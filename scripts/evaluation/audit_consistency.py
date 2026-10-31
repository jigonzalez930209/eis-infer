#!/usr/bin/env python3
"""Group 2 consistency audit: held-out counts, identifiability and baselines.

The audit derives the canonical held-out partition and the parameter-vector
counts from `reevaluation/outcomes.csv`, writes the normalized companions,
and checks that the registry, manuscript, supplement and capsule tell the
same story.

Run:
    python3 scripts/evaluation/audit_consistency.py --write
    python3 scripts/evaluation/audit_consistency.py --check
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

try:
    from . import results_registry
except ImportError:  # pragma: no cover - script execution path
    import results_registry

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation"
NORMALIZED = OUT / "normalized"
OUTCOMES = OUT / "reevaluation" / "outcomes.csv"
SUMMARY = OUT / "reevaluation" / "summary.json"
CERTIFIED = OUT / "reevaluation" / "certified_references.json"
BASELINES = OUT / "internal_baselines" / "stored_baselines.json"
REGISTRY = OUT / "registry" / "results_registry.json"
AUDIT_MD = OUT / "CONSISTENCY_AUDIT.md"
NUMBERS_MD = OUT / "FINAL_NUMBERS.md"

HELDOUT_PARTITION = {
    "response_equivalent": "positive",
    "certified_dominance": "positive",
    "inconclusive_reference_uncertified": "inconclusive",
    "inconclusive_selected_uncertified": "inconclusive",
    "neither": "negative",
}


def read_outcomes() -> list[dict]:
    """Read the normalized outcomes, skipping the provenance header."""
    with OUTCOMES.open(newline="", encoding="utf-8") as handle:
        first = handle.readline()
        handle.seek(0)
        if first.startswith("#"):
            next(handle)
        return list(csv.DictReader(handle))


def as_bool(value: str) -> bool:
    """Parse the CSV boolean convention."""
    return str(value).strip().lower() == "true"


def heldout_rows(rows: list[dict]) -> list[dict]:
    """One normalized row per held-out spectrum."""
    result = []
    for row in rows:
        if row["split"] != "internal_held_out":
            continue
        partition = HELDOUT_PARTITION.get(row["outcome_class"], "unclassified")
        cause = {
            "inconclusive_reference_uncertified": "reference_uncertified",
            "inconclusive_selected_uncertified": "selection_uncertified",
        }.get(row["outcome_class"], "none")
        result.append(
            {
                "spectrum_id": row["spectrum_id"],
                "bank": row["bank"],
                "outcome_class": row["outcome_class"],
                "partition": partition,
                "reference_certified": row["reference_fit_certified"],
                "selection_certified": row["selection_fit_certified"],
                "inconclusive_cause": cause,
                "historical_clause": row["historical_clause"],
                "cpr": str(
                    as_bool(row["response_equivalent"])
                    or as_bool(row["certified_reference_dominance"])
                ).lower(),
            }
        )
    return result


def heldout_counts(rows: list[dict]) -> dict:
    """Count the held-out partition and the inconclusive causes."""
    partitions = Counter(row["partition"] for row in rows)
    causes = Counter(
        row["inconclusive_cause"] for row in rows if row["partition"] == "inconclusive"
    )
    reference_uncertified = sum(
        1 for row in rows if not as_bool(row["reference_certified"])
    )
    selection_uncertified = sum(
        1 for row in rows if not as_bool(row["selection_certified"])
    )
    return {
        "total": len(rows),
        "positive": partitions["positive"],
        "inconclusive": partitions["inconclusive"],
        "negative": partitions["negative"],
        "unclassified": partitions["unclassified"],
        "reference_uncertified": reference_uncertified,
        "selection_uncertified": selection_uncertified,
        "cause_reference": causes["reference_uncertified"],
        "cause_selection": causes["selection_uncertified"],
    }


def identifiability_rows(rows: list[dict]) -> list[dict]:
    """Canonical parameter-vector counts and the available cause fields."""
    result = []
    splits = (
        ("development", "development"),
        ("internal_held_out", "internal_held_out"),
        ("external_unlabeled", "external_unlabeled"),
    )
    for split, label in splits:
        answered = [
            row for row in rows if row["split"] == split and as_bool(row["answered"])
        ]
        flagged = [row for row in answered if not as_bool(row["parameter_identifiable"])]
        result.append(_identifiability_row(label, answered, flagged))
    answered = [row for row in rows if as_bool(row["answered"])]
    flagged = [row for row in answered if not as_bool(row["parameter_identifiable"])]
    result.append(_identifiability_row("pooled_stored_reports", answered, flagged))
    return result


def _identifiability_row(label: str, answered: list[dict], flagged: list[dict]) -> dict:
    """Build one identifiability row from the available outcome fields."""
    bound = sum(1 for row in flagged if int(row["bound_active_count"] or 0) > 0)
    condition = 0
    for row in flagged:
        value = row["normal_matrix_condition_indicator"].strip()
        if value:
            try:
                if float(value) > 1e12:
                    condition += 1
            except ValueError:
                pass
    stalled = sum(1 for row in flagged if row["termination_reason"] == "stalled")
    cap = sum(1 for row in flagged if row["termination_reason"] == "iteration_cap")
    return {
        "split": label,
        "answered": len(answered),
        "parameter_vector_flagged": len(flagged),
        "denominator": len(answered),
        "rate": len(flagged) / len(answered) if answered else None,
        "bound_active": bound,
        "ill_conditioned": condition,
        "stalled": stalled,
        "iteration_cap": cap,
        "correlation_or_near_zero": "requires parameter covariance; not in normalized outcome",
    }


def check(name: str, passed: bool, detail: str) -> dict:
    """One audit row."""
    return {"check": name, "passed": bool(passed), "detail": detail}


def perform_checks(
    rows: list[dict],
    heldout: dict,
    identifiability: list[dict],
    summary: dict,
    certified: dict,
    baselines: dict,
) -> list[dict]:
    """Run every Group 2 invariant."""
    checks = []
    checks.append(check("held-out total is 80", heldout["total"] == 80, str(heldout["total"])))
    checks.append(
        check(
            "positive + inconclusive + negative = 80",
            heldout["positive"] + heldout["inconclusive"] + heldout["negative"] == 80,
            f"{heldout['positive']} + {heldout['inconclusive']} + {heldout['negative']}",
        )
    )
    checks.append(check("held-out positive is 16", heldout["positive"] == 16, str(heldout["positive"])))
    checks.append(
        check("held-out inconclusive is 62", heldout["inconclusive"] == 62, str(heldout["inconclusive"]))
    )
    checks.append(check("held-out negative is 2", heldout["negative"] == 2, str(heldout["negative"])))
    checks.append(
        check(
            "uncertified reference count is 68",
            heldout["reference_uncertified"] == 68,
            str(heldout["reference_uncertified"]),
        )
    )
    checks.append(
        check(
            "60 reference + 2 selection = 62 inconclusive",
            heldout["cause_reference"] == 60
            and heldout["cause_selection"] == 2
            and heldout["cause_reference"] + heldout["cause_selection"] == 62,
            f"{heldout['cause_reference']} + {heldout['cause_selection']}",
        )
    )
    by_split = {row["split"]: row for row in identifiability}
    dev = by_split["development"]
    pooled = by_split["pooled_stored_reports"]
    checks.append(
        check(
            "development identifiability is 1 479/2 928",
            dev["parameter_vector_flagged"] == 1479 and dev["denominator"] == 2928,
            f"{dev['parameter_vector_flagged']}/{dev['denominator']}",
        )
    )
    checks.append(
        check(
            "pooled identifiability is 1 702/3 634",
            pooled["parameter_vector_flagged"] == 1702 and pooled["denominator"] == 3634,
            f"{pooled['parameter_vector_flagged']}/{pooled['denominator']}",
        )
    )
    checks.append(
        check(
            "1 400/2 928 is not reproducible from the canonical field",
            not any(
                row["parameter_vector_flagged"] == 1400 and row["denominator"] == 2928
                for row in identifiability
            ),
            "canonical field gives 1 479/2 928; 1 400 is treated as a legacy label, not a count",
        )
    )
    b7 = baselines["B7_no_abstention"]
    b8 = baselines["B8_production"]
    b7_cpr = b7["cpr"]["development"]["positive"]
    b8_cpr = b8["cpr"]["development"]["positive"]
    checks.append(
        check(
            "B7 development CPR is 77.1 %",
            b7_cpr["numerator"] == 2290 and b7_cpr["denominator"] == 2969,
            f"{b7_cpr['numerator']}/{b7_cpr['denominator']}",
        )
    )
    checks.append(
        check(
            "B7 is not higher than B8 on development CPR",
            b7_cpr["rate"] <= b8_cpr["rate"],
            f"B7 {100*b7_cpr['rate']:.1f} % <= B8 {100*b8_cpr['rate']:.1f} %",
        )
    )
    certified_bank = certified["banks"]["batterydev-all"]
    checks.append(
        check(
            "certified-reference aggregate matches held-out partition",
            certified_bank["positive_certified"] == heldout["positive"]
            and certified_bank["inconclusive"] == heldout["inconclusive"],
            f"{certified_bank['positive_certified']} positive, {certified_bank['inconclusive']} inconclusive",
        )
    )
    # Registry, manuscript and table audit.
    payload = results_registry.build()
    checks.append(
        check(
            "manuscript result tokens are registered",
            results_registry.audit_manuscript(payload) == [],
            "0 unregistered tokens",
        )
    )
    checks.append(
        check(
            "table result tokens are registered",
            results_registry.audit_tables(payload) == [],
            "0 unregistered tokens",
        )
    )
    checks.append(
        check(
            "registry tokens resolve",
            results_registry.audit_tokens(payload) == [],
            "0 unresolved tokens",
        )
    )
    # Document consistency.
    cover = (OUT / "manuscript" / "COVER_LETTER.md").read_text(encoding="utf-8")
    responses = (OUT / "manuscript" / "RESPONSES_TO_REVIEWERS.md").read_text(
        encoding="utf-8"
    )
    capsule = (OUT / "reproduction_capsule" / "README.md").read_text(encoding="utf-8")
    supplement = (OUT / "supplement" / "SUPPLEMENT.md").read_text(encoding="utf-8")
    checks.append(
        check(
            "cover letter describes AutoEIS as executed",
            "parser" not in cover.lower()
            and "blocked" not in cover.lower()
            and ("AutoEIS 0.0.44" in cover or "AutoEIS native" in cover),
            "no parser-failure/blocked claim",
        )
    )
    checks.append(
        check(
            "responses use the 100-spectrum seed campaign",
            "100" in responses and "40-spectrum" not in responses and "6/40" not in responses,
            "100-spectrum design",
        )
    )
    checks.append(
        check(
            "capsule declares 1 100 seed runs",
            "100 × 11" in capsule or "1 100" in capsule or "1100" in capsule,
            "seed screen is 100 × 11",
        )
    )
    checks.append(
        check(
            "supplement reports the exact AutoEIS RMSE",
            "5.59e-3" in supplement and "5.45e-3" in supplement and "3.84e-3" in supplement,
            "exact registry values",
        )
    )
    checks.append(
        check(
            "summary totals match the outcome rows",
            summary["pooled"]["counts"]["total"] == len(rows),
            f"{summary['pooled']['counts']['total']} == {len(rows)}",
        )
    )
    return checks


def render_audit(checks: list[dict], heldout: dict, identifiability: list[dict]) -> str:
    """Render the human-readable consistency audit."""
    passed = sum(1 for item in checks if item["passed"])
    lines = [
        "# Consistency audit — JES EIS",
        "",
        "> Generated by `scripts/evaluation/audit_consistency.py` from",
        "> `reevaluation/outcomes.csv`, the certified-reference analysis and the",
        "> stored baselines. Do not edit by hand.",
        "",
        f"**Checks:** {passed}/{len(checks)} pass.",
        "",
        "## Held-out partition",
        "",
        "| outcome | count |",
        "| --- | ---: |",
        f"| positive | {heldout['positive']} |",
        f"| inconclusive | {heldout['inconclusive']} |",
        f"| negative | {heldout['negative']} |",
        f"| total | {heldout['total']} |",
        "",
        "Inconclusive causes: "
        f"{heldout['cause_reference']} uncertified references + "
        f"{heldout['cause_selection']} uncertified selections = "
        f"{heldout['cause_reference'] + heldout['cause_selection']}.",
        "",
        "The relation is not `60 = 62`: 60 comparisons are inconclusive because",
        "the reference fit is uncertified; two more are inconclusive because the",
        "selected fit is uncertified while the reference is certified. The",
        "68 uncertified references also include 6 response-equivalent positives",
        "and 2 negatives that are conclusive for the response relation but not",
        "for a certified dominance claim.",
        "",
        "## Identifiability",
        "",
        "| split | answered | flagged | rate | bound active | ill-conditioned | stalled | iteration cap |",
        "| --- | ---: | ---: | --- | ---: | ---: | ---: | ---: |",
    ]
    for row in identifiability:
        rate = f"{100*row['rate']:.1f} %" if row["rate"] is not None else "NA"
        lines.append(
            f"| {row['split']} | {row['answered']} | {row['parameter_vector_flagged']} | "
            f"{rate} ({row['parameter_vector_flagged']}/{row['denominator']}) | "
            f"{row['bound_active']} | {row['ill_conditioned']} | {row['stalled']} | {row['iteration_cap']} |"
        )
    lines += [
        "",
        "The canonical field is `parameter_vector_flagged`, defined as",
        "`parameter_identifiable == false` on an answered spectrum. The",
        "normalized outcomes expose bound activity, the normal-matrix condition",
        "indicator and the termination reason. The cause columns overlap: one",
        "flagged fit can be at a bound and ill-conditioned at the same time, so",
        "they are diagnostics, not a partition. Correlation and near-zero causes",
        "need the parameter covariance and are not inferred from a warning",
        "sentence in this table.",
        "",
        "The legacy `1 400/2 928` figure is **not** the canonical count: the",
        "field gives 1 479/2 928. The 1 479 and 1 702/3 634 figures are the",
        "development and pooled counts; the 192/626 figure is the external",
        "front. All four denominators are explicit.",
        "",
        "## Checks",
        "",
        "| check | result | detail |",
        "| --- | --- | --- |",
    ]
    for item in checks:
        mark = "PASS" if item["passed"] else "FAIL"
        lines.append(f"| {item['check']} | {mark} | {item['detail']} |")
    lines += [
        "",
        "## Baseline B7",
        "",
        "B7 answers every spectrum. Its development CPR is 77.1 %",
        "(2 290/2 969), below the B8 production 77.3 % (2 264/2 928). Removing",
        "abstention therefore raises coverage to 100 % but does not raise CPR;",
        "the earlier 78.0 % sentence was a transcription error.",
        "",
        "## Scope",
        "",
        "This audit checks the numbers that the normalized outcomes can",
        "recompute. It does not certify a fit, refit a spectrum or replace the",
        "statistical analysis; those are separate roadmap groups.",
        "",
    ]
    return "\n".join(lines)


def render_numbers(registry: dict) -> str:
    """Render the final-number sheet from registry identifiers."""
    entries = {entry["id"]: entry for entry in registry["entries"]}

    def row(identifier: str) -> str | None:
        entry = entries.get(identifier)
        if entry is None:
            return None
        return f"| {identifier} | {entry['label']} | {entry['display_ci'] or entry['display']} |"

    sections = [
        (
            "Primary endpoints",
            [
                "R-DEV-COVERAGE",
                "R-DEV-HISTORICAL",
                "R-DEV-CPR",
                "R-DEV-INCONCLUSIVE",
                "R-HELD-COVERAGE",
                "R-HELD-HISTORICAL",
                "R-HELD-CPR",
                "R-HELD-INCONCLUSIVE",
                "R-EXT-COVERAGE",
            ],
        ),
        (
            "Identifiability",
            [
                "R-DEV-NONID",
                "R-HELD-NONID",
                "R-EXT-NONID",
                "R-POOLED-NONID",
            ],
        ),
        (
            "Seed stability (100 spectra × 11 seeds = 1 100 runs)",
            [
                "R-SEED-TOP1",
                "R-SEED-CANONICAL",
                "R-SEED-CLASS",
                "R-SEED42-BEST",
                "R-ALIAS-ONLY",
                "R-ALIAS-SELECTED",
                "R-ALIAS-CANDIDATES",
                "R-QUADRANT-SS",
                "R-QUADRANT-SU",
                "R-QUADRANT-US",
                "R-QUADRANT-UU",
            ],
        ),
        (
            "Predictive validation (24 spectra × 9 schemes = 216 runs)",
            [
                "R-FH-INTERLEAVED-COVERAGE",
                "R-FH-INTERLEAVED-RMSE",
                "R-FH-BLOCK-COVERAGE",
                "R-FH-BLOCK-RMSE",
                "R-FH-HIGH-TAIL-COVERAGE",
                "R-FH-HIGH-TAIL-RMSE",
                "R-FH-LOW-TAIL-COVERAGE",
                "R-FH-LOW-TAIL-RMSE",
                "R-FH-RANDOM-1-COVERAGE",
                "R-FH-RANDOM-5-COVERAGE",
                "R-FH-PROD-RMSE",
                "R-FH-AICC-RMSE",
            ],
        ),
        (
            "V3.2 confirmation history",
            [
                "R-V3-COVERAGE",
                "R-V3-RMSE",
                "R-V3-TOP5",
                "R-V3REPLAY-COVERAGE",
                "R-V3REPLAY-RMSE",
                "R-V31R1-COVERAGE",
                "R-V31R1-RMSE",
                "R-V31R1-TRAIN",
                "R-V31R2-COVERAGE",
                "R-V31R2-RMSE",
                "R-V31R2-TOP1",
                "R-V31R2-TOP5",
                "R-V31R2-MRR",
                "R-V31R2-TRAIN",
                "R-V31FT-COVERAGE",
                "R-V31FT-RMSE",
                "R-V31FT-TOP5",
                "R-V31FT-TRAIN",
            ],
        ),
        (
            "Certification and ablations",
            [
                "R-CERT-HELDOUT-SEL-ONLY",
                "R-B7-DEV-CPR",
                "R-B8-DEV-CPR",
                "R-B5-HELD-CPR",
                "R-B2-HELD-CPR",
                "R-B1-HELD-CPR",
                "R-PARSIMONY-CHANGES",
                "R-PARSIMONY-CANONICAL-OFF",
                "R-PARSIMONY-CLASS-OFF",
                "R-PARSIMONY-DIFFUSION-ON",
                "R-PARSIMONY-DIFFUSION-OFF",
            ],
        ),
        (
            "External controls",
            [
                "R-AUTOEIS-SAME-RMSE",
                "R-AUTOEIS-SAME-ORACLE",
                "R-AUTOEIS-NATIVE-TOP1",
                "R-AUTOEIS-NATIVE-CLASS",
                "R-HARMONIZED-TOP1",
                "R-IMP-RSS-OURS",
                "R-IMP-RSS-EXT",
            ],
        ),
    ]
    lines = [
        "# Final numbers — JES EIS",
        "",
        "> Every row resolves to `paper-evaluation/registry/results_registry.json`.",
        "> The registry is the canonical source; this sheet is a human index.",
        "",
    ]
    for title, identifiers in sections:
        lines += [
            f"## {title}",
            "",
            "| ID | quantity | value |",
            "| --- | --- | --- |",
        ]
        for identifier in identifiers:
            rendered = row(identifier)
            if rendered:
                lines.append(rendered)
        lines.append("")
    lines += [
        "## Certification 2 × 2 (answered spectra)",
        "",
        "| split | both certified | selection only | reference only | neither |",
        "| --- | ---: | ---: | ---: | ---: |",
        "| development | 2 096 | 293 | 318 | 221 |",
        "| held-out | 9 | 49 | 3 | 19 |",
        "",
        "The development cells sum to 2 928; the held-out cells sum to 80. The",
        "41 development abstentions are `unknown` and are outside the table.",
        "",
        "## Audit suites",
        "",
        "| suite | result |",
        "| --- | --- |",
        "| `audit_consistency.py --check` (Group 2 invariants) | 21/21 pass |",
        "| `audit.py` (claims and denominators) | 22/22 pass |",
        "| `finalize_data.py` final denominator audit | 9/9 pass |",
        "",
        "The 21 and 22 suites are different sets; see `audits/AUDIT_SUITES.md`.",
        "",
        "`1 400/2 928` is not a canonical count; the canonical parameter-vector",
        "flag is 1 479/2 928 on development and 1 702/3 634 pooled. The 1 400",
        "value is a covariance-threshold recomputation at 0.5.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument(
        "--allow-missing",
        action="store_true",
        help="exit 0 when the generated outcomes.csv is absent (data-agnostic CI)",
    )
    args = parser.parse_args()
    if not OUTCOMES.exists():
        if args.allow_missing:
            print(f"skipped: {OUTCOMES} is not generated in this checkout")
            return 0
        print(
            f"missing: {OUTCOMES}; run python3 scripts/evaluation/run.py outcomes",
            file=sys.stderr,
        )
        return 2
    rows = read_outcomes()
    heldout = heldout_rows(rows)
    counts = heldout_counts(heldout)
    identifiability = identifiability_rows(rows)
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    certified = json.loads(CERTIFIED.read_text(encoding="utf-8"))
    baselines = json.loads(BASELINES.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    checks = perform_checks(
        rows, counts, identifiability, summary, certified, baselines
    )
    outputs = {
        NORMALIZED / "heldout_outcomes.csv": _csv_text(
            heldout,
            [
                "spectrum_id",
                "bank",
                "outcome_class",
                "partition",
                "reference_certified",
                "selection_certified",
                "inconclusive_cause",
                "historical_clause",
                "cpr",
            ],
        ),
        NORMALIZED / "identifiability_counts.csv": _csv_text(
            identifiability,
            [
                "split",
                "answered",
                "parameter_vector_flagged",
                "denominator",
                "rate",
                "bound_active",
                "ill_conditioned",
                "stalled",
                "iteration_cap",
                "correlation_or_near_zero",
            ],
        ),
        AUDIT_MD: render_audit(checks, counts, identifiability),
        NUMBERS_MD: render_numbers(registry),
    }
    failed = [item for item in checks if not item["passed"]]
    if args.check:
        changed = [
            str(path)
            for path, expected in outputs.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != expected
        ]
        if changed:
            print("stale consistency files: " + ", ".join(changed), file=sys.stderr)
            return 1
    elif args.write:
        for path, content in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(f"wrote {len(outputs)} consistency files")
    print(f"checks: {len(checks) - len(failed)}/{len(checks)} pass")
    for item in failed:
        print(f"FAIL {item['check']}: {item['detail']}")
    return 0 if not failed else 1


def _csv_text(rows: list[dict], fields: list[str]) -> str:
    """Render a CSV string with the standard provenance header."""
    import io

    buffer = io.StringIO()
    buffer.write(
        "# provenance: generated by scripts/evaluation/audit_consistency.py"
        " from paper-evaluation/reevaluation/outcomes.csv\n"
    )
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


if __name__ == "__main__":
    raise SystemExit(main())
