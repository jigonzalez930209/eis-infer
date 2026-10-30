# EIS Infer — complete Markdown documentation

> Generated from the working tree of `eis-infer-paper`.
> Documents: **41** · Generated: 2026-10-30
> The file itself is excluded from the inventory.

## Scope

Every `.md` file in the repository, verbatim, with its path, size, line count
and SHA-256. Generated engine output, `.git/`, `target/` and the capsule smoke
temporary files are excluded.

## Contents

- [01. `CONTRIBUTING.md`](#doc-001)
- [02. `README.md`](#doc-002)
- [03. `TEST_REPORT.md`](#doc-003)
- [04. `docs/DATA.md`](#doc-004)
- [05. `docs/LIMITATIONS.md`](#doc-005)
- [06. `docs/METHOD.md`](#doc-006)
- [07. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`](#doc-007)
- [08. `docs/REPRODUCIBILITY.md`](#doc-008)
- [09. `docs/RUNBOOK.md`](#doc-009)
- [10. `models/README.md`](#doc-010)
- [11. `paper/FINAL_NUMBERS.md`](#doc-011)
- [12. `paper/MANUSCRIPT.md`](#doc-012)
- [13. `paper/SUPPLEMENT.md`](#doc-013)
- [14. `paper/audits/CLAIM_MATRIX.md`](#doc-014)
- [15. `paper/audits/DENOMINATORS.md`](#doc-015)
- [16. `paper/audits/EQUATION_AUDIT.md`](#doc-016)
- [17. `paper/audits/RELEASE_AUDIT.md`](#doc-017)
- [18. `paper/figures/final/README.md`](#doc-018)
- [19. `paper/submission/author_contributions.md`](#doc-019)
- [20. `paper/submission/checklist.md`](#doc-020)
- [21. `paper/submission/code_availability.md`](#doc-021)
- [22. `paper/submission/conflict_of_interest.md`](#doc-022)
- [23. `paper/submission/cover_letter.md`](#doc-023)
- [24. `paper/submission/data_availability.md`](#doc-024)
- [25. `paper/submission/graphical_abstract.md`](#doc-025)
- [26. `paper/submission/highlights.md`](#doc-026)
- [27. `paper/tables/final/README.md`](#doc-027)
- [28. `paper/tables/final/table01_datasets.md`](#doc-028)
- [29. `paper/tables/final/table02_configuration.md`](#doc-029)
- [30. `paper/tables/final/table03_evaluation_history.md`](#doc-030)
- [31. `paper/tables/final/table04_stability.md`](#doc-031)
- [32. `paper/tables/final/table05_starts.md`](#doc-032)
- [33. `paper/tables/final/table06_prediction.md`](#doc-033)
- [34. `paper/tables/final/table07_confirmations.md`](#doc-034)
- [35. `paper/tables/final/table08_identifiability.md`](#doc-035)
- [36. `paper/tables/final/table09_drt.md`](#doc-036)
- [37. `paper/tables/final/table10_external.md`](#doc-037)
- [38. `paper/tables/final/table11_negative.md`](#doc-038)
- [39. `paper/tables/final/table12_claims.md`](#doc-039)
- [40. `reproduction/EXPECTED_OUTPUTS.md`](#doc-040)
- [41. `reproduction/README.md`](#doc-041)

---

<a id="doc-001"></a>
## 01. `CONTRIBUTING.md`

**Path:** `CONTRIBUTING.md`  
**Size:** 1638 bytes · **Lines:** 48 · **SHA-256:** `93c5837645e5d20677bf433ad483dadcf3fc3d8d27a0464dead604572c7d0f43`

# Contributing

This is the public paper release. Changes should preserve the frozen results
and the reproducibility record.

## Rules

- Rust files stay below 500 lines. Split by responsibility when a file grows.
- Tests live in `crates/<crate>/tests/` or in a dedicated `src/<module>/tests.rs`;
  do not inline `#[cfg(test)] mod tests` blocks.
- Every public function has a `///` doc comment with units, errors and panics.
- Documentation, comments and error messages are in English.
- No `unsafe`; every crate forbids it.
- Frequencies are in Hz, angular frequency in rad/s, impedances in ohms,
  capacitances in farads and capacitive arcs have `Z'' < 0`.
- Every numerical function is deterministic for the same input and
  configuration. Seeds are explicit; no global randomness.
- External data paths return errors, not panics.
- Heavy commands run through `scripts/mem-guard.sh`.

## Before committing

```bash
cargo fmt --all -- --check
scripts/check-file-size.sh
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings
scripts/mem-guard.sh cargo test --workspace
make check
```

If a paper artefact changes, regenerate it from the evidence and update
`paper/CHECKSUMS.json`:

```bash
make tables
make figures
make paper
python3 scripts/paper/checksums.py --write
```

Do not hand-edit a generated table or figure. Do not change a published number
without a new evidence record and a new release note.

## Commits

Conventional Commits in English, with the crate or area prefix when applicable:
`feat(eis-fit): ...`, `fix(eis-core): ...`, `docs: ...`, `chore: ...`.
Every commit must leave the workspace green.

---

<a id="doc-002"></a>
## 02. `README.md`

**Path:** `README.md`  
**Size:** 3773 bytes · **Lines:** 98 · **SHA-256:** `dc1c1bdacf635ac411a719d60db60dce736bdfa4462f71925b3ddc6c3eb5e015`

# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the public paper release. It contains the Rust engine, the
result and decision schemas, the compact method/data documentation, the final
manuscript, the supporting information, the canonical result registry and the
small artefacts needed to audit a published number.

## Quick start

```bash
cargo build --release -p eis-pipeline --bin eis

./target/release/eis analyze \
  --input reproduction/data/spectrum-01.csv \
  --output runs/example \
  --mode full
```

The run writes the twelve report artefacts plus `report.json`. Use `--trace`
to add the decision trace and the researcher hints.

For a scientific consensus over a frozen seed panel:

```bash
./target/release/eis multiseed \
  --input reproduction/data/spectrum-01.csv \
  --output runs/multiseed \
  --panel standard
```

The command writes one report per seed and `multiseed_consensus.json`/`.md`.
Seed frequencies are descriptive, not probabilities.

## The paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` | manuscript source |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.md` | supporting information |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/FINAL_NUMBERS.md` | human index of the published numbers |
| `paper/results_registry.json` | canonical number source |
| `paper/tables/final/` | twelve final tables |
| `paper/figures/final/` | ten final figures as SVG, PDF and PNG |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, highlights, availability and checklist |

Every number in the manuscript resolves to `paper/results_registry.json`
through a `{{R-...}}` token. Tables and figures are regenerated from the frozen
evidence in `paper/evidence/`; they are never retyped.

## Repository map

| path | responsibility |
| --- | --- |
| `crates/eis-core` | spectra, circuit AST, impedance, ingestion, canonicalisation |
| `crates/eis-fit` | QC, Lin-KK, DRT, CNLS fitting, ranking, uncertainty, decisions |
| `crates/eis-ml` | synthetic generation, features, MLP training and inference |
| `crates/eis-pipeline` | orchestration, reports and the `eis` CLI |
| `crates/eis-wasm` | WebAssembly surface for the D4.2 annotator |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, multiseed protocol, reproducibility, limitations and runbook |
| `reproduction/` | smoke data, expected outputs and checksums |
| `scripts/` | build, verification and paper regeneration |

## Verification

```bash
make check        # registry tokens, tables, checksums and paper files
scripts/verify.sh # formatting, file size, lints and Rust tests
```

`make tables` and `make figures` regenerate the paper artefacts from
`paper/evidence/`. `make paper` compiles the PDFs with the local LaTeX
toolchain. The committed figures and PDFs are final; regeneration is optional.

## What the framework does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It does not claim universal superiority over other EIS tools.
- It does not provide calibrated probabilistic predictive intervals.
- It does not provide a universal abstention operating point.
- It does not provide structural identifiability.
- It does not claim an expert panel or an independent reproduction that was not
  performed.

The complete claim boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

## Citation and licence

See `CITATION.cff`. The code is dual-licensed under MIT or Apache-2.0; see
`LICENSE`, `LICENSE-MIT` and `LICENSE-APACHE`.

---

<a id="doc-003"></a>
## 03. `TEST_REPORT.md`

**Path:** `TEST_REPORT.md`  
**Size:** 3775 bytes · **Lines:** 76 · **SHA-256:** `1b8273c3c997453421abb66649fd64f6d6c358e32da55b5fd5d4a7e30de1dc1a`

# Verification evidence

**Release:** public paper release  
**Date:** 2026-10-30

This report records the final workspace and paper gates. The machine-readable
number source is `paper/results_registry.json`; the human index is
`paper/FINAL_NUMBERS.md`.

## Workspace gates

| gate | command | result |
| --- | --- | --- |
| formatting | `cargo fmt --all -- --check` | clean |
| file budget | `scripts/check-file-size.sh` | no `.rs` file over 500 lines |
| Python tests | `python3 -m unittest discover -s scripts/tests -t .` | 3 tests, 0 failures |
| registry tokens | `python3 scripts/paper/registry_tokens.py --check` | 48 tokens resolve |
| tables | `python3 scripts/paper/tables.py --check` | 12 tables current |
| checksums | `python3 scripts/paper/checksums.py --check` | current |
| lints | `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| workspace tests | `cargo test --workspace` | 414 passed, 0 failed, 0 ignored |
| DMCF unit tests | `cargo test -p eis-pipeline multiseed` | 7 passed |
| multiseed CLI smoke | `eis multiseed --mode quick --seeds 42,1,2 --starts 32` | 3/3 runs, AmbiguousSelection, JSON/Markdown written |
| standard panel | `eis multiseed --panel standard --mode quick --starts 32` | 11/11 runs, frozen seeds, JSON/Markdown written |
| GPU feature check | `cargo check -p eis-ml --features gpu` | optional; run with `EIS_VERIFY_GPU=1` |
| manuscript PDF | `make paper` | 17 pages, deterministic rebuild |
| supplement PDF | `make paper` | 13 pages |
| smoke capsule | `make smoke` | three spectra, twelve artefacts plus `report.json` |

## Scientific results

| set | spectra | answered | coverage | median train-only RMSE | decision |
| --- | ---: | ---: | ---: | ---: | --- |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | NO-GO |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | not promotional |
| Corrected run 1 | 150 | 82 | 54.7 % | 7.52e-3 | NO-GO |
| Corrected run 2 | 150 | 144 | 96.0 % | 5.29e-3 | GO |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | GO |

- The first confirmation failed because the quality report was computed on the
  split training subset. The diagnostic replay recovered the spectra but was
  not used for promotion.
- The corrected protocol separated measurement quality from train sufficiency.
  Its first run exposed an over-strict points-per-parameter clause; its second
  run, with that clause demoted to a warning, answered 96.0 %.
- The sealed final test was opened once after the second corrected GO and
  passed the same gates.
- `data_invalid` is zero in all closed corrected sets.
- The Top-5 labelled denominators are 10 and 6 spectra; Top-1/3/5 are secondary.

## Paper artefacts

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.pdf` | manuscript, 17 pages; 5 body tables; 8 figures |
| `paper/SUPPLEMENT.pdf` | supporting information, 13 pages; 12 long-form tables |
| `paper/tables/final/` | 12 tables regenerated from evidence |
| `paper/figures/final/` | 8 figures as SVG, PDF and PNG |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |
| `paper/audits/` | release, equation, claim and denominator audits |

## Declared limitations

- no expert panel, dummy cells or multi-institutional validation;
- no independent third-party reproduction;
- no calibrated probabilistic intervals;
- no universal abstention operating point;
- no calibrated topology probability;
- no universal superiority over external tools;
- parameters are topology-conditioned;
- DRT is auxiliary candidate generation only.

The manuscript abstract is 228 words with four numeric results. The main text
contains five tables and eight figures; the 12 detailed tables are in the
supplement. The complete boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

---

<a id="doc-004"></a>
## 04. `docs/DATA.md`

**Path:** `docs/DATA.md`  
**Size:** 7786 bytes · **Lines:** 152 · **SHA-256:** `53a36a9b0feaf313f6bdf81c4b09cdbba2adf5b5ba8cf827735a124672d858ae`

# Data

**Status:** public release  
**Scope:** the banks, splits, exclusions and manifests used by the manuscript.

The repository does not redistribute restricted raw datasets. It keeps the
aggregate manifests, the frozen confirmation/final-test manifests, the
machine-readable evidence used by the tables and the small records needed to
audit a published number. The raw banks are fetched from their public sources
with the adapters described in `docs/REPRODUCIBILITY.md`.

## 1. Data sources

The evaluation uses public EIS banks and a synthetic bank with generating
truth:

| source | role | reference |
| --- | --- | --- |
| BatteryDEV / AutoECM (QuantumScape) | labelled development bank | `10.1149/1945-7111/acd8fb` |
| EIS-GPT | synthetic spectra with DAG circuits | `10.5281/zenodo.19994257` |
| corrosion Bayesian sets | controlled corrosion regimes | `10.5281/zenodo.13351508` |
| frozen500 | synthetic, 16 families × 32, exact truth, 1 % noise | generated by `crates/eis-pipeline/examples/frozen_benchmark.rs` |
| Galeotti LiPo | real aging, fitted ECM parameters | `10.17632/stcppt2r68.1` |
| Leonardi INR18650-30Q | real aging, 9 ECM parameters | `10.17632/g7ncmhrcrz.2` |
| NREL capacity EIS | real EIS + DC-IR capacity | public NREL record |
| Buchicchio ICR18650-26J | real EIS + ECM fits | `10.17632/mbv3bx847g.1` |
| Mustafa LFP | real LFP, 10–90 % SoC | `10.17632/cb887gkmxw.2` |
| RealHyFC PEM | real PEM stack | `10.5281/zenodo.19068126` |
| Bronze conservation | heritage bronze | Bera & Martinez record |
| Cobalt corrosion | real cobalt in NaCl | public record |
| SiOₓ–PDMS | coating on AlSi10Mg | `10.5281/zenodo.18494794` |
| Wisconsin Panasonic | real 18650PF aging | `10.17632/wykht8y7tg.1` |

The full source catalogue (45 adapter slugs, 48 banks, 142 691 spectra) is
summarised in the manuscript's data-availability statement. The repository
does not claim that every catalogued source was used in every campaign.

## 2. Banks and roles

| bank / sample | n | role |
| --- | ---: | --- |
| `batterydev500` | 504 | production development bank |
| `batterydev-all` held-out | 80 | held-out front; leave-family-out, no dedicated candidate |
| `frozen500` | 512 | synthetic bank with generating truth |
| `corrosion-bayesian-sets` | 300 | production development bank |
| `galeotti-lipo` | 549 | production development bank |
| `leonardi-18650q` | 500 | production development bank |
| `nrel-capacity-eis` | 402 | production development bank |
| `single-dispersion` | 202 | production development bank; finite-dispersion models are outside the library |
| large campaign design | 300 | design sample for stability, prediction and budget campaigns |
| large campaign confirmation | 150 | confirmation sample; never used to choose defaults or thresholds |
| Track C harmonized | 147 | shared candidate set with AutoEIS |
| Track D native | 147 | native AutoEIS workflow |
| external same-topology controls | 203 synthetic + up to 150 real | fitting controls |
| pyimpspec controls | 480 | same-topology fitting control |
| full corpus quick pass | 142 691 | descriptive corpus-wide pass |

The seven tier-B banks in the production measurement are `batterydev500`,
`corrosion-bayesian-sets`, `frozen500`, `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`. The held-out front is
`batterydev-all` plus seven unseen sources.

## 3. Synthetic families

`frozen500` contains 32 spectra for each family: `debye`, `zarc`, `debye2`,
`zarc2`, `mixed`, `inductive`, `inductive_rc`, `randles_w`, `randles_wo`,
`randles_ws`, `zarc2_w`, `blocking_c`, `blocking_cpe`, `gerischer`,
`ws_series` and `randles_no_c`.

The seven families used by Track C/D are `debye`, `zarc`, `debye2`, `zarc2`,
`mixed`, `blocking_c` and `blocking_cpe`. AutoEIS 0.0.44 cannot express
W/Wo/Ws/Gerischer; those families are unsupported, not failed.

## 4. Splits

| scheme | definition |
| --- | --- |
| `interleaved` | every `1/fraction`-th point |
| `block` | one contiguous block in the middle |
| `high-tail` | highest-frequency tail |
| `low-tail` | lowest-frequency tail |
| `random-log-frequency` | deterministic seeded holdout over the log-spaced index grid |
| `leave-one-decade-out` | hold out one populated decade |

The split is built before fitting. The pipeline fits only the training indices,
selects on training evidence and evaluates the selected model on the test
indices. The test points never enter candidate generation or selection.

The split is a validation device, not a measurement. The quality report is
always computed on the full ingested spectrum, so removing points on purpose
cannot be reported as missing frequencies or robust outliers.

## 5. Confirmation and final-test sets

The closed evaluation sets are never reused as confirmation.

| set | n | state | decision |
| --- | ---: | --- | --- |
| First confirmation | 150 | `opened-first-confirmation` | NO-GO, coverage 86.7 % |
| Diagnostic replay | 150 | diagnostic only | not promotional, coverage 150/150 |
| Corrected run 1 | 150 | `opened-corrected-1` | NO-GO, coverage 54.7 % |
| Corrected run 2 | 150 | `opened-corrected-2` | GO, coverage 96.0 % |
| Sealed final test | 100 | `opened-sealed-final-test` | GO, coverage 96.0 % |

The manifests and opening records are in `paper/manifests/`. The summaries and
per-spectrum tables are in `paper/evidence/`. The sealed final test was opened
once, after the second corrected GO, and is not reusable.

## 6. Leakage rules

- The confirmation set is not used to choose defaults, thresholds, policies or
  hyperparameters.
- The held-out 80 is not used to select candidates or thresholds.
- A calibration map is fitted on the calibration half and evaluated on the
  confirmation half.
- The final test is opened once. A bug creates a new version and a new test;
  the opened set is not re-scored.
- Every licensed bank participated in the corpus-wide descriptive pass at the
  aggregate level. The corrected sets exclude every individually opened spectrum,
  but they do not claim a virgin bank.

## 7. Manifests and evidence

| path | content |
| --- | --- |
| `paper/manifests/*.json` | dataset, confirmation, final-test and freeze manifests |
| `paper/evidence/*/summary.json` | campaign summaries used by the tables |
| `paper/evidence/*/per_spectrum.csv` | per-spectrum confirmation records |
| `paper/evidence/stability_100x20_full/summary.json` | full-budget stability campaign |
| `paper/evidence/seed_budget/summary.json` | seed × budget grid |
| `paper/evidence/optimizer_pilot/summary.json` | six-strategy optimizer pilot |
| `paper/evidence/split_envelope_design/` | prediction envelope design |
| `paper/evidence/identifiability_states/summary.json` | per-model identifiability states |
| `paper/evidence/top5_uncertainty_150/summary.json` | Top-5 per-model uncertainty |
| `paper/evidence/drt_ablation_frozen500_300/summary.json` | DRT candidate-source ablation |
| `paper/evidence/harmonized_150/summary.json` | Track C comparison |
| `paper/evidence/autoeis_native_147/summary.json` | Track D native comparison |
| `paper/evidence/robustness/seeds/quadrants.json` | stability quadrants |

The canonical number source is `paper/results_registry.json`. The human index
is `paper/FINAL_NUMBERS.md`.

## 8. Licences and redistribution

Public instrument data remain under their original licences. The repository
does not redistribute restricted datasets. Synthetic `frozen500` and the
generated spectra are reproducible from the truth tables and the generator.
External-tool raw outputs are retained only where their licence permits.

The raw banks are fetched from their public landing pages. The repository keeps
the small contract files, the manifests and the aggregate evidence, not the
per-spectrum raw data.

---

<a id="doc-005"></a>
## 05. `docs/LIMITATIONS.md`

**Path:** `docs/LIMITATIONS.md`  
**Size:** 5223 bytes · **Lines:** 107 · **SHA-256:** `aedd172e492d4e81bb2064ff0c41516b9334aebd7b605ebcae209f21c75be103`

# Limitations and claims

**Status:** public release  
**Scope:** what the evidence supports and what it does not.

## 1. Allowed claims

- The engine reproduces deterministic fits, rankings and reports for the same
  input, seed and configuration.
- The raw Top-5 is a fixed, auditable candidate set; its stability is reported
  as a distribution, not as a probability of truth.
- Top-1 is stable on 35 % of the critical 100 × 20 spectra and Top-5 on 22 %
  at 1 024 starts. This is a measured limitation.
- The 100 × 20 causal audit classifies 19 000/19 000 seed pairs: 77.7 %
  stable, 17.1 % AICc order and 5.3 % candidate set.
- The 1 024-start budget is retained. 512 starts reproduces 86.0 % and the best
  adaptive replay 88.5 % at 0.86× cost, below the 95 % gate.
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- The full Top-5 per-model campaign reports 750/750 models, 64.9 % bootstrap
  success and 96.0 % finite profiles.
- `TopologyDependent` is a native state for a mixed Top-5.
- DRT is useful for candidate generation: 304-spectrum Top-5 recall 186 vs
  134 and Top-1 truth 170 vs 128 without DRT, at +5.5 % median time.
- L-curve is the production DRT selector; GCV/mGCV/LOO over-resolve on this
  grid.
- Track C and Track D are controls, not a leaderboard. Track D equal-deadline
  workspace 121/147 canonical vs AutoEIS 11/147 on the supported sample; the
  equal-CPU subset answers 14/14 vs 2/14 at 60 CPU-seconds per process.
- The integrated 300-spectrum matrix shows no candidate that dominates the
  baseline.
- The second corrected confirmation coverage is 96.0 % (144/150) and the final test is
  96.0 % (96/100), with median train-only relative RMSE 5.29e-3 and 6.14e-3.
- QC-before-split removes the earlier `data_invalid` failure mode; the correction is
  methodological and auditable.

## 2. Forbidden claims

- "The framework outperforms the historical selector" or "is the best EIS
  selector".
- "The framework identifies the true circuit" or "the Top-1 is the physical
  truth".
- "The 95 % predictive interval is calibrated".
- "Universal abstention is calibrated".
- "DRT peaks prove a physical mechanism".
- "AutoEIS fails in general" from the reduced-budget sample.
- "The workspace is universally faster or more accurate" from a single
  toolchain or synthetic sample.
- Any claim that an expert panel, multi-institutional validation or
  independent reproduction was completed.

## 3. Negative results preserved

| proposal | evidence | decision |
| --- | --- | --- |
| Calibrated probabilistic intervals | ±5-point band | missed on at least one scheme; not adopted |
| Universal abstention | cross-bank transfer | fails; not adopted |
| Calibrated topology probability | 192-spectrum audit | ECE 0.055–0.078 > 0.05; not adopted |
| Adaptive start budget | 50 × 20 × 4 budgets | 88.5 % at 0.86×; rejected |
| Alternative optimizers | six-strategy pilot | none dominates; not promoted |
| Alternative DRT solvers | 100-spectrum audit | none promoted |
| Predictive tie-break | policy grid | no policy dominates |
| Universal superiority | external tracks | not demonstrated |

## 4. Historical sequence

The record is deliberately reported including its failures:

- First confirmation: 150 spectra, coverage 86.7 % (130/150), NO-GO.
- Diagnostic replay: coverage 150/150; the 20 `data_invalid` cases were a
  quality-report artefact of the split; not promotional.
- Corrected run 1: QC-before-split plus a strict ratio gate; 54.7 % (82/150), NO-GO.
  Sixty-three of the 68 abstentions came from a 4-points-per-parameter clause
  frozen without calibration.
- Corrected run 2: the ratio clause became a warning; coverage 96.0 % (144/150), GO.
- Sealed final test: 96.0 % (96/100), GO. The test was opened once after the r2 GO.
- This release: editorial and packaging closure; no algorithm change, no new dataset,
  no new threshold.

The first corrected NO-GO remains published. The second corrected and final-test sets are closed and are
never reused as confirmation.

## 5. Human-only and external limitations

- No expert panel, dummy cells or multi-institutional validation.
- No independent third-party reproduction.
- A seed panel measures initialization dependence; it does not find a winning
  seed, and its frequencies are not probabilities.
- The DMCF consensus is not a prospective confirmation of a production default.
- The labelled denominators of 10 and 6 spectra are too small for a ranking
  claim; Top-1/3/5 are secondary.
- The corrected sets exclude every individually opened spectrum, but every licensed
  bank participated in the aggregate corpus pass; the sets do not claim a
  virgin bank.
- Unsupported AutoEIS families (W/Wo/Ws/Gerischer) remain unsupported, not
  failed.
- The full-sample equal-CPU external extension was not run.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- the full development history and historical tags;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

Those are either in the private archive, in the manuscript/supplement, or in
the published evidence record.

---

<a id="doc-006"></a>
## 06. `docs/METHOD.md`

**Path:** `docs/METHOD.md`  
**Size:** 10916 bytes · **Lines:** 245 · **SHA-256:** `6927d37176dbe4347629cf06b77ce4cc59bf3ba6a3eeb0ccbae9f929b94659fd`

# Method

**Status:** public release  
**Scope:** the method implemented by the workspace and reported in
`paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md`.

This document is the compact technical contract. The manuscript is the
authoritative statement of the results; the supplement carries the full
derivations and the campaign tables. The code is the implementation of record.

## 1. Purpose

The framework analyses electrochemical impedance spectra inside a declared
library of equivalent circuits. It does not search every possible circuit and
it does not claim to identify a unique physical mechanism. It makes the
following objects explicit and auditable:

- the candidate set and the raw Top-5;
- the quality of the ingested measurement;
- the sufficiency of the training subset left by a predictive split;
- stability across seeds and starts;
- disagreement across competitive predictions;
- identifiability conditioned on the selected topology;
- a descriptive decision state and a reason code.

The output is a preferred topology, a qualified answer or an abstention. A
better fit is not, by itself, evidence of a better mechanism.

## 2. Pipeline

```text
ingest and normalise
  -> measurement QC on the full spectrum
  -> Lin-KK
  -> deterministic frequency split
  -> train-sufficiency report
  -> DRT (auxiliary)
  -> candidate generation
  -> CNLS fitting and certification
  -> raw AICc ranking
  -> raw Top-5 and confidence set
  -> held-out prediction envelope
  -> identifiability, decision state and report
```

The measurement is never modified in place. A failure at any stage is recorded
with a reason code and remains in the denominator.

## 3. Frozen defaults

| component | value |
| --- | --- |
| scientific start budget | 1 024 LM starts per candidate |
| screening budget | 32 starts |
| optimizer | Levenberg–Marquardt multistart |
| initialisation | log-uniform over parameter boxes |
| root seed | 42, with pure per-start derivation |
| split | random log-frequency, 20 %, seed 7 |
| measurement QC scope | full ingested spectrum |
| modelling scope | training indices only |
| ranking | raw AICc |
| parsimony window | ΔAICc 8, sensitivity only |
| Top-5 | canonical unique certified models |
| confidence set | ΔAICc 8, certified fits, identifiability warning |
| probabilistic intervals | disabled |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 11 |

A change to any of these defaults is a new scientific version, not a silent
edit.

## 4. Measurement QC and train sufficiency

The two quality questions are separate.

| layer | question | input | report |
| --- | --- | --- | --- |
| measurement QC | is the ingested spectrum a valid measurement? | full spectrum | `AnalysisReport::quality` |
| train sufficiency | can the training subset support a fit? | train indices only | `SplitEvidence::train_sufficiency` |

Measurement QC is computed by `eis_fit::quality::assess_imported` on the full
spectrum. Its score is a descriptive penalty sum, not a probability. Outliers
are reported by index and are never removed silently.

Train sufficiency is computed by `eis_fit::quality::assess_train_sufficiency`
from the full spectrum and the split plan. The parameter-ratio clause is a
warning: below four training points per fitted parameter the subset becomes
`marginal` and the reason code is recorded, but the fit and selection continue.
Parameter reliability is handled by the identifiability layer.

| state | meaning | effect |
| --- | --- | --- |
| `sufficient` | no structural caveat | fit and select normally |
| `marginal` | thin density, narrow band or a ratio warning | fit and select, emit warnings |
| `insufficient` | too few points, too narrow, too sparse or overlapping split | selection withheld |

Frozen thresholds:

| parameter | value |
| --- | ---: |
| minimum points | 10 |
| minimum density | 3 points/decade |
| density guide for training | 5 points/decade |
| minimum training span | 1 decade |
| marginal training span | < 2 decades |
| minimum train fraction | 0.5 |
| minimum points per fitted parameter | 4 (warning) |
| usability score | ≥ 0.50 |
| Lin-KK pass / conditional | < 0.02 / < 0.05 |

The measurement-QC sequence is the quality-control correction. The earlier pipeline assessed quality on the
training subset after the split, so deliberately removed frequencies looked
like acquisition gaps and valid measurements were rejected as `data_invalid`.
The corrected pipeline computes measurement QC before the split and keeps the two layers
separate. The correction is summarised in the supplement and in
`docs/LIMITATIONS.md`.

## 5. Decision states

The first matching rule wins.

| # | state | condition | reason code |
| ---: | --- | --- | --- |
| 1 | `DataInvalid` | measurement QC unusable or Lin-KK failed | `data_invalid` |
| 2 | `TrainSubsetInsufficient` | measurement valid, train subset structurally insufficient | `train_subset_insufficient` |
| 3 | `LibraryInsufficient` | no candidate, no certified candidate, or best fit above the absolute limit | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` |
| 4 | `OptimizationUnresolved` | unresolved seed-transition rate above 5 % | `optimization_unresolved` |
| 5 | `PredictionUnstable` | envelope relative spread above 0.20 | `prediction_spread_above_limit` |
| 6 | `ParametersNotIdentifiable` | the selection is not locally identifiable | `parameters_not_identifiable` |
| 7 | `TopologyDependent` | the Top-5 mixes identifiable and non-identifiable models | `topology_dependent_identifiability` |
| 8 | `PredictivelyEquivalent` | competitive models agree within the response spread | `predictively_equivalent` |
| 9 | `NoConsensus` | modal top-1 frequency below 0.50 | `no_consensus` |
| 10 | `AmbiguousSelection` | modal top-1 frequency below 0.80 | `ambiguous_selection` |
| 11 | `StableSelection` | modal top-1 frequency at or above 0.80 | `stable_selection` |

The states are descriptive. `calibrated` is always false. No parameter vector
is reported for `TrainSubsetInsufficient`, `DataInvalid` or
`LibraryInsufficient`.

## 6. Metrics and denominators

Every rate reports its numerator and denominator. Failures stay in the
denominator unless a metric is explicitly named answered-only.

| metric | definition | denominator |
| --- | --- | --- |
| coverage | spectra with a non-abstaining final decision | all spectra |
| `data_invalid` rate | measurement-QC rejections | all spectra |
| `train_subset_insufficient` rate | valid measurements whose training subset cannot fit | all spectra |
| median train-only RMSE | median of `split.test_relative_rmse` | answered spectra with a held-out evaluation |
| Top-1/3/5 truth | canonical truth in the first 1/3/5 ranked models | labelled answered spectra |
| MRR | mean reciprocal rank of the canonical truth | labelled answered spectra |
| reason-code completeness | answered spectra with at least one reason code | answered spectra |

Micro averages pool the numerator and denominator. Macro averages are the
unweighted mean of per-domain rates and are reported beside the micro value,
never instead of it. A failed domain is never averaged into a global success
rate.

## 7. Top-5, confidence set and prediction

- **Raw Top-5** is immutable.
- **Policy Top-5** keeps the raw rank and adds a reason code.
- **Aggregated Top-5** merges seeds by canonical signature and reports
  frequency, rank, AICc, prediction and feature consensus.
- **Confidence set** is a descriptive set of certified candidates within the
  ΔAICc window. It is not a coverage statement and does not assign a
  probability of truth.

Prediction uses train-only frequency splits: interleaved, block, high/low
tail, random log-frequency and leave-one-decade. The test points never enter
candidate generation, fitting or selection. The adopted output is the
disagreement envelope of the Top-5. Split-conformal, combined and parametric
intervals were tested and are retained as negative evidence; no interval is
called a calibrated 95 % predictive interval.

## 8. Identifiability

Every parameter of every raw Top-5 model receives one state:

- `within_model_stable`;
- `topology_dependent`;
- `bound_limited`;
- `not_identifiable`.

The assessment combines the weighted Jacobian rank, the relative covariance
and profile likelihood/bootstrap diagnostics. Parameters are never averaged
across non-homologous models. A mixed Top-5 that contains both locally
identifiable and non-identifiable models emits `TopologyDependent`.

## 9. DRT

DRT is auxiliary candidate generation, not physical-mechanism evidence:

- TR-NNLS with L-curve is the production solver;
- TR-RBF is an audit/sensitivity solver;
- BHT, Loewner and m(RQ)fit are audit implementations;
- GCV, modified GCV and LOO-CV were rejected as production selectors on the
  current grid;
- peaks require independent evidence before a mechanism is claimed.

The 304-spectrum ablation reports Top-5 recall 186/304 with DRT vs 134/304
without it, Top-1 truth 170 vs 128, at +5.5 % median time. This is a
candidate-generation effect.

## 10. Fitting, certification and ranking

Each candidate is fitted with LM. The fit records convergence, certification,
parameter intervals, Jacobian rank and relative covariance. The raw AICc
ranking is the reference. The policy ranking and the parsimony tie-break are
sensitivity analyses. `LibraryInsufficient` is an absolute-fit and
certification gate evaluated before information criteria.

## 11. Determinism

All scientific functions are deterministic for the same input, seed and
configuration. Seeds are explicit; per-start streams are pure and
context-sensitive. Rayon parallelism preserves output order or sorts
explicitly. The reproduction checks compare one-thread runs after the five
documented volatile fields and compare 1/2/4/8 threads.

## 12. Implementation map

| area | code |
| --- | --- |
| ingest, spectra, circuit AST | `crates/eis-core/` |
| QC, Lin-KK, DRT, fitting, ranking, decision | `crates/eis-fit/` |
| orchestration, reports, CLI, traces | `crates/eis-pipeline/` |
| MLP generation, training, features, inference | `crates/eis-ml/` |
| WASM surface for the D4.2 annotator | `crates/eis-wasm/` |
| result and decision schemas | `schemas/` |

The JSON contracts are in `schemas/`. The registry of published numbers is
`paper/results_registry.json`; every token in the manuscript resolves to it.

## 13. Claim boundary

The method supports claims about auditable, library-constrained,
topology-conditioned analysis. It does not support a claim of a unique physical
mechanism, universal superiority over other tools, calibrated probabilistic
intervals, a universal abstention operating point or structural
identifiability. The complete boundary is in `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

---

<a id="doc-007"></a>
## 07. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`

**Path:** `docs/MULTISEED_CONSENSUS_PROTOCOL.md`  
**Size:** 5612 bytes · **Lines:** 146 · **SHA-256:** `f6f0dcf535b9cd8c137537963d17550c1013f9fb1fd0c320d8b0215c4b160807`

# Deterministic Multiseed Consensus Fit (DMCF)

**Protocol:** `dmcf`  
**Status:** implemented and frozen for the public release  
**Scope:** scientific analysis of one spectrum with a fixed seed panel.

## 1. Purpose

The protocol replaces the single-seed fit as the inferential unit with a
frozen panel of seeds. Each seed remains deterministic. The panel makes
optimization uncertainty, ranking uncertainty and candidate-set uncertainty
explicit without selecting a winning seed after looking at the data.

Seed frequency is a descriptive vote. It is **not** a posterior probability and
it does not measure the probability that a circuit is physically true.

## 2. Frozen panels

| panel | seeds | use |
| --- | --- | --- |
| standard | `42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10` | scientific consensus |
| critical | `42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19` | critical audit |

The lists are frozen. Seeds are never replaced after inspecting results. The
scientific budget is **1 024 multistarts per seed**; 32 starts is screening
only; 512 starts does not replace the final analysis; adaptive stopping is not
adopted.

## 3. Command

```bash
eis multiseed \
  --input spectrum.csv \
  --output runs/multiseed \
  --panel standard \
  --starts 1024 \
  --mode full
```

Useful options:

| option | meaning |
| --- | --- |
| `--panel standard\|critical` | frozen seed list |
| `--seeds 42,1,2` | explicit panel; overrides the preset |
| `--starts N` | multistart budget per seed |
| `--split-scheme ...` | train-only prediction evidence |
| `--top-k N` | Top-K cutoff (default 5) |
| `--no-uncertainty` | skip the selected-candidate uncertainty block |

The command writes `seed-<n>/report.json` for each successful seed and
`multiseed_consensus.json` plus `multiseed_consensus.md` at the output root.
A failed seed is recorded, not dropped from the operational denominator.

## 4. Aggregation by canonical topology

For a panel of `S` requested seeds and canonical model `m`:

- **top-1 frequency**: `p_m = count(m is raw top-1) / S`;
- **Top-5 frequency**: `f_m = count(m in raw Top-5) / S`;
- **median rank** and **median AICc** over the seeds where `m` appears;
- **AICc IQR** over the same seeds;
- **certification rate**: certified appearances / appearances;
- **held-out test RMSE median**, when a split exists;
- **parameter interpretation**: within-model stable, topology-dependent,
  bound-limited or not identifiable.

Aliases collapse to the canonical signature. The raw ranking is never rewritten.

## 5. Stability metrics

| metric | definition |
| --- | --- |
| modal frequency | `max_m p_m` |
| modal margin | first minus second `p_m` |
| top-1 entropy | `H = -sum_m p_m ln p_m` |
| normalized entropy | `H / ln(M)`, `M` = distinct top-1 models |
| Top-5 Jaccard median | median pairwise Jaccard of the raw Top-5 sets |
| candidate-set stability | pairwise equality of candidate-set fingerprints |
| AICc-order stability | median pairwise Kendall tau among common candidates |
| transition causes | stable, AICc-order change, candidate-set change, unresolved |

The frequency is computed over the requested panel; failures are visible in
`runs_failed` and in the operational denominator.

## 6. Decision states

The thresholds are descriptive and frozen. They are not calibrated abstention.

| state | rule |
| --- | --- |
| `StableSelection` | modal frequency ≥ 0.80, Top-5 Jaccard ≥ 0.80, modal certification ≥ 0.90 |
| `AmbiguousSelection` | modal frequency ≥ 0.50 but a stable rule is not met |
| `NoConsensus` | modal frequency < 0.50 |
| `PredictivelyEquivalent` | competitive models and held-out disagreement ≤ 0.20 |
| `PredictionUnstable` | competitive models and held-out disagreement > 0.20 |
| `OptimizationUnresolved` | at least one seed run failed, or the fit evidence is not auditable |

`PredictivelyEquivalent` and `PredictionUnstable` are reported as the
`prediction_class` next to the structural state; they do not overrule a failed
seed run. `primary_is_unique_claim` is always false and
`calibrated_probability` is always false.

## 7. Output contract

`multiseed_consensus.json` contains:

- `protocol`, `panel`, `seeds`, `starts_per_seed`;
- `runs_requested`, `runs_successful`, `runs_failed`, `failures`;
- `primary_model`, `primary_is_unique_claim`;
- `modal_frequency`, `modal_margin`, `entropy`, `normalized_entropy`;
- `top5_jaccard_median`, `candidate_set_stability`, `aicc_order_stability`;
- `causes`;
- `prediction_class`;
- `models` with the per-model fields of section 4;
- `decision` with `state`, `reason_codes`, `primary_model`,
  `calibrated_probability` and `note`.

The schema is `schemas/multiseed-consensus.schema.json`.

## 8. Tests

The implementation is covered by unit tests for:

- stable, ambiguous and no-consensus panels;
- failure accounting;
- order independence;
- candidate-set pairwise stability;
- the exact 0.80 boundary;
- canonical collapse through the existing aggregate.

The workspace tests and the paper checks are run by `scripts/verify.sh`.

## 9. What the protocol does not claim

- It does not find a winning seed.
- It does not guarantee the correct circuit.
- It does not turn seed frequency into a probability.
- It does not average parameters across non-homologous topologies.
- It does not replace a prospective confirmation of the software default.
- It does not make a model set unnecessary when the data support several
  circuits.

The correct statement is: the panel measures the dependence on the
initialization and reports a model set when the data do not support a unique
top-1.

---

<a id="doc-008"></a>
## 08. `docs/REPRODUCIBILITY.md`

**Path:** `docs/REPRODUCIBILITY.md`  
**Size:** 4174 bytes · **Lines:** 112 · **SHA-256:** `4c7694d7636de402a72ce15a4542bbb8650720a652898ab881d79ce9c5924c4c`

# Reproducibility

**Status:** public release  
**Scope:** build, test, regenerate the paper artefacts and run the smoke
capsule.

The repository is the public, pruned release. The full development history and
the raw campaign trees are kept in a private archive; they are not needed to
build the engine, regenerate the published tables and figures, or audit a
number.

## 1. Environment

| item | value |
| --- | --- |
| Rust | toolchain in `rust-toolchain.toml`, edition 2021 |
| Cargo | workspace lockfile `Cargo.lock` |
| Python | 3.10+ for the paper scripts |
| PDF | `tectonic` for the manuscript and supplement |
| figures | `matplotlib` for regeneration only; the committed masters are final |
| memory guard | `scripts/mem-guard.sh` for heavy commands |

The engine itself has no Python dependency. The Python scripts use the standard
library except for `matplotlib` in the optional figure regeneration.

## 2. Build and test

```bash
cargo build --release -p eis-pipeline --bin eis
cargo fmt --all -- --check
scripts/check-file-size.sh
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings
scripts/mem-guard.sh cargo test --workspace
```

The scientific evaluation profile is:

```bash
scripts/build-eval.sh
```

It builds `target/eval/eis` with locked dependencies and no default features.
The `eis` binary writes twelve artefacts per run (`normalized_spectrum.csv`,
`quality_report.json`, `kk_residuals.csv`, `drt.json`, `ml_predictions.json`,
`candidates.json`, `fits/`, `uncertainty/`, `final_report.json`,
`final_report.md`, `run_config.yaml`, `run_manifest.json`).

## 3. Paper artefacts

The canonical number source is `paper/results_registry.json`. The manuscript
uses `{{R-...}}` tokens; the PDF builder resolves them.

```bash
make tables       # regenerate paper/tables/final/*.md from paper/evidence/
make figures      # regenerate paper/figures/final/*.{svg,pdf,png} (matplotlib)
make paper        # compile paper/MANUSCRIPT.pdf and paper/SUPPLEMENT.pdf
make check        # registry tokens, tables, checksums and paper files
```

The tables and figures scripts never refit and never retype a value: they read
the frozen summaries in `paper/evidence/`. A table or figure that cannot be
regenerated from that evidence is a release failure.

## 4. Registry and checksums

```bash
python3 scripts/paper/registry_tokens.py --check
python3 scripts/paper/tables.py --check
python3 scripts/paper/checksums.py --check
```

`paper/CHECKSUMS.json` records the SHA-256 of the manuscript, supplement,
registry, final numbers, tables, figures and audits. `reproduction/CHECKSUMS.txt`
records the capsule manifest and the published artefacts.

## 5. Smoke capsule

```bash
make smoke
```

The capsule runs the frozen binary on the three small spectra in
`reproduction/data/`, verifies the twelve artefacts plus `report.json`, and
writes `reproduction/manifest.json` with the binary and artefact hashes. It is
a plumbing test, not a scientific reproduction.

## 6. Determinism

- every scientific function is deterministic for the same input, seed and
  configuration;
- per-start RNG streams are pure and context-sensitive;
- one-thread runs are compared after the five documented volatile fields;
- 1/2/4/8 threads are compared in the development archive;
- Rayon parallelism preserves output order or sorts explicitly.

## 7. What is not reproduced

- The raw per-spectrum campaign trees are not in this repository. They are
  large, regenerable from the public banks and kept in the private archive.
- AutoEIS, pyimpspec and impedance.py are external tools with their own
  environments. The final comparison numbers are frozen in
  `paper/evidence/`; rerunning the external tools is not required to verify the
  paper.
- No independent third-party reproduction was performed. This is a declared
  limitation, not a hidden claim.
- No expert panel or multi-institutional validation was performed.

## 8. Failure handling

If a gate fails, record the command, environment and error; do not delete the
failing case; fix and rerun the affected gate. If a frozen confirmation set
was opened, do not rescore it: open a new version with a new set.

---

<a id="doc-009"></a>
## 09. `docs/RUNBOOK.md`

**Path:** `docs/RUNBOOK.md`  
**Size:** 3354 bytes · **Lines:** 111 · **SHA-256:** `24106966b378ad19888f5a28bd41e6477ba25c9c12cc950e13a4cda4b1abd647`

# Runbook

**Status:** public release  
**Scope:** the commands a reader or reviewer needs. The detailed protocol is
in `docs/REPRODUCIBILITY.md`; the method is in `docs/METHOD.md`.

## 1. Quick start

```bash
cargo build --release -p eis-pipeline --bin eis

target/release/eis analyze \
  --input reproduction/data/spectrum-01.csv \
  --output runs/example \
  --mode full
```

The run writes the twelve artefacts plus `report.json` when the report
schema is requested. Use `--trace` to add the decision trace and the
researcher hints.

## 2. Verify the workspace

```bash
cargo fmt --all -- --check
scripts/check-file-size.sh
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings
scripts/mem-guard.sh cargo test --workspace
scripts/verify.sh
```

`scripts/verify.sh` runs the formatting, file-size, linting and test gates. It
does not require the external explorer or annotator.

## 3. Regenerate the paper

```bash
make tables
make figures
make paper
make check
```

| target | output |
| --- | --- |
| `make tables` | `paper/tables/final/table01…table12.md` |
| `make figures` | `paper/figures/final/fig01…fig10.{svg,pdf,png}` |
| `make paper` | `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf` |
| `make check` | registry tokens, table freshness, checksums |

`make figures` needs `matplotlib`; the committed masters are final and do not
need regeneration for reading the paper. `make paper` needs `tectonic`.

## 4. Smoke capsule

```bash
make smoke
```

It runs the engine on the three small spectra in `reproduction/data/`, checks
the twelve artefacts plus `report.json`, and writes
`reproduction/manifest.json`. It is a plumbing test, not a scientific
reproduction.

## 5. Multiseed consensus

```bash
target/release/eis multiseed \
  --input reproduction/data/spectrum-01.csv \
  --output runs/multiseed \
  --panel standard \
  --starts 1024
```

The standard panel is 11 seeds and the critical panel is 20 seeds. The command
writes `seed-<n>/report.json` and `multiseed_consensus.json`/`.md`. A failed
seed stays visible in `runs_failed`; it is not silently dropped. The protocol
is `docs/MULTISEED_CONSENSUS_PROTOCOL.md`.

## 6. Registry

```bash
python3 scripts/paper/registry_tokens.py --check
python3 scripts/paper/tables.py --check
python3 scripts/paper/checksums.py --check
```

The manuscript uses `{{R-...}}` tokens. The registry is
`paper/results_registry.json`; the human index is `paper/FINAL_NUMBERS.md`.

## 7. Troubleshooting

| symptom | action |
| --- | --- |
| `tectonic` missing | install Tectonic or use the committed PDF |
| `matplotlib` missing | use the committed figures; install it only to regenerate |
| no GPU | tests and analysis run on CPU; `--features gpu` is optional |
| disk pressure | run heavy commands through `scripts/mem-guard.sh` |
| table check stale | rerun `make tables`; do not hand-edit a generated table |
| registry token unknown | add the entry to `paper/results_registry.json` or fix the manuscript token |
| capsule reports missing source | confirm `reproduction/data/` is present |

## 8. Release state

- release: public paper release;
- no version labels or historical tags;
- paper release: this repository;
- no production selector promotion;
- no calibrated interval, universal abstention or topology probability.

The full claim boundary is `docs/LIMITATIONS.md`.

---

<a id="doc-010"></a>
## 10. `models/README.md`

**Path:** `models/README.md`  
**Size:** 2350 bytes · **Lines:** 61 · **SHA-256:** `5737cdc4176ba17589ee4e4b430edd32e14bc15a071aff50d300f03e8497d8fa`

# Trained models

Model artifacts in format v2 (`eis-features-v2`). They are loaded with
`Model::load`, which validates the format, feature version, dimensions,
normalization and calibration before use.

## `eis-model.json` (reference, GPU)

| Field | Value |
| --- | --- |
| Backend | `wgpu` (pre-migration artifact; NVIDIA RTX 5050 8 GB) |
| Bins | 48 |
| Hidden width | 192 |
| Classes | 7 circuits + `artifact` |
| Dataset | 14 000 taxonomy spectra + 800 artifact negatives, seed 42 |
| Training | 80 epochs, `lr = 3e-3`, batch 128 |
| Validation / test accuracy | 0.4122 / 0.4034 |
| Test top-5 accuracy | 0.8885 |
| Test macro F1 | 0.4277 |
| Test ECE (calibrated) | 0.0316 |
| Temperature | 1.177 |
| `taxonomy_hash` | `122da3bde7520032...` |
| `dataset_hash` | `43c118f829c30bb0...` |

Reproduce it with:

```bash
cargo run --release -p eis-ml --features gpu -- generate \
    --output train.json --per-class 2000 --negatives 800 --bins 48 --seed 42
cargo run --release -p eis-ml --features gpu -- train \
    --dataset train.json --model models/eis-model.json \
    --epochs 80 --hidden 192 --lr 3e-3 --batch-size 128 --device gpu
```

Use it in inference and in the analysis pipeline:

```bash
cargo run --release -p eis-ml -- predict --input spectrum.csv --model models/eis-model.json --top-k 5
cargo run --release -p eis-pipeline --bin eis -- analyze \
    --input spectrum.csv --output results --mode full --model models/eis-model.json
```

## `eis-model-cpu.json` (lightweight)

Same pipeline on CPU with 32 bins, hidden 128 and 60 epochs (validation
0.4119, temperature 2.118). It is smaller and useful for quick checks and
tests; the reference artifact above is the one used for validation.

## Notes

- The classifier proposes candidates; it never decides. Fit quality,
  identifiability and AICc determine the final answer (see
  `docs/DATA.md`).
- The artifacts are deterministic given the documented seeds; `dataset_hash`
  and `taxonomy_hash` are recorded in the pipeline run manifest.
- The committed reference artifact was trained **before** the tch/CUDA
  migration, so its `"backend"` string is `wgpu` (provenance only). Retraining
  with the current backend records `"libtorch"` and leaves every other field
  unchanged.
- `artifact` is a negative class with no equivalent circuit; the pipeline
  ignores it as a candidate.

---

<a id="doc-011"></a>
## 11. `paper/FINAL_NUMBERS.md`

**Path:** `paper/FINAL_NUMBERS.md`  
**Size:** 8256 bytes · **Lines:** 145 · **SHA-256:** `e0008250da2aed6430e4076b9c85672aacd76b328b72034a894170386efa608f`

# Final numbers — EIS

> Every row resolves to `paper/results_registry.json`.
> The registry is the canonical source; this sheet is a human index.

## Primary endpoints

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-COVERAGE | Development coverage | 98.6 % (2 928/2 969); 95 % CI 98.1–99.0 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 96.7 % (2 872/2 969); 95 % CI 96.0–97.3 |
| R-DEV-CPR | Development certified positive relation | 77.3 % (2 264/2 928); 95 % CI 75.8–78.8 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 20.0 % (585/2 928) |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 95.0 % (76/80); 95 % CI 87.8–98.0 |
| R-HELD-CPR | Held-out certified positive relation | 20.0 % (16/80); 95 % CI 12.7–30.0 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 77.5 % (62/80) |
| R-EXT-COVERAGE | External unlabeled coverage | 98.4 % (626/636); 95 % CI 97.1–99.1 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 50.5 % (1 479/2 928); 95 % CI 48.7–52.3 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 38.8 % (31/80); 95 % CI 28.8–49.7 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 30.7 % (192/626); 95 % CI 27.2–34.4 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 46.8 % (1 702/3 634); 95 % CI 45.2–48.5 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 25.0 % (25/100) |
| R-SEED-CANONICAL | Seed-stable canonical topology | 32.0 % (32/100) |
| R-SEED-CLASS | Seed-stable class | 29.0 % (29/100) |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 10.0 % (10/100) |
| R-ALIAS-ONLY | Alias-only stability transitions | 7 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 20 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 104 |
| R-QUADRANT-SS | Stable topology and stable parameters | 22 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 3 |
| R-QUADRANT-US | Unstable topology and stable parameters | 64 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 11 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 95.8 % (23/24) |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 6.6e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 75.0 % (18/24) |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 1.9e-3 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24) |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.7e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24) |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 2.4e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 91.7 % (22/24) |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24) |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 4.74e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 6.16e-3 |

## Evaluation history

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First confirmation coverage | 86.7 % (130/150) |
| R-FIRST-RMSE | First confirmation median train-only relative RMSE | 2.49e-3 |
| R-FIRST-TOP5 | First confirmation Top-5 truth on the labelled subset | 100.0 % (20/20) |
| R-REPLAY-COVERAGE | Diagnostic replay coverage | 100.0 % (150/150) |
| R-REPLAY-RMSE | Diagnostic replay median train-only relative RMSE | 4.31e-3 |
| R-CORR1-COVERAGE | Corrected run 1 coverage | 54.7 % (82/150) |
| R-CORR1-RMSE | Corrected run 1 median train-only relative RMSE | 7.52e-3 |
| R-CORR1-TRAIN | Corrected run 1 train-subset-insufficient spectra | 45.3 % (68/150) |
| R-CORR2-COVERAGE | Corrected run 2 coverage | 96.0 % (144/150) |
| R-CORR2-RMSE | Corrected run 2 median train-only relative RMSE | 5.29e-3 |
| R-CORR2-TOP1 | Corrected run 2 Top-1 truth | 50.0 % (5/10) |
| R-CORR2-TOP5 | Corrected run 2 Top-5 truth | 90.0 % (9/10) |
| R-CORR2-MRR | Corrected run 2 mean reciprocal rank | 0.642 |
| R-CORR2-TRAIN | Corrected run 2 train-subset-insufficient spectra | 3.3 % (5/150) |
| R-FINAL-COVERAGE | Sealed final test coverage | 96.0 % (96/100) |
| R-FINAL-RMSE | Sealed final test median train-only relative RMSE | 6.14e-3 |
| R-FINAL-TOP5 | Sealed final test Top-5 truth | 100.0 % (6/6) |
| R-FINAL-TRAIN | Sealed final test train-subset-insufficient spectra | 4.0 % (4/100) |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 61.3 % (49/80) |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 77.1 % (2 290/2 969); 95 % CI 75.6–78.6 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 12.9 % (377/2 928) |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 59.6 % (1 746/2 928) |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 61.9 % (1 813/2 928) |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 35.3 % (1 035/2 928) |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 39.1 % (1 144/2 928) |

## External controls

| ID | quantity | value |
| --- | --- | --- |
| R-AUTOEIS-SAME-RMSE | AutoEIS same-topology median RMSE | 5.59e-3 |
| R-AUTOEIS-SAME-ORACLE | Workspace oracle same-topology median RMSE | 5.45e-3 |
| R-AUTOEIS-NATIVE-TOP1 | AutoEIS native canonical top-1 | 16.7 % (1/6) |
| R-AUTOEIS-NATIVE-CLASS | AutoEIS native class top-1 | 33.3 % (2/6) |
| R-HARMONIZED-TOP1 | Harmonized candidate-set top-1 agreement | 47.6 % (10/21) |
| R-IMP-RSS-OURS | impedance.py control: workspace median relative RSS | 3.111e-5 |
| R-EQ-SUCCESS | pyimpspec equation-equivalence vectors | 100.0 % (160/160) |
| R-EQ-MAX | maximum relative complex error against pyimpspec | 1.53e-15 |
| R-PYIMPSPEC-COVERAGE | pyimpspec same-topology coverage | 100.0 % (480/480) |
| R-PYIMPSPEC-RMSE | pyimpspec same-topology median relative RMSE | 5.69e-3 |
| R-PYIMPSPEC-RSS | pyimpspec same-topology median relative RSS | 3.23e-5 |
| R-PYIMPSPEC-PARAM | pyimpspec same-topology median parameter recovery | 5.92e-4 |
| R-HARMONIZED-147-TOP1 | harmonized 147 top-1 agreement | 46.9 % (69/147) |
| R-HARMONIZED-147-ENGINE | harmonized 147 workspace truth | 33.3 % (49/147) |
| R-HARMONIZED-147-AUTOEIS | harmonized 147 AutoEIS truth | 39.5 % (58/147) |
| R-NATIVE-147-ENGINE | native 147 workspace answered | 100.0 % (147/147) |
| R-NATIVE-147-AUTOEIS | native 147 AutoEIS answered | 74.1 % (109/147) |
| R-NATIVE-147-ENGINE-TRUTH | native 147 workspace canonical truth | 82.3 % (121/147) |
| R-NATIVE-147-AUTOEIS-TRUTH | native 147 AutoEIS canonical truth | 7.5 % (11/147) |
| R-EQUALCPU-14-ENGINE | equal-CPU 14 workspace answered | 100.0 % (14/14) |
| R-EQUALCPU-14-AUTOEIS | equal-CPU 14 AutoEIS answered | 14.3 % (2/14) |

## Certification 2 × 2 (answered spectra)

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 096 | 293 | 318 | 221 |
| held-out | 9 | 49 | 3 | 19 |

The development cells sum to 2 928; the held-out cells sum to 80. The
41 development abstentions are `unknown` and are outside the table.

## Audit suites

| suite | result |
| --- | --- |
| `audit_consistency.py --check` (Group 2 invariants) | 21/21 pass |
| `audit.py` (claims and denominators) | 22/22 pass |
| `finalize_data.py` final denominator audit | 9/9 pass |

The 21 and 22 suites are different sets; see `audits/AUDIT_SUITES.md`.

`1 400/2 928` is not a canonical count; the canonical parameter-vector
flag is 1 479/2 928 on development and 1 702/3 634 pooled. The 1 400
value is a covariance-threshold recomputation at 0.5.

---

<a id="doc-012"></a>
## 12. `paper/MANUSCRIPT.md`

**Path:** `paper/MANUSCRIPT.md`  
**Size:** 30999 bytes · **Lines:** 638 · **SHA-256:** `0db603723e68d704c7735aa0a6d469280b170ff24bd45662235cdd581a17a4e0`

# Separating topological, predictive and parametric uncertainty in automated equivalent-circuit analysis of electrochemical impedance spectra

**José Iván González**

*Manuscript — public release*

---

## Abstract

Equivalent-circuit analysis of electrochemical impedance spectra is intrinsically
non-unique: several topologies can fit the measured frequency band, and the
selected model can depend on candidate generation, initialization and the
optimization seed. We present a library-constrained framework that replaces an
unqualified top-1 answer with an auditable multimodel report. Each reported
model carries a certification status, a stability frequency and a
topology-conditioned parameter state, so a stable selection can be distinguished
from a coincidental one. Measurement quality is evaluated before predictive splitting, candidate fits are certified
and canonicalized, and the system returns a Top-5 model set together with
multiseed stability, held-frequency prediction disagreement and
topology-conditioned parameter diagnostics. In a critical multispectrum
campaign, only 35 % of spectra retained the same top-ranked topology across
seeds, while the complete Top-5 set was stable in 22 %, showing that
computational reproducibility does not imply selection uniqueness. The corrected
frozen workflow achieved 96 % coverage in an independent confirmation set and
96 % in a sealed final test while retaining complete reason-code traceability.
External controls confirmed equation and same-topology fitting consistency,
whereas candidate ranking remained method-dependent. Calibrated probabilistic
intervals, a universal abstention threshold and universal selector superiority
were not supported. The framework therefore reports competing hypotheses and
their predictive consequences rather than interpreting a single fitted circuit
as a unique physical mechanism.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit
modeling; model selection; uncertainty; reproducibility; multimodel reporting.

---

## Introduction

### Non-uniqueness in equivalent-circuit interpretation

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in
frequency: charge transfer, double-layer charging, diffusion, coatings, porous
electrodes and instrumental artefacts. The measured spectrum is a complex
function of frequency, and the usual interpretation is an equivalent circuit
whose elements are fitted to the data. The circuit is not unique. Different
topologies can describe the same band within the noise, and a better fit is not
evidence of a better mechanism.

The practical question is therefore not only "which circuit fits best" but
"what can this measurement support, and what can it not support". A single
topology hides the candidate space, the ranking rule, the initialization and the
predictive consequences of the alternatives behind one number.

### Why top-1 reporting is insufficient

Automated analysis has to solve a non-convex fitting problem with many local
minima, an initialization that changes the selected basin, a candidate library
that determines what can be found, a ranking rule with assumptions that are
rarely checked, a quality-control decision that can remove a valid measurement
and an uncertainty statement that is often absent. A top-1 output collapses all
of these choices into one circuit and gives the reader no way to distinguish a
stable selection from a lucky one.

Two uncertainty axes are routinely conflated. **Topological uncertainty** is the
question of which model class the data support. **Predictive uncertainty** is the
question of whether the competitive models make different predictions inside the
measured band. A third axis, **parametric uncertainty**, asks whether the
parameters of a given topology are identifiable. A report that does not
separate them cannot say whether a change of circuit matters.

### What existing tools do and what remains missing

Existing tools provide excellent fitters and, in some cases, automatic model
generation. `impedance.py` isolates the complex nonlinear least-squares (CNLS)
implementation. `pyimpspec` provides fitting, circuit utilities and an
independent implementation of the standard elements. AutoEIS provides a native
candidate-generation and ranking workflow. These tools are used here as
controls, not as a leaderboard.

What remains missing is an integrated decision contract: the candidate space,
the ranking rule, the abstention rule, the identifiability condition and the
reference comparison are not reported as separate, recomputable objects. The
gap is widest where two legitimate validation devices are confused. A
predictive split removes points on purpose; a quality-control rule that does not
know this can classify a valid measurement as invalid. This work makes that
separation explicit.

### Contributions

1. **Quality control before the split.** Measurement quality is assessed on the
   ingested spectrum, and the training-subset sufficiency is a separate report
   and a separate decision state.
2. **Certified canonical Top-5.** Candidates are fitted, certified and ranked;
   the report keeps a raw Top-5 independent of any policy.
3. **Multiseed stability.** Every change between seeds is classified, so
   instability is reported as a mechanism, not as noise.
4. **Train-only predictive disagreement.** Prediction is evaluated on held-out
   frequencies and reported as a Top-5 envelope, never as a calibrated interval.
5. **Topology-conditioned identifiability.** Parameter reliability is reported
   per model, and mixed Top-5 sets emit `TopologyDependent`.

The paper does not claim a leaderboard against other software, a unique physical
mechanism or structural identifiability. The library is a declared prior; the
reference is fitted outside the ranking; the published dataset label is a label,
not an adjudicated truth.

[[FIG01]]

## Methods

### Data partitions and governance

The evaluation uses six populations, never pooled into one headline. Table 1
summarises their roles. Development banks are used to build and sanity-check the
method. The internal held-out front is never used to select candidates or
thresholds. External unlabeled banks have no circuit truth and are used for
coverage only. `frozen500` is synthetic and carries the generating circuit. The
confirmation and final-test sets were frozen, opened once and are never reused.

**Table 1. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports | method development | fitting, ranking, QC, stability |
| internal held-out | 80 | leave-family-out front | prediction and CPR |
| external unlabeled | 636 | no circuit truth | coverage and workflow |
| synthetic truth | 512 | exact generating circuit | fitting and candidate controls |
| corrected confirmation | 150 | frozen, opened once | coverage and prediction |
| sealed final test | 100 | frozen, opened once | final coverage and prediction |

The measurement-QC sequence is deliberate. The earlier pipeline assessed quality on the
training subset after the split, so deliberately removed frequencies looked like
acquisition gaps and valid measurements were rejected as `data_invalid`. The
current pipeline computes measurement quality before the split and keeps the two
layers separate. The first confirmation and its diagnostic replay are reported
as governance evidence, not as a promotion set.

### Complex impedance and circuit representation

The measured impedance is a complex function of frequency:

$$
Z(\omega) = Z'(\omega) + j Z''(\omega), \qquad \omega = 2\pi f .
\tag{1}
$$

A circuit is a series/parallel expression over R, C, L, CPE, W, Wo, Ws and G.
Capacitive arcs have `Z'' < 0`. Parameters follow the depth-first order of the
circuit AST; the canonical signature removes spelling and series-resistance
aliases. The library is a declared prior: the engine does not search all possible
circuits.

### Measurement QC and train sufficiency

Measurement QC is computed on the full ingested spectrum. It reports point
count, frequency span, density, duplicates, real acquisition gaps, robust
outliers, noise, phase and magnitude continuity, drift, saturation and sign
mix. The score is a descriptive penalty sum, not a probability. A spectrum below
the usability threshold is `DataInvalid` before any fit.

Train sufficiency is computed after the deterministic split, on the train
indices only. A subset is structurally insufficient when it has fewer than ten
points, spans less than one decade, is sparser than three points per decade or
keeps less than half of the ingested points. Overlapping train/test indices also
fail. A subset with fewer than four training points per fitted parameter is
reported as `marginal` with the reason code
`train_parameter_ratio_insufficient`, but the fit and the selection continue,
because parameter reliability is the job of the identifiability layer. The state
is `TrainSubsetInsufficient`, never `DataInvalid`, and every split report records
`qc_scope = full_measurement` and `modeling_scope = train_only`.

### Candidate generation and DRT

Candidates come from the DRT source, the heuristic families, the structural
enumeration and an optional ML proposal/veto that never removes physics
evidence. DRT is auxiliary candidate generation, not physical-mechanism
evidence. The distribution of relaxation times is written as

$$
Z(\omega) = R_\infty + \int_{-\infty}^{\infty}
\frac{\gamma(\ln\tau)}{1 + j\omega\tau}\,d\ln\tau .
\tag{2}
$$

TR-NNLS with an L-curve selector is the production solver. TR-RBF is an
audit/sensitivity solver; BHT, Loewner and m(RQ)fit are audit implementations.
GCV, modified GCV and LOO-CV were rejected as production selectors on the current
grid. Peaks are not interpreted as mechanisms without independent evidence.

### CNLS fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart with an analytic
Jacobian. The normalized complex residual and the objective are

$$
r_i(\theta) = \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}
{|Z_i^{\mathrm{obs}}|},
\tag{3}
$$

$$
RSS(\theta) = \sum_{i=1}^{N}
\left[\Re(r_i)^2 + \Im(r_i)^2\right],
\tag{4}
$$

and the relative RMSE is

$$
RMSE_{\mathrm{rel}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}|r_i|^2}.
\tag{5}
$$

A fit is certified only when the optimizer converged, the residual is finite,
the objective is finite, the relative RMSE is finite and the parameter count is
positive. Certification is separate from the termination flag: a numerical stop
is not scientific acceptability. A comparison against a reference is certified
only when both the selection and the reference are certified, the selected
relative RMSE is inside the acceptance band and the selected AICc is at least
eight units better than the reference. An abstention is `unknown`, not `failed`.

### Ranking and canonical Top-5

The ranking uses AICc with the effective number of observations:

$$
AIC = n_{\mathrm{eff}}\ln\left(\frac{RSS}{n_{\mathrm{eff}}}\right) + 2k,
\qquad n_{\mathrm{eff}} = 2N,
\tag{6}
$$

$$
AIC_c = AIC + \frac{2k(k+1)}{n_{\mathrm{eff}} - k - 1}.
\tag{7}
$$

The criterion difference is

$$
\Delta_i = AIC_{c,i} - \min_j AIC_{c,j}.
\tag{8}
$$

The raw Top-5 is immutable. A policy Top-5 keeps the raw rank and adds a reason
code. The confidence set is a descriptive set of certified candidates within the
ΔAICc window; it is not a coverage statement and does not assign a probability
of truth.

### Multiseed stability

The deterministic multiseed consensus fit (DMCF) uses a frozen panel of 11
seeds for scientific analysis and 20 for a critical audit, always at 1,024
starts per seed. Each seed keeps its own deterministic stream, and the panel is
aggregated by canonical topology. A primary model is reported only when the
modal frequency is at least 0.80, the Top-5 Jaccard is at least 0.80 and the
modal model is certified in at least 90 % of its appearances; otherwise the
output is a model set. Seed frequency is descriptive and is never interpreted
as a posterior probability. For two Top-5 sets $A$ and $B$, the Jaccard overlap is

$$
J(A,B) = \frac{|A \cap B|}{|A \cup B|}.
\tag{9}
$$

The selection entropy over the observed modal frequencies is

$$
H = -\sum_m p_m \ln p_m,
\tag{10}
$$

and the modal margin is the difference between the first and second modal
frequencies. Every transition between seeds is classified as stable, AICc-order
change or candidate-set change. The classifier is descriptive: it does not
promote a consensus selector.

### Held-frequency predictive disagreement

A deterministic split removes a fraction of the frequencies before fitting. The
pipeline fits only the train indices, selects on training evidence and evaluates
the selected model on the test indices. For the Top-5 set $\mathcal{T}_5$, the
disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega)
- \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{11}
$$

where $d_m$ is the model response. The envelope is a descriptive spread, not a
calibrated predictive interval. Split-conformal, combined and parametric
intervals were tested and are retained as negative evidence.

### Topology-conditioned identifiability

Every parameter of every raw Top-5 model receives one state:
`within_model_stable`, `topology_dependent`, `bound_limited` or
`not_identifiable`. The assessment combines the weighted Jacobian rank, the
relative covariance and profile likelihood/bootstrap diagnostics. For parameter
$j$,

$$
PL_j(\theta_j) = \min_{\theta_{-j}} RSS(\theta_j, \theta_{-j}).
\tag{12}
$$

Parameters are never averaged across non-homologous models. A mixed Top-5 that
contains both locally identifiable and non-identifiable models emits
`TopologyDependent`.

### External comparison tracks

Five tracks separate different questions:

- **A — equation equivalence.** The same element equations are evaluated against
  an independent implementation over a frequency grid.
- **B — same-topology fitting.** The same circuit and data are fitted by each
  tool; this isolates the CNLS implementation.
- **C — harmonized ranking.** All tools receive the same candidate set and
  starting point.
- **D — native workflow.** Each tool uses its own candidate generation and
  ranking, with declared budgets.
- **E — budget curve.** The external tool budget is varied to show what the
  workflow needs before it converges.

Unsupported families are separated from failed runs. No track is a leaderboard.

### Confirmation and final-test protocol

The corrected pipeline was frozen before the confirmation. The confirmation set
was opened once; its first run exposed an over-strict points-per-parameter
clause, and the second run, with that clause demoted to a warning, passed the
pre-registered gates. A final test, sealed before the confirmation, was opened
once after the second-run GO and evaluated with the same endpoints. The first
confirmation and its diagnostic replay are reported as governance evidence and
are never reused as promotion sets. Table 2 lists the frozen configuration.

**Table 2. Frozen configuration.**

| item | value |
| --- | --- |
| optimizer | Levenberg–Marquardt multistart |
| initialisation | log-uniform over parameter boxes |
| scientific starts | 1 024 |
| screening starts | 32 |
| root seed | 42, with pure per-start derivation |
| split | random log-frequency, 20 %, seed 7 |
| measurement QC scope | full ingested spectrum |
| modelling scope | training indices only |
| ranking | raw AICc |
| parsimony window | ΔAICc 8, sensitivity only |
| Top-5 | canonical unique certified models |
| confidence set | ΔAICc 8, descriptive, `calibrated = false` |
| probabilistic intervals | disabled |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 11 |

## Results

### Computational and mathematical validation

The element equations agree with the independent `pyimpspec` implementation.
Across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz), the
maximum relative complex error is at most {{R-EQ-MAX}} for all eight
elements and the tolerance is $10^{-6}$ (Table 4). The same-topology fitting
control is also consistent: `pyimpspec` answers {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a
median relative RMSE of {{R-PYIMPSPEC-RMSE}}, a median relative RSS of
{{R-PYIMPSPEC-RSS}} and a median parameter recovery of {{R-PYIMPSPEC-PARAM}}.
`impedance.py` answers 48/48 spectra with a median relative RSS of
{{R-IMP-RSS-OURS}}, the same value as the workspace engine. AutoEIS answers
21/21 same-topology spectra with a median relative RMSE of {{R-AUTOEIS-SAME-RMSE}}
against {{R-AUTOEIS-SAME-ORACLE}} for the workspace oracle. These controls support the fitting
implementation; they do not support a ranking claim.

**Table 3. Main outcomes.**

| outcome | value |
| --- | --- |
| Top-1 stable in all seeds | 35/100 (35 %) |
| Top-5 stable in all seeds | 22/100 (22 %) |
| Stable topology and stable parameters | 22/100 |
| Median Top-5 Jaccard | 0.892 |
| Median normalized seed entropy | 0.325 |
| Transition causes (stable / AICc / candidate) | 77.7 % / 17.1 % / 5.3 % |
| Corrected confirmation coverage | 96.0 % (144/150) |
| Corrected confirmation median RMSE | 5.29e-3 |
| Sealed final-test coverage | 96.0 % (96/100) |
| Sealed final-test median RMSE | 6.14e-3 |
| Identifiability states (stable / topology / bound / non-identifiable) | 1 927 / 2 521 / 303 / 951 |
| DRT Top-5 truth, with / without | 186 / 134 |
| DRT Top-1 truth, with / without | 170 / 128 |

### Topological stability across seeds

The critical campaign fits 100 spectra with 20 seeds at 1,024 starts; this
20-seed audit is the reference evidence, while the 11-seed panel is the standard
scientific unit. Only 35 %
retain the same top-ranked canonical topology in all 20 seeds; the complete Top-5
set is stable in 22 %. The stable-topology/stable-parameter quadrant contains 22
spectra, while 64 have unstable topology and stable conditional parameters. The
median Top-5 Jaccard is 0.892, the median normalized seed entropy is 0.325 and
the median modal frequency is 0.90.

The full-budget causal audit classifies all 19,000 seed pairs: 77.7 % are stable,
17.1 % are AICc-order changes and 5.3 % are candidate-set changes. No pair is
attributed to acceptance, basin, numerical-tie or parsimony changes. The
instability is therefore multimodel competition and criterion reordering, not an
unexplained numerical artifact. Reducing the budget does not remove it: 512
starts reproduces the 1,024-start top-1 on 86.0 % of spectra, below the 95 %
gate, and the best post-hoc adaptive policy reaches 88.5 % at 0.86x cost. The
1,024-start budget stays.

[[FIG02]]

[[FIG03]]

### Top-5 membership and predictive disagreement

The native envelope campaign evaluates 1,800 train-only splits (300 design
spectra x 6 schemes) at 1,024 starts. The envelope is present on 99.3 % of
interleaved runs, 94.3 % of random-log-frequency runs, 91.3 % of block and
leave-one-decade runs, and 100 % of the high-frequency tail runs. Median test
relative RMSE is 6.61e-3 for interleaved, 3.39e-3 for block, 4.15e-3 for
random-log-frequency, 5.30e-3 for leave-one-decade, 3.22e-2 for high-tail and
1.75e-2 for low-tail. The two extrapolation tails are the hardest and are
reported separately.

Figure 4 shows the relation between maximum Top-5 spread and held-out error
across the 1,800 splits. Disagreement is informative but not a calibrated error
bar: some low-spread cases still have large held-out error, and some high-spread
cases are predictively equivalent on the measured band. The model set is the
honest output when the alternatives disagree; a forced top-1 would hide the
disagreement.

[[FIG04]]

### Parameter interpretation depends on topology

The per-model campaign covers 150 spectra x 5 models = 750 fitted models and
5,702 parameters. Each parameter is classified independently: 1,927 are
within-model stable, 2,521 are topology-dependent, 303 are bound-limited and 951
are not identifiable. Bootstrap success is 9,732/15,000 (64.9 %); profile
likelihood is finite for 5,472/5,702 points (96.0 %). A parameter that is stable
inside one topology can change sign or interval when a competing topology is
used, so reporting a single parameter vector without the model is not a
topology-free statement.

[[FIG05]]

### External ranking and workflow comparison

The external tracks separate fitting from ranking. Equation equivalence and
same-topology fitting agree with independent implementations to numerical
precision. The harmonized candidate set gives a top-1 agreement of {{R-HARMONIZED-147-TOP1}}; the
workspace recovers the generating truth on {{R-HARMONIZED-147-ENGINE}} and AutoEIS on
{{R-HARMONIZED-147-AUTOEIS}}. On the native workflow, the workspace answers
{{R-NATIVE-147-ENGINE}} and AutoEIS {{R-NATIVE-147-AUTOEIS}}; canonical truth is
{{R-NATIVE-147-ENGINE-TRUTH}} and {{R-NATIVE-147-AUTOEIS-TRUTH}}. On the 14-spectrum
equal-CPU subset at 60 CPU-seconds per process, the workspace answers
{{R-EQUALCPU-14-ENGINE}} and cold-start AutoEIS {{R-EQUALCPU-14-AUTOEIS}}. These are controls with declared budgets; they are not a
leaderboard and they do not establish universal superiority.

**Table 4. External comparison by track.**

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; canonical truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |

[[FIG06]]

### DRT improves candidate coverage but is not mechanistic proof

The 304-spectrum ablation compares the default candidate source with the same
pipeline without DRT. Top-5 recall is 186/304 with DRT and 134/304 without it;
Top-1 truth is 170/304 and 128/304. Median run time is 235 ms and 222 ms, a
5.5 % increase. DRT is therefore useful for candidate generation, but the peaks
are not interpreted as a physical mechanism and no alternative DRT solver is
promoted.

[[FIG07]]

### Certified-reference analysis

The certified positive response relation is a secondary analysis, not the
organising result. On development material it is {{R-DEV-CPR}}; on the held-out
front it is {{R-HELD-CPR}} with {{R-HELD-INCONCLUSIVE}} inconclusive comparisons
because the reference fit is not certified, while the historical rule would
report {{R-HELD-HISTORICAL}}. The difference is not a contradiction: the
historical rule counts label agreement, while the certified rule requires both
sides of the comparison to be certified. The held-out result therefore says
that most reference fits cannot support a dominance claim, not that the
framework fails to fit.

### Confirmation and final test

The corrected confirmation answered {{R-CORR2-COVERAGE}} with a median train-only
relative RMSE of {{R-CORR2-RMSE}}, {{R-CORR2-TOP5}} Top-5 truth, {{R-CORR2-TOP1}}
Top-1 truth and {{R-CORR2-MRR}} MRR; {{R-CORR2-TRAIN}} spectra were structurally
insufficient. The sealed final test answered {{R-FINAL-COVERAGE}} with
{{R-FINAL-RMSE}}, {{R-FINAL-TOP5}} Top-5 truth and {{R-FINAL-TRAIN}} structural
insufficiencies. `data_invalid` is zero in both sets. The first confirmation,
its diagnostic replay and the first corrected run remain visible as governance
evidence in the inset of Figure 8; they are not pooled with the promotion sets.

[[FIG08]]

### Negative decisions

Table 5 records the negative decisions. Calibrated probabilistic intervals were
not adopted because no level stayed within the plus/minus 5-point band on both
split schemes. A universal abstention threshold was not adopted because
cross-bank transfer failed. A calibrated topology probability was not adopted
because the 192-spectrum audit gave an expected calibration error of 0.055-0.078,
above the 0.05 gate. Adaptive start budgets, alternative optimizers, alternative
DRT solvers and a predictive tie-break were tested and not promoted. Universal
superiority over external tools is not supported by the evidence.

**Table 5. Negative decisions.**

| proposal | evidence | decision |
| --- | --- | --- |
| calibrated probabilistic intervals | plus/minus 5-point band | not adopted |
| universal abstention | cross-bank transfer | not adopted |
| calibrated topology probability | ECE 0.055-0.078 > 0.05 | not adopted |
| adaptive start budget | 88.5 % at 0.86x cost | rejected |
| alternative optimizers | six-strategy pilot | not promoted |
| alternative DRT solvers | 100-spectrum audit | not promoted |
| predictive tie-break | policy grid | not promoted |
| universal superiority | external tracks | forbidden claim |

## Discussion

### Reproducibility is not selection uniqueness

The same binary and seed reproduce a decision trace, but the selected topology
changes across seeds. Exact reproducibility is therefore not inferential
robustness. The dominant uncertainty is multimodel competition: a different
initialization lands in a different basin, the AICc order changes among
near-equivalent candidates, or the candidate set itself changes. More starts
reduce but do not remove this competition. A report that shows only the
production seed hides the instability that the campaign makes measurable.

### Topological and predictive uncertainty are different axes

Changing the topology does not always change the response inside the measured
band. The quadrant analysis separates stable-topology/stable-parameter,
stable/unstable, unstable/stable and unstable/unstable cases. The largest group
is unstable topology with stable conditional parameters (64/100), which means
that the data often support several circuits whose parameters are locally
well-determined. The predictive envelope adds the complementary question: when
the Top-5 members disagree on held-out frequencies, the disagreement is reported;
when they agree, the model set is predictively equivalent on that band. Neither
axis is a probability statement.

### Parameter interpretation must be model-conditioned

Parameter identifiability is conditional on the topology. A parameter can be
stable inside a model and topology-dependent across the Top-5. The engine
therefore reports per-model states and never averages parameters across
non-homologous circuits. The local covariance warning is a screen, not a
structural-identifiability test: it is sensitive to bootstrap instability but
over-flags relative to profile likelihood.

### What external controls establish and what they do not

The equation and same-topology controls establish that the fitting implementation
is consistent with independent tools. They do not establish that the ranking is
better. The harmonized and native tracks show that candidate generation and
ranking remain method-dependent, and the equal-CPU subset shows that cold-start
workflows have a different cost profile. The correct conclusion is narrower than
a leaderboard: fitting can agree while selection differs.

### Limitations

The framework does not search all possible circuits and does not identify a
unique physical mechanism. The labelled denominators are small (10 and 6 spectra
for the corrected Top-k endpoints), so Top-1/3/5 are secondary. The first confirmation and the first corrected run are reported as failures and are not
reused. No expert panel, dummy cells or multi-institutional validation was
performed. No independent third-party reproduction was performed. Calibrated
probabilistic intervals, a universal abstention threshold and a calibrated
topology probability were not supported. AutoEIS cannot express W/Wo/Ws/Gerischer
families; those families are unsupported, not failed. The full-sample equal-CPU
extension was not run.

### Practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the
Top-5 model set; multiseed stability; prediction disagreement on held-out
frequencies; a topology-conditioned identifiability state for each parameter; a
reason code; and the library and configuration. The report should state which
part of the evidence is a label, which part is a response comparison and which
part is a certified reference comparison. A single circuit without these objects
is not an auditable result.

## Conclusion

Automated equivalent-circuit analysis should not report a single topology as if
it were a unique physical mechanism. The evidence in this work shows that
topological stability, predictive disagreement and parameter identifiability are
separate axes, and that a multimodel report is the defensible output when the
data support several circuits. The corrected pipeline reaches high coverage on a
frozen confirmation and a sealed final test while keeping the failed runs and
the negative decisions visible. The contribution is the contract, not a
leaderboard: a declared library, certified fits, a canonical Top-5, a
train-only predictive envelope and topology-conditioned parameter diagnostics.

The limits are equally part of the result. A universal selector, calibrated
probabilistic intervals, a universal abstention rule and a calibrated topology
probability were not supported. Future work should test the report on an
independent multi-institutional corpus and with an expert panel; until then, the
framework should be read as an auditable uncertainty report, not as a replacement
for physical interpretation.

## Data and code availability

The engine, schemas, paper scripts, final tables, figures, registry and
reproduction capsule are in this repository. The raw per-spectrum campaign trees
are not committed; they are large, regenerable from the public banks and kept in
the private archive. The smoke capsule runs the engine on three small spectra and
verifies the twelve report artefacts plus `report.json`.

## Supporting information

The Supporting Information contains the detailed confirmation history, per-bank
tables, the full identifiability counts, the DRT methods and selectors, the
external-tool logs, the optimizer grid, the equations with their code anchors,
and the twelve long-form tables. The main text keeps five tables and eight
figures; the supplement keeps the audit detail.

---

<a id="doc-013"></a>
## 13. `paper/SUPPLEMENT.md`

**Path:** `paper/SUPPLEMENT.md`  
**Size:** 17850 bytes · **Lines:** 374 · **SHA-256:** `31777433e6e8e58dd69e7d52373c391e9555d3ff9a317e06fe0b4c51a5a059bc`

# Supporting Information

**Manuscript:** A multimodel, stability-aware framework for auditable
equivalent-circuit analysis of electrochemical impedance spectra.
**Release:** public paper release.

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| crate version | `0.2.0` |
| Cargo lock | `Cargo.lock` |
| scientific build | `scripts/build-eval.sh` |
| method | `docs/METHOD.md` |
| data | `docs/DATA.md` |
| reproducibility | `docs/REPRODUCIBILITY.md` |

The evaluation layer is Python; every refit experiment calls the Rust
binary. The per-spectrum reports are regenerable; the aggregate artefacts
and the tables are tracked.

## S2. Datasets and roles

| bank | split | n | circuit truth | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–2e6 | development-in-library |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–2.6e4 | development-in-library |
| `frozen500` | development | 512 | synthetic truth | 0.01–1e6 | synthetic truth |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–5e3 | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–9.95e3 | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–3.2e4 | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–6.28e6 | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–2e6 | held-out family |
| `mustafa-lfp` | external unlabeled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | external unlabeled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | external unlabeled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | external unlabeled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | external unlabeled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | external unlabeled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | external unlabeled | 20 | none | 0.001–6e3 | coverage only |

Full datasheets: `paper/manifests/`.

## S3. Outcome schema

Per spectrum: `decision_status`, `answered`, `candidate_exists`,
`selected_model`, `raw_aicc_winner`, `parsimony_moved`,
`reference_available`, `reference_fit_certified`,
`selection_fit_certified`, `label_eligible`, `exact_match`,
`canonical_match`, `class_match`, `response_equivalent`, `identity`,
`dominance_claim`, `historical_clause`,
`certified_reference_dominance`, `uncertified_reference_comparison`,
`outcome_class`, `parameter_identifiable`, `termination_reason`, `stalled`,
`iteration_cap_reached`, `bound_active_count`,
`normal_matrix_condition_indicator`, `selected_relative_rmse`,
`reference_relative_rmse`, `delta_aicc`, `reference_delta_aicc`,
`warnings`.

## S4. Decision and coverage by bank

| bank | n | answered | Qualified | Rejected | coverage | non-identifiable |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `batterydev500` | 504 | 498 | 193 | 6 | 98.8 % | 36.5 % |
| `corrosion-bayesian-sets` | 300 | 298 | 287 | 2 | 99.3 % | 50.3 % |
| `frozen500` | 512 | 512 | 112 | 0 | 100 % | 10.9 % |
| `galeotti-lipo` | 549 | 549 | 341 | 0 | 100 % | 52.8 % |
| `leonardi-18650q` | 500 | 500 | 327 | 0 | 100 % | 55.2 % |
| `nrel-capacity-eis` | 402 | 399 | 378 | 3 | 99.3 % | 93.7 % |
| `single-dispersion` | 202 | 172 | 152 | 30 | 85.1 % | 87.8 % |
| `batterydev-all` | 80 | 80 | 32 | 0 | 100 % | 38.8 % |
| external (7 banks) | 636 | 626 | 207 | 10 | 98.4 % | 30.7 % |

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 928 | 52.6 % (688/1 308) | 58.4 % (764/1 308) | 60.5 % (791/1 308) | 49.2 % (1 440/2 928) | 28.1 % (824/2 928) | 585 |
| internal held-out | 80 | 0.0 % (0/80) | 16.2 % (13/80) | 20.0 % (16/80) | 16.2 % (13/80) | 3.8 % (3/80) | 62 |
| external unlabeled | 626 | NA | NA | NA | NA | NA | 0 |

## S6. Certified-reference breakdown (BatteryDEV held-out)

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 12 |
| uncertified references | 68 |
| response-equivalent among certified | 7 |
| certified dominance among certified | 3 |
| uncertified selected fit among certified | 2 |
| response-equivalent among uncertified | 6 |
| neither among uncertified | 2 |
| inconclusive among uncertified | 60 |
| historical rule | 76/80 (95.0 %) |
| certified positive relation | 16/80 (20.0 %) |
| inconclusive comparisons | 62/80 (77.5 %) |

The historical rule is sensitivity A; the certified rate is the primary
endpoint. The two are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 096 | 293 | 318 | 221 |
| held-out | 9 | 49 | 3 | 19 |

The development cells sum to 2 928 answered; the held-out cells to 80. The
41 development abstentions are `unknown`, not `failed`, and are outside the
table. The dominant held-out cell is certified selection with an uncertified
reference (49/80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 928 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 80.2 % | 67.3 % | 96.2 % | 20.0 % |
| 0.01 | 88.4 % | 73.0 % | 96.2 % | 20.0 % |
| 0.02 | 89.8 % | 73.6 % | 96.2 % | 20.0 % |
| 0.03 | 93.3 % | 76.1 % | 97.5 % | 20.0 % |
| 0.05 | 95.7 % | 76.9 % | 97.5 % | 20.0 % |
| 0.075 | 96.3 % | 77.2 % | 97.5 % | 20.0 % |
| 0.1 | 97.2 % | 77.3 % | 97.5 % | 20.0 % |
| 0.15 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |
| 0.2 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 87.8 % | 49.3 % | 52.8 % | 97.5 % |
| 2 | 91.8 % | 54.4 % | 57.0 % | 97.5 % |
| 4 | 94.7 % | 56.3 % | 58.7 % | 98.8 % |
| 6 | 97.4 % | 57.3 % | 59.4 % | 98.8 % |
| 8 | 100 % | 58.4 % | 60.5 % | 100 % |
| 10 | 98.1 % | 58.9 % | 60.7 % | 100 % |
| 16 | 91.4 % | 59.0 % | 60.8 % | 100 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points.

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 3 | 6 | 45 | 46 |
| bootstrap instability | 13 | 1 | 35 | 51 |

Profile flatness: sensitivity 33.3 % (3/9), specificity 50.5 % (46/91).
Bootstrap instability: sensitivity 92.9 % (13/14), specificity 59.3 %
(51/86). The warning is a sensitive screen for bootstrap instability, not a
profile-likelihood test.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 98.6 % | 49.3 % (649/1 316) | - |
| B7 no abstention | development | 100 % | 58.4 % (768/1 316) | 77.1 % |
| B8 production | development | 98.6 % | 58.4 % (764/1 308) | 77.3 % |
| B1 one start/no structural | development screen | 100 % | 36.4 % (4/11) | 50.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 54.5 % (6/11) | 70.0 % |
| B5 full pipeline | development screen | 100 % | 54.5 % (6/11) | 65.0 % |
| B1/B2/B5 | development, 140 spectra | 99.3/100/100 % | 41.7/51.7/51.7 % | 35.0/74.3/74.3 % |
| B1/B2/B5 | held-out full | 92.5/100/100 % | 3.8/7.5/16.2 % | 3.8/12.5/20.0 % |

The development and external columns are a 20-spectrum-per-split screen; the
held-out column is the full 80-spectrum front. The exact numerators and
denominators are in `private-archive/internal_baselines/refit/summary.json`
and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | best objective reached on 26, 37, 37, 50, 60, 80, 100 % |
| seed 42 + 1–10 | 100 spectra | same top-1 on 25/100; same class on 29/100; seed 42 best on 10/100; quadrants 22/3/64/11 stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 19/30; CPR 8/20 → 5/20 |

Stability has three views: exact selected circuit 25/100, canonical topology
32/100 and class 29/100. Seven transitions are alias-only and 68 are
genuinely topology-unstable. The selected pools contain 20 alias reductions;
the separate candidate-pool audit counts 104 aliases. Seed 42 is the best
objective on 10/100, with median rank 6 and median relative regret 0.342.
Median topology entropy is 0.655 and median modal margin is 0.455.

The parsimony window is 8. Disabling the diffusion protection changes
377/2928 development selections; canonical agreement rises from 58.4 % to
59.6 %, class from 60.5 % to 61.9 %, and the diffusion-containing selection
rate from 35.3 % to 39.1 %. Held-out window-8 selections are unchanged. The
protection is a declared policy trade, not an optimum.

## S11. Frequency holdout

| scheme | coverage | median relative RMSE | leakage diagnostic |
| --- | ---: | ---: | ---: |
| interleaved | 95.8 % | 6.55e-3 | 2.15e-3 |
| block | 75.0 % | 1.93e-3 | 1.06e-3 |
| high tail | 100 % | 3.67e-2 | 1.01e-3 |
| low tail | 100 % | 2.40e-2 | 3.28e-3 |
| random 1–5 | 70.8–91.7 % | 1.18e-3–3.85e-3 | 0.88e-3–2.76e-3 |

Each scheme attempted 24 spectra; the successful count and the per-spectrum
errors are in `private-archive/robustness/frequency_holdout/README.md` and
`summary.json`. On the same 216 runs, production parsimony and the raw AICc
winner disagree on 18 selections; production median relative RMSE is 4.74e-3
(192 evaluated) and the AICc winner 6.16e-3 (210 evaluated). The comparison
is descriptive, not a leaderboard, and does not change the selector.

## S12. External tools

`impedance.py` same-topology audit, 48 synthetic spectra: median relative
RSS 3.111e-5 both sides, median Lin-KK 0.0040 both sides, median parameter
recovery 0.0055. AutoEIS 0.0.44 same-topology audit, 21 synthetic spectra:
median relative RMSE 5.59e-3 (AutoEIS) and 5.45e-3 (workspace oracle), median
parameter recovery 3.84e-3, 21/21 converged. Harmonized candidate set on the
same 21 spectra: top-1 agreement 10/21, generating truth 8/21 (workspace) vs
11/21 (AutoEIS), median selected RMSE 5.38e-3 vs 5.60e-3. AutoEIS native
workflow on 6 spectra, reduced budget: 6/6 produced a candidate, canonical
top-1 1/6, class top-1 2/6, median relative RMSE 3.46e-2, median 61.7 s.
A one-spectrum check at the default per-iteration hyperparameters found the
generating topology with RMSE 5.49e-3 in 56 s (one iteration).
`pyimpspec` 5.2.0 provides the equation-level control: 160/160 vectors
(20 per element, 60 frequencies) agree within 1.53e-15 maximum relative
complex error at a tolerance of 1e-6, and 480/480 same-topology fits succeed
with median relative RMSE 5.69e-3, median relative RSS 3.23e-5 and median
parameter recovery 5.92e-4. The harmonized set was expanded from the 21-spectrum
control to 147 spectra: top-1 agreement 69/147, generating truth 49/147
(workspace) vs 58/147 (AutoEIS). The native workflow at 147 supported-family
spectra answered 147/147 (workspace) vs 109/147 (AutoEIS), with canonical truth
121/147 vs 11/147; the 14-spectrum equal-CPU subset answered 14/14 vs 2/14 at
60 CPU-s per process.

`perform_full_analysis` is not implemented in 0.0.44; the step-by-step path
is used and the budget reduction is declared.

## S13. Expert panel

No expert annotation was collected. The bank, workbook, protocol and scorer
are shipped; the absence is a principal limitation and no expert number is
used.

## S14. Reproduce

```bash
python3 scripts/evaluation/run.py all
python3 scripts/evaluation/tables.py --write
python3 scripts/evaluation/sensitivity.py --write
python3 -m scripts.evaluation.denominators --write
python3 scripts/evaluation/audit.py
python3 scripts/evaluation/capsule.py
python3 scripts/evaluation/finalize_data.py --write
python3 scripts/evaluation/finalize_docs.py
```

The audit passes 22/22 checks. The capsule smoke test writes the twelve
artefacts for three spectra. The final denominator audit is 9/9, the Group 2
consistency audit is 21/21, and the claim audit is 22/22; they are different
suites (`paper/audits/DENOMINATORS.md`).

## S15. Grammar, canonicalisation and aliases

The circuit DSL is a series/parallel expression grammar with `p(a,b)` for a
parallel group and element codes such as `R`, `C`, `CPE`, `W`, `Ws`, `Wo`
and `G`. Commutative children are sorted before comparison and numeric
instance labels are dropped. The canonical signature groups equivalent
spellings; it is not a claim of physical equivalence.

The seed campaign shows 25/100 exact stability, 32/100 canonical stability
and 29/100 class stability. Seven transitions disappear under
canonicalisation and 68 remain genuine topology changes. The candidate-pool
audit counts 104 aliases across 100 spectra; the selected pools contain 20.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Evaluation history

Every set is reported with its denominator; the first corrected run and the
diagnostic replay are negative evidence and are never pooled with the promotion sets.

| set | coverage | median train-only relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | verdict |
| --- | --- | --- | --- | --- | --- |
| First confirmation (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | - | NO-GO |
| Diagnostic replay (150) | {{R-REPLAY-COVERAGE}} | {{R-REPLAY-RMSE}} | - / - | - | not promotional |
| Corrected run 1 (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | NO-GO |
| Corrected run 2 (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | GO |
| Sealed final test (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | GO |

MRR of the second corrected run: {{R-CORR2-MRR}}. The corrected Top-k endpoints are
secondary because the labelled denominators are 10 and 6 spectra.

## S18. Equations and implementation anchors

Frequencies are in Hz and the angular frequency is $\omega = 2\pi f$; the
capacitive convention is $Z'' < 0$.

| element | impedance |
| --- | --- |
| resistance | $Z_R = R$ |
| capacitance | $Z_C = 1/(j\omega C)$ |
| inductance | $Z_L = j\omega L$ |
| CPE | $Z_{CPE} = 1/(Q(j\omega)^\alpha)$, $0 < \alpha \le 1$ |

Series and parallel composition: $Z_{series} = \sum_i Z_i$ and
$Z_{parallel}^{-1} = \sum_i Z_i^{-1}$.

The fit minimises the complex residual sum of squares

$$
\mathrm{RSS} = \sum_{i=1}^{n} \left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2 ,
$$

and the relative RMSE reported for the held-out points is

$$
\mathrm{RMSE}_{rel} =
\sqrt{ \frac{1}{n} \sum_{i=1}^{n}
\frac{\left| Z_i^{obs} - Z_i^{pred} \right|^2}{\left| Z_i^{obs} \right|^2} } ,
$$

which normalises each point by its own magnitude
(`test_relative_rmse` in `crates/eis-pipeline/src/pipeline/split.rs`); it is not
$\sqrt{\sum|\Delta|^2/\sum|Z|^2}$.

Information criteria use the fitted point count $n$ and the free parameter
count $k$:

$$
\mathrm{AIC} = n \ln(\mathrm{RSS}/n) + 2k, \qquad
\mathrm{AIC}_c = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1}, \qquad
\mathrm{BIC} = n \ln(\mathrm{RSS}/n) + k \ln n ,
$$

with $n-k-1 > 0$ required for AICc
(`crates/eis-fit/src/stats.rs`). Relative support inside the candidate set is
$\Delta_i = \mathrm{IC}_i - \mathrm{IC}_{min}$ and
$w_i = e^{-\Delta_i/2} / \sum_j e^{-\Delta_j/2}$; the weights are conditional on
the candidate set and are not the probability of a physical circuit.

Top-5 set agreement is the Jaccard index $J(A,B) = |A \cap B| / |A \cup B|$;
the seed-vote entropy is $H = -\sum_m p_m \ln p_m$ with
$H_{norm} = H/\ln M$, and the modal margin is $p_{(1)} - p_{(2)}$. Coverage is
the number of spectra with a valid final decision over all spectra;
$\mathrm{TopKRecall} = N_{eligible}^{-1} \sum_i \mathbf{1}\{y_i \in
\mathcal{T}_{i,K}\}$ and $\mathrm{MRR} = N_{eligible}^{-1} \sum_i 1/\mathrm{rank}_i$
over eligible labelled spectra.

The Top-5 prediction envelope is defined per held-out frequency by the minimum
and maximum of the complex predictions of the raw Top-5 models; the relative
spread is that range divided by the median prediction at the same frequency.
It is a disagreement envelope, not a probabilistic interval.

Profile likelihood for parameter $j$ is
$\mathrm{PL}_j(\theta_j) = \min_{\theta_{-j}} \mathrm{RSS}(\theta_j,
\theta_{-j})$, evaluated on the frozen grid and classified as open or closed
against the model RSS plus the configured threshold.

The DRT representation is
$Z(\omega) = R_\infty + \int \gamma(\ln\tau)/(1+j\omega\tau)\,d\ln\tau$ with
$R_p = \int \gamma(\ln\tau)\,d\ln\tau$; TR-NNLS with L-curve regularisation is
used for candidate generation only. The external Wo/Ws mapping applied in the
comparator is $Y = \tau/R^2$ and $B = \tau$.

---

<a id="doc-014"></a>
## 14. `paper/audits/CLAIM_MATRIX.md`

**Path:** `paper/audits/CLAIM_MATRIX.md`  
**Size:** 2278 bytes · **Lines:** 22 · **SHA-256:** `567257812ebfb573e4cf1bb975b63e17b8991e2f54ac63b6058a8df18cd15ea2`

# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological, predictive and parametric uncertainty | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| Top-1 selection is not stable across seeds; the Top-5 is more stable but not universal | `R-SEED-TOP1`, `R-SEED-CANONICAL` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| The corrected confirmation and the sealed final test pass coverage and prediction gates | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE` | confirmation, final test | supported |
| The certified positive relation is secondary; most held-out references are inconclusive | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The first confirmation and the first corrected run failed their coverage gates | `R-FIRST-COVERAGE`, `R-CORR1-COVERAGE` | governance history | supported |
| QC-before-split removes the earlier `data_invalid` failure mode | `paper/tables/final/table07_confirmations.md` | all closed sets | supported |
| DRT is auxiliary candidate generation only | `paper/tables/final/table09_drt.md` | DRT ablation | supported |
| Parameters are topology-conditioned | `paper/tables/final/table08_identifiability.md` | identifiability | supported |
| No universal superiority over external tools | `paper/tables/final/table10_external.md` | external tracks | forbidden claim |
| No calibrated probabilistic intervals | `paper/tables/final/table11_negative.md` | calibration campaigns | forbidden claim |
| No universal abstention operating point | `paper/tables/final/table11_negative.md` | abstention campaigns | forbidden claim |
| No calibrated topology probability | `paper/tables/final/table11_negative.md` | topology calibration | forbidden claim |

`secondary` claims use a labelled denominator below 20 and are not pass/fail
gates. `forbidden claim` rows record claims that the evidence does not support
and that the manuscript must not make.

---

<a id="doc-015"></a>
## 15. `paper/audits/DENOMINATORS.md`

**Path:** `paper/audits/DENOMINATORS.md`  
**Size:** 821 bytes · **Lines:** 18 · **SHA-256:** `ca0f6cc15f8391893f5836357987df7f6bd6e03ba0d99407ae0a67f9aa5fea2b`

# Denominator audit

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 16 + 62 + 2 | PASS | 16 positive + 62 inconclusive + 2 negative |
| inconclusive causes | PASS | 60 uncertified references + 2 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 928 |
| development certified positive relation | PASS | 2 264/2 928 |
| development inconclusive | PASS | 585/2 928 |
| development parameter warning | PASS | 1 479/2 928 |
| pooled parameter warning | PASS | 1 702/3 634 |

The 1 479 count is the canonical `parameter_vector_flagged` field (engine
warning). The 1 400 count in the threshold recomputation is a different
estimand: a warning rebuilt from stored covariance at a 0.5 relative-error
threshold. They are not interchangeable.

---

<a id="doc-016"></a>
## 16. `paper/audits/EQUATION_AUDIT.md`

**Path:** `paper/audits/EQUATION_AUDIT.md`  
**Size:** 3071 bytes · **Lines:** 59 · **SHA-256:** `79534813c58951a732d36f911ca7349024863127eb757cfc1856b055184b589b`

# Equation audit

**Status:** every published equation has a code anchor; two corrections are
recorded against the historical draft.  
**Scope:** `paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md` §S18.

## 1. Checklist

| equation | symbol domain | code anchor | test | status |
| --- | --- | --- | --- | --- |
| $\omega = 2\pi f$ | f > 0 | `eis-core/src/spectrum.rs`, `eis-fit` element models | element unit tests | pass |
| $Z_R, Z_C, Z_L$ | SI units | `eis-core/src/circuit` | element tests | pass |
| $Z_{CPE} = 1/(Q(j\omega)^\alpha)$ | 0 < α ≤ 1 | `eis-core/src/circuit` | CPE recovery | pass |
| series / parallel | complex | `eis-core/src/circuit` | composition tests | pass |
| RSS objective | $w_i$ absent | `eis-fit/src/fitting` | fit tests | pass |
| relative RMSE | per-point normalisation | `pipeline/split.rs::test_relative_rmse` | `split.rs` | pass |
| AIC / AICc / BIC | n, k, n−k−1 > 0 | `eis-fit/src/stats.rs` | ranking tests | pass |
| $\Delta_i$, $w_i$ | candidate set | `eis-fit/src/stats.rs` | ranking tests | pass |
| Jaccard | truncated Top-5 | `report/model/analysis/stability.rs` | `top5_analysis` | pass |
| entropy, margin | vote distribution | `report/model/analysis/stability.rs` | `top5_analysis` | pass |
| coverage | all spectra | campaign harnesses | confirmation tables | pass |
| Top-k, MRR | eligible labelled | campaign harnesses | confirmation tables | pass |
| envelope | per frequency | `report/model/analysis/envelope.rs` | `split.rs` | pass |
| profile likelihood | per parameter | `eis-fit/src/uncertainty` | uncertainty tests | pass |
| DRT integral | τ > 0 | `eis-fit/src/drt` | DRT tests | pass |
| Wo/Ws mapping | Y, B | external comparator | Track C/D | pass |
| element equations | 8 elements | `pyimpspec` 5.2.0 | 160/160 vectors; max relative complex error 1.53e-15 | pass |

## 2. Corrections against the draft

1. **Relative RMSE.** The draft formula
   $\sqrt{\sum|\Delta|^2/\sum|Z|^2}$ does not match the implementation, which
   normalises each point by its own $|Z_i|^2$ and averages over $n$. The
   supplement publishes the implemented form and names the function.
2. **Information weights.** The draft text could be read as a probability of
   the physical circuit; the supplement states that $w_i$ is conditional on the
   evaluated candidate set.

## 3. Units and conventions

- frequency in Hz, angular frequency in rad/s;
- impedance in Ω, capacitance in F, CPE $Q$ in S·s^α (not called capacitance);
- capacitive arcs with $Z'' < 0$;
- parameters follow the depth-first AST order.

## 4. Not published as equations

- any probabilistic interval, because none is calibrated;
- any abstention threshold, because none transfers across banks;
- any DRT-to-mechanism mapping, because the evidence is candidate generation
  only.

## 5. Gate

- [x] every equation is present and non-empty;
- [x] every equation has a code anchor;
- [x] symbols and units are defined once;
- [x] the two draft mismatches are corrected in the supplement;
- [x] no equation without a test or a frozen campaign behind it.

---

<a id="doc-017"></a>
## 17. `paper/audits/RELEASE_AUDIT.md`

**Path:** `paper/audits/RELEASE_AUDIT.md`  
**Size:** 1354 bytes · **Lines:** 42 · **SHA-256:** `a71b73ffa06fcc6b147025009692fec5092a2404d8be8a0ddc1cf74828cbc0c8`

# Release audit

**Status:** **GO**

## Technical gates

| gate | result |
| --- | --- |
| registry tokens | PASS |
| tables current | PASS |
| figures current | PASS |
| checksums | PASS |
| smoke capsule | PASS |
| multiseed consensus | PASS |

## Scientific checklist

- [x] the first confirmation, the diagnostic replay, the corrected runs and the
  final test are separate;
- [x] the final test was opened once, after the second corrected confirmation;
- [x] failures stay in the denominators;
- [x] negative results are included (Table 5 in the main text, Table 11 in the supplement);
- [x] the limitations are complete (`docs/LIMITATIONS.md`);
- [x] no universal-superiority claim;
- [x] no calibrated-interval claim;
- [x] no universal-abstention claim;
- [x] parameters are topology-conditioned.

## Numeric consistency

- [x] manuscript tokens resolve;
- [x] no unregistered result token;
- [x] `paper/FINAL_NUMBERS.md` renders from the registry;
- [x] tables and figures regenerate with identical hashes.

## Open, declared limitations

- no expert panel, dummy cells or multi-institutional validation;
- no independent third-party reproduction;
- labelled denominators of 10 and 6 spectra for the confirmation endpoints;
- no untouched bank; the closed sets exclude every individually opened
  spectrum, but the corpus was used in aggregate.

---

<a id="doc-018"></a>
## 18. `paper/figures/final/README.md`

**Path:** `paper/figures/final/README.md`  
**Size:** 1366 bytes · **Lines:** 31 · **SHA-256:** `c2f4a5669f07b0c7bb36151a74e62affd34819202f07f5ab60152d3a6e7c7a97`

# Figures

> Generated by `scripts/paper/figures.py` from frozen artefacts.
> SVG and PDF are the vector masters; PNG is at least 3 000 px wide.

| file | sha256 |
| --- | --- |
| `fig01_framework.svg` | `bd8c1e05fb6561bc…` |
| `fig01_framework.pdf` | `5bd5f089e45c1c2b…` |
| `fig01_framework.png` | `b69a15fef171247b…` |
| `fig02_stability.svg` | `5797102cc552375c…` |
| `fig02_stability.pdf` | `e1e5d442a4bcfa7b…` |
| `fig02_stability.png` | `0172496ccc6feb86…` |
| `fig03_quadrant.svg` | `9640465b49c4f266…` |
| `fig03_quadrant.pdf` | `01fe42b9dff6e816…` |
| `fig03_quadrant.png` | `2c901b06957fd85b…` |
| `fig04_top5.svg` | `13f77eab79f722b2…` |
| `fig04_top5.pdf` | `36218904981a1a50…` |
| `fig04_top5.png` | `62a43b5b8bbbfafe…` |
| `fig05_identifiability.svg` | `22ca43c62d92ad25…` |
| `fig05_identifiability.pdf` | `bf06357310f375ce…` |
| `fig05_identifiability.png` | `8ff047aceb2837a4…` |
| `fig06_external.svg` | `59591b110a0f1c36…` |
| `fig06_external.pdf` | `f049f0d8813ca7d6…` |
| `fig06_external.png` | `46fce63f91959970…` |
| `fig07_drt.svg` | `ae3ca64276504a00…` |
| `fig07_drt.pdf` | `659529e2339629d6…` |
| `fig07_drt.png` | `58d3491d584c1050…` |
| `fig08_confirmation.svg` | `04fe42553c2ca83b…` |
| `fig08_confirmation.pdf` | `47463f37b78f69ea…` |
| `fig08_confirmation.png` | `f80733bae66d893f…` |

---

<a id="doc-019"></a>
## 19. `paper/submission/author_contributions.md`

**Path:** `paper/submission/author_contributions.md`  
**Size:** 362 bytes · **Lines:** 8 · **SHA-256:** `191ab0588626593394807ad49dfa9503e130aad510a20d24f259fe1863a760bb`

# Author contributions

**José Iván González** — conceptualization, methodology, software, formal
analysis, data curation, writing (original draft), writing (review and
editing), visualization, project administration.

The template follows the CRediT taxonomy. A second author, if added, must have
their contribution stated explicitly; no ghost authorship.

---

<a id="doc-020"></a>
## 20. `paper/submission/checklist.md`

**Path:** `paper/submission/checklist.md`  
**Size:** 1527 bytes · **Lines:** 42 · **SHA-256:** `5402a2125b5b9391685e20d6633899a94ef2aec6393511357dd8996fcd0888a2`

# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/final/` (SVG, PDF, PNG)
- [x] `paper/tables/final/` (12 tables)
- [x] `paper/submission/cover_letter.md`
- [x] `paper/submission/highlights.md`
- [x] `paper/submission/graphical_abstract.md`
- [x] `paper/submission/author_contributions.md`
- [x] `paper/submission/code_availability.md`
- [x] `paper/submission/data_availability.md`
- [x] `paper/submission/conflict_of_interest.md`
- [ ] ORCID completed by the corresponding author
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required

## Preflight

- [x] Numbers resolve to `paper/results_registry.json`.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 16 positive / 62 inconclusive / 2 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS described as executed, not blocked.
- [x] Identifiability limited to the local covariance warning.
- [ ] Authors, affiliations and corresponding author confirmed by the PI.
- [ ] References and DOIs checked by a human.
- [ ] Figures inspected at final resolution.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Independent stability confirmation.
- External review and reproduction.
- Expert panel.

---

<a id="doc-021"></a>
## 21. `paper/submission/code_availability.md`

**Path:** `paper/submission/code_availability.md`  
**Size:** 295 bytes · **Lines:** 6 · **SHA-256:** `b03dc7d6eac54a194f76fcb6000087dfc6f0e1db754fe7b5423651fea37b8e46`

# Code availability

The Rust engine, the schemas and the paper scripts are in this repository.
The reproduction capsule is `reproduction/`; the smoke test is `make smoke`.
The final artefacts are `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf`,
`paper/tables/final/` and `paper/figures/final/`.

---

<a id="doc-022"></a>
## 22. `paper/submission/conflict_of_interest.md`

**Path:** `paper/submission/conflict_of_interest.md`  
**Size:** 139 bytes · **Lines:** 4 · **SHA-256:** `45fc9a68c8fd1f40bef2076941ae4a8dd75cd88b0b291a9e4bc495d7a837b469`

# Conflict of interest

The author declares no competing financial interest or personal relationship
that could have influenced this work.

---

<a id="doc-023"></a>
## 23. `paper/submission/cover_letter.md`

**Path:** `paper/submission/cover_letter.md`  
**Size:** 2244 bytes · **Lines:** 43 · **SHA-256:** `498e932e9e3df919045102ae1953606c6738a4929fabfb32f199aca438d0fa9d`

# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“A multimodel, stability-aware
framework for auditable equivalent-circuit analysis of electrochemical
impedance spectra”**, for publication.

Equivalent-circuit analysis of EIS requires a topology before any parameter can
be interpreted, and that topology is usually chosen by a human. The manuscript
presents an auditable, library-constrained framework that treats the candidate
set, the measurement quality, the training-subset sufficiency, the predictive
disagreement and the topology-conditioned identifiability as separate,
reportable objects rather than as a single number.

The contribution is a decision contract, not a leaderboard. The framework
returns a preferred topology, a qualified answer or an abstention, with a
reason code and a reproduction record. The reference fit is outside the ranking,
so it audits the answer without changing it. The manuscript reports the
negative results as well: calibrated probabilistic intervals, a universal
abstention threshold, a calibrated topology probability, alternative optimizers
and alternative DRT solvers were tested and not adopted.

The confirmation sequence is reported in full. The first confirmation failed
its coverage gate because the quality report was computed on the split training
subset. The diagnostic replay recovered the spectra but was not used for
promotion. The corrected protocol separated measurement quality from train
sufficiency; its first run exposed an over-strict points-per-parameter clause,
and its second run, with that clause demoted to a warning, answered 96.0 %
(144/150). A final test, sealed before the confirmation and opened once after
it, answered 96.0 % (96/100) and passed the same gates. The failures remain in
the record and the opened sets are not reused.

The code, the schemas, the registry, the final tables and figures, and the
reproduction capsule are in the repository. The per-spectrum campaign trees are
regenerable from the public banks and are not committed.

The manuscript is not under consideration elsewhere. The claim is limited to
library-constrained selection and response adequacy inside the measured band.

Yours sincerely,

José Iván González

---

<a id="doc-024"></a>
## 24. `paper/submission/data_availability.md`

**Path:** `paper/submission/data_availability.md`  
**Size:** 493 bytes · **Lines:** 10 · **SHA-256:** `bc0ec6f25b75a3d414a7d1944749123649c9c73d3e8e49cf73bb2904d432d0ae`

# Data availability

The evaluation uses public EIS banks; the raw data are not redistributed. The
frozen dataset manifests, the confirmation and final-test opening records, the
campaign summaries and the final tables are in `paper/manifests/`,
`paper/evidence/` and `paper/tables/final/`. The canonical numeric record is
`paper/results_registry.json`.

Per-spectrum campaign trees are large and regenerable from the public sources;
they are kept in the private archive and are not committed.

---

<a id="doc-025"></a>
## 25. `paper/submission/graphical_abstract.md`

**Path:** `paper/submission/graphical_abstract.md`  
**Size:** 935 bytes · **Lines:** 20 · **SHA-256:** `72a65cdb6a832fc396c3980c3e47d7af0fe0d57a8761fbabbc9926669a41d7c7`

# Graphical abstract

A three-panel figure.

**Left — the input.** A measured Nyquist and Bode spectrum on a neutral
background. The caption says: *what the measurement contains*.

**Centre — the decision.** A vertical stack of three states: `StableSelection`,
`AmbiguousSelection`, `DataInvalid` (abstention). Below them, a small candidate
table with the top three circuits and an AICc bar. A side branch labelled
*reference fitted outside the ranking* points to a separate comparison box. The
caption says: *what the engine returns and what it refuses to return*.

**Right — the evidence.** A two-column bar chart: *historical rule* 95.0 %
(76/80) and *certified positive relation* 20.0 % (16/80), with an
`inconclusive 62/80` block in grey. Under it, the sentence: *a better fit is
not a certified comparison*.

The visual message is the trade between coverage and evidence, not a
leaderboard. No other software logo appears.

---

<a id="doc-026"></a>
## 26. `paper/submission/highlights.md`

**Path:** `paper/submission/highlights.md`  
**Size:** 588 bytes · **Lines:** 8 · **SHA-256:** `d4c665238ee36b9286597d67e78505179ac83ab0ef50a389e123c479ca6f9064`

# Highlights

- A library-constrained EIS decision returns a topology, a qualified answer or an abstention.
- Certified reference comparisons replace an uncertified dominance headline.
- The corrected confirmation answered 96.0 % (144/150); the sealed final test answered 96.0 % (96/100).
- The three report layers stay separate: measurement quality, train sufficiency and held-out prediction.
- Seed dependence is reported: 35/100 exact top-1 and 22/100 Top-5 stability at 1 024 starts.
- The engine, schemas, registry, tables, figures and reproduction capsule are frozen and auditable.

---

<a id="doc-027"></a>
## 27. `paper/tables/final/README.md`

**Path:** `paper/tables/final/README.md`  
**Size:** 872 bytes · **Lines:** 19 · **SHA-256:** `e1a664ef175160f1493e71518d68b58cd7e20efcb632f18b19ead6ffd21f7148`

# Tables

> Generated by `scripts/paper/tables.py` from frozen artefacts.
> Do not edit by hand; regenerate and compare hashes.

| table | sha256 | bytes |
| --- | --- | ---: |
| `table01_datasets.md` | `5e2615fcc2a623c3…` | 1348 |
| `table02_configuration.md` | `1971870a416cf976…` | 639 |
| `table03_evaluation_history.md` | `75a5a0a1b3162825…` | 459 |
| `table04_stability.md` | `eb0950a74ef6748c…` | 412 |
| `table05_starts.md` | `ef82bc0bf1cb9a33…` | 875 |
| `table06_prediction.md` | `e6fd062852a74e4d…` | 616 |
| `table07_confirmations.md` | `e2a48e3cf2ef31af…` | 709 |
| `table08_identifiability.md` | `e1487e510490dc18…` | 461 |
| `table09_drt.md` | `8ffd89b55e622554…` | 462 |
| `table10_external.md` | `b4cc204d2ccd4f1b…` | 608 |
| `table11_negative.md` | `aaebc12470cd2aee…` | 782 |
| `table12_claims.md` | `c90fdb9c79d85f5c…` | 1465 |

---

<a id="doc-028"></a>
## 28. `paper/tables/final/table01_datasets.md`

**Path:** `paper/tables/final/table01_datasets.md`  
**Size:** 1348 bytes · **Lines:** 35 · **SHA-256:** `5e2615fcc2a623c3ab4f8062625f332e967395979d1b78ebc585c0bc0b5036ff`

# Table 1 — datasets and evaluative role

| bank | role | spectra |
| --- | --- | ---: |
| `batterydev500` | confirmation | 21 |
| `bronze-conservation` | confirmation | 3 |
| `buchicchio` | confirmation | 5 |
| `cobalt-corrosion` | confirmation | 1 |
| `corrosion-bayesian-sets` | confirmation | 13 |
| `frozen500` | confirmation | 10 |
| `galeotti-lipo` | confirmation | 23 |
| `leonardi-18650q` | confirmation | 21 |
| `mustafa-lfp` | confirmation | 19 |
| `nrel-capacity-eis` | confirmation | 17 |
| `realhyfc-pem` | confirmation | 3 |
| `single-dispersion` | confirmation | 9 |
| `siox-pdms` | confirmation | 2 |
| `wisconsin-panasonic` | confirmation | 3 |
| `batterydev500` | final_test | 13 |
| `bronze-conservation` | final_test | 3 |
| `buchicchio` | final_test | 4 |
| `cobalt-corrosion` | final_test | 2 |
| `corrosion-bayesian-sets` | final_test | 9 |
| `frozen500` | final_test | 6 |
| `galeotti-lipo` | final_test | 14 |
| `leonardi-18650q` | final_test | 13 |
| `mustafa-lfp` | final_test | 12 |
| `nrel-capacity-eis` | final_test | 11 |
| `realhyfc-pem` | final_test | 3 |
| `single-dispersion` | final_test | 6 |
| `siox-pdms` | final_test | 2 |
| `wisconsin-panasonic` | final_test | 2 |

Development banks (2 969 labelled spectra) are unchanged from the public
release. The closed evaluation sets are not listed as available.

---

<a id="doc-029"></a>
## 29. `paper/tables/final/table02_configuration.md`

**Path:** `paper/tables/final/table02_configuration.md`  
**Size:** 639 bytes · **Lines:** 19 · **SHA-256:** `1971870a416cf976fdcf3b7f3a7f8eddd8a8750fe5cfdeab3c4449614bbbbfb9`

# Table 2 — frozen configuration

| item | value |
| --- | --- |
| QC scope | full measurement |
| train sufficiency | structural; ratio warning only |
| optimizer | LM multistart, log-uniform |
| starts | 1 024 |
| root seed | 42 |
| split | random-log-frequency, 20 %, seed 7 |
| ranking | raw AICc |
| Top-5 | canonical unique certified models |
| prediction output | disagreement envelope only |
| probabilistic intervals | disabled |
| confidence set | descriptive, calibrated = false |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 11 |

---

<a id="doc-030"></a>
## 30. `paper/tables/final/table03_evaluation_history.md`

**Path:** `paper/tables/final/table03_evaluation_history.md`  
**Size:** 459 bytes · **Lines:** 9 · **SHA-256:** `75a5a0a1b3162825ef753a7cbb5857f29e0329e75e969e021d754cfa895b873b`

# Table 3 — evaluation and decision history

| set | spectra | answered | coverage | median RMSE | decision |
| --- | ---: | ---: | ---: | ---: | --- |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | NO-GO |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | not promotional |
| Corrected run 1 | 150 | 82 | 54.7 % | 7.52e-3 | NO-GO |
| Corrected run 2 | 150 | 144 | 96.0 % | 5.29e-3 | GO |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | GO |

---

<a id="doc-031"></a>
## 31. `paper/tables/final/table04_stability.md`

**Path:** `paper/tables/final/table04_stability.md`  
**Size:** 412 bytes · **Lines:** 8 · **SHA-256:** `eb0950a74ef6748cc57938c1c894bfce9e23bf505b46c18a3c3229d729a2cdda`

# Table 4 — multiseed stability

| campaign | spectra | seeds | starts | Top-1 stable | Top-5 stable | median Jaccard | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 × 20 full budget | 100 | 20 | 1024 | 35.0 % (35/100) | 22.0 % (22/100) | 0.907 | 0.325 |

Stability is exact canonical stability in all seeds; the representative
campaign is reported in `paper/MANUSCRIPT.md`.

---

<a id="doc-032"></a>
## 32. `paper/tables/final/table05_starts.md`

**Path:** `paper/tables/final/table05_starts.md`  
**Size:** 875 bytes · **Lines:** 24 · **SHA-256:** `ef82bc0bf1cb9a330878bc3eb24d3d667bfc39155545f9fa40cd351b0f10bb82`

# Table 5 — starts and optimizer strategies

## Start budget

| starts | runs | same Top-1 as 1 024 | median entropy |
| ---: | ---: | ---: | ---: |
| 32 | 1000 | 41.3 % | 1.013 |
| 128 | 1000 | 61.4 % | 0.630 |
| 512 | 1000 | 86.0 % | 0.360 |
| 1024 | 1000 | 100.0 % | 0.262 |

The last column is the median entropy of the seed vote; the budget
decision is reported in `paper/MANUSCRIPT.md`.

## Start generators

| strategy | runs | median best AICc | median relative RMSE | median duration (ms) | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| log-uniform | 50 | -1018.68 | 5.98e-3 | 1898.5 | 0 |
| latin-hypercube | 50 | -980.93 | 5.98e-3 | 1736.0 | 0 |
| halton | 50 | -1001.72 | 5.98e-3 | 1803.0 | 0 |
| basin-hopping | 50 | -966.18 | 6.48e-3 | 1777.5 | 0 |
| sobol | 50 | -968.41 | 6.37e-3 | 1687.0 | 0 |
| cma-es | 50 | -996.34 | 5.98e-3 | 1852.5 | 0 |

---

<a id="doc-033"></a>
## 33. `paper/tables/final/table06_prediction.md`

**Path:** `paper/tables/final/table06_prediction.md`  
**Size:** 616 bytes · **Lines:** 13 · **SHA-256:** `e6fd062852a74e4d5a4841dea3b92876d65a6646919b4c84bd593aff34a11d23`

# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.61e-3 | 0.182 | 99.3 % | 2 |
| block | 300 | 3.39e-3 | 0.078 | 91.3 % | 26 |
| high-tail | 300 | 3.22e-2 | 0.759 | 100.0 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.250 | 99.3 % | 2 |
| random-log-frequency | 300 | 4.15e-3 | 0.164 | 94.3 % | 17 |
| leave-one-decade-out | 300 | 5.30e-3 | 0.116 | 91.3 % | 26 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.

---

<a id="doc-034"></a>
## 34. `paper/tables/final/table07_confirmations.md`

**Path:** `paper/tables/final/table07_confirmations.md`  
**Size:** 709 bytes · **Lines:** 12 · **SHA-256:** `e2a48e3cf2ef31af757556f5846a028d9261f8c74820078ebc33d6a576b3025a`

# Table 7 — confirmations and final test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | 100 % | NA | NA | 20 |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | 100 % | NA | NA | 20 |
| Corrected run 1 | 150 | 82 | 54.7 % | 7.52e-3 | 100 % | 0 | 68 | 9 |
| Corrected run 2 | 150 | 144 | 96.0 % | 5.29e-3 | 100 % | 0 | 5 | 10 |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | 100 % | 0 | 4 | 6 |

The diagnostic replay is not promotional. Denominators are the
full set; failures are never dropped.

---

<a id="doc-035"></a>
## 35. `paper/tables/final/table08_identifiability.md`

**Path:** `paper/tables/final/table08_identifiability.md`  
**Size:** 461 bytes · **Lines:** 19 · **SHA-256:** `e1487e510490dc187697d08275b05a5629ecf3e18d074946a6b1f8cb12bc0e20`

# Table 8 — topology-conditioned identifiability

| state | parameters |
| --- | ---: |
| `not_identifiable` | 951 |
| `bound_limited` | 303 |
| `topology_dependent` | 2521 |
| `within_model_stable` | 1927 |

| quantity | value |
| --- | ---: |
| spectra | 150 |
| models | 750 |
| parameters | 5702 |
| bootstrap samples | 9732/15000 |
| finite profiles | 5472/5702 |

Identifiability is local and conditioned on the model; it is not a
structural guarantee.

---

<a id="doc-036"></a>
## 36. `paper/tables/final/table09_drt.md`

**Path:** `paper/tables/final/table09_drt.md`  
**Size:** 462 bytes · **Lines:** 10 · **SHA-256:** `8ffd89b55e6225547f1e4c3c1f296f898b68c6274adc2c85f79e5f7350576aea`

# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 14 | 170/304 | 186/304 | 6.09e-3 | 235 |
| no-drt | 304 | 13 | 128/304 | 134/304 | 6.17e-3 | 222 |

Paired AICc: no-DRT better in 7, worse in 81, tie in 216 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.

---

<a id="doc-037"></a>
## 37. `paper/tables/final/table10_external.md`

**Path:** `paper/tables/final/table10_external.md`  
**Size:** 608 bytes · **Lines:** 11 · **SHA-256:** `b4cc204d2ccd4f1b87ddcc2f888835575bb7a178746dfc90f7266d926c0ae20f`

# Table 10 — external comparison by track

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | 160/160 | max relative complex error 1.53e-15 |
| same-topology fitting | pyimpspec 5.2.0 | 480/480 | median relative RMSE 5.69e-3; RSS 3.23e-5 |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 agreement 69/147; truth 49 vs 58 |
| native workflow | AutoEIS 0.0.44 | 147 | answered 147 vs 109; canonical truth 121 vs 11 |

The comparison is descriptive: unsupported families, reduced budgets and
equal-CPU subsets are documented in `paper/MANUSCRIPT.md`.

---

<a id="doc-038"></a>
## 38. `paper/tables/final/table11_negative.md`

**Path:** `paper/tables/final/table11_negative.md`  
**Size:** 782 bytes · **Lines:** 12 · **SHA-256:** `aaebc12470cd2aee9c6b1dfaf27fd53200c8bcb347c2182112372f06f441fca1`

# Table 11 — negative decisions

| proposal | evidence | result | decision |
| --- | --- | --- | --- |
| Calibrated probabilistic intervals | ±5-point calibration band | missed on at least one scheme | not adopted |
| Universal abstention | cross-bank transfer | fails | not adopted |
| Calibrated topology probability | 192-spectrum audit | ECE 0.055–0.078 > 0.05 | not adopted |
| Adaptive start budget | 50 × 20 × 4 budgets | 88.5 % at 0.86× cost | rejected |
| Alternative optimizers | six-strategy pilot | none dominates | not promoted |
| Alternative DRT solvers | 100-spectrum audit | none promoted | not promoted |
| Predictive tie-break | policy grid | no policy dominates | not promoted |
| Universal superiority | external tracks | not demonstrated | forbidden |

---

<a id="doc-039"></a>
## 39. `paper/tables/final/table12_claims.md`

**Path:** `paper/tables/final/table12_claims.md`  
**Size:** 1465 bytes · **Lines:** 18 · **SHA-256:** `c90fdb9c79d85f5c5ebdff87c3ee9fbb07c5a43bc6ed4dcdfbec6ddab67eb76e`

# Table 12 — claims matrix

| claim | evidence ID | value | scope | status |
| --- | --- | --- | --- | --- |
| Corrected run 2 confirmation coverage | `R-CORR2-COVERAGE` | 96.0 % (144/150) | corrected-confirmation-2 | certified |
| Corrected run 2 median train-only relative RMSE | `R-CORR2-RMSE` | 5.29e-3 | corrected-confirmation-2 | certified |
| Corrected run 2 Top-5 truth | `R-CORR2-TOP5` | 90.0 % (9/10) | corrected-confirmation-2 | certified |
| Sealed final test coverage | `R-FINAL-COVERAGE` | 96.0 % (96/100) | sealed-final-test | certified |
| Sealed final test median train-only relative RMSE | `R-FINAL-RMSE` | 6.14e-3 | sealed-final-test | certified |
| Sealed final test Top-5 truth | `R-FINAL-TOP5` | 100.0 % (6/6) | sealed-final-test | certified |
| First confirmation coverage | `R-FIRST-COVERAGE` | 86.7 % (130/150) | first-confirmation | certified |
| First confirmation Top-5 truth on the labelled subset | `R-FIRST-TOP5` | 100.0 % (20/20) | first-confirmation | certified |
| Seed-stable canonical topology | `R-SEED-CANONICAL` | 32.0 % (32/100) | seed_stability | certified |
| Seed-stable canonical top-1 | `R-SEED-TOP1` | 25.0 % (25/100) | seed_stability | certified |
| Development certified positive relation | `R-DEV-CPR` | 77.3 % (2 264/2 928) | development | certified |
| Held-out certified positive relation | `R-HELD-CPR` | 20.0 % (16/80) | internal_held_out | certified |

Every value resolves to `paper/results_registry.json`.

---

<a id="doc-040"></a>
## 40. `reproduction/EXPECTED_OUTPUTS.md`

**Path:** `reproduction/EXPECTED_OUTPUTS.md`  
**Size:** 582 bytes · **Lines:** 14 · **SHA-256:** `eb19a1a213edf12a58d0036e27d954d6dbf7a5772c1423ecdae65e7471b97b55`

# Expected outputs

| path | content |
| --- | --- |
| `reproduction/manifest.json` | binary hash and three-spectrum artefact hashes |
| `reproduction/smoke/<name>/` | twelve artefacts plus `report.json` |
| `paper/tables/final/table01…table12.md` | final tables |
| `paper/figures/final/fig01…fig10.{svg,pdf,png}` | final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |

The commands are in `reproduction/README.md`; the full verification is
`make check`.

---

<a id="doc-041"></a>
## 41. `reproduction/README.md`

**Path:** `reproduction/README.md`  
**Size:** 1740 bytes · **Lines:** 53 · **SHA-256:** `9de84e1eef33a4c560d5f6242c408f1f500bb5235be2555467be7cdd27fd835a`

# Reproduction capsule

The capsule lets a reviewer check that the engine builds and produces the
expected report artefacts without the author's machine.

## Smoke test

```bash
cargo build --release -p eis-pipeline --bin eis
make smoke
```

`scripts/paper/capsule.py` runs the engine on the three small spectra in
`reproduction/data/`, verifies the twelve artefacts plus `report.json`, and
writes `reproduction/manifest.json` with the binary and artefact hashes.

Expected result: `smoke_ok=True` and one directory per spectrum under
`reproduction/smoke/`.

## Paper artefacts

```bash
make tables
make figures
make paper
make check
```

The tables and figures are regenerated from `paper/evidence/`; the PDFs are
compiled from `paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md`. The committed
artefacts are final; regeneration is optional.

## What is not reproduced

The raw per-spectrum campaign trees are not in this repository. They are large,
regenerable from the public banks and kept in the private archive. The external
tool comparisons (AutoEIS, pyimpspec, impedance.py) are frozen in
`paper/evidence/`; rerunning those tools is not required to verify the paper.

No independent third-party reproduction was performed. This is a declared
limitation, not a hidden claim.

## Expected outputs

| path | content |
| --- | --- |
| `reproduction/manifest.json` | binary hash and three-spectrum artefact hashes |
| `reproduction/smoke/<name>/` | twelve artefacts plus `report.json` |
| `paper/tables/final/` | twelve final tables |
| `paper/figures/final/` | ten final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |

---
