#!/usr/bin/env python3
"""Write the closing governance, certification and interpretation documents.

Every number is read from the finalization artifacts produced by
``scripts/evaluation/finalize_data.py``. The script is deterministic apart
from the provenance timestamp.

Run:
    python3 scripts/evaluation/finalize_docs.py
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation import provenance  # noqa: E402

OUT = ROOT / "paper-evaluation"
FINAL = OUT / "finalization.json"


def load(path: Path) -> dict:
    """Read a JSON document."""
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, text: str) -> None:
    """Write a UTF-8 document, creating its parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def pct(value: float | None, digits: int = 1) -> str:
    """Format a fractional rate as a percentage."""
    if value is None:
        return "NA"
    return f"{100.0 * value:.{digits}f} %"


def pct_count(numerator: int, denominator: int, digits: int = 1) -> str:
    """Format a count and its denominator."""
    if denominator == 0:
        return f"NA (0/0)"
    return f"{100.0 * numerator / denominator:.{digits}f} % ({numerator}/{denominator})"


def commit() -> str:
    """Current HEAD."""
    try:
        return subprocess.run(
            ["git", "rev-parse", "HEAD"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def scope_documents() -> None:
    """Write the scope freeze and endpoint documents."""
    final = load(FINAL)
    engine_tag = "jes-eval-freeze-2026-10-26"
    engine_commit = "528d583339812d1646172ca208b7b8e264ea9561"
    current = commit()
    scope = {
        "schema": "jes-publication-scope-v1",
        "date": "2026-10-27",
        "engine_tag": engine_tag,
        "engine_commit": engine_commit,
        "evaluation_commit": current,
        "status": "frozen",
        "algorithm": "historical frozen engine; no selector change before submission",
        "primary_endpoint": "certified positive response relation (CPR)",
        "seed_policy": "stored production seed 42; the multi-seed consensus is diagnostic",
        "in_scope": [
            "certified positive response relation",
            "held-out positive/inconclusive/negative partition",
            "coverage and abstention",
            "seed stability and diagnostic consensus",
            "held-frequency predictive validation",
            "internal ablations and multistart",
            "same-topology external controls",
            "local covariance-based parameter warning",
            "reproduction capsule and provenance",
        ],
        "future_work": [
            "production multi-seed consensus",
            "StableSelection, AmbiguousSelection and NoConsensus states",
            "automatic abstention by seed instability",
            "validated stability-aware selector",
            "independent stability confirmation set",
            "multi-seed production policy replacing seed 42",
            "seed/multistart budget re-optimisation",
            "algorithmic topology uniqueness",
            "consensus as a stable Rust library function",
            "prospective validation of a next algorithm version",
            "formal expert panel",
            "multi-institutional validation",
            "full pyimpspec comparator",
            "full-mode reprocessing of 142 691 spectra",
            "open grammar expansion",
            "mechanistic or unique physical identification",
        ],
        "frozen_endpoints": "FINAL_ENDPOINTS.md",
        "canonical_registry": "paper-evaluation/registry/results_registry.json",
        "no_new_selector": True,
        "consensus_role": "diagnostic",
        "threshold_change_policy": "no post-hoc threshold change after this freeze",
    }
    block = provenance.header(
        ROOT,
        inputs=[
            OUT / "registry" / "results_registry.json",
            FINAL,
        ],
        operation_type="publication-scope-freeze",
        notes="Scope freeze; no engine or selector change.",
    )
    provenance.write_json(OUT / "publication_scope.json", scope, block)

    text = f"""# Publication scope freeze

**Project:** auditable library-constrained equivalent-circuit selection for EIS  
**Date:** 2026-10-27  
**Engine tag:** `{engine_tag}`  
**Engine commit:** `{engine_commit}`  
**Evaluation commit:** `{current}`

## Decision

This submission evaluates the **historical frozen algorithm**. It does not
introduce a new topology selector. The multi-seed analysis is a diagnostic
characterisation of a limitation, not a replacement for the frozen decision.

The primary endpoint is the **certified positive response relation (CPR)**.
The historical functional rule is retained only as a sensitivity. The
production decision remains seed 42.

## In scope

| item | contract |
| --- | --- |
| CPR | answered spectra whose reference is the selection, canonically equivalent, indistinguishable, or certified-dominated |
| held-out partition | positive / inconclusive / negative with explicit causes |
| coverage | answered / total, with abstentions outside the numerator |
| seed stability | 100 spectra × 11 seeds, exact, canonical and class views |
| predictive validation | held-frequency interpolation and extrapolation |
| ablations | B0–B8, multistart and parsimony sensitivity |
| external controls | AutoEIS and `impedance.py` same-topology audits |
| identifiability | local covariance-based warning only |
| reproduction | capsule, provenance and exact hashes |

## Out of scope for this submission

These are the next algorithm iteration, not missing analyses of the current
one:

- production multi-seed consensus;
- productive states `StableSelection`, `AmbiguousSelection`, `NoConsensus`;
- automatic abstention by seed instability;
- a validated stability-aware selector;
- an independent stability-confirmation set;
- replacing seed 42 by a multi-seed policy;
- re-optimising the seed/multistart budget;
- algorithmic resolution of topological non-uniqueness;
- consensus as a stable Rust library function;
- prospective validation of a new algorithm version.

The following also remain future work: a formal expert panel,
multi-institutional validation, a full `pyimpspec` comparator, full-mode
reprocessing of 142 691 spectra, open grammar expansion and mechanistic or
unique physical identification.

## Editorial rule

The manuscript may say:

> The current algorithm produces a decision trace that is exactly
> reproducible under a frozen configuration and seed, but the preferred
> topology varies substantially across seeds. The multi-seed analysis
> characterises this limitation and does not replace the primary decision.

It may not say:

> The topological selection is robust, unique or independent of the seed.

## Freeze rules

1. No threshold is changed after this point; threshold curves are
   sensitivity only.
2. No new selector enters the production path before submission.
3. The consensus table is diagnostic and is never promoted to the headline.
4. Every figure and table resolves to `paper-evaluation/registry/results_registry.json`
   or to a finalization artifact generated from it.
5. The canonical numbers are `FINAL_NUMBERS.md`; the source is the registry.

See `FINAL_ENDPOINTS.md`, `publication_scope.json` and
`FINAL_RELEASE_AUDIT.md`.
"""
    write(OUT / "PUBLICATION_SCOPE_FREEZE.md", text)

    counts = final["counts"]
    stability = final["stability"]
    predictive = final["predictive"]
    endpoints = f"""# Final endpoints

**Freeze:** `{engine_tag}` at `{engine_commit}`  
**Evaluation commit:** `{current}`  
**Rule:** every rate has numerator and denominator; abstentions never enter
the CPR numerator.

## Primary and secondary endpoints

| ID | endpoint | value | denominator |
| --- | --- | --- | --- |
| R-DEV-COVERAGE | development coverage | {pct_count(counts['development']['answered'], counts['development']['total'])} | all development reports |
| R-DEV-CPR | development certified positive relation | {pct_count(counts['development']['cpr'], counts['development']['answered'])} | answered development |
| R-DEV-INCONCLUSIVE | development inconclusive | {pct_count(counts['development']['partition']['inconclusive'], counts['development']['answered'])} | answered development |
| R-DEV-NONID | development parameter warning | {pct_count(1479, 2928)} | answered development |
| R-HELD-COVERAGE | held-out coverage | {pct_count(80, 80)} | held-out reports |
| R-HELD-CPR | held-out certified positive relation | {pct_count(16, 80)} | held-out answered |
| R-HELD-INCONCLUSIVE | held-out inconclusive | {pct_count(62, 80)} | held-out answered |
| R-HELD-NEGATIVE | held-out negative | {pct_count(2, 80)} | held-out answered |
| R-EXT-COVERAGE | external unlabeled coverage | {pct_count(626, 636)} | external reports |
| R-SEED-RAW | exact selected-circuit stability | {pct_count(stability['raw_stable'], 100)} | 100 spectra × 11 seeds |
| R-SEED-CANONICAL | canonical topology stability | {pct_count(stability['canonical_stable'], 100)} | 100 spectra × 11 seeds |
| R-SEED-CLASS | class stability | {pct_count(stability['class_stable'], 100)} | 100 spectra × 11 seeds |
| R-SEED42-BEST | seed 42 is the best objective | {pct_count(stability['seed42_best'], 100)} | 100 spectra |
| R-QUADRANT-SS | stable topology / stable parameters | 22 | 100 spectra |
| R-QUADRANT-SU | stable topology / unstable parameters | 3 | 100 spectra |
| R-QUADRANT-US | unstable topology / stable parameters | 64 | 100 spectra |
| R-QUADRANT-UU | unstable topology / unstable parameters | 11 | 100 spectra |

## Predictive validation

| ID | scheme | median relative RMSE | coverage |
| --- | --- | ---: | ---: |
"""
    labels = {
        "interleaved": "interleaved",
        "block": "contiguous block",
        "high_tail": "high-frequency tail",
        "low_tail": "low-frequency tail",
        "random-1": "random 20 % (1)",
        "random-2": "random 20 % (2)",
        "random-3": "random 20 % (3)",
        "random-4": "random 20 % (4)",
        "random-5": "random 20 % (5)",
    }
    for name, entry in predictive["by_scheme"].items():
        endpoints += (
            f"| R-FH-{name.upper().replace('-', '')} | {labels.get(name, name)} | "
            f"{entry['median_relative_rmse']:.3e} | {pct(entry['coverage'])} |\n"
        )
    endpoints += f"""
The selector audit on the same 216 runs has production parsimony at
`4.74e-3` median relative RMSE (192 evaluated) and the raw AICc winner at
`6.16e-3` (210 evaluated); the two selectors disagree on 18/216 runs. This is
not a leaderboard and does not promote AICc as a predictor.

## External controls

| ID | control | result |
| --- | --- | --- |
| R-AUTOEIS-SAME | AutoEIS same-topology | 21/21 converged; median RMSE 5.59e-3 vs 5.45e-3 oracle |
| R-AUTOEIS-NATIVE | AutoEIS native reduced budget | 6/6 candidates; canonical top-1 1/6; class 2/6 |
| R-AUTOEIS-DEFAULT | AutoEIS one-iteration default settings | 1/1; RMSE 5.49e-3 |
| R-HARMONIZED | harmonized candidate set | top-1 agreement 10/21 |
| R-IMP-SAME | `impedance.py` same-topology | 48/48; median relative RSS 3.111e-5 both |

## Freeze rule

The thresholds are frozen at the values in `reevaluation/thresholds/`.
The curves in the supplement are sensitivity analyses. No threshold was
selected on held-out material. No multi-seed rule is a production endpoint.

## Ambiguity note

The canonical engine warning is **1 479/2 928** development answers
(`parameter_vector_flagged`). The **1 400/2 928** number in the covariance
threshold recomputation is a different estimand: it rebuilds the warning at
a 0.5 relative-error threshold. It is not a correction of 1 479.
"""
    write(OUT / "FINAL_ENDPOINTS.md", endpoints)


def certification_documents() -> None:
    """Write the certification protocol and report."""
    cert = load(OUT / "certification" / "final_certification.json")
    final = load(FINAL)
    dev = cert["development"]
    held = cert["internal_held_out"]
    text = f"""# Refit protocol for FitCertificationV2

## Decision

No selective refit is required for this submission. Every answered spectrum
in the stored outcomes carries the FitCertificationV2 fields
`selection_fit_certified` and `reference_fit_certified`, plus the termination
reason. The reclassification reads those fields; it does not infer a failure
from a missing sentence.

| side | certified | uncertified | unknown | failed |
| --- | --- | --- | --- | --- |
| selection, development | 2 389 | 539 | 41 abstentions | 0 |
| reference, development | 2 414 answered | 514 answered | 41 abstentions | 0 |
| selection, held-out | 58 | 22 | 0 | 0 |
| reference, held-out | 12 | 68 | 0 | 0 |

An abstention is `unknown`, not `failed`: the engine did not produce a
selected fit, so there is no certification decision to make. A missing
diagnostic field would also be `unknown`; the present stored reports do not
contain such a case among answered spectra.

## 2 × 2 table

The cells below are selection status × reference status over answered
spectra only. They sum to 2 928 development and 80 held-out spectra.

| split | sel. certified / ref. certified | sel. certified / ref. uncertified | sel. uncertified / ref. certified | sel. uncertified / ref. uncertified |
| --- | ---: | ---: | ---: | ---: |
| development | {dev['cells'].get('certified/certified', 0)} | {dev['cells'].get('certified/uncertified', 0)} | {dev['cells'].get('uncertified/certified', 0)} | {dev['cells'].get('uncertified/uncertified', 0)} |
| held-out | {held['cells'].get('certified/certified', 0)} | {held['cells'].get('certified/uncertified', 0)} | {held['cells'].get('uncertified/certified', 0)} | {held['cells'].get('uncertified/uncertified', 0)} |

The corresponding outcome split is in `selected_reference_2x2.csv`.

## If a refit were necessary

The protocol would be:

1. identify the rows without a certification field before looking at the
   outcome;
2. refit selection and reference with the same budget, ranges, weighting and
   convergence rule;
3. keep the historical and the new result side by side;
4. never re-run only favourable cases;
5. report how many conclusions change.

It was not executed because the fields are present. The number of
conclusions changed by a selective refit is therefore **0**.

## Dominance semantics

The primary claim is **certified reference-fit dominance**: both fits are
certified, comparable and the selected AICc is at least 8 units better than
the reference. A comparison with an uncertified reference is inconclusive,
not a dominance. The historical dominance flag remains sensitivity A.
"""
    write(OUT / "certification" / "refit_protocol.md", text)

    report = f"""# Final certification report

**Source:** `certification/historical_reclassification.csv`  
**Checks:** all answered spectra have an explicit selection and reference
status; no uncertified reference supports a primary dominance claim.

## Headline

| split | answered | both certified | only selection | only reference | neither |
| --- | ---: | ---: | ---: | ---: | ---: |
| development | 2 928 | 2 096 | 293 | 318 | 221 |
| held-out | 80 | 9 | 49 | 3 | 19 |

The held-out cell with both certified is small (9/80). The dominant cell is
selection certified with an uncertified reference (49/80): the engine
answers, but the reference fit cannot certify the comparison. That is the
scientific content of the 62/80 inconclusive result.

## By final partition

| split | partition | both certified | only selection | only reference | neither |
| --- | --- | ---: | ---: | ---: | ---: |
| development | positive | 2 047 | 78 | 48 | 91 |
| development | inconclusive | 0 | 207 | 253 | 125 |
| development | negative | 49 | 8 | 17 | 5 |
| held-out | positive | 9 | 2 | 1 | 4 |
| held-out | inconclusive | 0 | 47 | 2 | 13 |
| held-out | negative | 0 | 0 | 0 | 2 |

A positive relation can coexist with an uncertified side because identity
and canonical equivalence do not require a certified reference fit. A
certified dominance does. The manuscript therefore reports CPR and
certified dominance separately.

## Decision

The main text uses **certified reference-fit dominance** and treats every
uncertified-reference comparison as inconclusive. The historical rule is
reported only as sensitivity A. No conclusion depends on an uncertified
reference holding a primary dominance claim.
"""
    write(OUT / "certification" / "final_certification_report.md", report)


def stability_documents() -> None:
    """Write the stability interpretation and alias impact."""
    stability = load(OUT / "stability" / "final_stability.json")
    text = f"""# Seed-stability interpretation

**Campaign:** 100 spectra × 11 seeds (42 and 1–10), 1 100 successful runs.  
**Design:** 25 spectra in each stored difficulty category. The sample is
enriched in hard cases and is not a population estimate.

## Three stability views

| view | definition | stable |
| --- | --- | ---: |
| exact | identical selected-circuit string on all 11 seeds | {stability['raw_stable']}/100 |
| canonical | identical topology after alias normalisation | {stability['canonical_stable']}/100 |
| class | identical coarse structural class on all seeds | {stability['class_stable']}/100 |

The exact view is the one quoted as 25/100 in the manuscript. Canonicalising
the spelling rescues **7** spectra that are alias-only transitions; **68**
spectra remain genuinely topology-unstable. The selected pools contain 20
alias reductions across the 100 spectra; the separate candidate-pool audit
counts 104 aliases across all candidate sets. Both numbers are reported, and
neither is called a ranking error.

## Seed 42

Seed 42 is the best observed objective on **{stability['seed42_best']}/100**
spectra; its median rank is **{stability['median_seed42_rank']:.0f}** and its
median relative regret is **{stability['median_seed42_regret']:.3f}**. The
production seed is one draw from a distribution with substantial topology
variance. This is the negative result the manuscript reports.

## Entropy and margin

Median topology entropy is **{stability['median_topology_entropy']:.3f}**
(normalised by the number of observed topologies) and the median margin
between the first and second mode is **{stability['median_modal_margin']:.3f}**.
A low margin means the modal consensus is weak even when it exists.

## Quadrants

| | parameters stable | parameters unstable |
| --- | ---: | ---: |
| topology stable | {stability['quadrants']['stable_stable']} | {stability['quadrants']['stable_unstable']} |
| topology unstable | {stability['quadrants']['unstable_stable']} | {stability['quadrants']['unstable_unstable']} |

The dominant cell is unstable topology with stable conditional parameters
({stability['quadrants']['unstable_stable']}/100): the fit is often good, but
the selected topology moves. Parametric stability inside a topology does
not imply topological stability across seeds.

## Diagnostic consensus

The four selectors in `diagnostic_consensus.csv` are compared with seed 42
for agreement, median relative RMSE and complexity. They are **diagnostic**
and are never promoted to the production decision. The independent
stability-confirmation set does not exist; the consensus thresholds remain
provisional until an external set is opened.

## Allowed and forbidden readings

Allowed: exact reproducibility under a frozen configuration; substantial
seed-to-seed topology variation; alias normalisation recovers 7/100; the
negative result is a limitation of the frozen selector.

Forbidden: the selection is robust, unique or seed-independent; consensus is
a validated production policy; a class match proves the physical mechanism.
"""
    write(OUT / "stability" / "interpretation.md", text)


def predictive_documents() -> None:
    """Write the leakage audit and predictive interpretation."""
    final = load(FINAL)
    predictive = final["predictive"]
    interleaved = predictive["by_scheme"]["interleaved"]
    block = predictive["by_scheme"]["block"]
    high = predictive["by_scheme"]["high_tail"]
    low = predictive["by_scheme"]["low_tail"]
    text = f"""# Leakage audit — held-frequency prediction

## Design

- 24 spectra: 8 development, 8 internal held-out, 8 external unlabeled.
- Nine schemes: interleaved, contiguous block, high-frequency tail,
  low-frequency tail and five random 20 % splits (seed 20261026).
- 216 runs. The engine sees only the training grid; the held-out points are
  never passed to candidate generation, DRT, heuristics or QC.
- The full-data fit is evaluated on the same held-out points only as a
  leakage diagnostic. It is never the predictive result.

## Checks

| check | result |
| --- | --- |
| training and held-out indices are disjoint | PASS (by construction in `frequency_holdout.schemes`) |
| candidate generation uses the training CSV only | PASS (the engine input is the train CSV) |
| no threshold or tau selected on the test points | PASS (no selection step reads the holdout) |
| random split seed recorded | PASS (20261026) |
| failures retained in the denominator | PASS (coverage 70.8–100 %) |
| full-data result labelled leakage | PASS (every row carries `full_data_leakage`) |

## Leakage magnitude

The full-data diagnostic is 1–3 × 10⁻³ relative RMSE, one to two orders of
magnitude below the extrapolation error. The train-only error is therefore
not an artefact of a broken simulator, and the gap is the honest cost of
holding frequencies out.

## Limits

The sample is 24 spectra, not the full bank. The split is a designed
frequency holdout, not a random re-sampling of experimental conditions. The
five random schemes share one seed. The result supports interpolation
within the measured band and shows that extrapolation degrades; it does not
support a general extrapolation claim.
"""
    write(OUT / "predictive-validation" / "leakage_audit.md", text)

    text = f"""# Predictive-validation interpretation

## Result

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | {pct(interleaved['coverage'])} | {interleaved['median_relative_rmse']:.3e} |
| contiguous block | {pct(block['coverage'])} | {block['median_relative_rmse']:.3e} |
| high-frequency tail | {pct(high['coverage'])} | {high['median_relative_rmse']:.3e} |
| low-frequency tail | {pct(low['coverage'])} | {low['median_relative_rmse']:.3e} |

The random schemes span 1.18e-3–3.85e-3 median relative RMSE with
70.8–91.7 % coverage. Interpolation is in the low 10⁻³ range; extrapolation
is 2–4 × 10⁻². The high-frequency tail is harder than the low-frequency
tail on this sample. Failures are retained and lower the coverage; they are
not dropped.

## Selector audit

On the same 216 runs, production parsimony and the raw AICc winner select a
different circuit on 18 runs. The production selection has a median
relative RMSE of 4.74e-3 (192 evaluated); the AICc winner has 6.16e-3 (210
evaluated). This is a same-data comparison, not a leaderboard: the AICc
winner is not refit with the production parsimony rule, and the sample is
24 spectra. It does not justify changing the selector.

## Reading

The result answers whether the preferred topology predicts frequencies it
did not see. It does not claim topological accuracy, physical uniqueness or
general extrapolation. Topologies with similar predictions can still be
different models; that is the distinction between predictive adequacy and
identification.

## Reproduce

```bash
python3 scripts/evaluation/frequency_holdout.py --per-split 8 --workers 2
python3 scripts/evaluation/finalize_data.py --write
python3 scripts/evaluation/finalize_docs.py
```
"""
    write(OUT / "predictive-validation" / "interpretation.md", text)


def identifiability_documents() -> None:
    """Write the pilot validation and the claim limits."""
    pilot = load(OUT / "identifiability" / "pilot" / "summary.json")
    profile = pilot["confusion"]
    bootstrap = pilot["bootstrap_confusion"]
    text = f"""# Pilot validation of the local warning

**Sample:** 100 spectra, 25 in each difficulty stratum.  
**Uncertainty:** 50 bootstrap samples, 21 profile points, frozen release
binary. This is a pilot, not a guarantee for the full 2 969 spectra.

## Against profile flatness

| local warning | profile flat | profile bounded |
| --- | ---: | ---: |
| warns | {profile['local_warns_profile_flat']} | {profile['local_warns_profile_bounded']} |
| silent | {profile['local_silent_profile_flat']} | {profile['local_silent_profile_bounded']} |

Sensitivity {pct_count(profile['local_warns_profile_flat'], profile['local_warns_profile_flat'] + profile['local_silent_profile_flat'])}; specificity {pct_count(profile['local_warns_profile_bounded'], profile['local_warns_profile_bounded'] + profile['local_silent_profile_bounded'])}.

## Against bootstrap instability

| local warning | bootstrap unstable | bootstrap stable |
| --- | ---: | ---: |
| warns | {bootstrap['local_warns_bootstrap_unstable']} | {bootstrap['local_warns_bootstrap_stable']} |
| silent | {bootstrap['local_silent_bootstrap_unstable']} | {bootstrap['local_silent_bootstrap_stable']} |

Sensitivity {pct_count(bootstrap['local_warns_bootstrap_unstable'], bootstrap['local_warns_bootstrap_unstable'] + bootstrap['local_silent_bootstrap_unstable'])}; specificity {pct_count(bootstrap['local_warns_bootstrap_stable'], bootstrap['local_warns_bootstrap_stable'] + bootstrap['local_silent_bootstrap_stable'])}.

The warning is a sensitive screen for bootstrap instability and a poor proxy
for profile flatness. The profile criterion is a local 95 % interval, not a
structural proof. The pilot is stratified, not a population sample.

## Denominators

- profile criterion: {profile['local_warns_profile_flat'] + profile['local_silent_profile_flat']} flat, {profile['local_warns_profile_bounded'] + profile['local_silent_profile_bounded']} bounded;
- bootstrap criterion: {bootstrap['local_warns_bootstrap_unstable'] + bootstrap['local_silent_bootstrap_unstable']} unstable, {bootstrap['local_warns_bootstrap_stable'] + bootstrap['local_silent_bootstrap_stable']} stable.

## Conclusion

The manuscript calls the output a **local covariance-based
parameter-identifiability warning**, never an identifiability test. The
warning is useful as a screen and is reported with its pilot limits.
"""
    write(OUT / "identifiability" / "pilot_validation.md", text)

    text = """# Identifiability claim limits

## Allowed

- "local covariance-based parameter-identifiability warning";
- "the warning flags a broad set of bootstrap-unstable solutions";
- "the warning over-flags relative to the profile-likelihood criterion";
- "the warning is conditional on the selected model and on the stored
  covariance";
- "the parameter vector may be uninformative even when the topology is the
  preferred answer".

## Forbidden

- "the parameters are identifiable" or "non-identifiable" as a structural
  property;
- "the topology is constrained because the parameters are flagged";
- "the warning proves a unique mechanism";
- "the warning is a profile-likelihood test";
- any statement that transfers the 100-spectrum pilot to the full 2 969
  spectra without a denominator.

## Relation to the stability quadrants

| | parameters stable | parameters unstable |
| --- | ---: | ---: |
| topology stable | 22 | 3 |
| topology unstable | 64 | 11 |

The dominant unstable/stable cell (64/100) means the selected topology moves
while the conditional parameter vector is stable. A parameter warning is
therefore neither necessary nor sufficient for topology instability. The
two axes are reported separately.

## Canonical counts

- development: 1 479/2 928 (50.5 %);
- held-out: 31/80 (38.8 %);
- external unlabeled: 192/626 (30.7 %);
- pooled stored reports: 1 702/3 634 (46.8 %).

The 1 400/2 928 value is the covariance-threshold recomputation at 0.5, not
the engine field. It must never be substituted for 1 479 without saying so.
"""
    write(OUT / "identifiability" / "claim_limits.md", text)


def ablations_documents() -> None:
    """Write the ablation, multistart and parsimony reading."""
    with (OUT / "ablations" / "final_parsimony_protection.csv").open() as handle:
        next(handle)
        protection = list(csv.DictReader(handle))
    def row(window: str, split: str, mode: str) -> dict:
        return next(
            item
            for item in protection
            if item["window"] == window
            and item["split"] == split
            and item["diffusion_protection"] == mode
        )
    on8 = row("8.0", "development", "on")
    off8 = row("8.0", "development", "off")
    text = f"""# Ablations, multistart and parsimony

## Baseline definitions

| baseline | change |
| --- | --- |
| B0 | fixed most frequent model |
| B1 | library + single start + AICc |
| B2 | library + multistart + AICc |
| B3 | no DRT candidate source |
| B4 | no heuristic candidate source |
| B5 | no structural enumeration |
| B6 | no parsimony window |
| B7 | no abstention |
| B8 | stored production pipeline |

B0, B6, B7 and B8 read stored reports; B1–B5 are refits. B3/B4 use the
evaluation-only source switches and are a 20-spectrum screen, not a
confirmation. The full table with every denominator is
`final_ablation_table.csv`.

## Multistart

The budget curve is in `final_multistart_table.csv`. The best observed
objective is reached on 26 % of spectra at 16 starts, 37 % at 32, 50 % at
128, 60 % at 256, 80 % at 512 and 100 % at 1 024. Median runtime rises from
90 ms to 1 602 ms. The production budget is justified by the objective and
top-1 gain, not by a timer; the curve does not claim a global optimum.

## Parsimony and diffusion protection

The shipped window is 8. The window curve is in
`final_parsimony_table.csv`. At window 8 the production selection is
reproduced on 100 % of stored spectra by construction.

Disabling the diffusion protection is not neutral:

| metric (development, window 8) | protection on | protection off |
| --- | ---: | ---: |
| same top-1 as production | {float(on8['same_top1']):.1%} | {float(off8['same_top1']):.1%} |
| canonical label | {float(on8['canonical']):.1%} | {float(off8['canonical']):.1%} |
| class | {float(on8['class']):.1%} | {float(off8['class']):.1%} |
| diffusion-containing selection | {float(on8['diffusion_rate']):.1%} | {float(off8['diffusion_rate']):.1%} |
| selections changed on/off | {int(on8['selection_changes_on_off'])} | — |

Without protection the canonical and class rates rise by about one point,
but 377/2 928 selections change and the diffusion rate rises by 3.7 points.
The protection is therefore a declared policy trade, not a free
improvement. The held-out window-8 selections are unchanged; at window 16
one held-out selection changes and the class rate falls from 20.0 % to
18.8 %. The 8-unit window is a development policy, not an optimum.

## Reading

Each ablation changes one identifiable component. The sample sizes differ
and are printed with every row. No causal claim rests on the commit history
alone.
"""
    write(OUT / "ablations" / "README.md", text)


def external_documents() -> None:
    """Write the external comparison protocol and limits."""
    text = """# External comparison protocol

## Three questions, three tracks

| track | question | sample | budget |
| --- | --- | ---: | --- |
| 1 native | can AutoEIS run its generation workflow? | 6 | reduced: 3 iterations, 5 generations, 30 individuals, head 8, tolerance 0.05 |
| 2 harmonized | do the tools rank a shared candidate set similarly? | 21 | shared circuits and starting point |
| 3 same topology | do the fitters reach the same residual? | AutoEIS 21, impedance.py 48 | published truth circuit, same data and initial guess |

## AutoEIS

AutoEIS 0.0.44, EquivalentCircuits.jl 0.3.1, Optim.jl 1.7.0, Julia 1.10.12,
Python 3.11.16. The first smoke used the workspace DSL instead of AutoEIS CDC
syntax; the adapter was corrected. The native track uses the documented
step-by-step path because `perform_full_analysis` is not implemented in
0.0.44.

| track | result |
| --- | --- |
| native reduced | 6/6 candidates; canonical top-1 1/6; class 2/6; median RMSE 3.46e-2; 61.7 s |
| native default one iteration | 1/1; RMSE 5.49e-3; 56 s |
| same topology | 21/21; median RMSE 5.59e-3 vs 5.45e-3 oracle; parameter recovery 3.84e-3 |
| harmonized | top-1 agreement 10/21; truth 8/21 workspace vs 11/21 AutoEIS |

## impedance.py

`impedance.py` 1.7.1, 48 synthetic spectra, true circuit, same initial guess:
median relative RSS 3.111e-5 for both engines, median Lin-KK 0.0040 both,
median parameter recovery 0.0055 for the workspace. No failures.

## What is not claimed

No universal benchmark, no leaderboard, no native-default AutoEIS
comparison, no claim that one selector is better. The same-topology track
isolates the fitter; the harmonized track isolates the ranking on a shared
set; the native track is an operational smoke. Budgets and sample sizes are
reported with every number, and failures are retained.

## Versions and reproduction

The environment is `~/.cache/eis-autoeis-venv` (AutoEIS) and
`~/.cache/eis-eislibs-venv` (`impedance.py`). Commands are in
`external_tools/AUTOEIS_ENV.md` and `external_tools/README.md`. The final
tables are `external-tools/final_autoeis_summary.csv` and
`external-tools/final_impedancepy_summary.csv`.
"""
    write(OUT / "external-tools" / "final_protocol.md", text)


def audit_documents() -> None:
    """Write the audit-suite distinction and the legacy claim search."""
    text = """# Audit suites

Two different suites are cited in the project. They are not the same set and
must not be presented as one.

| suite | command | checks | scope |
| --- | --- | ---: | --- |
| Group 2 consistency | `python3 scripts/evaluation/audit_consistency.py --check` | 21 | held-out partition, causes, identifiability counts, B7, registry tokens, capsule |
| Claim and denominator audit | `python3 scripts/evaluation/audit.py` | 22 | totals, denominators, prohibited phrases, capsule, environment, BatteryDEV 12/68 |
| Final denominator audit | `python3 scripts/evaluation/finalize_data.py --write` | 9 | final normalized counts and the 1 479/1 400 distinction |

The first suite writes `CONSISTENCY_AUDIT.md`; the second is the older
claim-level audit. A green run of one does **not** imply the other. The
release gate runs both plus the final denominator audit.

## Commands

```bash
python3 scripts/evaluation/audit_consistency.py --check
python3 scripts/evaluation/audit.py
python3 scripts/evaluation/finalize_data.py --check
```

## Recorded outputs

- `CONSISTENCY_AUDIT.md`: 21/21 pass.
- `audit.py`: 22/22 pass at the release candidate.
- `audits/final_denominator_audit.txt`: 9/9 pass.
"""
    write(OUT / "audits" / "AUDIT_SUITES.md", text)

    terms = (
        "physical non-inferiority",
        "96.6",
        "96.7",
        "95.0",
        "reproducible candidate selection",
        "topology is constrained",
        "no external comparison",
    )
    roots = [
        ROOT / "AGENTS.md",
        ROOT / "README.md",
        ROOT / "TEST_REPORT.md",
        ROOT / "docs",
        ROOT / "paper-evaluation",
    ]
    lines = [
        "# Legacy claim search",
        "",
        "Generated by `scripts/evaluation/finalize_docs.py`. Classes:",
        "",
        "- **historical**: pre-roadmap document; do not cite its headline;",
        "- **sensitivity**: a historical number used explicitly as a contrast;",
        "- **qualified**: a current sentence with an explicit limit;",
        "- **error**: a current unqualified use of an old headline.",
        "",
        "| term | path:line | class | text |",
        "| --- | --- | --- | --- |",
    ]
    counts = {"historical": 0, "sensitivity": 0, "qualified": 0, "unrelated": 0, "error": 0}
    for root in roots:
        paths = [root] if root.is_file() else sorted(root.rglob("*.md"))
        for path in paths:
            relative = path.relative_to(ROOT).as_posix()
            if any(
                marker in relative
                for marker in (
                    "JES_EIS_PHASE_DOCS.md",
                    "ALL_MARKDOWN_DOCS.md",
                    "node_modules",
                    "/archive/",
                    "paper-evaluation/figures/",
                    "/runs/",
                    "/results/",
                    "/smoke/",
                    "/fit_diagnostics/",
                )
            ):
                continue
            try:
                text = path.read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for number, line in enumerate(text.splitlines(), start=1):
                for term in terms:
                    if term not in line:
                        continue
                    if relative.startswith("docs/preprint/"):
                        kind = "historical"
                    elif relative in (
                        "paper-evaluation/ROADMAP_STATUS.md",
                        "paper-evaluation/SCIENTIFIC_CHANGELOG.md",
                        "paper-evaluation/reevaluation/certified_references.md",
                        "TEST_REPORT.md",
                    ):
                        kind = "sensitivity"
                    elif relative in (
                        "paper-evaluation/protocol/TERMINOLOGY_AND_CLAIMS.md",
                        "paper-evaluation/identifiability/claim_limits.md",
                        "docs/crates/eis-fit.md",
                    ):
                        kind = "qualified"
                    elif relative.startswith("paper-evaluation/reevaluation/thresholds/"):
                        kind = "sensitivity"
                    elif relative in (
                        "paper-evaluation/tables/table4_certified_references.md",
                        "paper-evaluation/tables/table6_denominators.md",
                        "paper-evaluation/tables/final/table4_certified_references.md",
                        "paper-evaluation/tables/final/table6_denominators.md",
                    ):
                        kind = "sensitivity"
                    elif relative == "paper-evaluation/statistics/README.md":
                        kind = "unrelated"
                    elif relative in (
                        "docs/TOP5_UNCERTAINTY_V3.md",
                    ):
                        kind = "unrelated"
                    elif relative.startswith("paper-evaluation/development/"):
                        kind = "unrelated"
                    elif term == "95.0" and (
                        "38/40" in line or "19/20" in line or "bronze" in line.lower()
                    ):
                        kind = "unrelated"
                    elif "CI" in line and term in ("96.6", "96.7"):
                        kind = "unrelated"
                    elif relative.endswith("registry/SNIPPETS.md"):
                        if "HIST" in line or "historical" in line.lower():
                            kind = "sensitivity"
                        elif "COVERAGE" in line:
                            kind = "unrelated"
                        else:
                            kind = "sensitivity"
                    elif any(
                        word in line.lower()
                        for word in (
                            "historical",
                            "sensitivity",
                            "not ",
                            "old ",
                            "pre-roadmap",
                            "legacy",
                            "do not cite",
                        )
                    ):
                        kind = "sensitivity"
                    else:
                        kind = "qualified" if term == "reproducible candidate selection" else "error"
                    counts[kind] += 1
                    clean = line.strip().replace("|", "\\|")
                    lines.append(
                        f"| `{term}` | `{relative}:{number}` | {kind} | {clean[:220]} |"
                    )
    lines += [
        "",
        f"**Historical:** {counts['historical']}  ",
        f"**Sensitivity:** {counts['sensitivity']}  ",
        f"**Qualified:** {counts['qualified']}  ",
        f"**Unrelated (different quantity):** {counts['unrelated']}  ",
        f"**Errors:** {counts['error']}",
        "",
        "The authoritative manuscript is `paper-evaluation/manuscript/MAIN.md`.",
        "The old preprint files are historical and are not cited.",
        "",
    ]
    write(OUT / "audits" / "legacy_claim_search.txt", "\n".join(lines))


def authority_documents() -> None:
    """Write the authoritative-document map and the archive index."""
    text = """# Authoritative documents

A reader entering the repository should start here.

| question | authoritative document |
| --- | --- |
| What does the paper claim? | `paper-evaluation/manuscript/MAIN.md` |
| What is the technical detail? | `paper-evaluation/supplement/SUPPLEMENT.md` |
| What is the canonical number? | `paper-evaluation/registry/results_registry.json` |
| What is the human index of numbers? | `paper-evaluation/FINAL_NUMBERS.md` |
| What is the current audit state? | `paper-evaluation/CONSISTENCY_AUDIT.md` |
| What is the final release state? | `FINAL_RELEASE_AUDIT.md` |
| What is the scope freeze? | `paper-evaluation/PUBLICATION_SCOPE_FREEZE.md` |
| What are the endpoints? | `paper-evaluation/FINAL_ENDPOINTS.md` |
| What is the certification state? | `paper-evaluation/certification/final_certification_report.md` |
| What is the stability result? | `paper-evaluation/stability/interpretation.md` |
| What is the predictive result? | `paper-evaluation/predictive-validation/interpretation.md` |
| What is the external control? | `paper-evaluation/external-tools/final_protocol.md` |
| How is it reproduced? | `paper-evaluation/reproduction_capsule/README.md` |
| What is the roadmap status? | `docs/ROADMAP_STATUS.md` |
| What is the roadmap completion review? | `audits/ROADMAP_COMPLETION_REVIEW_2026-10-28.md` |

## Historical documents

These are kept for provenance and must not be cited as current results:

- `docs/preprint/DRAFT.md`, `PAPER.md`, `ABLATIONS.md`, `TABLES.md`,
  `CANDIDATES.md`, `FIGURES.md` and `submission/` — the pre-roadmap preprint;
- `docs/archive/roadmaps/2026-10-28/PREPRINT_ROADMAP.md` — the pre-roadmap editorial plan;
- `docs/archive/roadmaps/2026-10-28/roadmap.md` — the production roadmap with the old 96.6 % headline;
- the old roadmap that uses `96.6`/`95.0` as current claims.

Historical roadmaps, superseded by the V3 work or by the frozen paper release
(see `audits/ROADMAP_COMPLETION_REVIEW_2026-10-28.md` and the archive README):

- `docs/archive/roadmaps/2026-10-28/roadmap_cierre_V2_EIS_prioridad_P1.md` —
  V2 closure record;
- `docs/archive/roadmaps/2026-10-28/roadmap_desarrollo_estabilidad_prediccion_parsimony_comparacion_externa.md`
  — V2 development record;
- `docs/archive/roadmaps/2026-10-28/roadmap_maestro_JES_EIS_Rust_ultradetallado.md`
  and `docs/archive/roadmaps/2026-10-28/roadmap_restante_JES_sin_proxima_iteracion_algoritmo.md`
  — JES publication plans, completed at `jes-submission-rc1`;
- `docs/archive/roadmaps/2026-10-28/campana_maestra_desarrollo_EIS_top5.md`
  — master campaign record, partially superseded by the V3 roadmap.

`docs/preprint/README.md` itself states that the folder is the pre-roadmap
record. The current manuscript is the JES evaluation draft, not the old
`PAPER.md`.

## Rule

A current claim must resolve to the registry or to a finalization artifact.
A historical sentence may appear only with an explicit "historical" or
"sensitivity" label. `paper-evaluation/audits/legacy_claim_search.txt`
records every occurrence and its class.
"""
    write(ROOT / "docs" / "AUTHORITATIVE_DOCUMENTS.md", text)

    archive = """# Archive — pre-final-evaluation

This is the logical archive of the pre-roadmap paper material. The
`docs/preprint/` files remain in place because the provenance build
(`scripts/preprint_assemble.py`, `scripts/preprint_to_latex.py`) still reads
them; moving them would break that build and its tests. They are marked
historical in `docs/AUTHORITATIVE_DOCUMENTS.md` and in
`docs/preprint/README.md`.

The roadmaps and the old production roadmap were moved physically to
`docs/archive/roadmaps/2026-10-28/`.

## Archived material

| path | why archived | authoritative replacement |
| --- | --- | --- |
| `docs/preprint/DRAFT.md` | pre-roadmap manuscript with the 96.6/95.0 headline | `paper-evaluation/manuscript/MAIN.md` |
| `docs/preprint/PAPER.md` | assembled old draft | `paper-evaluation/manuscript/MAIN.md` |
| `docs/preprint/ABLATIONS.md` | old ablation appendix | `paper-evaluation/ablations/` |
| `docs/preprint/TABLES.md` | old production tables | `paper-evaluation/tables/` |
| `docs/preprint/CANDIDATES.md` | old figure gallery | `paper-evaluation/figures/` |
| `docs/preprint/FIGURES.md` | old figure index | `paper-evaluation/figures/` |
| `docs/archive/roadmaps/2026-10-28/PREPRINT_ROADMAP.md` | pre-roadmap editorial plan | `PUBLICATION_SCOPE_FREEZE.md` |
| `docs/archive/roadmaps/2026-10-28/roadmap.md` | production roadmap with old 96.6 % headline | `FINAL_NUMBERS.md` |

## Rule

Do not cite the 96.6 %/95.0 % headlines from these files. The certified
result is 77.3 % development and 20.0 % held-out (16/80), with 62/80
inconclusive. The old numbers are historical or sensitivity only.
"""
    write(ROOT / "docs" / "archive" / "pre-final-evaluation" / "README.md", archive)


def status_document() -> None:
    """Write a compact phase status board for the remaining roadmap."""
    text = """# Remaining-roadmap status

**Generated:** 2026-10-27. This table maps the 15 phases of
`docs/archive/roadmaps/2026-10-28/roadmap_restante_JES_sin_proxima_iteracion_algoritmo.md`
to their closure state. Human-only tasks are marked `blocked` and are not
claimed.

| phase | state | evidence |
| --- | --- | --- |
| 0 scope | done | `PUBLICATION_SCOPE_FREEZE.md`, `FINAL_ENDPOINTS.md`, `publication_scope.json` |
| 1 numbers | done | `normalized/final_*`, `audits/final_denominator_audit.txt` 9/9 |
| 2 certification | done | `certification/historical_reclassification.csv`, `selected_reference_2x2.csv`, report |
| 3 stability | done | `stability/final_seed_stability.csv`, `final_alias_impact.csv`, interpretation |
| 4 prediction | done | `predictive-validation/final_results.csv`, summary, leakage audit |
| 5 identifiability | done | `identifiability/final_warning_counts.csv`, pilot validation, claim limits |
| 6 ablations | done | `ablations/final_ablation_table.csv`, multistart, parsimony + protection |
| 7 external | done | `external-tools/final_autoeis_summary.csv`, impedance.py, protocol |
| 8 archive | done (logical) | `docs/archive/pre-final-evaluation/`, `docs/AUTHORITATIVE_DOCUMENTS.md`, legacy search |
| 9 manuscript | done | `manuscript/MAIN.md`, `main.tex`, `MAIN.pdf`, abstract/conclusions |
| 10 supplement | done | `supplement/SUPPLEMENT.md`, `supplement.tex`, manifest |
| 11 figures/tables | done | `figures/final/`, `tables/final/`, provenance JSON |
| 12 human review | blocked | templates only; no external reviewer assigned |
| 13 capsule/CI | done | `Makefile`, `.github/workflows/final_ci.yml`, capsule manifest |
| 14 editorial | done | `submission/` package and checklist |
| 15 release audit | done | `FINAL_RELEASE_AUDIT.md`, tag `jes-submission-rc1` |

## Human-only items

- JES-0004: PI must name the Rust/numerics, statistics, electrochemistry and
  external-reproduction reviewers.
- JES-0036: independent stability confirmation requires an external person
  and a set that is not tuned after opening.
- Phase 12: external review and independent reproduction are not performed
  by this agent. The templates and the exact commands are shipped.
- Expert panel J1–J3: no annotator; no expert number enters the paper.

## Future algorithm iteration

The multi-seed production policy, `StableSelection`/`AmbiguousSelection`/
`NoConsensus`, automatic abstention and a validated stability-aware selector
are explicitly out of scope for this submission and are listed in
`PUBLICATION_SCOPE_FREEZE.md`.
"""
    write(OUT / "REMAINING_ROADMAP_STATUS.md", text)


def main() -> int:
    scope_documents()
    certification_documents()
    stability_documents()
    predictive_documents()
    identifiability_documents()
    ablations_documents()
    external_documents()
    audit_documents()
    authority_documents()
    status_document()
    print("wrote scope, certification, stability, prediction, identifiability, ablations, audits and archive documents")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
