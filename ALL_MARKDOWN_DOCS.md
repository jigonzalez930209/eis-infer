# EIS Infer — complete Markdown documentation

> One Markdown file with every non-artifact Markdown document.
> Each entry starts with its source path and integrity metadata,
> followed by the file content verbatim.

| field | value |
| --- | --- |
| repository | `eis-infer-paper` |
| branch | `main` |
| HEAD | `d93f02445f00cddf7f03c068f74e0b7efa463b16` |
| scope | `literal` |
| documents | 96 |
| total bytes | 287271 |
| generator | `python3 scripts/evaluation/consolidate_docs.py` |

## Scope

This compilation covers every `.md` file that is not an engine
artifact: no curated root list, no submission de-duplication and
no graphify exclusion. Per-spectrum `final_report.md` files under
`runs/`, `results/`, `pipeline/` and `pipeline-holdout/` remain in
their directories and are not duplicated here.
The content of every entry is literal: internal headings, tables and
relative links keep their original form.

Regenerate with:

```bash
python3 scripts/evaluation/consolidate_docs.py
python3 scripts/evaluation/consolidate_docs.py --scope phase
python3 scripts/evaluation/consolidate_docs.py --scope literal \
  --out paper-evaluation/ALL_MARKDOWN_DOCS.md
python3 scripts/evaluation/consolidate_docs.py --check
```

## Contents

### Workspace rules and overview

- [01. `README.md`](#doc-01)

### Status, overview and verification

- [02. `TEST_REPORT.md`](#doc-02)

### Method, contracts and runbooks

- [03. `docs/RUNBOOK.md`](#doc-03)
- [04. `docs/CAMPAIGNS.md`](#doc-04)
- [05. `docs/DATA.md`](#doc-05)
- [06. `docs/LIMITATIONS.md`](#doc-06)
- [07. `docs/METHOD.md`](#doc-07)
- [08. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`](#doc-08)
- [09. `docs/REPRODUCIBILITY.md`](#doc-09)

### Other documents

- [10. `CONTRIBUTING.md`](#doc-10)
- [11. `corpus/DATASET-README.md`](#doc-11)
- [12. `corpus/DOI.md`](#doc-12)
- [13. `corpus/FORMAT.md`](#doc-13)
- [14. `corpus/LICENSE-NOTES.md`](#doc-14)
- [15. `corpus/PROVENANCE.md`](#doc-15)
- [16. `corpus/README.md`](#doc-16)
- [17. `corpus/ZENODO.md`](#doc-17)
- [18. `corpus/legacy/COMPONENTS.md`](#doc-18)
- [19. `corpus/legacy/DELETION-REQUEST.md`](#doc-19)
- [20. `corpus/legacy/DOIS-raw.md`](#doc-20)
- [21. `corpus/legacy/LICENSE-NOTES-raw.md`](#doc-21)
- [22. `corpus/legacy/README.md`](#doc-22)
- [23. `corpus/legacy/REASSEMBLE-raw.md`](#doc-23)
- [24. `corpus/legacy/zenodo/complete-readme.md`](#doc-24)
- [25. `datasets/README.md`](#doc-25)
- [26. `models/README.md`](#doc-26)
- [27. `paper/FINAL_NUMBERS.md`](#doc-27)
- [28. `paper/MANUSCRIPT.md`](#doc-28)
- [29. `paper/SUPPLEMENT.md`](#doc-29)
- [30. `paper/audits/CLAIM_MATRIX.md`](#doc-30)
- [31. `paper/audits/DENOMINATORS.md`](#doc-31)
- [32. `paper/audits/EQUATION_AUDIT.md`](#doc-32)
- [33. `paper/audits/RELEASE_AUDIT.md`](#doc-33)
- [34. `paper/evidence/corpus_survey_20261031/README.md`](#doc-34)
- [35. `paper/evidence/development_large/README.md`](#doc-35)
- [36. `paper/evidence/external_controls/README.md`](#doc-36)
- [37. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`](#doc-37)
- [38. `paper/evidence/external_controls/equal_compute_14/README.md`](#doc-38)
- [39. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`](#doc-39)
- [40. `paper/evidence/identifiability_states/README.md`](#doc-40)
- [41. `paper/evidence/internal_baselines/refit/summary.md`](#doc-41)
- [42. `paper/evidence/internal_baselines/refit_holdout/summary.md`](#doc-42)
- [43. `paper/evidence/negative/README.md`](#doc-43)
- [44. `paper/evidence/negative/abstention/README.md`](#doc-44)
- [45. `paper/evidence/negative/adaptive_budget/README.md`](#doc-45)
- [46. `paper/evidence/negative/calibration/README.md`](#doc-46)
- [47. `paper/evidence/negative/drt_alternatives/README.md`](#doc-47)
- [48. `paper/evidence/negative/drt_methods/README.md`](#doc-48)
- [49. `paper/evidence/negative/drt_selectors/README.md`](#doc-49)
- [50. `paper/evidence/negative/integrated/README.md`](#doc-50)
- [51. `paper/evidence/negative/risk_coverage/README.md`](#doc-51)
- [52. `paper/evidence/negative/topology_bootstrap/README.md`](#doc-52)
- [53. `paper/evidence/negative/topology_calibration/README.md`](#doc-53)
- [54. `paper/evidence/parsimony/README.md`](#doc-54)
- [55. `paper/evidence/reevaluation/README.md`](#doc-55)
- [56. `paper/evidence/reevaluation/certified_references.md`](#doc-56)
- [57. `paper/evidence/reevaluation/thresholds/README.md`](#doc-57)
- [58. `paper/evidence/reevaluation/thresholds/parsimony.md`](#doc-58)
- [59. `paper/evidence/reevaluation/thresholds/rmse_floor.md`](#doc-59)
- [60. `paper/evidence/robustness/candidates/README.md`](#doc-60)
- [61. `paper/evidence/robustness/jacobian/README.md`](#doc-61)
- [62. `paper/evidence/robustness/multistart/summary.md`](#doc-62)
- [63. `paper/evidence/robustness/seeds/README.md`](#doc-63)
- [64. `paper/evidence/robustness/weighting/README.md`](#doc-64)
- [65. `paper/evidence/robustness/weighting/summary.md`](#doc-65)
- [66. `paper/evidence/split_envelope_design/README.md`](#doc-66)
- [67. `paper/evidence/stability_100x20_full/README.md`](#doc-67)
- [68. `paper/evidence/stability_design/README.md`](#doc-68)
- [69. `paper/evidence/stability_replication/README.md`](#doc-69)
- [70. `paper/evidence/top5_uncertainty_150/README.md`](#doc-70)
- [71. `paper/figures/final/README.md`](#doc-71)
- [72. `paper/submission/author_contributions.md`](#doc-72)
- [73. `paper/submission/checklist.md`](#doc-73)
- [74. `paper/submission/code_availability.md`](#doc-74)
- [75. `paper/submission/conflict_of_interest.md`](#doc-75)
- [76. `paper/submission/cover_letter.md`](#doc-76)
- [77. `paper/submission/data_availability.md`](#doc-77)
- [78. `paper/submission/graphical_abstract.md`](#doc-78)
- [79. `paper/submission/highlights.md`](#doc-79)
- [80. `paper/tables/final/README.md`](#doc-80)
- [81. `paper/tables/final/table01_datasets.md`](#doc-81)
- [82. `paper/tables/final/table02_configuration.md`](#doc-82)
- [83. `paper/tables/final/table03_evaluation_history.md`](#doc-83)
- [84. `paper/tables/final/table04_stability.md`](#doc-84)
- [85. `paper/tables/final/table05_starts.md`](#doc-85)
- [86. `paper/tables/final/table06_prediction.md`](#doc-86)
- [87. `paper/tables/final/table07_confirmations.md`](#doc-87)
- [88. `paper/tables/final/table08_identifiability.md`](#doc-88)
- [89. `paper/tables/final/table09_drt.md`](#doc-89)
- [90. `paper/tables/final/table10_external.md`](#doc-90)
- [91. `paper/tables/final/table11_negative.md`](#doc-91)
- [92. `paper/tables/final/table12_claims.md`](#doc-92)
- [93. `reproduction/EXPECTED_OUTPUTS.md`](#doc-93)
- [94. `reproduction/README.md`](#doc-94)
- [95. `scripts/corpus/legacy/README.md`](#doc-95)
- [96. `scripts/evaluation/README.md`](#doc-96)

## Workspace rules and overview

<a id="doc-01"></a>
### 01. `README.md`

**Path:** `README.md`  
**Size:** 4336 bytes · **Lines:** 108 · **SHA-256:** `3ca970bf72b2420b57732d1b6b27fd1b08fec8ecbcd40e0a54fe5b68bca3c509`

# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the public paper release. It contains the Rust engine, the
result and decision schemas, the compact method/data documentation, the final
manuscript, the supporting information, the canonical result registry and the
small artefacts needed to audit a published number.

## Dataset

The normalized, engine-ready corpus (142 691 spectra, 48 banks) is published in
Zenodo: [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930). It
contains the exact `spectra.csv` used by the library, with the source reference,
adapter and transformation recorded for every bank.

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
| `paper/figures/final/` | eight final figures as SVG, PDF and PNG |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, highlights, availability and checklist |

Every `{{R-...}}` token resolves to `paper/results_registry.json`; the registry
covers the headline endpoints, while the remaining values are read from the
frozen evidence in `paper/evidence/`. Tables and figures are regenerated from
that evidence and are never retyped.

## Repository map

| path | responsibility |
| --- | --- |
| `crates/eis-core` | spectra, circuit AST, impedance, ingestion, canonicalisation |
| `crates/eis-fit` | QC, Lin-KK, DRT, CNLS fitting, ranking, uncertainty, decisions |
| `crates/eis-ml` | synthetic generation, features, MLP training and inference |
| `crates/eis-pipeline` | orchestration, reports and the `eis` CLI |
| `crates/eis-wasm` | WebAssembly surface for the D4.2 annotator |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations and runbook |
| `datasets/` | exact evaluated spectra, labels and source manifests |
| `corpus/` | single normalized Zenodo dataset: manifest, provenance, format, checksums and build scripts |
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

## Status, overview and verification

<a id="doc-02"></a>
### 02. `TEST_REPORT.md`

**Path:** `TEST_REPORT.md`  
**Size:** 3983 bytes · **Lines:** 79 · **SHA-256:** `0382dab46ea0019c9c922d8b617ab60c8867100bb63a847b67adb34294ea380d`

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
| Python tests | `python3 -m unittest discover -s scripts/tests -t .` | 6 tests, 0 failures |
| registry tokens | `python3 scripts/paper/registry_tokens.py --check` | 48 tokens resolve |
| tables | `python3 scripts/paper/tables.py --check` | 12 tables current |
| references | `python3 scripts/paper/references.py --check` | 35 entries resolve |
| schemas | `python3 scripts/paper/schema_check.py` | registry sources + 11 decision states pass |
| checksums | `python3 scripts/paper/checksums.py --check` | current |
| lints | `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| workspace tests | `cargo test --workspace` | 415 passed, 0 failed, 0 ignored |
| DMCF unit tests | `cargo test -p eis-pipeline multiseed` | 7 passed |
| multiseed CLI smoke | `eis multiseed --mode quick --seeds 42,1,2 --starts 32` | 3/3 runs, AmbiguousSelection, JSON/Markdown written |
| standard panel | `eis multiseed --panel standard --mode quick --starts 32` | 11/11 runs, frozen seeds, JSON/Markdown written |
| GPU feature check | `cargo check -p eis-ml --features gpu` | optional; run with `EIS_VERIFY_GPU=1` |
| manuscript PDF | `make paper` | 21 pages, deterministic rebuild |
| supplement PDF | `make paper` | 17 pages |
| smoke capsule | `make smoke` | three spectra, twelve artefacts plus `report.json` |

## Scientific results

| set | spectra | answered | coverage | median train-only RMSE | decision |
| --- | ---: | ---: | ---: | ---: | --- |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | NO-GO |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | not promotional |
| Corrected set A | 150 | 82 | 54.7 % | 7.52e-3 | NO-GO |
| Corrected set B | 150 | 144 | 96.0 % | 5.29e-3 | GO |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | GO |

- The first confirmation failed because the quality report was computed on the
  split training subset. The diagnostic replay recovered the spectra but was
  not used for promotion.
- The corrected protocol separated measurement quality from train sufficiency.
  Its first 150-spectrum set exposed an over-strict points-per-parameter clause;
  a second, disjoint 150-spectrum set, with that clause demoted to a warning,
  answered 96.0 %.
- The sealed final test was opened once after the set-B GO and
  passed the same gates.
- `data_invalid` is zero in all closed corrected sets.
- The Top-5 labelled denominators are 10 and 6 spectra; Top-1/3/5 are secondary.

## Paper artefacts

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.pdf` | manuscript, 21 pages; 5 body tables; 8 figures |
| `paper/SUPPLEMENT.pdf` | supporting information, 17 pages; 12 long-form tables |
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

The manuscript abstract is 237 words with four numeric results. The main text
contains five tables and eight figures; the 12 detailed tables are in the
supplement. The complete boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

---

## Method, contracts and runbooks

<a id="doc-03"></a>
### 03. `docs/RUNBOOK.md`

**Path:** `docs/RUNBOOK.md`  
**Size:** 3354 bytes · **Lines:** 111 · **SHA-256:** `e737e7ce484c270c57b23ed97512b792fc423b9768d1c410771496fd5c293eaf`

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
| `make figures` | `paper/figures/final/fig01…fig08.{svg,pdf,png}` |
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

<a id="doc-04"></a>
### 04. `docs/CAMPAIGNS.md`

**Path:** `docs/CAMPAIGNS.md`  
**Size:** 4573 bytes · **Lines:** 79 · **SHA-256:** `4be819b6c4f29ea43ca6d6a28c361c93baf053162629a9f645a72c588c710065`

# Campaign map

**Status:** public release  
**Scope:** every evaluated sample, its role and its budget. The same table is
the guard against mixing a single-bank stress test with a population estimate.

## 1. Why this table exists

The paper reports several kinds of evidence. They do not share a sample, a seed
panel or a start budget. A result is only interpretable with all three attached.
The exact spectra used by every campaign are in `datasets/`; the evaluation
summary is in `paper/evidence/`.

## 2. Evaluated samples

| campaign | bank(s) | spectra | seeds | starts | purpose | figure/table |
| --- | --- | ---: | ---: | ---: | --- | --- |
| development | 7 tier-B banks | 2 969 | 1 | 1 024 | fitting, ranking, QC, CPR | Tables 1, 5, S4-S9 |
| internal held-out | `batterydev-all` | 80 | 1 | 1 024 | leave-family-out front | S5, S6 |
| external unlabeled | 7 unseen sources | 636 | 1 | 1 024 | coverage only | S4, S5 |
| synthetic truth | `frozen500` | 512 | 1 | 1 024 | exact generating circuit | S4, DRT ablation |
| critical stability | `lg3500-cathode-eis` (72) + `zenodo-21700-eis` (28) | 100 | 20 | 1 024 | single-bank stress test | Fig. 2, Table 4 |
| hard-case stability | `batterydev500` | 100 | 11 | 1 024 | stratified hard cases; quadrants | Fig. 3, S10 |
| design stability | 15 banks | 300 | 11 | 1 024 | population estimate | Table 4, S10 |
| replication stability | 15 banks | 150 | 11 | 1 024 | fresh replication | Table 4, S10 |
| start budget | 15 banks | 50 | 20 | 32-1 024 | budget policy | Table 5 |
| optimizer pilot | 15 banks | 50 | 1 | 128 | start-generator pilot | Table 5 |
| prediction envelope | 15 banks | 300 | 1 | 1 024 | 6 split schemes, 1 800 runs | Fig. 4, Table 6 |
| frequency holdout | 10 banks | 24 | 1 | 1 024 | 9 split schemes, 216 runs | S11 |
| identifiability states | confirmation set | 150 | 1 | 128 | 5 models, 5 702 parameters | Fig. 5, Table 8 |
| DRT ablation | `frozen500` | 304 | 1 | 128 | candidate source | Fig. 7, Table 9 |
| first confirmation | 14 banks | 150 | 1 | 1 024 | governance; NO-GO | Fig. 8, Table 7 |
| diagnostic replay | first confirmation | 150 | 1 | 1 024 | governance; not promotional | Fig. 8, Table 7 |
| corrected set A | 14 banks | 150 | 1 | 1 024 | governance; NO-GO | Fig. 8, Table 7 |
| corrected set B | 14 banks | 150 | 1 | 1 024 | confirmation; GO | Fig. 8, Table 7 |
| sealed final test | 14 banks | 100 | 1 | 1 024 | final test; GO | Fig. 8, Table 7 |
| external controls | synthetic + real | 21-480 | 1 | declared | equation and same-topology controls | Fig. 6, Table 10 |

`development` includes `frozen500`; the synthetic row is a role, not a
disjoint sample. The first confirmation, corrected set A, corrected set B and
the sealed final test are pairwise disjoint. The 100 × 20 stress test, the
100 × 11 hard-case panel and the 300 × 11 design are different samples and are
never pooled.

## 3. Dataset tree

| path | content |
| --- | --- |
| `datasets/banks/<bank>/spectra/` | exact CSV inputs used by the engine |
| `datasets/banks/<bank>/truth.csv` | published or synthetic circuit label |
| `datasets/banks/<bank>/manifest.json` | source, licence and checksum record |
| `datasets/banks/<bank>/params.csv` | published fitted parameters, where available |
| `datasets/campaigns/<campaign>/spectra/` | exact campaign sample |
| `datasets/README.md` | source table and licence notes |

The three-spectrum capsule is `reproduction/data/spectrum-01.csv`,
`spectrum-02.csv` and `spectrum-03.csv`.

## 4. Budgets and settings

- Measurement QC: full ingested spectrum.
- Modelling: training indices only.
- Fit: Levenberg-Marquardt multistart, log-uniform boxes, analytic Jacobian.
- Scientific starts: 1 024. Screening/ablation starts: 128; declared per row.
- Split: random log-frequency, 20 %, seed 7 unless a scheme is named.
- Identifiability campaign: 128 starts, 20 bootstrap samples, 11 profile points;
  it is a screening budget and is reported as such.
- DRT ablation: 128 starts.
- Seed budget: 50 spectra × 20 seeds × 4 budgets = 4 000 runs.
- Frequency holdout: 24 spectra × 9 schemes = 216 runs.
- Prediction envelope: 300 spectra × 6 schemes = 1 800 runs.

## 5. What is not in this repository

The raw per-spectrum campaign trees (one report directory per seed and
spectrum) are large and are not committed. The exact inputs, labels, manifests
and aggregate summaries are committed; the engine and the evaluation layer
regenerate the reports from the inputs. External-tool environments are not
vendored; their frozen summaries are in `paper/evidence/`.

---

<a id="doc-05"></a>
### 05. `docs/DATA.md`

**Path:** `docs/DATA.md`  
**Size:** 10035 bytes · **Lines:** 183 · **SHA-256:** `bbd1ead61f340a065b88abcf08ab0b22e0e482048f4aeaa9648bd832c8a2c44e`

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
| NREL capacity EIS | real EIS + DC-IR capacity | `https://github.com/NREL/battery_capacity_from_eis` |
| Buchicchio ICR18650-26J | real EIS + ECM fits | `10.17632/mbv3bx847g.3` |
| Mustafa LFP | real LFP, 10–90 % SoC | `10.17632/cb887gkmxw.2` |
| RealHyFC PEM | real PEM stack | `10.5281/zenodo.19068126` |
| Bronze conservation | heritage bronze | Bera & Martinez record |
| Cobalt corrosion | real cobalt in NaCl | public record |
| SiOₓ–PDMS | coating on AlSi10Mg | `10.5281/zenodo.18494794` |
| Wisconsin Panasonic | real 18650PF aging | `10.17632/wykht8y7tg.1` |
| LG3500 cathode | real NMC 18650 EIS per SoC | `10.5281/zenodo.15536917` |
| Zenodo 21700 | real 21700 NMC811 EIS batch | `10.5281/zenodo.15422339` |

The full source catalogue (45 adapter slugs, 48 banks, 142 691 spectra) is
summarised in the manuscript's data-availability statement. The complete corpus
is published as a single normalized Zenodo dataset
(`10.5281/zenodo.23835930`); it contains the engine-ready spectra, labels,
per-bank source/transformation manifests, one `CHECKSUMS.txt` and the licence
notes. `corpus/manifest.json` mirrors the global manifest, `corpus/DOI.md`
records the DOI and `corpus/ZENODO.md` describes the deposit. The paper
repository keeps the exact evaluated subset under `datasets/`, not the whole raw
catalogue. The repository does not claim that every catalogued source was used
in every campaign.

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
| full corpus quick pass | 142 691 | 132 144 answered / 10 547 abstained (7.39 %); 65 234 Valid, 66 910 Qualified, 10 547 Rejected |

The full-corpus quick pass is descriptive and is not used by the primary
confirmation or final-test evidence. The 2026-10-31 current-release pass uses
the quick candidate set with the six literature diffusion/Gerischer shapes; the
2026-10-25 snapshot used a smaller quick set and abstained on 1,088 more
spectra. The primary full-mode results use the 24-candidate set and are
unchanged; Lin-KK is identical (7,606 failures, 5.33 %).

The seven tier-B banks in the production measurement are `batterydev500`,
`corrosion-bayesian-sets`, `frozen500`, `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`. The held-out front is
`batterydev-all` plus seven unseen sources.

The exact spectra, labels and source manifests used by every campaign are in
`datasets/`; `docs/CAMPAIGNS.md` maps each campaign to its bank, sample size,
seed panel and start budget.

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
| Corrected set A | 150 | `opened-corrected-1` | NO-GO, coverage 54.7 % |
| Corrected set B | 150 | `opened-corrected-2` | GO, coverage 96.0 % |
| Sealed final test | 100 | `opened-sealed-final-test` | GO, coverage 96.0 % |

The manifests and opening records are in `paper/manifests/`. The first
confirmation, corrected set A, corrected set B and the sealed final test are
pairwise disjoint; every opened spectrum is excluded from the later sets. The
summaries and per-spectrum tables are in `paper/evidence/`. The sealed final
test was opened once, after the second corrected GO, and is not reusable.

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
| `paper/evidence/reevaluation/` | development/held-out/external core counts and certified references |
| `paper/evidence/negative/` | negative and sensitivity decisions |
| `paper/evidence/external_controls/` | AutoEIS, impedance.py and pyimpspec controls |
| `paper/evidence/internal_baselines/` | B0-B8 baseline summaries |
| `paper/evidence/parsimony/` | window and diffusion-protection grid |
| `paper/evidence/*/per_spectrum.csv` | per-spectrum confirmation records |
| `paper/evidence/stability_100x20_full/summary.json` | 100 × 20 single-bank stress test |
| `paper/evidence/stability_design/summary.json` | 300 × 11 population design |
| `paper/evidence/stability_replication/summary.json` | 150 × 11 replication |
| `paper/evidence/frequency_holdout/summary.json` | corrected 24 × 9 frequency holdout |
| `paper/evidence/development_large/summary.json` | design/replication aggregates and domain breakdown |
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

<a id="doc-06"></a>
### 06. `docs/LIMITATIONS.md`

**Path:** `docs/LIMITATIONS.md`  
**Size:** 5425 bytes · **Lines:** 109 · **SHA-256:** `e4c6089e1c1c91816898bf5253573c195b96700a1cd92fa0717fa0759ba08173`

# Limitations and claims

**Status:** public release  
**Scope:** what the evidence supports and what it does not.

## 1. Allowed claims

- The engine reproduces deterministic fits, rankings and reports for the same
  input, seed and configuration.
- The raw Top-5 is the AICc order after certification and canonical
  deduplication, before the parsimony policy; the production Top-5 applies the
  frozen window-8 policy. Both are fixed, auditable candidate sets and their
  stability is reported as a distribution, not as a probability of truth.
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
  134 and Top-1 truth 170 vs 128 without DRT, at +5.9 % median time.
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
- Corrected set A: QC-before-split plus a strict ratio gate; 54.7 % (82/150), NO-GO.
  Sixty-three of the 68 abstentions came from a 4-points-per-parameter clause
  frozen without calibration.
- Corrected set B (disjoint from set A): the ratio clause became a warning; coverage 96.0 % (144/150), GO.
- Sealed final test: 96.0 % (96/100), GO. Disjoint from A and B; opened once after the set-B GO.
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

<a id="doc-07"></a>
### 07. `docs/METHOD.md`

**Path:** `docs/METHOD.md`  
**Size:** 11293 bytes · **Lines:** 245 · **SHA-256:** `af32a374cc71f4e5fb8cd2efec9dc2c98694f9712dc6ece61f916f27cc2468a9`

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
  -> AICc ranking (raw order and production policy)
  -> raw Top-5, production Top-5 and confidence set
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
| ranking | AICc; raw and production orders reported separately |
| parsimony window | ΔAICc 8 (production policy) |
| Top-5 | canonical unique certified models; raw and production views |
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
| 6 | `ParametersNotIdentifiable` | the selection is not locally identifiable | `primary_not_identifiable` |
| 7 | `TopologyDependent` | the Top-5 mixes identifiable and non-identifiable models | `topology_dependent_identifiability` |
| 8 | `PredictivelyEquivalent` | competitive models agree within the response spread | `prediction_spread_within_limit` |
| 9 | `NoConsensus` | modal top-1 frequency below 0.50 | `no_modal_consensus` |
| 10 | `AmbiguousSelection` | modal top-1 frequency below 0.80 | `multiple_structural_classes` or `weak_modal_top1` |
| 11 | `StableSelection` | modal top-1 frequency at or above 0.80 | `stable_modal_top1` |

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

- **Raw Top-5** is the AICc order after certification and canonical deduplication, before any policy.
- **Policy Top-5** moves the selected model first and keeps the remaining raw order.
- **Production Top-5** applies the frozen window-8 parsimony policy.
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

Every parameter of every model in the per-model Top-5 campaign receives one state:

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
parameter intervals, Jacobian rank and relative covariance. The raw AICc ranking is the reference. The production policy applies the frozen
parsimony window and is reported separately from the raw order. `LibraryInsufficient` is an absolute-fit and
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

<a id="doc-08"></a>
### 08. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`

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

<a id="doc-09"></a>
### 09. `docs/REPRODUCIBILITY.md`

**Path:** `docs/REPRODUCIBILITY.md`  
**Size:** 5033 bytes · **Lines:** 130 · **SHA-256:** `d9f1ac5813865e753c0f55b0046898a0d0953b12f5a04878d23f3a43c71db8cf`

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
| Python packages | `requirements.txt` (`jsonschema` for checks; `matplotlib` for figure regeneration) |
| PDF | `tectonic` for the manuscript and supplement |
| figures | `matplotlib` for regeneration only; the committed masters are final |
| memory guard | `scripts/mem-guard.sh` for heavy commands |

The engine itself has no Python dependency. The Python scripts use the standard
library except for `matplotlib` in the optional figure regeneration.

The source adapters are in `scripts/adapters/`; `scripts/fetch_datasets.py`,
`scripts/fetch-batterydev.sh` and `scripts/fetch-real-data.sh` fetch the public
sources. The exact normalized spectra, labels and source manifests used by the
paper are committed under `datasets/`, so the paper can be audited without
re-downloading the original archives.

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

A public spot check runs the frozen engine on the committed exact inputs:

```bash
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/sealed_final_test --limit 2 --mode quick --starts 32
```

The full evaluation layer is `scripts/evaluation/`; it reads the per-spectrum
reports and regenerates the paper tables. The exact inputs, labels and source
manifests are in `datasets/`.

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

## Other documents

<a id="doc-10"></a>
### 10. `CONTRIBUTING.md`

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

<a id="doc-11"></a>
### 11. `corpus/DATASET-README.md`

**Path:** `corpus/DATASET-README.md`  
**Size:** 1467 bytes · **Lines:** 48 · **SHA-256:** `dd5489529ae7b6223e2ae4c5504eaeafe3e7b9796576e46831c6e5f7b0cf64ed`

# EIS corpus — normalized engine-ready spectra (v1)

**142,691 spectra · 48 banks · 7 sectors · 7,580,436 points.**

This is the **normalized dataset used directly by the engine**, not a copy
of the raw source archives. Each bank contains a tidy `spectra.csv` with
`id,label,frequency_hz,z_re,z_im`, a `truth.csv` with the published circuit
expression where one exists, optional `params.csv`/`labels.csv` and a
`manifest.json` with the source DOI/URL, adapter and transformation notes.

## Structure

```
banks/<sector>/<bank>/spectra.csv
banks/<sector>/<bank>/truth.csv
banks/<sector>/<bank>/params.csv        # when available
banks/<sector>/<bank>/labels.csv        # when available
banks/<sector>/<bank>/manifest.json
tools/split_spectra.py
tools/validate_corpus.py
FORMAT.md   PROVENANCE.md   LICENSE-NOTES.md   manifest.json
CHECKSUMS.txt
```

## Quick start

```python
import pandas as pd
df = pd.read_csv('banks/batteries/batterydev500/spectra.csv')
```

To run the engine on one spectrum, split the bank first:

```bash
python tools/split_spectra.py banks/batteries/batterydev500 --out spectra
eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full
```

## Verify

```bash
sha256sum -c CHECKSUMS.txt
python tools/validate_corpus.py
```

`FORMAT.md` defines every column and unit; `PROVENANCE.md` maps each bank
to its source and adapter; `LICENSE-NOTES.md` records the licence boundary.
Cite the Zenodo record shown on the record page.

---

<a id="doc-12"></a>
### 12. `corpus/DOI.md`

**Path:** `corpus/DOI.md`  
**Size:** 608 bytes · **Lines:** 22 · **SHA-256:** `3ecbe3f80c4bb74fb36b63e8cb810636daa8f7b4aa9144a9b7fff549213a3eed`

# Zenodo DOI — complete EIS corpus

One normalized, engine-ready dataset. The raw source archives are not
redistributed; each bank manifest records the source DOI/URL, adapter and
transformation.

| dataset | spectra | DOI |
| --- | ---: | --- |
| complete normalized corpus | 142,691 | [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930) |

## Record files

- `eis-corpus-normalized-v1.tar.zst`
- `README.md`
- `FORMAT.md`
- `PROVENANCE.md`
- `LICENSE-NOTES.md`
- `manifest.json`
- `CHECKSUMS.txt`

Generated by `scripts/corpus/collect_doi.py` from
`corpus/zenodo/normalized-deposit.json`.

---

<a id="doc-13"></a>
### 13. `corpus/FORMAT.md`

**Path:** `corpus/FORMAT.md`  
**Size:** 2054 bytes · **Lines:** 63 · **SHA-256:** `c755a5b490bb9dd4fe62ffc236adc7def8d9455b09f56b8482c31e91028dc355`

# Data format

Every bank directory contains the exact normalized data consumed by the engine.
The raw source archives are not included; the source reference and the
transformation are recorded in `manifest.json` and `PROVENANCE.md`.

## `spectra.csv`

Long/tidy CSV with one row per measured point:

| column | meaning |
| --- | --- |
| `id` | spectrum id, unique **within the bank**; use `bank/id` as the global key |
| `label` | bank-specific condition/class label (not necessarily a circuit) |
| `frequency_hz` | frequency in Hz |
| `z_re` | real part of the impedance in ohm |
| `z_im` | imaginary part of the impedance in ohm (negative for capacitive response) |

Rows for one `id` are contiguous and ordered by frequency. No smoothing,
interpolation or filtering is applied unless the bank manifest says otherwise.

## `truth.csv`

| column | meaning |
| --- | --- |
| `id` | spectrum id |
| `label` | bank label |
| `expression` | published equivalent-circuit expression in the engine DSL; empty when the source publishes none |
| `points` | number of points in the spectrum |
| `source` | bank slug |

Synthetic banks can add ground-truth columns (`parameters`, `noise`, `seed`).

## `params.csv` / `labels.csv`

Optional companions. `params.csv` carries the source/ground-truth parameters;
`labels.csv` carries source metadata that is not a circuit label.

## `manifest.json`

Bank-level provenance: source string, DOI/URL, adapter, transformation notes,
counts, label mapping, source hashes, file hashes and validation counts.

## Quick start

```python
import pandas as pd
df = pd.read_csv("banks/batteries/batterydev500/spectra.csv")
spectrum = df[df["id"] == "L-R-RCPE-000"].sort_values("frequency_hz")
```

Split a bank into per-spectrum CSVs accepted by the engine:

```bash
python tools/split_spectra.py banks/batteries/batterydev500 --out spectra
eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full
```

Validate the extracted corpus against its checksums and manifest:

```bash
python tools/validate_corpus.py
```

---

<a id="doc-14"></a>
### 14. `corpus/LICENSE-NOTES.md`

**Path:** `corpus/LICENSE-NOTES.md`  
**Size:** 11282 bytes · **Lines:** 62 · **SHA-256:** `5d704c45aab2b603b23f59febe9ec60f6771b729c588e5f3ea653c0c8cc7794b`

# Source and licence notes

The **selection, arrangement, normalization, manifests and checksums** in
this dataset are released under CC BY 4.0. The normalized spectra are
derived from the sources below; each source retains its own licence. This
dataset does not re-license the original archives. Check the source record
before commercial redistribution of a bank.

| sector | bank | source | DOI / URL | source terms |
| --- | --- | --- | --- | --- |
| batteries | `batterydev-all` | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | source record |
| batteries | `batterydev-unlabeled` | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) |  | source record |
| batteries | `batterydev500` | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | source record |
| batteries | `buchicchio` | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | [10.17632/mbv3bx847g.3](https://doi.org/10.17632/mbv3bx847g.3) | source record |
| batteries | `buchicchio-allsoc` | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | [10.17632/ch3sydbbrg.2](https://doi.org/10.17632/ch3sydbbrg.2) | source record |
| batteries | `galeotti-lipo` | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | [10.17632/stcppt2r68.1](https://doi.org/10.17632/stcppt2r68.1) | source record |
| batteries | `leonardi-18650q` | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | [10.17632/g7ncmhrcrz.2](https://doi.org/10.17632/g7ncmhrcrz.2) | source record |
| batteries | `lg3500-cathode-eis` | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | [10.5281/zenodo.15536917](https://doi.org/10.5281/zenodo.15536917) | source record |
| batteries | `liion-100kcycles` | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | [10.6084/m9.figshare.32787192](https://doi.org/10.6084/m9.figshare.32787192) | source record |
| batteries | `multistage-aging` | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | [10.17632/mn9fb7xdx6.3](https://doi.org/10.17632/mn9fb7xdx6.3) | source record |
| batteries | `mustafa-lfp` | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | [10.17632/cb887gkmxw.2](https://doi.org/10.17632/cb887gkmxw.2) | source record |
| batteries | `nasa-pcoe` | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) |  | source record |
| batteries | `nrel-capacity-eis` | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) |  | source record |
| batteries | `wisconsin-panasonic` | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | [10.17632/wykht8y7tg.1](https://doi.org/10.17632/wykht8y7tg.1) | source record |
| batteries | `zenodo-21700-eis` | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | [10.5281/zenodo.15422339](https://doi.org/10.5281/zenodo.15422339) | source record |
| batteries | `zhu-zenodo` | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | [10.5281/zenodo.3633835](https://doi.org/10.5281/zenodo.3633835) | source record |
| biointerfaces-tissue | `neural-electrode-eis` | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | [10.5281/zenodo.11624656](https://doi.org/10.5281/zenodo.11624656) | source record |
| biointerfaces-tissue | `organ-on-chip` | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | [10.5281/zenodo.17085953](https://doi.org/10.5281/zenodo.17085953) | source record |
| biointerfaces-tissue | `tissue-bioimpedance` | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | [10.5281/zenodo.20408128](https://doi.org/10.5281/zenodo.20408128) | source record |
| biosensors | `ammonia-gas-sensor` | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | [10.5281/zenodo.20341379](https://doi.org/10.5281/zenodo.20341379) | source record |
| biosensors | `candida-aptasensor` | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | [10.6084/m9.figshare.30986587](https://doi.org/10.6084/m9.figshare.30986587) | source record |
| biosensors | `cavallaro-pathogens` | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | [10.5281/zenodo.10719208](https://doi.org/10.5281/zenodo.10719208) | source record |
| biosensors | `jaric-mmp2` | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | [10.5281/zenodo.13857064](https://doi.org/10.5281/zenodo.13857064) | source record |
| biosensors | `kana-aptasensor` | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | [10.5281/zenodo.15128334](https://doi.org/10.5281/zenodo.15128334) | source record |
| biosensors | `microneedle-eis` | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | [10.5281/zenodo.13381456](https://doi.org/10.5281/zenodo.13381456) | source record |
| biosensors | `oect-il6` | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | [10.5281/zenodo.10053241](https://doi.org/10.5281/zenodo.10053241) | source record |
| biosensors | `rgo-egt-immunosensor` | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | [10.5281/zenodo.8138121](https://doi.org/10.5281/zenodo.8138121) | source record |
| biosensors | `skin-contact-impedance` | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | [10.5281/zenodo.17691766](https://doi.org/10.5281/zenodo.17691766) | source record |
| biosensors | `textrode-mxene` | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | [10.5281/zenodo.17691812](https://doi.org/10.5281/zenodo.17691812) | source record |
| biosensors | `tullii-p3ht` | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | [10.5281/zenodo.3837333](https://doi.org/10.5281/zenodo.3837333) | source record |
| corrosion-coatings | `bronze-conservation` | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | [10.17632/tkdg8wvw4h.1](https://doi.org/10.17632/tkdg8wvw4h.1) | source record |
| corrosion-coatings | `cobalt-corrosion` | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | [10.1021/acsomega.6c01299.s001](https://doi.org/10.1021/acsomega.6c01299.s001) | source record |
| corrosion-coatings | `copper-inhibitors` | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | [10.17632/mj6jd2cp75.4](https://doi.org/10.17632/mj6jd2cp75.4) | source record |
| corrosion-coatings | `corrosion-bayesian` | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | source record |
| corrosion-coatings | `corrosion-bayesian-sets` | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | source record |
| corrosion-coatings | `gas-evolution-eis` | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | [10.5281/zenodo.21890823](https://doi.org/10.5281/zenodo.21890823) | source record |
| corrosion-coatings | `graphene-epoxy-corrosion` | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | [10.5281/zenodo.4985780](https://doi.org/10.5281/zenodo.4985780) | source record |
| corrosion-coatings | `siox-pdms` | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | [10.5281/zenodo.18494794](https://doi.org/10.5281/zenodo.18494794) | source record |
| corrosion-coatings | `thermo-electrochemical-cell` | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | [10.5281/zenodo.7467855](https://doi.org/10.5281/zenodo.7467855) | source record |
| corrosion-coatings | `zr-alloys-14981665` | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | [10.5281/zenodo.14981665](https://doi.org/10.5281/zenodo.14981665) | source record |
| fuel-cells | `flexum-soec` | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | [10.11583/DTU.32852171](https://doi.org/10.11583/DTU.32852171) | source record |
| fuel-cells | `realhyfc-pem` | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | [10.5281/zenodo.19068126](https://doi.org/10.5281/zenodo.19068126) | source record |
| materials-devices | `carbon-microelectrode-eis` | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | [10.5281/zenodo.16741479](https://doi.org/10.5281/zenodo.16741479) | source record |
| materials-devices | `impedance-mixed` | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | [10.5281/zenodo.10794584](https://doi.org/10.5281/zenodo.10794584) | source record |
| materials-devices | `porous-microelectrode-eis` | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | [10.5281/zenodo.18184436](https://doi.org/10.5281/zenodo.18184436) | source record |
| materials-devices | `single-dispersion` | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | [10.5281/zenodo.15795175](https://doi.org/10.5281/zenodo.15795175) | source record |
| synthetic | `eis-gpt` | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | [10.5281/zenodo.19994257](https://doi.org/10.5281/zenodo.19994257) | source record |
| synthetic | `frozen500` | eis-pipeline examples/frozen_benchmark.rs |  | source record |

The compilation metadata (manifests, provenance, checksums, README and
format guide) are CC BY 4.0. The `frozen500` bank is generated by this
project and is covered by the repository licence (MIT OR Apache-2.0).

---

<a id="doc-15"></a>
### 15. `corpus/PROVENANCE.md`

**Path:** `corpus/PROVENANCE.md`  
**Size:** 13111 bytes · **Lines:** 74 · **SHA-256:** `fa8f24f59bbc0905e062fd8832f5d7056bb575c4556b2f97f1bac628233692ec`

# Provenance and transformation

This dataset contains the **normalized output** used by the engine, not the
raw source archives. Every bank was read with the adapter recorded below;
the adapter maps the source columns to `id,label,frequency_hz,z_re,z_im`,
applies the documented sign convention, sorts frequencies within each
spectrum and drops non-finite points. The exact bank-specific notes are in
each `manifest.json`.

| sector | bank | spectra | source | DOI / URL | adapter |
| --- | --- | ---: | --- | --- | --- |
| batteries | `batterydev-all` | 9,327 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | `scripts/fetch-batterydev.sh` |
| batteries | `batterydev-unlabeled` | 18,568 | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) |  | `scripts/adapters/batterydev_unlabeled.py` |
| batteries | `batterydev500` | 504 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) |  | `scripts/batterydev_bank.py` |
| batteries | `buchicchio` | 240 | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | [10.17632/mbv3bx847g.3](https://doi.org/10.17632/mbv3bx847g.3) | `scripts/adapters/buchicchio.py` |
| batteries | `buchicchio-allsoc` | 130 | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | [10.17632/ch3sydbbrg.2](https://doi.org/10.17632/ch3sydbbrg.2) | `scripts/adapters/buchicchio_allsoc.py` |
| batteries | `galeotti-lipo` | 549 | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | [10.17632/stcppt2r68.1](https://doi.org/10.17632/stcppt2r68.1) | `scripts/adapters/galeotti_lipo.py` |
| batteries | `leonardi-18650q` | 500 | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | [10.17632/g7ncmhrcrz.2](https://doi.org/10.17632/g7ncmhrcrz.2) | `scripts/adapters/leonardi_18650q.py` |
| batteries | `lg3500-cathode-eis` | 72 | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | [10.5281/zenodo.15536917](https://doi.org/10.5281/zenodo.15536917) | `scripts/adapters/lg3500_cathode.py` |
| batteries | `liion-100kcycles` | 1,197 | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | [10.6084/m9.figshare.32787192](https://doi.org/10.6084/m9.figshare.32787192) | `scripts/adapters/liion_100kcycles.py` |
| batteries | `multistage-aging` | 360 | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | [10.17632/mn9fb7xdx6.3](https://doi.org/10.17632/mn9fb7xdx6.3) | `scripts/adapters/multistage_aging.py` |
| batteries | `mustafa-lfp` | 440 | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | [10.17632/cb887gkmxw.2](https://doi.org/10.17632/cb887gkmxw.2) | `scripts/adapters/mustafa_lfp.py` |
| batteries | `nasa-pcoe` | 1,956 | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) |  | `scripts/adapters/nasa_pcoe.py` |
| batteries | `nrel-capacity-eis` | 402 | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) |  | `scripts/adapters/nrel_capacity_eis.py` |
| batteries | `wisconsin-panasonic` | 58 | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | [10.17632/wykht8y7tg.1](https://doi.org/10.17632/wykht8y7tg.1) | `scripts/adapters/wisconsin_eis.py` |
| batteries | `zenodo-21700-eis` | 54 | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | [10.5281/zenodo.15422339](https://doi.org/10.5281/zenodo.15422339) | `scripts/adapters/zenodo_21700_eis.py` |
| batteries | `zhu-zenodo` | 19,597 | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | [10.5281/zenodo.3633835](https://doi.org/10.5281/zenodo.3633835) | `scripts/adapters/zhu_zenodo.py` |
| biointerfaces-tissue | `neural-electrode-eis` | 1,133 | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | [10.5281/zenodo.11624656](https://doi.org/10.5281/zenodo.11624656) | `scripts/adapters/neural_electrode_eis.py` |
| biointerfaces-tissue | `organ-on-chip` | 90 | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | [10.5281/zenodo.17085953](https://doi.org/10.5281/zenodo.17085953) | `scripts/adapters/organ_on_chip.py` |
| biointerfaces-tissue | `tissue-bioimpedance` | 21 | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | [10.5281/zenodo.20408128](https://doi.org/10.5281/zenodo.20408128) | `scripts/adapters/tissue_bioimpedance.py` |
| biosensors | `ammonia-gas-sensor` | 80 | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | [10.5281/zenodo.20341379](https://doi.org/10.5281/zenodo.20341379) | `scripts/adapters/ammonia_gas_sensor.py` |
| biosensors | `candida-aptasensor` | 945 | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | [10.6084/m9.figshare.30986587](https://doi.org/10.6084/m9.figshare.30986587) | `scripts/adapters/candida_aptasensor.py` |
| biosensors | `cavallaro-pathogens` | 84 | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | [10.5281/zenodo.10719208](https://doi.org/10.5281/zenodo.10719208) | `scripts/adapters/cavallaro_pathogens.py` |
| biosensors | `jaric-mmp2` | 84 | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | [10.5281/zenodo.13857064](https://doi.org/10.5281/zenodo.13857064) | `scripts/adapters/jaric_mmp2.py` |
| biosensors | `kana-aptasensor` | 3 | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | [10.5281/zenodo.15128334](https://doi.org/10.5281/zenodo.15128334) | `scripts/adapters/kana_aptasensor.py` |
| biosensors | `microneedle-eis` | 1 | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | [10.5281/zenodo.13381456](https://doi.org/10.5281/zenodo.13381456) | `scripts/adapters/microneedle_eis.py` |
| biosensors | `oect-il6` | 2 | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | [10.5281/zenodo.10053241](https://doi.org/10.5281/zenodo.10053241) | `scripts/adapters/oect_il6.py` |
| biosensors | `rgo-egt-immunosensor` | 3 | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | [10.5281/zenodo.8138121](https://doi.org/10.5281/zenodo.8138121) | `scripts/adapters/rgo_egt_immunosensor.py` |
| biosensors | `skin-contact-impedance` | 16 | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | [10.5281/zenodo.17691766](https://doi.org/10.5281/zenodo.17691766) | `scripts/adapters/skin_contact_impedance.py` |
| biosensors | `textrode-mxene` | 7 | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | [10.5281/zenodo.17691812](https://doi.org/10.5281/zenodo.17691812) | `scripts/adapters/textrode_mxene.py` |
| biosensors | `tullii-p3ht` | 2 | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | [10.5281/zenodo.3837333](https://doi.org/10.5281/zenodo.3837333) | `scripts/adapters/tullii_p3ht.py` |
| corrosion-coatings | `bronze-conservation` | 84 | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | [10.17632/tkdg8wvw4h.1](https://doi.org/10.17632/tkdg8wvw4h.1) | `scripts/adapters/bronze_conservation.py` |
| corrosion-coatings | `cobalt-corrosion` | 13 | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | [10.1021/acsomega.6c01299.s001](https://doi.org/10.1021/acsomega.6c01299.s001) | `scripts/adapters/cobalt_corrosion.py` |
| corrosion-coatings | `copper-inhibitors` | 4 | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | [10.17632/mj6jd2cp75.4](https://doi.org/10.17632/mj6jd2cp75.4) | `scripts/adapters/copper_inhibitors.py` |
| corrosion-coatings | `corrosion-bayesian` | 3 | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | `scripts/adapters/corrosion_bayesian.py` |
| corrosion-coatings | `corrosion-bayesian-sets` | 3,000 | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | [10.5281/zenodo.13351508](https://doi.org/10.5281/zenodo.13351508) | `scripts/adapters/corrosion_bayesian_sets.py` |
| corrosion-coatings | `gas-evolution-eis` | 4 | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | [10.5281/zenodo.21890823](https://doi.org/10.5281/zenodo.21890823) | `scripts/adapters/gas_evolution_eis.py` |
| corrosion-coatings | `graphene-epoxy-corrosion` | 18 | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | [10.5281/zenodo.4985780](https://doi.org/10.5281/zenodo.4985780) | `scripts/adapters/graphene_epoxy_corrosion.py` |
| corrosion-coatings | `siox-pdms` | 13 | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | [10.5281/zenodo.18494794](https://doi.org/10.5281/zenodo.18494794) | `scripts/adapters/siox_pdms.py` |
| corrosion-coatings | `thermo-electrochemical-cell` | 1 | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | [10.5281/zenodo.7467855](https://doi.org/10.5281/zenodo.7467855) | `scripts/adapters/thermo_electrochemical_cell.py` |
| corrosion-coatings | `zr-alloys-14981665` | 6 | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | [10.5281/zenodo.14981665](https://doi.org/10.5281/zenodo.14981665) | `scripts/adapters/zr_alloys_eis.py` |
| fuel-cells | `flexum-soec` | 108 | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | [10.11583/DTU.32852171](https://doi.org/10.11583/DTU.32852171) | `scripts/adapters/flexum_soec.py` |
| fuel-cells | `realhyfc-pem` | 30 | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | [10.5281/zenodo.19068126](https://doi.org/10.5281/zenodo.19068126) | `scripts/adapters/realhyfc_pem.py` |
| materials-devices | `carbon-microelectrode-eis` | 1 | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | [10.5281/zenodo.16741479](https://doi.org/10.5281/zenodo.16741479) | `scripts/adapters/carbon_microelectrode_eis.py` |
| materials-devices | `impedance-mixed` | 3 | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | [10.5281/zenodo.10794584](https://doi.org/10.5281/zenodo.10794584) | `scripts/adapters/impedance_mixed.py` |
| materials-devices | `porous-microelectrode-eis` | 9 | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | [10.5281/zenodo.18184436](https://doi.org/10.5281/zenodo.18184436) | `scripts/adapters/porous_microelectrode_eis.py` |
| materials-devices | `single-dispersion` | 1,457 | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | [10.5281/zenodo.15795175](https://doi.org/10.5281/zenodo.15795175) | `scripts/adapters/single_dispersion.py` |
| synthetic | `eis-gpt` | 81,000 | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | [10.5281/zenodo.19994257](https://doi.org/10.5281/zenodo.19994257) | `scripts/adapters/eis_gpt.py` |
| synthetic | `frozen500` | 512 | eis-pipeline examples/frozen_benchmark.rs |  | `crates/eis-pipeline/examples/frozen_benchmark.rs` |

## Reproducing a bank

The adapters live in the engine repository. The command shape is:

```bash
python3 -m scripts.adapters <bank-slug> --out benchmarks/<bank-slug>
```

`batterydev500` is built by `scripts/batterydev_bank.py`; `frozen500` is
generated by `crates/eis-pipeline/examples/frozen_benchmark.rs`.

The source identifiers and upstream file hashes are in each bank
`manifest.json` (`source`, `source_sha256`). The normalized files carry
their own SHA-256 values in `manifest.json` and in `CHECKSUMS.txt`.

---

<a id="doc-16"></a>
### 16. `corpus/README.md`

**Path:** `corpus/README.md`  
**Size:** 3180 bytes · **Lines:** 83 · **SHA-256:** `8674c47a0dd952c7dcb909b942d50b0d75b87b8f671faa1ef3695d101aef0069`

# EIS corpus — normalized engine-ready spectra

**142 691 spectra · 48 banks · 7 sectors · 7 580 436 points.**

This directory documents the single public dataset:

**DOI:** [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930)

The dataset contains the **exact normalized output used by the engine**, not a
copy of the raw source archives. Every bank has a tidy `spectra.csv`
(`id,label,frequency_hz,z_re,z_im`), a `truth.csv` with the published circuit
where one exists, optional `params.csv`/`labels.csv`, and a `manifest.json` with
the source DOI/URL, adapter and transformation notes.

`corpus/DATASET-README.md` is the record's own README; this file is the
repository guide.

## Record files

| file | contents |
| --- | --- |
| `eis-corpus-normalized-v1.tar.zst` | the 48 banks grouped by sector, plus format/provenance/licence/tools |
| `CHECKSUMS.txt` | SHA-256 of the archive and every metadata file |
| `manifest.json` | global manifest: banks, sectors, counts, source references, file hashes |
| `FORMAT.md` | column definitions, units, sign convention and quick start |
| `PROVENANCE.md` | source DOI/URL and adapter for every bank, plus the transformation rules |
| `LICENSE-NOTES.md` | compilation licence and source-licence boundary |
| `README.md` | dataset overview |

Inside the archive:

```text
banks/<sector>/<bank>/spectra.csv
banks/<sector>/<bank>/truth.csv
banks/<sector>/<bank>/params.csv        # when available
banks/<sector>/<bank>/labels.csv        # when available
banks/<sector>/<bank>/manifest.json
tools/split_spectra.py
tools/validate_corpus.py
FORMAT.md  PROVENANCE.md  LICENSE-NOTES.md  manifest.json  CHECKSUMS.txt
```

## Why this dataset is the contribution

The raw sources are public but heterogeneous: different column layouts, units,
sign conventions, file formats and metadata. This dataset provides the **final
normalized spectra that the library consumes**, with the source reference and
the exact transformation recorded per bank, so a user does not have to repeat
the ingestion work.

## Build and upload

```bash
python3 scripts/corpus/build_normalized_corpus.py
python3 scripts/corpus/zenodo_upload_normalized.py
```

The build reads the normalized `benchmarks/<bank>/` outputs, validates every
spectrum and point count, writes the global manifest and provenance, and packs
the archive. The uploader validates `CHECKSUMS.txt`, uploads the record and
checks the size and MD5 returned by Zenodo.

## Verify

The archive is not committed; download it from the Zenodo record. With the
record files in one directory:

```bash
sha256sum -c CHECKSUMS.txt
tar --zstd -xf eis-corpus-normalized-v1.tar.zst
cd eis-corpus-normalized-v1
python tools/validate_corpus.py
```

## Licence and provenance

The selection, arrangement, normalization, manifests and checksums are CC BY
4.0. The normalized spectra are derived from the sources; each source retains
its own licence. See `LICENSE-NOTES.md` and `PROVENANCE.md`.

The earlier sector-level records created during preparation are legacy
components and are **not** separate citations; they are recorded under
`corpus/legacy/` only as provenance. Cite the single DOI above.

---

<a id="doc-17"></a>
### 17. `corpus/ZENODO.md`

**Path:** `corpus/ZENODO.md`  
**Size:** 2258 bytes · **Lines:** 71 · **SHA-256:** `34541b68d9a24d6f3762b38210fdc92d21dcf905764e9b27ea8f0d8c0b5825c8`

# Zenodo publication

The corpus is published as **one normalized dataset**, not as one record per
sector:

**DOI:** [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930)

The record contains:

- `eis-corpus-normalized-v1.tar.zst` — the 48 banks grouped by sector, with the
  engine-ready `spectra.csv`, `truth.csv`, optional `params.csv`/`labels.csv`,
  per-bank `manifest.json`, `FORMAT.md`, `PROVENANCE.md`, `LICENSE-NOTES.md`,
  `manifest.json` and `tools/`;
- `CHECKSUMS.txt` — one SHA-256 list for the archive and metadata;
- `README.md`, `FORMAT.md`, `PROVENANCE.md`, `LICENSE-NOTES.md`,
  `manifest.json` — browsable copies of the same files.

## Build

```bash
python3 scripts/corpus/build_normalized_corpus.py
```

The build reads the normalized `benchmarks/<bank>/` outputs, validates every
spectrum and point count, writes the global manifest and provenance, and packs
the archive into `../eis-infer-corpus-release/normalized-record/`.

## Token

Create a Zenodo personal access token with the `deposit:write` and
`deposit:actions` scopes, then store it outside the repository:

```bash
mkdir -p ~/.config/zenodo
printf '%s' 'YOUR_TOKEN' > ~/.config/zenodo/token
chmod 600 ~/.config/zenodo/token
```

`ZENODO_TOKEN` in the environment takes precedence over the file.

## Upload

```bash
python3 scripts/corpus/zenodo_upload_normalized.py
# to resume a draft:
python3 scripts/corpus/zenodo_upload_normalized.py --record-id <id>
```

The uploader validates the archive and metadata against `CHECKSUMS.txt`, checks
the size and MD5 returned by Zenodo, and writes the DOI to
`corpus/zenodo/normalized-deposit.json`.

## DOI placement

The DOI is cited in:

- `paper/MANUSCRIPT.md` §Data and code availability;
- `paper/submission/data_availability.md`;
- `datasets/README.md`;
- `corpus/README.md`;
- `CITATION.cff`.

`corpus/DOI.md` is generated by `scripts/corpus/collect_doi.py`.

## Legacy component records

The seven sector-level records created during preparation are retained only
because Zenodo does not allow deleting published records through the API. They
are **not** separate citations. Their metadata is in `corpus/legacy/`, and a
support request for their removal is drafted in
`corpus/legacy/DELETION-REQUEST.md`.

---

<a id="doc-18"></a>
### 18. `corpus/legacy/COMPONENTS.md`

**Path:** `corpus/legacy/COMPONENTS.md`  
**Size:** 1032 bytes · **Lines:** 16 · **SHA-256:** `775b31164f0025dc5b1f471f5ac4458bfb86a7d7a5be89a81c53e8b7ef696c79`

# Legacy sector records (components)

These seven records were created during preparation, before the corpus
was normalized and consolidated. **Do not cite them for the dataset;**
cite the single normalized record in `corpus/DOI.md`. They are retained
here only as provenance and as candidates for removal by Zenodo support.

| sector | DOI | record |
| --- | --- | --- |
| batteries | 10.5281/zenodo.23826660 | [23826660](https://zenodo.org/records/23826660) |
| biointerfaces-tissue | 10.5281/zenodo.23826587 | [23826587](https://zenodo.org/records/23826587) |
| biosensors | 10.5281/zenodo.23826592 | [23826592](https://zenodo.org/records/23826592) |
| corrosion-coatings | 10.5281/zenodo.23826618 | [23826618](https://zenodo.org/records/23826618) |
| fuel-cells | 10.5281/zenodo.23826598 | [23826598](https://zenodo.org/records/23826598) |
| materials-devices | 10.5281/zenodo.23826566 | [23826566](https://zenodo.org/records/23826566) |
| synthetic | 10.5281/zenodo.23826579 | [23826579](https://zenodo.org/records/23826579) |

---

<a id="doc-19"></a>
### 19. `corpus/legacy/DELETION-REQUEST.md`

**Path:** `corpus/legacy/DELETION-REQUEST.md`  
**Size:** 1625 bytes · **Lines:** 34 · **SHA-256:** `57a76be5ace439d89d5257b8823573dce6b56c2ddda8df83e4f5f0f3ed2a75f8`

# Zenodo support request — remove superseded sector records

**Status:** prepared, not sent. Send it from the corresponding author's Zenodo
account if you want only the canonical record to remain.

Hello Zenodo support,

While preparing the EIS corpus we published seven sector-level records. They
were created before the dataset was normalized and consolidated, they are not
cited in the paper, and they are superseded by the single normalized record:

- **Canonical record:** `10.5281/zenodo.23835930`
  (`https://zenodo.org/records/23835930`)

Could you delete the seven records below, or mark them as superseded if
deletion is not possible? The canonical record is the only dataset we cite; the
sector records are preparation artefacts.

| DOI | title | record |
| --- | --- | --- |
| `10.5281/zenodo.23826660` | EIS corpus — batteries sector | 23826660 |
| `10.5281/zenodo.23826618` | EIS corpus — corrosion coatings sector | 23826618 |
| `10.5281/zenodo.23826598` | EIS corpus — fuel cells sector | 23826598 |
| `10.5281/zenodo.23826592` | EIS corpus — biosensors sector | 23826592 |
| `10.5281/zenodo.23826587` | EIS corpus — biointerfaces tissue sector | 23826587 |
| `10.5281/zenodo.23826566` | EIS corpus — materials devices sector | 23826566 |
| `10.5281/zenodo.23826579` | EIS corpus — synthetic sector | 23826579 |

The canonical record contains the normalized, engine-ready data, the source
references, the transformation notes, one `CHECKSUMS.txt` and the licence
notes. The seven sector records contain an earlier raw/sector bundle that is no
longer part of the published dataset.

Thank you.

---

<a id="doc-20"></a>
### 20. `corpus/legacy/DOIS-raw.md`

**Path:** `corpus/legacy/DOIS-raw.md`  
**Size:** 1339 bytes · **Lines:** 16 · **SHA-256:** `8ee0eddd6ccb5577a8cb8a97276f2054fad6d708010988a5f97158f7556d2c99`

# Zenodo DOIs — complete EIS corpus

Seven sector records. The compilation metadata are CC BY 4.0; the source
data retain their original licences (see `LICENSE-NOTES.md`).

| sector | spectra | DOI | record |
| --- | ---: | --- | --- |
| batteries | 53,954 | [10.5281/zenodo.23826660](https://doi.org/10.5281/zenodo.23826660) | [23826660](https://zenodo.org/records/23826660) |
| corrosion-coatings | 3,146 | [10.5281/zenodo.23826618](https://doi.org/10.5281/zenodo.23826618) | [23826618](https://zenodo.org/records/23826618) |
| fuel-cells | 138 | [10.5281/zenodo.23826598](https://doi.org/10.5281/zenodo.23826598) | [23826598](https://zenodo.org/records/23826598) |
| biosensors | 1,227 | [10.5281/zenodo.23826592](https://doi.org/10.5281/zenodo.23826592) | [23826592](https://zenodo.org/records/23826592) |
| biointerfaces-tissue | 1,244 | [10.5281/zenodo.23826587](https://doi.org/10.5281/zenodo.23826587) | [23826587](https://zenodo.org/records/23826587) |
| materials-devices | 1,470 | [10.5281/zenodo.23826566](https://doi.org/10.5281/zenodo.23826566) | [23826566](https://zenodo.org/records/23826566) |
| synthetic | 81,512 | [10.5281/zenodo.23826579](https://doi.org/10.5281/zenodo.23826579) | [23826579](https://zenodo.org/records/23826579) |

Generated by `scripts/corpus/collect_dois.py` from `corpus/zenodo/*-deposit.json`.

---

<a id="doc-21"></a>
### 21. `corpus/legacy/LICENSE-NOTES-raw.md`

**Path:** `corpus/legacy/LICENSE-NOTES-raw.md`  
**Size:** 9003 bytes · **Lines:** 63 · **SHA-256:** `115686ac3d02a600945c62dafe45cc0bb58d0e522a2b081613f08ae5324a7abe`

# Source and licence notes

This repository and the sector deposits redistribute a **normalized evaluation corpus**. The original instrument archives remain under their own licences. The compilation metadata (manifests, checksums, sector descriptions) are released under CC BY 4.0; the source data are not re-licensed.

Each bank manifest records the upstream identifier and file hashes. The table below is the source summary used to build the corpus.

| sector | bank | spectra | source | licence note |
| --- | --- | ---: | --- | --- |
| biosensors | `ammonia-gas-sensor` | 80 | Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air) | source record |
| batteries | `batterydev-all` | 9327 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) | source record |
| batteries | `batterydev-unlabeled` | 18568 | BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no labels; the generator's semi-supervised complement) | source record |
| batteries | `batterydev500` | 504 | BatteryDEV/QuantumScape (data/real/batterydev, fetched by scripts/fetch-batterydev.sh) | source record |
| corrosion-coatings | `bronze-conservation` | 84 | Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, 3 years urban exposure; \|Z\|+phase table) | source record |
| batteries | `buchicchio` | 240 | Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J multi-sine EIS, 4 cells x 10 SoC x 6 reps) | source record |
| batteries | `buchicchio-allsoc` | 130 | Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS at all SoC; same instrument grid as mbv3bx847g) | source record |
| biosensors | `candida-aptasensor` | 945 | Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for Candida albicans; VersaStudio EIS exports) | source record |
| materials-devices | `carbon-microelectrode-eis` | 1 | Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; full EIS spectrum plus single-frequency tracking) | source record |
| biosensors | `cavallaro-pathogens` | 84 | Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical sensor calibration; VersaStudio exports) | source record |
| corrosion-coatings | `cobalt-corrosion` | 13 | Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/electrolysis in NaCl; VersaSTAT4 potentiostatic EIS) | source record |
| corrosion-coatings | `copper-inhibitors` | 4 | Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/alginate inhibitors; CHI604D A.C. impedance) | source record |
| corrosion-coatings | `corrosion-bayesian` | 3 | Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, characteristic spectra; arXiv 2407.20297) | source record |
| corrosion-coatings | `corrosion-bayesian-sets` | 3000 | Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, 1 000 generated spectra each, 2 % noise) | source record |
| synthetic | `eis-gpt` | 81000 | Zenodo 10.5281/zenodo.19994257 (EIS-GPT training corpus: 81 000 synthetic spectra, 50 points each, 1 Hz-100 kHz) | source record |
| fuel-cells | `flexum-soec` | 108 | Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; 700 degC tests at -0.75 and -1 A/cm2) | source record |
| synthetic | `frozen500` | 512 | see the bank manifest | source record |
| batteries | `galeotti-lipo` | 549 | Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, 5 cells x aging cycles x 11 SoC; EIS + ECM fits) | source record |
| corrosion-coatings | `gas-evolution-eis` | 4 | Zenodo 10.5281/zenodo.21890823 (physically motivated impedance expressions for EIS under gas evolution; experimental data) | source record |
| corrosion-coatings | `graphene-epoxy-corrosion` | 18 | Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/waterborne epoxy coatings; EIS per immersion time) | source record |
| materials-devices | `impedance-mixed` | 3 | Zenodo 10.5281/zenodo.10794584 (impedance of Li-ion, LiFePO4 and redox-flow systems in one record) | source record |
| biosensors | `jaric-mmp2` | 84 | Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; Eurosensors 2023 / Talanta 2024 exports) | source record |
| biosensors | `kana-aptasensor` | 3 | Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance spectroscopy before/after immobilization and blocking) | source record |
| batteries | `leonardi-18650q` | 500 | Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes) | source record |
| batteries | `lg3500-cathode-eis` | 72 | Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw EIS per condition) | source record |
| batteries | `liion-100kcycles` | 1197 | Figshare 10.6084/m9.figshare.32787192 (lithium-ion capacitor EIS: Capxx / Vinatech / Eaton x SOH x SOC, LIC_Dataset.mat v7.3) | source record |
| biosensors | `microneedle-eis` | 1 | Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET sensor; microneedle impedance spectrum) | source record |
| batteries | `multistage-aging` | 360 | Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various commercial cells; EIS per SOH/temperature/SOC) | source record |
| batteries | `mustafa-lfp` | 440 | Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 cells x 10-90 % SoC, Hioki EIS) | source record |
| batteries | `nasa-pcoe` | 1956 | NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, 48 points per sweep) | source record |
| biointerfaces-tissue | `neural-electrode-eis` | 1133 | Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of implantable neural electrodes) | source record |
| batteries | `nrel-capacity-eis` | 402 | GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at varying T and SoC; 402 Denso measurements with published fits) | source record |
| biosensors | `oect-il6` | 2 | Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; electrode interface impedance) | source record |
| biointerfaces-tissue | `organ-on-chip` | 90 | Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE toolkit; ZView ASCII EIS) | source record |
| materials-devices | `porous-microelectrode-eis` | 9 | Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab PEIS characterization) | source record |
| fuel-cells | `realhyfc-pem` | 30 | Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS per operating point) | source record |
| biosensors | `rgo-egt-immunosensor` | 3 | Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-gated transistor immunosensor; EIS during functionalization) | source record |
| materials-devices | `single-dispersion` | 1457 | Zenodo 10.5281/zenodo.15795175 (single-dispersion bioimpedance measurements compilation, 1457 records) | source record |
| corrosion-coatings | `siox-pdms` | 13 | Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl) | source record |
| biosensors | `skin-contact-impedance` | 16 | Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-based Ecoflex dry electrodes for sEMG) | source record |
| biosensors | `textrode-mxene` | 7 | Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; textrode EIS with reference textile electrode) | source record |
| corrosion-coatings | `thermo-electrochemical-cell` | 1 | Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a thermo-electrochemical cell; experimental + fit) | source record |
| biointerfaces-tissue | `tissue-bioimpedance` | 21 | Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; nine spot frequencies per sweep) | source record |
| biosensors | `tullii-p3ht` | 2 | Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic biointerface EIS) | source record |
| batteries | `wisconsin-panasonic` | 58 | Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS characterisation per aging test at -20..10 degC) | source record |
| batteries | `zenodo-21700-eis` | 54 | Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at 30 % SoC, Keysight Scienlab, CC-BY) | source record |
| batteries | `zhu-zenodo` | 19597 | Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 sweeps x 60 frequencies; unlabeled) | source record |
| corrosion-coatings | `zr-alloys-14981665` | 6 | Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, OCP-EIS protocol; Autolab Nova .irf) | source record |

## Redistribution rules

- If a source licence forbids redistribution, use the adapter in `scripts/adapters/` and do not upload that bank.
- The `datasets/` tree in the paper repository contains only the exact spectra used in the paper; the sector archives contain the broader normalized corpus.
- The `frozen500` synthetic bank is generated by this project and is covered by the repository licence (MIT OR Apache-2.0).
- The EIS-GPT synthetic corpus is covered by its Zenodo record; see the bank manifest.

---

<a id="doc-22"></a>
### 22. `corpus/legacy/README.md`

**Path:** `corpus/legacy/README.md`  
**Size:** 1215 bytes · **Lines:** 25 · **SHA-256:** `21557747b82c13a7e40f2c63776b1ccfdfeca306f967f19e36eb6c85421c3b86`

# Legacy raw/sector bundle

This directory preserves the earlier publication attempt. It mixed the raw
source archives with the normalized outputs and split the corpus into seven
sector-level Zenodo records. It is **superseded** by the single normalized
record:

**DOI:** [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930)

The legacy files are **not cited** in the paper or in the dataset documentation.

| path | contents |
| --- | --- |
| `checksums/` | per-bank checksums of the raw+normalized bundle |
| `sectors/` | raw sector inventories |
| `archives-raw.json` | hashes of the seven raw sector archives |
| `manifest-raw.json` | inventory of the raw+normalized 7.2 GB bundle |
| `DOIS-raw.md` | the seven component DOIs created during preparation |
| `zenodo/` | metadata and deposit records of the seven components |
| `COMPONENTS.md` | generated component table (when `collect_doi.py` runs) |
| `DELETION-REQUEST.md` | draft request to Zenodo support to remove the components |

The canonical dataset contains the normalized engine-ready spectra, the source
references, the transformation notes, one `CHECKSUMS.txt` and the licence
notes. It does not redistribute the raw source archives.

---

<a id="doc-23"></a>
### 23. `corpus/legacy/REASSEMBLE-raw.md`

**Path:** `corpus/legacy/REASSEMBLE-raw.md`  
**Size:** 493 bytes · **Lines:** 14 · **SHA-256:** `d8e31d39d27b7e5c7c789a19baff49cc046628b4700c145f25d753424360e9ef`

# Reassembling the batteries archive

GitHub release assets are limited to 2 GiB per file. The batteries sector is
therefore uploaded as two numbered parts:

```bash
cat batteries-part00.part batteries-part01.part > batteries.tar.zst
sha256sum batteries.tar.zst
# expected:
# f8410a25664bd3f04d625b0c62379671e9869cea7ce79ad0b6a845235c2cf59c
```

The other six sector archives are single files below 2 GiB. Their checksums are
in the corresponding `.sha256` file and in `corpus/archives.json`.

---

<a id="doc-24"></a>
### 24. `corpus/legacy/zenodo/complete-readme.md`

**Path:** `corpus/legacy/zenodo/complete-readme.md`  
**Size:** 1654 bytes · **Lines:** 47 · **SHA-256:** `6b0fc7f6be0c88c7777b508f9e23c6f9ac01ba1957d95eea003606b9c8062b09`

# EIS corpus — complete dataset (v1)

**142,691 spectra · 48 banks · 7 sectors · 21,607 files · 6.74 GB uncompressed.**

This is the complete electrochemical impedance spectroscopy corpus used in the
paper. It is distributed as seven sector archives inside this single record.

## Files

| archive | spectra | compressed size |
| --- | ---: | ---: |
| `batteries.tar.zst` | 53,954 | 2.89 GB |
| `corrosion-coatings.tar.zst` | 3,146 | 0.58 GB |
| `fuel-cells.tar.zst` | 138 | 0.18 GB |
| `biosensors.tar.zst` | 1,227 | 0.13 GB |
| `biointerfaces-tissue.tar.zst` | 1,244 | 0.10 GB |
| `materials-devices.tar.zst` | 1,470 | 0.01 GB |
| `synthetic.tar.zst` | 81,512 | 0.11 GB |

| file | contents |
| --- | --- |
| `CHECKSUMS.txt` | SHA-256 of every file in this record |
| `LICENSE-NOTES.md` | source and licence boundary |
| `manifest.json` | bank-level manifest: source, spectra, files, bytes, checksums |
| `archives.json` | archive sizes and SHA-256 values |

## Verify

```bash
sha256sum -c CHECKSUMS.txt
```

The archives are `.tar.zst`; extract with `tar --zstd -xf <archive>`.

## Licence

The compilation metadata, manifests, checksums and the selection and
arrangement are released under CC BY 4.0. The normalized spectra are
redistributed under the terms recorded in each source manifest; the original
source data retain their own licences. See `LICENSE-NOTES.md`. This record does
not re-license the original archives.

## Source and code

Source identifiers are in `manifest.json` and in each bank manifest. The paper
repository is `https://github.com/jigonzalez930209/eis-infer` (private during
review; public with the library release).

---

<a id="doc-25"></a>
### 25. `datasets/README.md`

**Path:** `datasets/README.md`  
**Size:** 4322 bytes · **Lines:** 88 · **SHA-256:** `1d9c530c7af54bd9ab1c4b9598835d54f129477e5a293948ebe1ff640a6e91f8`

# Evaluated datasets

This directory contains the exact spectra, labels and source manifests used by
the paper. The engine reads the CSVs; the evaluation layer reads the reports.
The files are normalized inputs, not a redistribution of the original
instrument archives.

## Layout

| path | content |
| --- | --- |
| `banks/<bank>/spectra/` | exact CSV inputs used by the engine |
| `banks/<bank>/truth.csv` | published label or synthetic truth |
| `banks/<bank>/manifest.json` | source, licence and checksum record |
| `banks/<bank>/params.csv` | published fitted parameters, where available |
| `banks/<bank>/labels.csv` | bank-specific labels, where available |
| `campaigns/<campaign>/spectra/` | exact sample of a campaign |
| `reproduction/data/` | three-spectrum capsule (outside this directory) |

## Banks and sources

| bank | role | source | spectra |
| --- | --- | --- | ---: |
| `batterydev500` | development | BatteryDEV/AutoECM, doi:10.1149/1945-7111/acd8fb | 504 |
| `corrosion-bayesian-sets` | development | Zenodo, doi:10.5281/zenodo.13351508 | 300 |
| `frozen500` | development | synthetic, generated by this project | 512 |
| `galeotti-lipo` | development | Mendeley, doi:10.17632/stcppt2r68.1 | 549 |
| `leonardi-18650q` | development | Mendeley, doi:10.17632/g7ncmhrcrz.2 | 500 |
| `nrel-capacity-eis` | development | NREL/DENSO, Gasper et al. 2022 | 402 |
| `single-dispersion` | development | Zenodo, doi:10.5281/zenodo.15795175 | 202 |
| `batterydev-all` | internal held-out | BatteryDEV/AutoECM, leave-family-out | 80 |
| `mustafa-lfp` | external unlabeled | Mendeley, doi:10.17632/cb887gkmxw.2 | 440 |
| `buchicchio` | external unlabeled | Mendeley, doi:10.17632/mbv3bx847g.3 | 80 |
| `bronze-conservation` | external unlabeled | Mendeley, doi:10.17632/tkdg8wvw4h.1 | 40 |
| `realhyfc-pem` | external unlabeled | Zenodo, doi:10.5281/zenodo.19068126 | 30 |
| `siox-pdms` | external unlabeled | Zenodo, doi:10.5281/zenodo.18494794 | 13 |
| `cobalt-corrosion` | external unlabeled | ACS Omega, doi:10.1021/acsomega.6c01299 | 13 |
| `wisconsin-panasonic` | external unlabeled | Mendeley, doi:10.17632/wykht8y7tg.1 | 20 |
| `lg3500-cathode-eis` | stability stress test | Zenodo, doi:10.5281/zenodo.15536917 | 72 used |
| `zenodo-21700-eis` | stability stress test | Zenodo, doi:10.5281/zenodo.15422339 | 28 used |
| `eis-gpt` | synthetic corpus | Zenodo, doi:10.5281/zenodo.19994257 | corpus |

The source identifiers and the original licence statements are in each
`manifest.json` and in `docs/DATA.md`. The repository does not relicense the
source data; it redistributes the normalized evaluation inputs needed to audit
the paper. If a source licence does not permit redistribution, use the adapter
instead of the committed CSV.

## Campaigns

| campaign | source under `campaigns/` | spectra |
| --- | --- | ---: |
| critical stability 100 × 20 | `stability_100x20/` | 100 |
| design 300 × 11 | `design_300/` | 300 |
| replication 150 × 11 | `replication_150/` | 150 |
| first confirmation | `first_confirmation/` | 150 |
| corrected set A | `corrected_confirmation_1/` | 150 |
| corrected set B | `corrected_confirmation_2/` | 150 |
| sealed final test | `sealed_final_test/` | 100 |

The first confirmation, corrected set A, corrected set B and the sealed final
test are pairwise disjoint. The 100 × 20, 100 × 11 and 300 × 11 stability
samples are different samples.

## Checksums

The per-bank `manifest.json` records the source and file checksums. The full
dataset tree is hashed in `datasets/CHECKSUMS.txt`. The paper artefact
checksums are in `paper/CHECKSUMS.json`; the capsule checksums are in
`reproduction/CHECKSUMS.txt`. Verify the dataset tree with:

```bash
sha256sum -c datasets/CHECKSUMS.txt
```

## Complete corpus

The complete corpus is published as a single normalized dataset in Zenodo:

| dataset | spectra | DOI |
| --- | ---: | --- |
| normalized complete corpus | 142 691 | [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930) |

The record contains the engine-ready spectra for all 48 banks, with the source
DOI/URL, adapter and transformation in each bank manifest, plus one
`CHECKSUMS.txt` and the licence notes. The raw source archives are not
redistributed. See `corpus/DOI.md` for the record links and `corpus/ZENODO.md`
for the deposit metadata.

---

<a id="doc-26"></a>
### 26. `models/README.md`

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

<a id="doc-27"></a>
### 27. `paper/FINAL_NUMBERS.md`

**Path:** `paper/FINAL_NUMBERS.md`  
**Size:** 11762 bytes · **Lines:** 215 · **SHA-256:** `f27f01713563b2182faf0b9faeffb904e1771b092c6ad9d1659a1d542ac9a278`

# Final numbers — EIS

> Every numeric row resolves to `paper/results_registry.json` unless marked as
> a suite result. The registry is the canonical source; this sheet is a human
> index.

## Primary endpoints and reference diagnostics

The CPR rows are secondary reference diagnostics under the multimodel scope of
this paper; the stability, prediction, identifiability and confirmation rows are
the primary evidence.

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

## Critical 100 × 20 battery stress test

| ID | quantity | value |
| --- | --- | --- |
| R-STAB-20-TOP1 | Production Top-1 stable in all 20 seeds | 35/100 (35.0 %) |
| R-STAB-20-RAW-TOP5 | Raw AICc Top-5 stable in all 20 seeds | 14/100 (14.0 %) |
| R-STAB-20-PROD-TOP5 | Production Top-5 stable in all 20 seeds | 22/100 (22.0 %) |
| R-STAB-20-JACCARD-RAW | Median raw Top-5 Jaccard | 0.846 |
| R-STAB-20-JACCARD-PROD | Median production Top-5 Jaccard | 0.907 |
| R-STAB-20-ENTROPY | Median seed entropy (nats) | 0.325 |
| R-STAB-20-MODAL | Median modal frequency | 0.90 |

## Design and replication stability (11 seeds)

| ID | quantity | value |
| --- | --- | --- |
| R-DESIGN-300-CANONICAL | 300 × 11 design canonical Top-1 stable | 53.0 % (159/300) |
| R-DESIGN-300-TOP5 | 300 × 11 design raw Top-5 stable | 13.3 % (40/300) |
| R-DESIGN-300-JACCARD | 300 × 11 design median Top-5 Jaccard | 0.667 |
| R-REPLICATION-150-CANONICAL | 150 × 11 replication canonical Top-1 stable | 54.0 % (81/150) |
| R-REPLICATION-150-TOP5 | 150 × 11 replication raw Top-5 stable | 16.7 % (25/150) |
| R-REPLICATION-150-JACCARD | 150 × 11 replication median Top-5 Jaccard | 0.667 |

## Full corpus descriptive pass (2026-10-31)

Descriptive `quick` pass over all 142,691 spectra. Not used by the
confirmation or final-test primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-CORPUS-SPECTRA | Spectra | 142 691 |
| R-CORPUS-ANSWERED | Answered | 132 144 |
| R-CORPUS-ABSTAINED | Abstained | 7.39 % (10 547/142 691) |
| R-CORPUS-VALID | Valid | 65 234 |
| R-CORPUS-QUALIFIED | Qualified | 66 910 |
| R-CORPUS-REJECTED | Rejected | 10 547 |
| R-CORPUS-REAL-ABSTAINED | Real spectra abstained | 16.89 % (9 825/58 179) |
| R-CORPUS-SYNTHETIC-ABSTAINED | Synthetic spectra abstained | 0.85 % (722/84 512) |
| R-CORPUS-KK-FAIL | Lin-KK failures | 5.33 % (7 606/142 691) |
| R-CORPUS-ERRORS | Errors | 0 |

The 2026-10-25 snapshot answered 131,056 and abstained on 11,635 (8.15 %).
The difference is the quick candidate set; the primary full-mode evidence uses
the 24-candidate set and is unchanged. Lin-KK is identical.

## Identifiability (raw AICc Top-5)

| ID | quantity | value |
| --- | --- | --- |
| R-IDENT-SPECTRA | Spectra | 150 |
| R-IDENT-MODELS | Models | 750 |
| R-IDENT-PARAMS | Parameters | 5 956 |
| R-IDENT-STABLE | Within-model stable | 2 267 |
| R-IDENT-TOPOLOGY | Topology-dependent | 2 599 |
| R-IDENT-BOUND | Bound-limited | 295 |
| R-IDENT-NONID | Not identifiable | 795 |
| R-IDENT-BOOTSTRAP | Bootstrap success | 70.7 % (10 602/15 000) |
| R-IDENT-PROFILES | Finite profile likelihoods | 97.1 % (5 782/5 956) |
| R-IDENT-TOPO-SPECTRA | Spectra with at least one topology-dependent parameter | 146/150 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 100.0 % (24/24) |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 4.51e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 79.2 % (19/24) |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 1.24e-3 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24) |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.67e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24) |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 2.40e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 95.8 % (23/24) |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24) |
| R-FH-PROD-EVALUATED | Held-frequency production evaluated | 198/216 |
| R-FH-AICC-EVALUATED | Held-frequency AICc-winner evaluated | 216/216 |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 3.08e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 4.12e-3 |

## Evaluation history

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First confirmation coverage | 86.7 % (130/150) |
| R-FIRST-RMSE | First confirmation median train-only relative RMSE | 2.49e-3 |
| R-FIRST-TOP5 | First confirmation Top-5 truth on the labelled subset | 100.0 % (20/20) |
| R-REPLAY-COVERAGE | Diagnostic replay coverage | 100.0 % (150/150) |
| R-REPLAY-RMSE | Diagnostic replay median train-only relative RMSE | 4.31e-3 |
| R-CORR1-COVERAGE | Corrected set A coverage | 54.7 % (82/150) |
| R-CORR1-RMSE | Corrected set A median train-only relative RMSE | 7.52e-3 |
| R-CORR1-TRAIN | Corrected set A train-subset-insufficient spectra | 45.3 % (68/150) |
| R-CORR2-COVERAGE | Corrected set B coverage | 96.0 % (144/150) |
| R-CORR2-RMSE | Corrected set B median train-only relative RMSE | 5.29e-3 |
| R-CORR2-TOP1 | Corrected set B Top-1 truth | 50.0 % (5/10) |
| R-CORR2-TOP5 | Corrected set B Top-5 truth | 90.0 % (9/10) |
| R-CORR2-MRR | Corrected set B mean reciprocal rank | 0.642 |
| R-CORR2-TRAIN | Corrected set B train-subset-insufficient spectra | 3.3 % (5/150) |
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
| R-PARSIMONY-CANONICAL-ON | Development canonical agreement with diffusion protection | 58.4 % (1 710/2 928) |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 59.6 % (1 746/2 928) |
| R-PARSIMONY-CLASS-ON | Development class agreement with diffusion protection | 60.5 % (1 771/2 928) |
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
| `make check` (tokens, tables, references, schemas, checksums) | pass |
| `make smoke` (three-spectrum capsule) | 3/3 pass |
| `cargo test --workspace` | 415 passed, 0 failed |
| `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| `scripts/evaluation/audit.py` (full evaluation layer) | 22/22 in the working archive |
| `scripts/evaluation/audit_consistency.py` (Group 2) | 21/21 in the working archive |

The canonical parameter-vector flag is 1 479/2 928 on development and
1 702/3 634 pooled. A covariance-threshold recomputation at 0.5 defines a
different estimand and is not used here.

---

<a id="doc-28"></a>
### 28. `paper/MANUSCRIPT.md`

**Path:** `paper/MANUSCRIPT.md`  
**Size:** 44658 bytes · **Lines:** 769 · **SHA-256:** `3693d7f5f9b9736da932aa0737ef7c67ee3c899456caaa8c8ef4911c38927c62`

# Separating topological, predictive and parametric uncertainty in automated equivalent-circuit analysis of electrochemical impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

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
seeds, while the complete raw Top-5 set was stable in 14 % (22 % under the
production parsimony policy), showing that computational reproducibility does
not imply selection uniqueness. The corrected set-B workflow achieved 96 %
coverage in both an independent confirmation set and a sealed final test, with
a reason code on every answered spectrum.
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
whose elements are fitted to the data [@barsoukov2005; @wang2021eis]. The circuit is not unique [@boukamp1986]. Different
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
implementation [@murbach2020]. `pyimpspec` provides fitting, circuit utilities
and an independent implementation of the standard elements [@yrjana2022pyimpspec].
AutoEIS provides a native candidate-generation and ranking workflow
[@zhang2023autoeis; @sadeghi2025autoeis]. These tools are used here as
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
   frequencies and reported as a raw AICc Top-5 envelope, never as a calibrated interval.
5. **Topology-conditioned identifiability.** Parameter reliability is reported
   per model, and mixed Top-5 sets emit `TopologyDependent`.

The paper does not claim a leaderboard against other software, a unique physical
mechanism or structural identifiability. The library is a declared prior; the
reference is fitted outside the ranking; the published dataset label is a label,
not an adjudicated truth.

[[FIG01]]

## Methods

### Data partitions and governance

The evaluation uses several partitions, never pooled into one headline. Table 1
summarises their roles. Development banks are used to build and sanity-check the
method. The internal held-out front is never used to select candidates or
thresholds. External unlabeled banks have no circuit truth and are used for
coverage only. `frozen500` is synthetic and carries the generating circuit. The
confirmation and final-test sets were frozen, opened once and are never reused.

**Table 1. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports (2 457 real + 512 synthetic) | method development | fitting, ranking, QC, stability |
| internal held-out | 80 | leave-family-out front | prediction and CPR |
| external unlabeled | 636 | no circuit truth | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | single-bank stress test |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| corrected set A | 150 | frozen, opened once | NO-GO governance |
| corrected set B | 150 | disjoint from set A, opened once | coverage and prediction |
| sealed final test | 100 | disjoint from A and B, opened once | final coverage and prediction |

The measurement-QC sequence is deliberate. The earlier pipeline assessed quality on the
training subset after the split, so deliberately removed frequencies looked like
acquisition gaps and valid measurements were rejected as `data_invalid`. The
current pipeline computes measurement quality before the split and keeps the two
layers separate. The first confirmation and its diagnostic replay are reported
as governance evidence, not as a promotion set.

The dataset records are cited in the reference list: BatteryDEV/AutoECM
[@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this
work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation
[@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS
[@prussner2026siox], cobalt corrosion [@yang2026cobalt] and
Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is
[@eisgpt2026]; the stability stress-test records are
[@lg3500_2026; @zenodo21700_2026].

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
the usability threshold is `DataInvalid` before any fit. Lin-KK is evaluated on
the modelling subset and is reported separately from the full-spectrum
measurement QC; a Lin-KK failure is a modelling-consistency abstention, not a
missing-frequency artefact.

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

TR-NNLS with an L-curve selector is the production solver [@saccoccio2014;
@wan2015; @ciucci2019]. TR-RBF is an audit/sensitivity solver; BHT, Loewner and
m(RQ)fit are audit implementations. GCV, modified GCV and LOO-CV were rejected
as production selectors on the current grid. Peaks are not interpreted as mechanisms without independent evidence.

### CNLS fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart with an analytic
Jacobian [@marquardt1963; @boukamp1986]. The normalized complex residual and the objective are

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

### Reference certification and the certified positive relation

The reference circuit is fitted with the same protocol but outside the ranking,
so it audits the answer without changing it. A reference is certified when its
hypothesis row converged, carries a finite ΔAICc, a finite relative RMSE and a
positive parameter count. A selection is certified when its fit converged and
did not stall. A dominance is certified only when both sides are certified, the
selected relative RMSE is inside the acceptance band and the selected AICc is
at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra
whose reference is the selection, canonically equivalent to it, indistinguishable
from it, or certified-dominated by it, divided by the answered spectra with a
reference. The historical rule (identity + indistinguishability + dominance
without the certification filter) is reported only as a sensitivity analysis.
An abstention is never in the CPR numerator. Under the multimodel scope of this
paper the CPR is a secondary reference diagnostic, not the organising endpoint;
the primary evidence is the stability, prediction and identifiability report.

### Ranking and canonical Top-5

The ranking uses AICc with the effective number of observations [@akaike1974;
@hurvich1989; @burnham2002]:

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

The raw Top-5 is the AICc order after certification and canonical
deduplication, before the parsimony/decision policy. The policy Top-5 moves the
selected model to the first position and keeps the remaining raw order; it never
rewrites the raw list. The production Top-5 applies the frozen window-8
parsimony policy and is reported separately. The confidence set is a descriptive
set of certified candidates within the ΔAICc window; it is not a coverage
statement and does not assign a probability of truth.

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
the selected model on the test indices. For the raw AICc Top-5 set $\mathcal{T}_5$, the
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

Every parameter of every model in the per-model Top-5 campaign receives one state:
`within_model_stable`, `topology_dependent`, `bound_limited` or
`not_identifiable`. The assessment combines the weighted Jacobian rank, the
relative covariance and profile likelihood/bootstrap diagnostics [@raue2009;
@efron1979]. For parameter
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

The corrected pipeline was frozen before the first corrected confirmation. Set
A (150 spectra) was opened once; its first run exposed an over-strict
points-per-parameter clause and was NO-GO. A second, disjoint 150-spectrum set
B, excluding every spectrum opened in set A and the sealed test, was then
frozen and opened once; with the ratio clause demoted to a warning it passed the
pre-registered gates. Set A is never reused as a promotion set. The sealed
100-spectrum final test was opened once after the set-B GO and evaluated with
the same endpoints; it is disjoint from set A, set B, the first confirmation and
its replay. The first confirmation and its diagnostic replay are reported as
governance evidence and are never reused as promotion sets. Table 2 lists the
frozen configuration.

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
| ranking | AICc; raw Top-5 and production policy reported separately |
| parsimony window | ΔAICc 8 (production policy; raw AICc reported separately) |
| Top-5 | canonical unique certified models; raw and production views |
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
| Top-1 selected stable in all 20 seeds | 35/100 (35 %) |
| Raw Top-5 stable in all 20 seeds | 14/100 (14 %) |
| Production Top-5 stable in all 20 seeds | 22/100 (22 %) |
| Median raw Top-5 Jaccard | 0.846 |
| Median production Top-5 Jaccard | 0.907 |
| Median seed entropy (nats) | 0.325 |
| Transition causes (stable / AICc / candidate) | 77.7 % / 17.1 % / 5.3 % |
| Corrected confirmation coverage | 96.0 % (144/150) |
| Corrected confirmation median RMSE | 5.29e-3 |
| Sealed final-test coverage | 96.0 % (96/100) |
| Sealed final-test median RMSE | 6.14e-3 |
| Identifiability states (stable / topology / bound / non-identifiable) | 2 267 / 2 599 / 295 / 795 |
| DRT Top-5 truth, with / without | 186 / 134 |
| DRT Top-1 truth, with / without | 170 / 128 |

### Topological stability across seeds

The critical campaign fits 100 spectra from two battery sources
(`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) with 20 seeds at
1,024 starts. This is a single-bank stress test, not a population estimate.
The production Top-1 is stable on 35/100 spectra. The raw AICc Top-5 is
stable on 14/100, and the production Top-5 (the same ranking with the frozen
window-8 parsimony policy) is stable on 22/100. The median raw Top-5 Jaccard
is 0.846 (production 0.907), the median seed entropy is 0.325 nats, and the
median modal frequency is 0.90. The separate 300-spectrum, 11-seed,
15-bank design gives 53.0 % canonical Top-1 stability and 13.3 % raw Top-5
stability, with median Jaccard 0.667; the 11-seed `batterydev500` hard-case
panel gives 25/100 exact, 32/100 canonical and 29/100 class stability, with
quadrants 22/3/64/11. The three samples are reported separately and are not
pooled.

The full-budget causal audit classifies all 19,000 seed pairs: 77.7 % are stable,
17.1 % are AICc-order changes and 5.3 % are candidate-set changes; the
remaining taxonomy categories have zero assigned pairs in this run. The
instability is therefore multimodel competition and criterion reordering, not an
unexplained numerical artifact. Reducing the budget does not remove it: 512
starts reproduces the 1,024-start top-1 on 86.0 % of the 1,000 spectrum-seed
pairs, below the 95 % gate, and the best post-hoc adaptive policy reaches
88.5 % at 0.86x cost. The 1,024-start budget stays.

[[FIG02]]

[[FIG03]]

### Top-5 membership and predictive disagreement

The native envelope campaign evaluates 1,800 train-only splits (300 design
spectra x 6 schemes) at 1,024 starts. The raw AICc Top-5 envelope is present on
98.7 % of interleaved runs, 93.3 % of random-log-frequency runs, 90.7 % of block
runs, 90.3 % of leave-one-decade runs, 98.7 % of high-frequency tail runs and
98.3 % of low-frequency tail runs. Median test relative RMSE is 6.61e-3 for
interleaved, 3.39e-3 for block, 4.15e-3 for random-log-frequency, 5.30e-3 for
leave-one-decade, 3.22e-2 for high-tail and 1.75e-2 for low-tail. The two
extrapolation tails are the hardest and are reported separately.

Figure 4 shows the relation between maximum raw Top-5 spread and held-out error
across the 1,800 splits. Disagreement is informative but not a calibrated error
bar: some low-spread cases still have large held-out error, and some high-spread
cases are predictively equivalent on the measured band. The model set is the
honest output when the alternatives disagree; a forced top-1 would hide the
disagreement.

[[FIG04]]

### Parameter interpretation depends on topology

The per-model campaign covers 150 spectra x 5 models = 750 fitted models and
5,956 parameters at 128 starts, 20 bootstrap samples and 11 profile points.
Each parameter is classified independently: 2,267 are
within-model stable, 2,599 are topology-dependent, 295 are bound-limited and 795
are not identifiable. Bootstrap success is 10,602/15,000 (70.7 %); profile
likelihood is finite for 5,782/5,956 points (97.1 %). A parameter that is stable
inside one topology can change sign or interval when a competing topology is
used, so reporting a single parameter vector without the model is not a
topology-free statement.

[[FIG05]]

### External ranking and workflow comparison

The external tracks separate fitting from ranking. Equation equivalence and
same-topology fitting agree with independent implementations to numerical
precision [@murbach2020; @yrjana2022pyimpspec]. The harmonized candidate set gives a top-1 agreement of {{R-HARMONIZED-147-TOP1}}; the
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
5.9 % increase. DRT is therefore useful for candidate generation, but the peaks
are not interpreted as a physical mechanism and no alternative DRT solver is
promoted.

[[FIG07]]

### Certified-reference analysis

The certified positive response relation is a secondary reference diagnostic,
not the organising result. On development material it is {{R-DEV-CPR}}; on the
held-out front it is {{R-HELD-CPR}} with {{R-HELD-INCONCLUSIVE}} inconclusive
comparisons because the reference fit is not certified, while the historical
rule would report {{R-HELD-HISTORICAL}}. The difference is not a contradiction:
the historical rule counts identity, indistinguishability and dominance without
a certification filter, while the certified rate counts identity,
indistinguishability and certified dominance. Only the dominance clause requires
both fits to be certified. The held-out result therefore says that most
reference fits cannot support a dominance claim, not that the framework fails to
fit.

The `batterydev-all` labels are partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are therefore conservative lower bounds on topological
agreement, not a complete failure of the fit.

### Confirmation and final test

Corrected set B answered {{R-CORR2-COVERAGE}} with a median train-only
relative RMSE of {{R-CORR2-RMSE}}, {{R-CORR2-TOP5}} Top-5 truth, {{R-CORR2-TOP1}}
Top-1 truth and {{R-CORR2-MRR}} MRR; {{R-CORR2-TRAIN}} spectra were structurally
insufficient. The sealed final test answered {{R-FINAL-COVERAGE}} with
{{R-FINAL-RMSE}}, {{R-FINAL-TOP5}} Top-5 truth and {{R-FINAL-TRAIN}} structural
insufficiencies. `data_invalid` is zero in both sets. Coverage counts answered
spectra, not stable selections: in set B the dominant states were
`TopologyDependent` (49/150), `PredictionUnstable` (45/150) and
`ParametersNotIdentifiable` (44/150), with six `LibraryInsufficient`, five
`TrainSubsetInsufficient` and one `PredictivelyEquivalent`; `StableSelection`
was not emitted in any closed set. The first confirmation, its diagnostic replay
and corrected set A remain visible as governance evidence in the inset
of Figure 8; they are not pooled with the promotion sets.

[[FIG08]]

### Negative decisions

Table 5 records the negative decisions. Calibrated probabilistic intervals were
not adopted because no level stayed within the plus/minus 5-point band on both
split schemes. A universal abstention threshold was not adopted because
cross-bank transfer failed. A calibrated topology probability was not adopted
because the 192-spectrum audit gave an expected calibration error of 0.055-0.078,
above the 0.05 gate. Adaptive start budgets, alternative optimizers, alternative
DRT solvers and a predictive tie-break were tested and not promoted. Universal
superiority over external tools is not supported by the evidence. The
calibration, abstention, risk-coverage, DRT-selector and adaptive-budget
summaries are in `paper/evidence/negative/`.

**Table 5. Negative decisions.**

| proposal | evidence | decision |
| --- | --- | --- |
| calibrated probabilistic intervals | `paper/evidence/negative/calibration/`; plus/minus 5-point band | not adopted |
| universal abstention | `paper/evidence/negative/abstention/`; cross-bank transfer | not adopted |
| calibrated topology probability | `paper/evidence/negative/topology_calibration/`; ECE 0.055-0.078 > 0.05 | not adopted |
| adaptive start budget | `paper/evidence/negative/adaptive_budget/`; 88.5 % at 0.86x cost | rejected |
| alternative optimizers | `paper/evidence/optimizer_pilot/`; six-strategy pilot | not promoted |
| alternative DRT solvers | `paper/evidence/negative/drt_*/`; 100-spectrum audit | not promoted |
| predictive tie-break | `paper/evidence/negative/policy/`; policy grid | not promoted |
| universal superiority | external tracks | forbidden claim |

## Discussion

### Reproducibility is not selection uniqueness

The same binary and seed reproduce a decision trace, but the selected topology
changes across seeds. Exact reproducibility is therefore not inferential
robustness. The dominant uncertainty is multimodel competition: a different
initialization lands in a different basin, the AICc order changes among
near-equivalent candidates, or the candidate set itself changes. More starts
reduce but do not remove this competition: the production Top-1 is stable on
35/100 spectra and the raw Top-5 on 14/100 in the 100 × 20 battery stress test.
A report that shows only the production seed hides the instability that the
campaign makes measurable.

### Topological and predictive uncertainty are different axes

Changing the topology does not always change the response inside the measured
band. The quadrant analysis on the 11-seed `batterydev500` panel separates
stable-topology/stable-parameter, stable/unstable, unstable/stable and
unstable/unstable cases. The largest group is unstable topology with stable
conditional parameters (64/100), which means that the data often support several
circuits whose parameters are locally well-determined. The predictive envelope
adds the complementary question: when the raw Top-5 members disagree on
held-out frequencies, the disagreement is reported; when they agree, the model
set is predictively equivalent on that band. Neither axis is a probability
statement.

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
for the corrected Top-k endpoints), so Top-1/3/5 are secondary. The first confirmation and corrected set A are reported as failures and are not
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

The engine, schemas, paper scripts, exact evaluated spectra, labels, source
manifests, final tables, figures, registry and reproduction capsule are in the
repository:

`https://github.com/jigonzalez930209/eis-infer`

The repository is private during review and becomes public with the library
release; reviewers can request access. The per-spectrum campaign
reports are not committed; they are large and are regenerated from the exact
inputs in `datasets/` with the frozen engine. The smoke capsule runs the engine
on three small spectra and verifies the twelve report artefacts plus
`report.json`. The dataset sources and licences are listed in `datasets/README.md`
and cited in the reference list. The full source catalogue (45 adapters, 48
banks, 142 691 spectra) is described in `docs/DATA.md`; not every catalogued
source enters every campaign. The complete corpus is published as a single
normalized Zenodo dataset (10.5281/zenodo.23835930): 142 691 engine-ready
spectra in 48 banks and seven sectors, with the source reference, adapter and
transformation recorded for every bank. The record contains one checksum file,
the format guide, the provenance table and the licence notes; the raw source
archives are not redistributed. The manuscript's exact evaluated subset remains
the `datasets/` tree.

## Supporting information

The Supporting Information contains the detailed confirmation history, per-bank
tables, the full identifiability counts, the DRT methods and selectors, the
external-tool logs, the optimizer grid, the equations with their code anchors,
and the twelve long-form tables. The main text keeps five tables and eight
figures; the supplement keeps the audit detail.

## References

1. E. Barsoukov and J. R. Macdonald (Eds.), *Impedance Spectroscopy: Theory, Experiment, and Applications*, Wiley, Hoboken, 2nd ed., 2005.
2. B. A. Boukamp, *A nonlinear least squares fit procedure for analysis of immittance data of electrochemical systems*, Solid State Ionics, 20, 31-44, 1986. doi:10.1016/0167-2738(86)90031-7.
3. D. W. Marquardt, *An algorithm for least-squares estimation of nonlinear parameters*, Journal of the Society for Industrial and Applied Mathematics, 11, 431-441, 1963. doi:10.1137/0111030.
4. B. A. Boukamp, *A linear Kronig-Kramers transform test for immittance data validation*, Journal of The Electrochemical Society, 142, 1885-1894, 1995. doi:10.1149/1.2044210.
5. M. Schonleber, D. Klotz, and E. Ivers-Tiffee, *A method for improving the robustness of linear Kramers-Kronig validity tests*, Electrochimica Acta, 131, 20-27, 2014. doi:10.1016/j.electacta.2014.01.034.
6. F. Ciucci, *Modeling electrochemical impedance spectroscopy*, Current Opinion in Electrochemistry, 13, 132-139, 2019. doi:10.1016/j.coelec.2018.12.005.
7. T. H. Wan, M. Saccoccio, C. Chen, and F. Ciucci, *Influence of the discretization methods on the distribution of relaxation times inversion in electrochemical impedance spectroscopy*, Electrochimica Acta, 184, 483-499, 2015. doi:10.1016/j.electacta.2015.09.002.
8. M. Saccoccio, T. H. Wan, C. Chen, and F. Ciucci, *Optimal regularization in distribution of relaxation times applied to electrochemical impedance spectroscopy: ridge and lasso regression methods*, Electrochimica Acta, 147, 470-482, 2014. doi:10.1016/j.electacta.2014.09.058.
9. M. D. Murbach, B. Gerwe, N. Dawson-Elli, and L.-k. Tsui, *impedance.py: a Python package for electrochemical impedance analysis*, Journal of Open Source Software, 5, 2349, 2020. doi:10.21105/joss.02349.
10. R. Zhang, R. Black, D. Sur, P. Karimi, K. Li, B. DeCost, J. R. Scully, and J. Hattrick-Simpers, *AutoEIS: automated Bayesian model selection and analysis for electrochemical impedance spectroscopy*, Journal of The Electrochemical Society, 170, 086502, 2023. doi:10.1149/1945-7111/aceab2.
11. M. A. Sadeghi, R. Zhang, and J. Hattrick-Simpers, *AutoEIS: automated equivalent circuit modeling from electrochemical impedance spectroscopy data using statistical machine learning*, Journal of Open Source Software, 10, 6256, 2025. doi:10.21105/joss.06256.
12. V. Yrjänä, *pyimpspec: a Python package for electrochemical impedance spectroscopy*, Zenodo, 2022. doi:10.5281/zenodo.7436137.
13. H. Akaike, *A new look at the statistical model identification*, IEEE Transactions on Automatic Control, 19, 716-723, 1974. doi:10.1109/TAC.1974.1100705.
14. C. M. Hurvich and C.-L. Tsai, *Regression and time series model selection in small samples*, Biometrika, 76, 297-307, 1989. doi:10.1093/biomet/76.2.297.
15. K. P. Burnham and D. R. Anderson, *Model Selection and Multimodel Inference: A Practical Information-Theoretic Approach*, Springer, New York, 2nd ed., 2002.
16. B. Efron, *Bootstrap methods: another look at the jackknife*, The Annals of Statistics, 7, 1-26, 1979. doi:10.1214/aos/1176344552.
17. A. Raue, C. Kreutz, T. Maiwald, J. Bachmann, M. Schilling, U. Klingmuller, and J. Timmer, *Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood*, Bioinformatics, 25, 1923-1929, 2009. doi:10.1093/bioinformatics/btp358.
18. E. B. Wilson, *Probable inference, the law of succession, and statistical inference*, Journal of the American Statistical Association, 22, 209-212, 1927. doi:10.1080/01621459.1927.10502953.
19. J. Schaeffer, P. Gasper, E. Garcia-Tamayo, R. Gasper, M. Adachi, J. P. Gaviria-Cardona, S. Montoya-Bedoya, A. Bhutani, A. Schiek, R. Goodall, R. Findeisen, R. D. Braatz, and S. Engelke, *Machine learning benchmarks for the classification of equivalent circuit models from electrochemical impedance spectra*, Journal of The Electrochemical Society, 170, 060512, 2023. doi:10.1149/1945-7111/acd8fb.
20. R. Zhang and J. Hattrick-Simpers, *Dataset for assessment of commonly used equivalent circuit models for corrosion analysis and frequency reduction analysis*, Zenodo, 2024. doi:10.5281/zenodo.13351508.
21. M. Galeotti, L. Cina, C. Giammanco, A. Di Carlo, F. Santoni, A. De Angelis, A. Moschitta, and P. Carbone, *LiPo batteries dataset: capacity, electrochemical impedance spectra, and fit of equivalent circuit model at various states-of-charge and states-of-health*, Data in Brief, 50, 109561, 2023. doi:10.17632/stcppt2r68.1.
22. S. G. Leonardi, G. Luca Trombetta, G. Musico, D. Aloisio, G. Brunaccini, and F. Sergi, *Lithium-ion cells EIS dataset with fitting and degradation modes*, Mendeley Data, 2026. doi:10.17632/g7ncmhrcrz.2.
23. P. Gasper, A. Schiek, K. Smith, Y. Shimonishi, and S. Yoshida, *Predicting battery capacity from impedance at varying temperature and state of charge using machine learning*, Cell Reports Physical Science, 3, 101184, 2022. doi:10.1016/j.xcrp.2022.101184.
24. A. H. Dell'Osa, N. Y. Bravo, and T. Villanueva Jousset, *Single dispersion EIS measurements: a compilation*, Zenodo, 2025. doi:10.5281/zenodo.15795175.
25. H. Mustafa, C. Bourelly, M. Vitelli, F. Milano, M. Molinara, and L. Ferrigno, *SoC estimation on Li-ion batteries: a new EIS-based dataset for data-driven applications*, Data in Brief, 57, 110947, 2024. doi:10.17632/cb887gkmxw.2.
26. E. Buchicchio, A. De Angelis, F. Santoni, P. Carbone, F. Bianconi, and F. Smeraldi, *Dataset on broadband electrochemical impedance spectroscopy of lithium-ion batteries for different values of the state-of-charge*, Data in Brief, 45, 108589, 2022. doi:10.17632/mbv3bx847g.3.
27. I. Bera and S. Martinez, *Data-driven classification of barrier levels of conservation coatings on bronze from an EIS dataset before and after three years of urban atmospheric exposure*, Mendeley Data, 2026. doi:10.17632/tkdg8wvw4h.1.
28. E. Fensterle, F. Rabsahl, J. Hunger, F. Wilhelm, J. Scholta, and M. Holzle, *Spatially resolved current density and electrochemical impedance spectroscopy in PEM fuel cells*, Zenodo, 2026. doi:10.5281/zenodo.19068126.
29. T. Prussner, *Atmospheric corrosion protection of LPBF manufactured AlSi10Mg by combining SiOx-CVD and PDMS grafting*, Zenodo, 2026. doi:10.5281/zenodo.18494794.
30. S. Yang, B. Liu, W. Yang, and H. Tan, *Corrosion and electrolysis mechanisms of elemental cobalt in NaCl solution*, ACS Omega, 11, 16946-16959, 2026. doi:10.1021/acsomega.6c01299.
31. P. Kollmeyer, *Panasonic 18650PF Li-ion battery data*, Mendeley Data, 2018. doi:10.17632/wykht8y7tg.1.
32. J. Zhang et al., *EIS-GPT: a dataset and model for electrochemical impedance spectra and circuit graphs*, Zenodo, 2026. doi:10.5281/zenodo.19994257.
33. S. Wang, J. Zhang, O. Gharbi, V. Vivier, M. Gao, and M. E. Orazem, *Electrochemical impedance spectroscopy*, Nature Reviews Methods Primers, 1, 41, 2021. doi:10.1038/s43586-021-00039-w.
34. LG3500 cathode EIS dataset, *Electrochemical impedance spectra of INR18650-LG-3500-MJ1 cathode cells across state of charge*, Zenodo, 2026. doi:10.5281/zenodo.15536917.
35. Zenodo 21700 EIS dataset, *Electrochemical impedance spectra of 21700 NMC811 cells at 30 % state of charge*, Zenodo, 2026. doi:10.5281/zenodo.15422339.

---

<a id="doc-29"></a>
### 29. `paper/SUPPLEMENT.md`

**Path:** `paper/SUPPLEMENT.md`  
**Size:** 29826 bytes · **Lines:** 496 · **SHA-256:** `56ed4c6a951f514dfd42d31b16d347898393c3925e428755176976ead64a1a90`

# Supporting Information

**Manuscript:** Separating topological, predictive and parametric uncertainty
in automated equivalent-circuit analysis of electrochemical impedance spectra.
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
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–2e6 | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–1e4 | 100 × 20 sample |
| `mustafa-lfp` | external unlabeled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | external unlabeled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | external unlabeled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | external unlabeled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | external unlabeled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | external unlabeled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | external unlabeled | 20 | none | 0.001–6e3 | coverage only |

Full datasheets: `datasets/banks/*/manifest.json`. Dataset records are cited in the main
text and in the reference list: BatteryDEV/AutoECM [@schaeffer2023], corrosion
[@zhang2024corrosion], Galeotti [@galeotti2023], Leonardi [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
[@mustafa2024], Buchicchio [@buchicchio2022], bronze [@bera2026bronze],
RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt
[@yang2026cobalt], Wisconsin/Panasonic [@kollmeyer2018] EIS-GPT
[@eisgpt2026], LG3500 [@lg3500_2026] and Zenodo 21700 [@zenodo21700_2026].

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

The held-out labels are partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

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

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter. It is sensitivity A; the certified rate is a secondary reference
diagnostic under the multimodel scope of this paper. Both are reported together.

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
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`.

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

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (Table 8);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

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
denominators are in `paper/evidence/internal_baselines/refit/summary.json`
and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | best objective reached on 26, 37, 37, 50, 60, 80, 100 % |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on 25/100; same class on 29/100; seed 42 best on 10/100; quadrants 22/3/64/11 stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 19/30; CPR 8/20 → 5/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`.

Stability has three views: exact selected circuit 25/100, canonical topology
32/100 and class 29/100 on the 100-spectrum `batterydev500` panel. Seven
transitions are alias-only and 68 are genuinely topology-unstable. The selected
pools contain 20 alias reductions; the separate candidate-pool audit counts
104 aliases. Seed 42 is the best objective on 10/100, with median rank 6 and
median relative regret 0.342. Median topology entropy is 0.655 and median modal
margin is 0.455.

Two further samples separate the population estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives 53.0 % canonical Top-1
stability, 13.3 % raw Top-5 stability and median Jaccard 0.667; the 150-spectrum
replication gives 54.0 %, 16.7 % and 0.667. The 100-spectrum × 20-seed battery
campaign gives 35/100 production Top-1 stability, 14/100 raw Top-5 stability,
22/100 production Top-5 stability, median raw Jaccard 0.846 and median
production Jaccard 0.907. The three samples are not pooled: the design sample
is the population estimate, the 100 × 20 campaign is a single-bank stress test,
and the `batterydev500` panel is deliberately enriched in hard cases.

The parsimony window is 8. Disabling the diffusion protection changes
377/2928 development selections. On the same 2 928 answered spectra,
canonical agreement rises from 58.4 % (1 710/2 928) to 59.6 % (1 746/2 928),
class agreement from 60.5 % (1 771/2 928) to 61.9 % (1 813/2 928), and the
diffusion-containing selection rate from 35.3 % (1 035/2 928) to 39.1 %
(1 144/2 928). Held-out window-8 selections are unchanged. The protection is
a declared policy trade, not an optimum.

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | 4.51e-3 |
| block | 79.2 % (19/24) | 1.24e-3 |
| high tail | 100 % (24/24) | 3.67e-2 |
| low tail | 100 % (24/24) | 2.40e-2 |
| random 1–5 | 75.0–95.8 % | 1.14e-3–2.95e-3 |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. On the same 216 runs,
production parsimony and the raw AICc winner disagree on 18 selections;
production median relative RMSE is 3.08e-3 (198 evaluated) and the AICc
winner 4.12e-3 (216 evaluated). The two extrapolation tails are unchanged;
the interpolation splits are the most sensitive to the fit-matching convention.
The comparison is descriptive, not a leaderboard, and does not change the selector.

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis].
The comparison summaries are in `paper/evidence/external_controls/`.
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

The public release ships the exact spectra, labels, manifests and aggregate
evidence. The public gates are:

```bash
cargo build --release -p eis-pipeline --bin eis
make smoke
make check
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/sealed_final_test --limit 2 --mode quick --starts 32
```

The full evaluation layer is in `scripts/evaluation/`; it expects a local
`paper-evaluation/` tree of per-spectrum reports and normalised tables. The
working-archive commands are kept for audit:

```bash
python3 scripts/evaluation/run.py all
python3 scripts/evaluation/tables.py --write
python3 scripts/evaluation/sensitivity.py --write
python3 -m scripts.evaluation.denominators --write
python3 scripts/evaluation/audit.py
python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
```

The public paper audit is `make check`; the capsule writes the twelve
artefacts for three spectra. The denominator audit is 9/9 in
`paper/audits/DENOMINATORS.md`; the full claim/consistency suites are part of
the evaluation layer.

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

Every set is reported with its denominator; corrected set A and the
diagnostic replay are negative evidence and are never pooled with the promotion
sets. The first confirmation, corrected set A, corrected set B and the sealed
final test are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions.

| set | coverage | median train-only relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | verdict |
| --- | --- | --- | --- | --- | --- |
| First confirmation (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | - | NO-GO |
| Diagnostic replay (150) | {{R-REPLAY-COVERAGE}} | {{R-REPLAY-RMSE}} | - / - | - | not promotional |
| Corrected set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | NO-GO |
| Corrected set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | GO |
| Sealed final test (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | GO |

MRR of corrected set B: {{R-CORR2-MRR}}. The corrected Top-k endpoints are
secondary because the labelled denominators are 10 and 6 spectra.

### State distribution in the closed sets

| state | first confirmation | replays | corrected A | corrected B | final test |
| --- | ---: | ---: | ---: | ---: | ---: |
| `TopologyDependent` | 65 | 66 | 22 | 49 | 32 |
| `PredictionUnstable` | 27 | 40 | 32 | 45 | 33 |
| `ParametersNotIdentifiable` | 30 | 36 | 25 | 44 | 27 |
| `LibraryInsufficient` | 4 | 4 | 3 | 6 | 3 |
| `TrainSubsetInsufficient` | 0 | 0 | 68 | 5 | 4 |
| `PredictivelyEquivalent` | 4 | 4 | 0 | 1 | 1 |
| `DataInvalid` | 20 | 0 | 0 | 0 | 0 |
| `StableSelection` | 0 | 0 | 0 | 0 | 0 |
| `AmbiguousSelection` | 0 | 0 | 0 | 0 | 0 |
| `NoConsensus` | 0 | 0 | 0 | 0 | 0 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 | 0 |

The table sums to the full sample in each column (150, 150, 150, 150 and 100).
Coverage is an answered-spectrum count; it is not a count of stable selections.
The state table is a descriptive re-read of the stored confirmation reports; the
raw-AICc Top-5 is used for the stability and identifiability layers, and the
state counts are not a second confirmation.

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

Information criteria use the scalar observation count $n = 2N$ (two real
residuals per complex frequency) and the free parameter count $k$:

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

The raw AICc Top-5 prediction envelope is defined per held-out frequency by the minimum
and maximum of the complex predictions of the raw AICc Top-5 models; the relative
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

## References

1. E. Barsoukov and J. R. Macdonald (Eds.), *Impedance Spectroscopy: Theory, Experiment, and Applications*, Wiley, Hoboken, 2nd ed., 2005.
2. B. A. Boukamp, *A nonlinear least squares fit procedure for analysis of immittance data of electrochemical systems*, Solid State Ionics, 20, 31-44, 1986. doi:10.1016/0167-2738(86)90031-7.
3. D. W. Marquardt, *An algorithm for least-squares estimation of nonlinear parameters*, Journal of the Society for Industrial and Applied Mathematics, 11, 431-441, 1963. doi:10.1137/0111030.
4. B. A. Boukamp, *A linear Kronig-Kramers transform test for immittance data validation*, Journal of The Electrochemical Society, 142, 1885-1894, 1995. doi:10.1149/1.2044210.
5. M. Schonleber, D. Klotz, and E. Ivers-Tiffee, *A method for improving the robustness of linear Kramers-Kronig validity tests*, Electrochimica Acta, 131, 20-27, 2014. doi:10.1016/j.electacta.2014.01.034.
6. F. Ciucci, *Modeling electrochemical impedance spectroscopy*, Current Opinion in Electrochemistry, 13, 132-139, 2019. doi:10.1016/j.coelec.2018.12.005.
7. T. H. Wan, M. Saccoccio, C. Chen, and F. Ciucci, *Influence of the discretization methods on the distribution of relaxation times inversion in electrochemical impedance spectroscopy*, Electrochimica Acta, 184, 483-499, 2015. doi:10.1016/j.electacta.2015.09.002.
8. M. Saccoccio, T. H. Wan, C. Chen, and F. Ciucci, *Optimal regularization in distribution of relaxation times applied to electrochemical impedance spectroscopy: ridge and lasso regression methods*, Electrochimica Acta, 147, 470-482, 2014. doi:10.1016/j.electacta.2014.09.058.
9. M. D. Murbach, B. Gerwe, N. Dawson-Elli, and L.-k. Tsui, *impedance.py: a Python package for electrochemical impedance analysis*, Journal of Open Source Software, 5, 2349, 2020. doi:10.21105/joss.02349.
10. R. Zhang, R. Black, D. Sur, P. Karimi, K. Li, B. DeCost, J. R. Scully, and J. Hattrick-Simpers, *AutoEIS: automated Bayesian model selection and analysis for electrochemical impedance spectroscopy*, Journal of The Electrochemical Society, 170, 086502, 2023. doi:10.1149/1945-7111/aceab2.
11. M. A. Sadeghi, R. Zhang, and J. Hattrick-Simpers, *AutoEIS: automated equivalent circuit modeling from electrochemical impedance spectroscopy data using statistical machine learning*, Journal of Open Source Software, 10, 6256, 2025. doi:10.21105/joss.06256.
12. V. Yrjänä, *pyimpspec: a Python package for electrochemical impedance spectroscopy*, Zenodo, 2022. doi:10.5281/zenodo.7436137.
13. H. Akaike, *A new look at the statistical model identification*, IEEE Transactions on Automatic Control, 19, 716-723, 1974. doi:10.1109/TAC.1974.1100705.
14. C. M. Hurvich and C.-L. Tsai, *Regression and time series model selection in small samples*, Biometrika, 76, 297-307, 1989. doi:10.1093/biomet/76.2.297.
15. K. P. Burnham and D. R. Anderson, *Model Selection and Multimodel Inference: A Practical Information-Theoretic Approach*, Springer, New York, 2nd ed., 2002.
16. B. Efron, *Bootstrap methods: another look at the jackknife*, The Annals of Statistics, 7, 1-26, 1979. doi:10.1214/aos/1176344552.
17. A. Raue, C. Kreutz, T. Maiwald, J. Bachmann, M. Schilling, U. Klingmuller, and J. Timmer, *Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood*, Bioinformatics, 25, 1923-1929, 2009. doi:10.1093/bioinformatics/btp358.
18. E. B. Wilson, *Probable inference, the law of succession, and statistical inference*, Journal of the American Statistical Association, 22, 209-212, 1927. doi:10.1080/01621459.1927.10502953.
19. J. Schaeffer, P. Gasper, E. Garcia-Tamayo, R. Gasper, M. Adachi, J. P. Gaviria-Cardona, S. Montoya-Bedoya, A. Bhutani, A. Schiek, R. Goodall, R. Findeisen, R. D. Braatz, and S. Engelke, *Machine learning benchmarks for the classification of equivalent circuit models from electrochemical impedance spectra*, Journal of The Electrochemical Society, 170, 060512, 2023. doi:10.1149/1945-7111/acd8fb.
20. R. Zhang and J. Hattrick-Simpers, *Dataset for assessment of commonly used equivalent circuit models for corrosion analysis and frequency reduction analysis*, Zenodo, 2024. doi:10.5281/zenodo.13351508.
21. M. Galeotti, L. Cina, C. Giammanco, A. Di Carlo, F. Santoni, A. De Angelis, A. Moschitta, and P. Carbone, *LiPo batteries dataset: capacity, electrochemical impedance spectra, and fit of equivalent circuit model at various states-of-charge and states-of-health*, Data in Brief, 50, 109561, 2023. doi:10.17632/stcppt2r68.1.
22. S. G. Leonardi, G. Luca Trombetta, G. Musico, D. Aloisio, G. Brunaccini, and F. Sergi, *Lithium-ion cells EIS dataset with fitting and degradation modes*, Mendeley Data, 2026. doi:10.17632/g7ncmhrcrz.2.
23. P. Gasper, A. Schiek, K. Smith, Y. Shimonishi, and S. Yoshida, *Predicting battery capacity from impedance at varying temperature and state of charge using machine learning*, Cell Reports Physical Science, 3, 101184, 2022. doi:10.1016/j.xcrp.2022.101184.
24. A. H. Dell'Osa, N. Y. Bravo, and T. Villanueva Jousset, *Single dispersion EIS measurements: a compilation*, Zenodo, 2025. doi:10.5281/zenodo.15795175.
25. H. Mustafa, C. Bourelly, M. Vitelli, F. Milano, M. Molinara, and L. Ferrigno, *SoC estimation on Li-ion batteries: a new EIS-based dataset for data-driven applications*, Data in Brief, 57, 110947, 2024. doi:10.17632/cb887gkmxw.2.
26. E. Buchicchio, A. De Angelis, F. Santoni, P. Carbone, F. Bianconi, and F. Smeraldi, *Dataset on broadband electrochemical impedance spectroscopy of lithium-ion batteries for different values of the state-of-charge*, Data in Brief, 45, 108589, 2022. doi:10.17632/mbv3bx847g.3.
27. I. Bera and S. Martinez, *Data-driven classification of barrier levels of conservation coatings on bronze from an EIS dataset before and after three years of urban atmospheric exposure*, Mendeley Data, 2026. doi:10.17632/tkdg8wvw4h.1.
28. E. Fensterle, F. Rabsahl, J. Hunger, F. Wilhelm, J. Scholta, and M. Holzle, *Spatially resolved current density and electrochemical impedance spectroscopy in PEM fuel cells*, Zenodo, 2026. doi:10.5281/zenodo.19068126.
29. T. Prussner, *Atmospheric corrosion protection of LPBF manufactured AlSi10Mg by combining SiOx-CVD and PDMS grafting*, Zenodo, 2026. doi:10.5281/zenodo.18494794.
30. S. Yang, B. Liu, W. Yang, and H. Tan, *Corrosion and electrolysis mechanisms of elemental cobalt in NaCl solution*, ACS Omega, 11, 16946-16959, 2026. doi:10.1021/acsomega.6c01299.
31. P. Kollmeyer, *Panasonic 18650PF Li-ion battery data*, Mendeley Data, 2018. doi:10.17632/wykht8y7tg.1.
32. J. Zhang et al., *EIS-GPT: a dataset and model for electrochemical impedance spectra and circuit graphs*, Zenodo, 2026. doi:10.5281/zenodo.19994257.
33. S. Wang, J. Zhang, O. Gharbi, V. Vivier, M. Gao, and M. E. Orazem, *Electrochemical impedance spectroscopy*, Nature Reviews Methods Primers, 1, 41, 2021. doi:10.1038/s43586-021-00039-w.
34. LG3500 cathode EIS dataset, *Electrochemical impedance spectra of INR18650-LG-3500-MJ1 cathode cells across state of charge*, Zenodo, 2026. doi:10.5281/zenodo.15536917.
35. Zenodo 21700 EIS dataset, *Electrochemical impedance spectra of 21700 NMC811 cells at 30 % state of charge*, Zenodo, 2026. doi:10.5281/zenodo.15422339.

---

<a id="doc-30"></a>
### 30. `paper/audits/CLAIM_MATRIX.md`

**Path:** `paper/audits/CLAIM_MATRIX.md`  
**Size:** 2861 bytes · **Lines:** 25 · **SHA-256:** `35d07ad86806aa41329722a926f05e8f2df292b554f565c6aaaf8035ff0a64cd`

# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological, predictive and parametric uncertainty | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| Top-1 selection is not stable across seeds; the raw Top-5 is also unstable and the production Top-5 is not universal | `R-STAB-20-TOP1`, `R-STAB-20-RAW-TOP5`, `R-STAB-20-PROD-TOP5` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| The corrected confirmation and the sealed final test pass coverage and prediction gates | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE` | confirmation, final test | supported |
| The certified positive relation is a secondary reference diagnostic; most held-out references are inconclusive | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The 300x11 design is the stability population estimate; the 100x20 campaign is a single-bank stress test | `R-DESIGN-300-CANONICAL`, `R-DESIGN-300-TOP5`, `R-STAB-20-TOP1` | stability | supported |
| Coverage counts answered spectra, not stable selections | `paper/evidence/corrected-confirmation-2/summary.json`, `paper/SUPPLEMENT.md` S17 | confirmation | supported |
| The frequency-holdout pilot uses exact-spelling fit matching | `paper/evidence/frequency_holdout/summary.json` | prediction | supported |
| The first confirmation and corrected set A failed their coverage gates | `R-FIRST-COVERAGE`, `R-CORR1-COVERAGE` | governance history | supported |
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

<a id="doc-31"></a>
### 31. `paper/audits/DENOMINATORS.md`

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

<a id="doc-32"></a>
### 32. `paper/audits/EQUATION_AUDIT.md`

**Path:** `paper/audits/EQUATION_AUDIT.md`  
**Size:** 3318 bytes · **Lines:** 63 · **SHA-256:** `d9ae31fc116682b724d2ac909864651bf02477fb9953a71ec81082456b0f8df4`

# Equation audit

**Status:** every published equation has a code anchor; three corrections are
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
3. **Information-criterion count.** The supplement now states that $n=2N$ is
   the scalar observation count (two real residuals per complex frequency),
   matching `crates/eis-fit/src/stats.rs`; the main text already used
   $n_{\mathrm{eff}}=2N$.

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
- [x] the draft mismatches are corrected in the supplement;
- [x] no equation without a test or a frozen campaign behind it.

---

<a id="doc-33"></a>
### 33. `paper/audits/RELEASE_AUDIT.md`

**Path:** `paper/audits/RELEASE_AUDIT.md`  
**Size:** 2194 bytes · **Lines:** 55 · **SHA-256:** `6b87fd5caf9f554f8f87756d46541ed611fd7b2c7b45a1ab6f33fd417a451b81`

# Release audit

**Status:** **GO**

## Technical gates

| gate | result |
| --- | --- |
| registry tokens | PASS |
| registry schema | PASS |
| reference markers | PASS (35 entries) |
| decision-state schemas | PASS (11 states; registry sources resolve) |
| tables current | PASS (12 tables) |
| figures current | PASS (8 figures) |
| checksums | PASS |
| smoke capsule | PASS (3/3 spectra) |
| campaign spot check | PASS (`scripts/reproduce/run_campaign.py`) |
| workspace tests | PASS |

## Scientific checklist

- [x] the first confirmation, the diagnostic replay, corrected set A, corrected
  set B and the final test are separate and pairwise disjoint;
- [x] the final test was opened once, after the set-B GO;
- [x] failures stay in the denominators;
- [x] negative results are included (Table 5 in the main text, Table 11 in the
  supplement) and their summaries are in `paper/evidence/negative/`;
- [x] the limitations are complete (`docs/LIMITATIONS.md`);
- [x] no universal-superiority claim;
- [x] no calibrated-interval claim;
- [x] no universal-abstention claim;
- [x] parameters are topology-conditioned;
- [x] raw AICc Top-5 and production parsimony Top-5 are reported separately;
- [x] the 300 × 11 design is the population stability estimate; the 100 × 20
  campaign is a single-bank stress test;
- [x] coverage is not presented as stable selection.

## Numeric consistency

- [x] manuscript tokens resolve;
- [x] no unregistered result token;
- [x] every registry source file resolves in the public repository;
- [x] `paper/FINAL_NUMBERS.md` renders from the registry;
- [x] tables and figures regenerate with identical hashes;
- [x] the frequency-holdout pilot uses exact-spelling matching;
- [x] the state distribution in Supplement S17 sums to each sample.

## Open, declared limitations

- no expert panel, dummy cells or multi-institutional validation;
- no independent third-party reproduction;
- labelled denominators of 10 and 6 spectra for the confirmation endpoints;
- no untouched bank; the closed sets exclude every individually opened
  spectrum, but the corpus was used in aggregate;
- the full per-spectrum campaign tree is local/regenerable, not committed.

---

<a id="doc-34"></a>
### 34. `paper/evidence/corpus_survey_20261031/README.md`

**Path:** `paper/evidence/corpus_survey_20261031/README.md`  
**Size:** 1471 bytes · **Lines:** 32 · **SHA-256:** `584ecf3669cfdf5c9b4c9c14f75ef72b4c0a8fa7bdd686f11621c2b2084df5e3`

# Full-corpus descriptive pass — 2026-10-31

One `quick` pass over all 142,691 spectra with the current release binary,
24 workers, traces enabled and uncertainty disabled. This is a descriptive
corpus-wide survey; it is not used by the confirmation or final-test primary
evidence.

| measure | value |
| --- | ---: |
| spectra | 142,691 |
| answered | 132,144 |
| abstained | 10,547 (7.39 %) |
| `Valid` / `Qualified` / `Rejected` | 65,234 / 66,910 / 10,547 |
| real spectra answered / abstained | 48,354 / 9,825 (16.89 %) |
| synthetic spectra answered / abstained | 83,790 / 722 (0.85 %) |
| Lin-KK failures | 7,606 (5.33 %) |
| errors / failures | 0 / 0 |

The 2026-10-25 snapshot answered 131,056 and abstained on 11,635 (8.15 %).
The difference is the quick candidate set: the current release always proposes
the six literature diffusion/Gerischer shapes (`ws_series`, `gerischer`,
`rc_g_g`, `randles_ws`, `randles_no_c`, `finite_open`), while the older quick
set did not. The extra answers are dominated by `eis-gpt` (+962),
`batterydev-unlabeled` (+66) and `batterydev-all` (+36). Lin-KK is identical
(7,606 failures).

The primary full-mode confirmation and final-test evidence uses the
24-candidate set, which already includes those shapes, and is unchanged.

Source: `/home/alukard/github/eis-infer-full-run/quick-20261031/` (per-spectrum
output, not committed); tracked summaries in
`/home/alukard/github/eis-infer-rs-v0.2/benchmarks/production-20261031/`.

---

<a id="doc-35"></a>
### 35. `paper/evidence/development_large/README.md`

**Path:** `paper/evidence/development_large/README.md`  
**Size:** 6699 bytes · **Lines:** 137 · **SHA-256:** `af0e8c61989299c89c2755b32fc92f978df5e736b9af2a0a70bd44dfccc223d3`

# Design and replication campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no production policy is frozen or promoted.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 48.0 % | 53.0 % | 52.0 % | 13.3 % | 0.667 |
| replication | 150 | 1650 | 50.0 % | 54.0 % | 53.3 % | 16.7 % | 0.667 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 45.2 % | 9.1 % |
| design | conservation | 4 | 0.0 % | 0.0 % |
| design | corrosion | 26 | 80.8 % | 30.8 % |
| design | fuel-cells | 3 | 0.0 % | 0.0 % |
| design | sensors | 3 | 66.7 % | 0.0 % |
| design | synthetic | 56 | 75.0 % | 23.2 % |
| replication | batteries | 105 | 46.7 % | 10.5 % |
| replication | conservation | 2 | 0.0 % | 0.0 % |
| replication | corrosion | 13 | 92.3 % | 76.9 % |
| replication | fuel-cells | 2 | 0.0 % | 0.0 % |
| replication | sensors | 1 | 0.0 % | 0.0 % |
| replication | synthetic | 27 | 74.1 % | 14.8 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 53.6 % | 65.2 % | 78.6 % | 0.618 | 0 |
| replication | 56 | 50.0 % | 57.1 % | 60.7 % | 0.542 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.386e-03 | 3.780e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 3.174e-02 | 5.054e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.3 % | 5.614e-03 | 5.060e-03 | 3.778e-03 |
| design | low_tail | 300 | 99.3 % | 1.750e-02 | 2.226e-02 | 2.898e-03 |
| design | random-1 | 300 | 96.7 % | 4.664e-03 | 5.935e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.227e-03 | 5.065e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.957e-03 | 7.720e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.860e-03 | 3.409e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 3.968e-03 | 4.900e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.223e-03 | 2.730e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 3.370e-02 | 4.837e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.734e-03 | 4.431e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.817e-02 | 2.508e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 3.458e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.201e-03 | 4.182e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 5.703e-03 | 7.809e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 3.769e-03 | 2.514e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.256e-03 | 3.329e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.864e-03 |
| design | conservation | 33 | 4.170e-02 |
| design | corrosion | 216 | 8.874e-02 |
| design | fuel-cells | 26 | 1.463e-02 |
| design | sensors | 27 | 1.067e-02 |
| design | synthetic | 498 | 5.878e-03 |
| replication | batteries | 905 | 3.802e-03 |
| replication | conservation | 18 | 2.032e-02 |
| replication | corrosion | 107 | 6.568e-02 |
| replication | fuel-cells | 18 | 1.581e-02 |
| replication | sensors | 9 | 6.620e-03 |
| replication | synthetic | 241 | 5.818e-03 |

### Selected-model prediction failures

- design: 2700 runs, 104 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.928e-03 | 5.534e-03 | 7.315e-03 | 1.158e-02 | 53.2 % | 47.0 % |
| replication | 1350 | 5.784e-03 | 5.350e-03 | 6.879e-03 | 1.097e-02 | 53.7 % | 45.8 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 9/50 | 0.625 | 1.013 |
| 128 | 50 | 1000 | 12/50 | 0.700 | 0.630 |
| 512 | 50 | 1000 | 19/50 | 0.900 | 0.360 |
| 1024 | 50 | 1000 | 21/50 | 0.925 | 0.262 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 41.3 % | 1000 | 257 |
| 128 | 61.4 % | 1000 | 339 |
| 512 | 86.0 % | 1000 | 1028 |
| 1024 | 100.0 % | 1000 | 1954 |

## Reading

- Stability replicates: canonical stability is 53.0 % on design and 54.0 % on replication, a gap of 1.0 points.
- The Top-5 set does not stabilize: it is identical across seeds on 13.3 % of design spectra and 16.7 % of replication spectra; the median Jaccard is 0.667.
- Prediction is split-dominated: the high and low frequency tails are
  several times worse than block and random holds; the selected model
  abstains or fails on a small but non-zero share of train-only runs,
  while the five stored fits remain evaluable.
- The envelope is an oracle, not a policy. It beats the returned model
  on roughly half the runs, but its paired median ratio is 1.0.
- More starts help: 1 024 starts more than double the stable fraction of
  32 starts and agree with the 1 024 reference far more often. The
  gain from 512 to 1 024 is small relative to its cost.

The design sample is the population estimate; the replication sample is
a fresh draw of the same frame. Agreement between them is descriptive
replication. No production policy is promoted by these campaigns.

---

<a id="doc-36"></a>
### 36. `paper/evidence/external_controls/README.md`

**Path:** `paper/evidence/external_controls/README.md`  
**Size:** 1073 bytes · **Lines:** 20 · **SHA-256:** `62433b498a8ad387f607c2cb1a45995fccdd145f4d1d102f2485ad569a8059df`

# External controls

Frozen summaries of the external-tool tracks. These are controls, not a
leaderboard.

| directory | tool | control |
| --- | --- | --- |
| `pyimpspec_same_topology/` | pyimpspec 5.2.0 | equation equivalence and same-topology fitting |
| `pyimpspec_same_topology200/`, `...500/` | pyimpspec | sample-size sensitivity |
| `autoeis_same_topology/` | AutoEIS 0.0.44 | same-topology fitting |
| `autoeis_native/` | AutoEIS 0.0.44 | native workflow, 6 spectra, reduced budget |
| `autoeis_native_default/` | AutoEIS 0.0.44 | one-spectrum default check |
| `impedancepy_same_topology/` | impedance.py 1.7.1 | same-topology fitting, 48 spectra |
| `real_same_topology/` | real spectra | same-topology control |
| `same_topology203/`, `same_topology70/` | workspace oracle | synthetic controls |
| `equal_compute_14/` | AutoEIS vs workspace | equal-CPU subset at 60 CPU-s |

The main-text tracks are A (equation), B (same topology), C (harmonized
ranking), D (native workflow) and E (budget curve). Unsupported families are
reported as unsupported, not failed.

---

<a id="doc-37"></a>
### 37. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`

**Path:** `paper/evidence/external_controls/autoeis_same_topology/comparison.md`  
**Size:** 720 bytes · **Lines:** 17 · **SHA-256:** `b433cc1877c27850395b68115c7fc2522a6ec5ab69afec719bb8415f8589a9a7`

# AutoEIS same-topology audit

Attempted 21, successful 21.

| metric | value |
| --- | ---: |
| median auto relative RSS (mean squared) | 3.129683354011425e-05 |
| median auto relative RMSE | 0.005594357294642008 |
| median our oracle relative RMSE | 0.005445552339944891 |
| median parameter recovery | 0.003835257227616963 |
| median seconds per inference | 2.643507647999286 |

The circuit is the published truth of each synthetic spectrum, translated
to AutoEIS CDC syntax. Both engines fit the same topology and the same
data; the comparison is a fitting-engine control, not an automated
model-selection comparison. AutoEIS is a Bayesian inference, so its
point estimate is the posterior mean, not a CNLS optimum.

---

<a id="doc-38"></a>
### 38. `paper/evidence/external_controls/equal_compute_14/README.md`

**Path:** `paper/evidence/external_controls/equal_compute_14/README.md`  
**Size:** 587 bytes · **Lines:** 19 · **SHA-256:** `f8fc6f9b6101c6d60a8f1190644033a3077ba73fbeba46abd9b7223e136b9763`

# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 14/14 | 2/14 |
| canonical truth | 10/14 | 0/14 |
| median CPU seconds | 11.49 | 60.09 |
| CPU timeouts | 0 | 9 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.

---

<a id="doc-39"></a>
### 39. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`

**Path:** `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`  
**Size:** 2702 bytes · **Lines:** 45 · **SHA-256:** `51ffc75253b87922395b5e4391d5f8a8e4ecc95de147bf97062ac989707913af`

# External comparison on the frozen benchmark (512 spectra)

Spectra: 48. Every tool fits the **true** circuit from the
same initial guess (the exact parameters); the recovery is the worst
per-parameter relative error against the truth and the RSS is relative
(`mean |Z - Zhat|^2 / |Z|^2`). `eis-fit` (ours) uses its production
path (data-derived ranges and multistart), not the shared guess.

| family | n | recovery ours (oracle) | recovery impedance.py | recovery impedancefitter | rss ours (oracle) | rss imp.py | rss imp.fitter |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `blocking_c` | 3 | 0.0011 | 0.0011 | nan | 2.97e-05 | 2.97e-05 | nan |
| `blocking_cpe` | 3 | 0.0016 | 0.0016 | nan | 3.34e-05 | 3.34e-05 | nan |
| `debye` | 3 | 0.0009 | 0.0009 | nan | 3.08e-05 | 3.08e-05 | nan |
| `debye2` | 3 | 0.0172 | 0.0172 | nan | 2.72e-05 | 2.72e-05 | nan |
| `gerischer` | 3 | 0.0123 | 0.0123 | nan | 3.49e-05 | 3.49e-05 | nan |
| `inductive` | 3 | 0.0079 | 0.0079 | nan | 3.11e-05 | 3.11e-05 | nan |
| `inductive_rc` | 3 | 0.0025 | 0.0025 | nan | 3.25e-05 | 3.25e-05 | nan |
| `mixed` | 3 | 0.0187 | 0.0187 | nan | 2.88e-05 | 2.89e-05 | nan |
| `randles_no_c` | 3 | 0.0030 | 0.0030 | nan | 3.02e-05 | 3.02e-05 | nan |
| `randles_w` | 3 | 0.0037 | 0.0037 | nan | 3.09e-05 | 3.09e-05 | nan |
| `randles_wo` | 3 | 0.0196 | 0.0196 | nan | 2.93e-05 | 2.93e-05 | nan |
| `randles_ws` | 3 | 0.0163 | 0.0162 | nan | 3.12e-05 | 3.12e-05 | nan |
| `ws_series` | 3 | 0.0053 | 0.0053 | nan | 3.29e-05 | 3.29e-05 | nan |
| `zarc` | 3 | 0.0042 | 0.0042 | nan | 2.92e-05 | 2.92e-05 | nan |
| `zarc2` | 3 | 0.0383 | 0.0388 | nan | 3.12e-05 | 3.13e-05 | nan |
| `zarc2_w` | 3 | 0.1106 | 0.1106 | nan | 3.27e-05 | 3.27e-05 | nan |

| metric | ours | impedance.py | impedancefitter |
| --- | --- | --- | --- |
| median recovery (worst parameter) | 0.0055 | 0.0055 | nan |
| median recovery (identifiable parameters) | 0.0055 | - | - |
| median relative RSS | 3.111e-05 | 3.111e-05 | nan |
| median Lin-KK residual RMS | 0.0040 | 0.0040 | nan |
| median seconds per CNLS fit | - | 0.0335 | nan |

- Lin-KK protocol: the dense rows use the same ladder size as `eis-fit`
  (one RC per point, complex fit); the Schönleber criterion runs natively
  in ours too (median M = 9.5, median mu = 0.7781 against impedance.py's
  M = 9.5, mu = 0.7799);
  impedancefitter's Schönleber run uses median M = nan and mu = nan.
- DRT: pyDRTtools peaks vs the `eis-fit` peaks: median (over our peaks)
  relative distance to the nearest pyDRTtools peak nan decades over 0
  spectra with both peak sets non-empty; peak-count agreement (equal
  count) 0.0 %.
- Failures: {'impedance': 0, 'impedancefitter': 0, 'pydrttools': 0}.

---

<a id="doc-40"></a>
### 40. `paper/evidence/identifiability_states/README.md`

**Path:** `paper/evidence/identifiability_states/README.md`  
**Size:** 737 bytes · **Lines:** 22 · **SHA-256:** `56f5607e709563d5e43d2ce81d11e3484f9306eda33b2263c60c1cf1a5a489c3`

# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 5956

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2267 |
| `topology_dependent` | 2599 |
| `bound_limited` | 295 |
| `not_identifiable` | 795 |

Spectra with at least one topology-dependent parameter: **146/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here. The campaign uses the raw
AICc order after certification and canonical deduplication, before the
parsimony policy.

---

<a id="doc-41"></a>
### 41. `paper/evidence/internal_baselines/refit/summary.md`

**Path:** `paper/evidence/internal_baselines/refit/summary.md`  
**Size:** 2306 bytes · **Lines:** 24 · **SHA-256:** `144a854508ebe8f4de7e2a688b443c75fb39bdd35c098121e4a5c1af9771b6e3`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 50.0 % (10/20) | 75.5 | 21 | 20.0 % (4/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 56.5 | 18 | 50.0 % (10/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 85.0 % (17/20) | 0.0 % (0/20) | 0.0 % (0/20) | 72 | 19.5 | 52.9 % (9/17) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 70.0 % (14/20) | 1590 | 21 | 45.0 % (9/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1374 | 18 | 25.0 % (5/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 5.0 % (1/20) | 15.0 % (3/20) | 1712 | 19.5 | 55.0 % (11/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 65.0 % (13/20) | 2384 | 24 | 35.0 % (7/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1957 | 26 | 25.0 % (5/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2546 | 24.5 | 50.0 % (10/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 60.0 % (12/20) | 2553 | 23 | 45.0 % (9/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1936 | 26 | 25.0 % (5/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2791 | 24 | 50.0 % (10/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 65.0 % (13/20) | 2406 | 24 | 35.0 % (7/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2026 | 26 | 25.0 % (5/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2563 | 24.5 | 50.0 % (10/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-42"></a>
### 42. `paper/evidence/internal_baselines/refit_holdout/summary.md`

**Path:** `paper/evidence/internal_baselines/refit_holdout/summary.md`  
**Size:** 856 bytes · **Lines:** 12 · **SHA-256:** `09a521e6195a2f40048b1b87a878762924d39c85e8fbe36ae7bdce43740be6a0`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 92.5 % (74/80) | 3.8 % (3/80) | 3.8 % (3/80) | 68.5 | 20 | 41.9 % (31/74) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 7.5 % (6/80) | 12.5 % (10/80) | 1992 | 20 | 41.2 % (33/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 16.2 % (13/80) | 20.0 % (16/80) | 2680 | 24 | 38.8 % (31/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-43"></a>
### 43. `paper/evidence/negative/README.md`

**Path:** `paper/evidence/negative/README.md`  
**Size:** 1423 bytes · **Lines:** 24 · **SHA-256:** `c2b2155ce72929217b4332561567ca88c2ca835bf7f0a387a5526c1eae0f9585`

# Negative and sensitivity evidence

This directory holds the aggregate summaries behind the negative decisions in
Table 5 of the manuscript. The per-spectrum trees are regenerated from
`datasets/`; these files are the frozen aggregate record.

| directory | proposal | key result |
| --- | --- | --- |
| `calibration/` | calibrated probabilistic intervals | no level stayed inside the ±5-point band on both split schemes |
| `abstention/` | universal abstention | cross-bank transfer failed |
| `topology_calibration/` | calibrated topology probability | ECE 0.055-0.078 > 0.05 |
| `adaptive_budget/` | adaptive start budget | best post-hoc policy 88.5 % at 0.86x cost; rejected |
| `drt_alternatives/` | alternative DRT solvers | none promoted |
| `drt_methods/` | DRT solver family | none promoted |
| `drt_selectors/` | DRT regularization selector | none promoted |
| `risk_coverage/` | risk-coverage scores | no score dominates the baseline |
| `integrated/` | integrated 300-spectrum matrix | no candidate dominates the baseline |
| `policy/` | predictive tie-break | no policy dominates |
| `topology_bootstrap/` | topology bootstrap | descriptive, not a selector |

The optimizer pilot is in `paper/evidence/optimizer_pilot/`. The external
controls are in `paper/evidence/autoeis_native_147/`,
`paper/evidence/harmonized_150/`, `paper/evidence/pyimpspec_same_topology/` and
`paper/evidence/equation_equivalence/`.

---

<a id="doc-44"></a>
### 44. `paper/evidence/negative/abstention/README.md`

**Path:** `paper/evidence/negative/abstention/README.md`  
**Size:** 1853 bytes · **Lines:** 40 · **SHA-256:** `f210db757a5ee7b312c8280659187833d54416fed89dd92497bea250ea26a6d8`

# Scale-free abstention scores across banks

| bank | spectra | accuracy | baseline risk | median RMSE |
| --- | ---: | ---: | ---: | ---: |
| batterydev500 | 279 | 28.7 % | 71.3 % | 9.045e-05 |
| frozen500 | 300 | 53.7 % | 46.3 % | 0.006098 |
| corrosion-bayesian-sets | 157 | 8.3 % | 91.7 % | 0.09757 |

## AURC by score

| bank | rmse | ratio_best | ratio_median | spread_rel | margin_rel | advantage_rel |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| batterydev500 | 0.4812 | 0.6021 | 0.4596 | 0.6882 | 0.4596 | 0.4596 |
| frozen500 | 0.4026 | 0.4594 | 0.5529 | 0.3000 | 0.5529 | 0.5533 |
| corrosion-bayesian-sets | 0.7912 | 0.7910 | 0.8044 | 0.8728 | 0.8044 | 0.8044 |

## BatteryDEV threshold transferred at 50 % target

| target bank | score | coverage | risk | baseline |
| --- | --- | ---: | ---: | ---: |
| frozen500 | rmse | 0.0 % | NA | 46.3 % |
| frozen500 | ratio_best | 49.0 % | 55.8 % | 46.3 % |
| frozen500 | ratio_median | 10.3 % | 64.5 % | 46.3 % |
| frozen500 | spread_rel | 68.0 % | 44.1 % | 46.3 % |
| frozen500 | margin_rel | 10.3 % | 64.5 % | 46.3 % |
| frozen500 | advantage_rel | 10.3 % | 64.5 % | 46.3 % |
| corrosion-bayesian-sets | rmse | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | ratio_best | 36.9 % | 87.9 % | 91.7 % |
| corrosion-bayesian-sets | ratio_median | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | spread_rel | 97.5 % | 91.5 % | 91.7 % |
| corrosion-bayesian-sets | margin_rel | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | advantage_rel | 0.0 % | NA | 91.7 % |

## Reading

- A transferable score must keep a useful risk–coverage curve on every
  bank with a single threshold rule.
- `ratio_*` and `margin_rel` remove the absolute RMSE scale but not the
  bank-specific relation between fit quality and topology correctness.
- No threshold is frozen; this is a diagnostic comparison.

---

<a id="doc-45"></a>
### 45. `paper/evidence/negative/adaptive_budget/README.md`

**Path:** `paper/evidence/negative/adaptive_budget/README.md`  
**Size:** 1510 bytes · **Lines:** 23 · **SHA-256:** `a83d865efed5483bd2f30d3d7b37f75505802b534705c94905e605defc23616c`

# Adaptive multistart-budget — post-hoc replay

The provisional rule is replayed on the stored 50 × 20 × 4 grid. The
reference is the 1 024-start selection of the same spectrum and seed.
This is a design simulation, not prospective validation.

| policy | agreement | changed Top-1 | mean starts | cost vs 1 024 | chosen budgets |
| --- | ---: | ---: | ---: | ---: | --- |
| always-1024 | 100.0 % | 0.0 % | 1024 | 1.00× | 1024:1000 |
| start-128-margin-6-ident-direct1024 | 88.5 % | 11.5 % | 886 | 0.86× | 1024:740, 128:260 |
| start-128-margin-4-ident-direct1024 | 88.3 % | 11.7 % | 870 | 0.85× | 1024:725, 128:275 |
| start-128-margin-6-ident | 87.4 % | 12.6 % | 1204 | 1.18× | 1024:681, 128:260, 512:59 |
| start-128-margin-4-ident | 87.2 % | 12.8 % | 1180 | 1.15× | 1024:665, 128:275, 512:60 |
| start-128-margin-2-ident-direct1024 | 86.4 % | 13.6 % | 758 | 0.74× | 1024:615, 128:385 |
| always-512 | 86.0 % | 14.0 % | 512 | 0.50× | 512:1000 |
| start-128-margin-2-ident | 85.2 % | 14.8 % | 1004 | 0.98× | 1024:548, 128:385, 512:67 |
| start-32-margin-6-ident-direct1024 | 79.4 % | 20.6 % | 717 | 0.70× | 1024:669, 32:331 |
| start-128-margin-6-direct1024 | 79.3 % | 20.7 % | 722 | 0.70× | 1024:580, 128:420 |
| start-128-margin-4-direct1024 | 78.9 % | 21.1 % | 684 | 0.67× | 1024:543, 128:457 |
| start-32-margin-4-ident-direct1024 | 78.9 % | 21.1 % | 706 | 0.69× | 1024:658, 32:342 |

The best rows are the candidates for a future prospective validation;
none is promoted by this replay.

---

<a id="doc-46"></a>
### 46. `paper/evidence/negative/calibration/README.md`

**Path:** `paper/evidence/negative/calibration/README.md`  
**Size:** 1193 bytes · **Lines:** 27 · **SHA-256:** `49444b02be5063c842747cf7a2b8eadbede9881ce3e2f8cf8456b97295ee35a0`

# Domain abstention calibration registry

**Status:** candidate entries only; no operating point is active  
**Protocol:** `docs/DOMAIN_ABSTENTION_PROTOCOL.md`  
**Registry:** `registry.json`

This registry is an audit artifact. The engine does not read it and no
threshold is enabled in production.

## Candidates

| domain | score | coverage | risk | baseline | status |
| --- | --- | ---: | ---: | ---: | --- |
| batterydev500 | ratio_median | 56.1 % | 55.1 % | 70.5 % | candidate |
| batterydev-independent | ratio_median | 66.8 % | **27.0 %** | 46.6 % | candidate |
| frozen500 | spread_rel | 0.0 % | — | 46.3 % | rejected |
| corrosion-bayesian-sets | ratio_best | 36.9 % | 87.9 % | 91.7 % | rejected |

The independent BatteryDEV set is disjoint from the 504 `batterydev500` ids
(drawn from the remaining `batterydev-all` spectra; the 300 ids are the first
300 such rows). The risk reduction is 19.6 percentage points at two thirds
coverage **within the domain**; the cross-domain transfer remains negative.

## Activation rule

An entry becomes `active` only after an independent reproduction of the same
domain with the threshold frozen beforehand. Until then `calibrated = false`.

---

<a id="doc-47"></a>
### 47. `paper/evidence/negative/drt_alternatives/README.md`

**Path:** `paper/evidence/negative/drt_alternatives/README.md`  
**Size:** 1241 bytes · **Lines:** 27 · **SHA-256:** `77f8faa9c4dca3d5cef6d85a391c49385632016a8a46e5f33aab4e88eda3349f`

# DRT alternatives — audit

**Sample:** 100 design spectra; **successful:** 100; **DRT-resolvable reference:** 80

The production solvers remain TR-NNLS (primary) and TR-RBF (audit).
The three methods below are independent audit implementations; they are
not production selectors and no threshold is calibrated on them. The
table uses the DRT-resolvable subset: at least one reference peak and
reference residual ≤ 0.05.

| method | spectra | median peaks | median Jaccard vs TR-NNLS | dominant ≤0.5 decades | median residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| `bht` | 80 | 3.0 | 0.400 | 30/69 | 5.289e-03 |
| `loewner` | 80 | 1.0 | 0.333 | 47/71 | 1.274e-01 |
| `mrq` | 80 | 1.0 | 0.500 | 37/77 | 4.846e-02 |

## Reading

- `bht` selects the Tikhonov strength with a BIC evidence
  approximation; it shares the grid with TR-NNLS.
- `loewner` removes the high-frequency resistance, builds the
  Loewner matrix from interleaved samples and turns its stable poles
  into Gaussian relaxation peaks.
- `mrq` fits 1–3 series RQ elements with a deterministic
  Levenberg-Marquardt loop and evaluates their analytic DRT.
- Agreement with TR-NNLS is descriptive. The audit does not claim
  that any method is the physical truth.

---

<a id="doc-48"></a>
### 48. `paper/evidence/negative/drt_methods/README.md`

**Path:** `paper/evidence/negative/drt_methods/README.md`  
**Size:** 569 bytes · **Lines:** 15 · **SHA-256:** `420b5825f56fb250c1867723a90f2fb0860c9523aef51f67fdff3354ac3bad34`

# DRT method comparison — TR-NNLS vs TR-RBF

**Sample:** 100 design spectra; **successful:** 200/200

| metric | value |
| --- | ---: |
| median peaks, TR-NNLS / TR-RBF | 1.0 / 1.0 |
| median peak-set Jaccard | 0.500 |
| dominant peak within 0.5 decades | 51/75 |
| median dominant distance (decades) | 0.137 |
| median relative polarization-resistance difference | 0.143 |
| median DRT residual, TR-NNLS / TR-RBF | 7.444e-03 / 9.979e-03 |

The comparison is descriptive: neither solver is treated as the
physical truth, and the DRT remains auxiliary/audit evidence.

---

<a id="doc-49"></a>
### 49. `paper/evidence/negative/drt_selectors/README.md`

**Path:** `paper/evidence/negative/drt_selectors/README.md`  
**Size:** 787 bytes · **Lines:** 17 · **SHA-256:** `53be29eb16a6e7a578261a3540b8b40992b982d62fc61f07b7eb802d2b160e23`

# DRT regularization selectors

**Sample:** 100 design spectra; **successful:** 100

The grid solver is shared; only the Tikhonov-strength selector changes.
L-curve is the production reference and the comparison is descriptive.

| selector | median peaks | median Jaccard | dominant ≤0.5 decades | median residual | median λ |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lcurve` | 3.0 | 1.000 | 91/91 | 2.206e-02 | 1.000e-03 |
| `gcv` | 5.0 | 0.600 | 78/90 | 9.787e-03 | 1.000e-06 |
| `mgcv` | 5.0 | 0.600 | 77/90 | 9.787e-03 | 1.000e-06 |
| `loo` | 4.0 | 0.625 | 78/90 | 1.123e-02 | 1.000e-06 |

`mgcv` uses the modified-GCV denominator `(n - 1.5·df)²`.
`loo` is the exact leave-one-out score of the linear smoother.
No selector is promoted: the production path remains L-curve.

---

<a id="doc-50"></a>
### 50. `paper/evidence/negative/integrated/README.md`

**Path:** `paper/evidence/negative/integrated/README.md`  
**Size:** 2315 bytes · **Lines:** 56 · **SHA-256:** `268a71468ce733add58d0df21a6a06a73dbc344aaf82bf5443ad86007250a457`

# Integrated V2 decision matrix

**Campaign:** `dev-20261027-integrated-matrix-001`  
**Sample:** 300 design spectra; 112 labelled;
300 with train-only prediction; 100 with DRT.

## Policy comparison (11 seeds)

| policy | canonical stable | changes | median complexity | diffusion | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: |
| production AICc w8 | 159/300 | 0.000 | 9.0 | 0.313 | 0.491 |
| BIC w8 | 172/300 | 0.096 | 9.0 | 0.298 | 0.515 |

The change rate is the fraction of runs whose selected circuit differs from
the stored production selection.

## Stability–prediction

- Top-1 accuracy: 0.536; Top-5 recall: 0.786.
- Quadrants: stable top-1/stable Top-5 32;
  stable top-1/unstable Top-5 127;
  unstable top-1/stable Top-5 8;
  unstable both 133.
- Spearman canonical stability vs prediction error: 0.17819332411154049.
- Spearman Top-5 Jaccard vs prediction spread: 0.2062221308027751.

## Diffusion and low-frequency prediction

| diffusion in selected model | spectra | median low-tail error |
| --- | ---: | ---: |
| False | 257 | 1.807e-02 |
| True | 43 | 1.514e-02 |

## Answers supported by the data

1. Top-5 stability does not imply prediction stability; the rank correlation
   is weak (0.18) and the unstable-both group has the **lowest** median
   prediction error (2.38e-3 vs 6.70e-3 for stable-stable). Stability is not a
   proxy for prediction quality.
2. BIC improves canonical stability by 4.3 points on this design sample
   (57.3 % vs 53.0 %), with the same median complexity, slightly lower
   diffusion and higher identifiability. The external confirmation still ties
   on held-out and prediction, so this is not a replacement gate.
3. Diffusion-containing models show a small low-tail advantage
   (1.51e-2 vs 1.81e-2), not a penalty; the group has 43 spectra and the
   comparison is descriptive.
4. The peak count/DRT and the external topology questions need the external
   and held-out tracks; they are not answered here.
5. Risk–coverage (separate campaign) shows no single stability score
   calibrates both topology and prediction.

## Limits

The matrix is design evidence. Identifiability is not joined because the
150-spectrum campaign uses the external sample, disjoint from the design
sample. The external comparison is not joined for the same reason.

---

<a id="doc-51"></a>
### 51. `paper/evidence/negative/risk_coverage/README.md`

**Path:** `paper/evidence/negative/risk_coverage/README.md`  
**Size:** 1059 bytes · **Lines:** 24 · **SHA-256:** `1a825724be8540ddeb410e6dd09e470cf56c7f1560c121e9d9e383228eed5b85`

# Risk–coverage curves

- Spectra: 300
- Labelled (topology target): 112
- With train-only prediction: 300

Baseline top-1 error: **46.4 %**; baseline bad-prediction rate: **24.7 %**.

| score | AURC top-1 | AURC prediction | risk top-1 @80 % | risk prediction @80 % |
| --- | ---: | ---: | ---: | ---: |
| modal_frequency | 0.347 | 0.268 | 0.400 | 0.246 |
| modal_margin | 0.349 | 0.267 | 0.400 | 0.246 |
| top5_jaccard | 0.544 | 0.253 | 0.467 | 0.208 |
| certified_fraction | 0.392 | 0.247 | 0.400 | 0.237 |
| neg_entropy | 0.605 | 0.213 | 0.456 | 0.204 |
| neg_class_diversity | 0.599 | 0.171 | 0.467 | 0.212 |
| neg_prediction_spread | 0.374 | 0.372 | 0.422 | 0.300 |

The curves are computed on the design sample only. No threshold was
selected on the external confirmation sample. Risk is the error rate
among the accepted spectra; prediction risk uses a 1e-2 relative-RMSE
threshold. AURC is the area under the risk–coverage curve; lower is
better. If a score's AURC is not below the baseline risk, the score
does not support selective prediction.

---

<a id="doc-52"></a>
### 52. `paper/evidence/negative/topology_bootstrap/README.md`

**Path:** `paper/evidence/negative/topology_bootstrap/README.md`  
**Size:** 730 bytes · **Lines:** 21 · **SHA-256:** `6214edb0517f6f0498d212c23ebe728fee4035b95ef951cbae09986391e93b3e`

# Topology-switching bootstrap on the stored Top-5

**Spectra:** 100  
**Samples per spectrum:** 100  
**Reference:** stored top-1  
**Samples succeeded:** 9192/10000

| metric | value |
| --- | ---: |
| median top-1 winner fraction | 0.900 |
| mean top-1 winner fraction | 0.783 |
| top-1 is the modal winner | 89/100 |
| top-1 fraction ≥ 0.5 | 89/100 |
| top-1 fraction ≥ 0.8 | 67/100 |
| median top-1 fraction, 20-seed stable | 0.9 |
| median top-1 fraction, 20-seed unstable | 0.89 |

The bootstrap resamples the stored top-1 residuals and refits the
five stored candidates once per replica. The winner fractions are
descriptive: they are not a calibrated probability and do not cover
topologies outside the stored Top-5.

---

<a id="doc-53"></a>
### 53. `paper/evidence/negative/topology_calibration/README.md`

**Path:** `paper/evidence/negative/topology_calibration/README.md`  
**Size:** 1110 bytes · **Lines:** 31 · **SHA-256:** `7a118bcaaa063541898f2b1a05716e2833586a494b395c13499dff6f07b5e3a7`

# Topology-bootstrap calibration audit

**Sample:** 192 synthetic spectra; **calibration / confirmation:** 96 / 96

The map is isotonic regression from the stored top-1 winner fraction to
the probability that the stored top-1 is canonically correct. The
confirmation spectra are disjoint and never enter the fit.

| metric | raw fraction | isotonic map | linear map |
| --- | ---: | ---: | ---: |
| Brier | 0.1025 | 0.1033 | 0.0948 |
| log loss | 0.4514 | 0.4486 | 0.3216 |
| ECE | 0.0776 | 0.0614 | 0.0554 |
| observed rate | 0.844 | 0.844 | 0.844 |

Base-rate Brier on confirmation: **0.1319**.
Adopted: **False** (ECE ≤ 0.05 and Brier below the base rate).
Linear map: p = 0.3352 + 0.6301 × fraction.

## Reliability (isotonic)

| bin | n | predicted | observed |
| --- | ---: | ---: | ---: |
| 0.0-0.2 | 3 | 0.000 | 0.333 |
| 0.4-0.6 | 7 | 0.500 | 0.429 |
| 0.6-0.8 | 5 | 0.750 | 0.400 |
| 0.8-1.0 | 81 | 0.893 | 0.926 |

The bootstrap fractions remain conditioned on the stored Top-5 and do
not cover topologies outside it. If the map is not adopted, the
fraction stays a descriptive trust diagnostic.

---

<a id="doc-54"></a>
### 54. `paper/evidence/parsimony/README.md`

**Path:** `paper/evidence/parsimony/README.md`  
**Size:** 1303 bytes · **Lines:** 27 · **SHA-256:** `5d9f4dc235c1c2249259066ef2f8fe8d1f78e5619cce0181a740d5ed86c8e4fa`

# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 377 | 59.6 % | 61.9 % | 39.1 % | 58.9 % | 53.6 % |
| aicc-w8-d0-l1 | 398 | 59.2 % | 62.0 % | 39.0 % | 59.8 % | 53.4 % |
| aicc-w8-d1-l0 | 0 | 58.4 % | 60.5 % | 35.3 % | 59.0 % | 49.5 % |
| aicc-w8-d1-l1 | 24 | 58.0 % | 60.6 % | 35.3 % | 59.8 % | 49.4 % |
| bic-w8-d0-l0 | 526 | 60.4 % | 62.6 % | 39.9 % | 58.9 % | 55.5 % |
| bic-w8-d0-l1 | 523 | 60.1 % | 62.7 % | 39.9 % | 59.2 % | 55.5 % |
| bic-w8-d1-l0 | 308 | 60.2 % | 62.5 % | 35.3 % | 58.9 % | 52.6 % |
| bic-w8-d1-l1 | 305 | 59.9 % | 62.5 % | 35.3 % | 59.2 % | 52.6 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.

---

<a id="doc-55"></a>
### 55. `paper/evidence/reevaluation/README.md`

**Path:** `paper/evidence/reevaluation/README.md`  
**Size:** 1596 bytes · **Lines:** 35 · **SHA-256:** `b171e9f2bd1d58ee68313325135615ed12f211858ea8b9d750ecb2f6a05d4ff5`

# Re-evaluation without refit

This folder is the C layer of the roadmap.

| file | content | operation |
| --- | --- | --- |
| `outcomes.csv` | one row per stored report, C1 schema (regenerable, untracked) | read |
| `summary.json` | counts and rates by bank and split | recompute |
| `certified_references.json` | A/B/C certified-reference sensitivity | recompute |
| `thresholds/` | RMSE floor, AICc window, indistinguishability | recompute/rerank |
| `fit_diagnostics/` | one sidecar per selected fit (regenerable) | read |

The script is `scripts/evaluation/run.py`; the schema is tested by
`scripts/tests/test_evaluation.py` (11 minimum cases). No stored decision is
changed.

## The key denominators

- Development: 2 969 reports, 2 928 answered, 1 308 label-eligible answered.
- Held-out: 80 reports, 80 answered, 80 label-eligible answered.
- External unlabeled: 636 reports, 626 answered, 0 label-eligible.
- Pooled outcomes: 3 685 reports, 3 634 answered.

The full counts and the Wilson intervals are in `summary.json`. The
certified-reference breakdown for the held-out BatteryDEV case is
`batterydev-all`: 80 total, 12 certified references, 68 uncertified,
16 positive certified relations, 62 inconclusive.

## Why a certified reference changes the headline

The historical rule counts any stored dominance flag, even when the reference
fit is `converged: false`. On the held-out front 66 of 71 dominance rows are
in that state. The certified analysis removes them from the numerator and
classifies them as inconclusive. The engine's answers do not change; the
evidence claim does.

---

<a id="doc-56"></a>
### 56. `paper/evidence/reevaluation/certified_references.md`

**Path:** `paper/evidence/reevaluation/certified_references.md`  
**Size:** 1377 bytes · **Lines:** 19 · **SHA-256:** `462ef7640537e84491156d79dd0859e80d4c9834cf5cc94045f0ac7e199bd280`

# Certified-reference reanalysis (C2)

| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| `batterydev-all` | 80 | 12 | 16 | 95.0 % (76/80) | 20.0 % (16/80) | 88.9 % (16/18) | 62 |
| `batterydev500` | 498 | 231 | 246 | 94.0 % (474/504) | 49.4 % (246/498) | 92.1 % (246/267) | 231 |
| `corrosion-bayesian-sets` | 298 | 259 | 266 | 95.7 % (287/300) | 89.3 % (266/298) | 95.3 % (266/279) | 19 |
| `frozen500` | 512 | 506 | 502 | 98.4 % (504/512) | 98.0 % (502/512) | 98.4 % (502/510) | 2 |
| `galeotti-lipo` | 549 | 547 | 460 | 98.7 % (542/549) | 83.8 % (460/549) | 98.5 % (460/467) | 82 |
| `leonardi-18650q` | 500 | 470 | 396 | 95.6 % (478/500) | 79.2 % (396/500) | 94.7 % (396/418) | 82 |
| `nrel-capacity-eis` | 399 | 242 | 295 | 98.0 % (394/402) | 73.9 % (295/399) | 97.4 % (295/303) | 96 |
| `single-dispersion` | 172 | 159 | 99 | 95.5 % (193/202) | 57.6 % (99/172) | 100.0 % (99/99) | 73 |

A is the historical rule and reproduces the published per-bank
number. B is the primary analysis: an uncertified reference is not
evidence and counts as a failure. C is conditional on the comparison
being conclusive; it must never be quoted without the inconclusive
count. The certified classes are the exclusive partition inside the
certified subset.

---

<a id="doc-57"></a>
### 57. `paper/evidence/reevaluation/thresholds/README.md`

**Path:** `paper/evidence/reevaluation/thresholds/README.md`  
**Size:** 4196 bytes · **Lines:** 85 · **SHA-256:** `8612fd32b344955d660a046cfb1560e519de1f55372d30209e969c54127ea918`

# D2–D4 — threshold and rule sensitivity

All three analyses read the stored per-spectrum reports. The RMSE floor and
the AICc window are re-evaluated from stored relative RMSE, ΔAICc and
parameter counts. The AICc-window analysis re-ranks stored candidates
(`rerank: true`); nothing is refitted.

## D2 — indistinguishability

The historical rule is `max |Z1 - Z2| <= selected_RMSE`. It compares a
maximum with a root-mean-square and has no noise model. Against the **next
distinct topology** in the same report it declares equivalence on:

| split | historical max <= selected RMS | RMS relative <= 1 % | <= 2 % | <= 5 % |
| --- | --- | --- | --- | --- |
| development | 53.1 % (1 556/2 928) | 87.0 % (2 547/2 928) | 92.2 % (2 701/2 928) | 97.0 % (2 839/2 928) |
| internal held-out | 1.2 % (1/80) | 85.0 % (68/80) | 88.8 % (71/80) | 95.0 % (76/80) |
| external unlabeled | 77.3 % (484/626) | 90.7 % (568/626) | 95.2 % (596/626) | 98.9 % (619/626) |

The spread between the historical rule and a homogeneous RMS rule is the
point: the historical rule is not an equivalence test, it is a very strict
maximum rule whose verdict depends on the selected fit's own residual. A
5 % RMS tolerance is too loose to be a scientific equivalence claim; 1 % is
plausible but was not pre-specified. The manuscript therefore keeps the
historical rule as **sensitivity C** and does not use it as the primary
response-equivalence metric. The predictive alternative is measured in the
frequency-holdout experiment (Group I); a tau is selected only from the
training/development side, never from the held-out result.

The noise-normalized alternative (`max relative difference <= c * noise`)
is in `indistinguishability.json`; it depends on the QC noise estimate,
which is available for most spectra but is itself an estimate.

## D3 — RMSE floor

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc, with the noise allowance set to zero. The identity and equivalence
clauses do not depend on the floor.

| floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 80.2 % | 67.3 % | 96.2 % | 20.0 % |
| 0.01 | 88.4 % | 73.0 % | 96.2 % | 20.0 % |
| 0.02 | 89.8 % | 73.6 % | 96.2 % | 20.0 % |
| 0.03 | 93.3 % | 76.1 % | 97.5 % | 20.0 % |
| 0.05 | 95.7 % | 76.9 % | 97.5 % | 20.0 % |
| 0.075 | 96.3 % | 77.2 % | 97.5 % | 20.0 % |
| **0.1** | **97.2 %** | **77.3 %** | **97.5 %** | **20.0 %** |
| 0.15 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |
| 0.2 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |

The shipped 0.1 floor is at the start of a plateau, not a cliff. It is an
operational threshold, not a calibrated noise level. The held-out collapse
is not caused by the floor: the certified rate is flat at 20.0 % across the
whole range.

## D4 — parsimony window

Re-ranking the stored candidates with the engine's cascade, including the
diffusion protection:

| window | development same top-1 | canonical label | class | held-out same top-1 | canonical label |
| ---: | --- | --- | --- | --- | --- |
| 0 | 87.8 % | 49.3 % | 52.8 % | 97.5 % | 16.2 % |
| 2 | 91.8 % | 54.4 % | 57.0 % | 97.5 % | 16.2 % |
| 4 | 94.7 % | 56.3 % | 58.7 % | 98.8 % | 16.2 % |
| 6 | 97.4 % | 57.3 % | 59.4 % | 98.8 % | 16.2 % |
| **8** | **100.0 %** | **58.4 %** | **60.5 %** | **100.0 %** | **16.2 %** |
| 10 | 98.1 % | 58.9 % | 60.7 % | 100.0 % | 16.2 % |
| 16 | 91.4 % | 59.0 % | 60.8 % | 100.0 % | 16.2 % |

The window-8 row reproduces the stored selection exactly (100 % same
top-1); that is a consistency check, not evidence that 8 is optimal. Above
8 the canonical label rate rises by less than one percentage point while
the selection changes more; below 8 the label rate falls and the complexity
is unchanged. The 8 is a development policy choice and is reported as such.
The diffusion-protected window is the only variant in which the held-out
top-1 never falls.

## What the paper reports

- D2: historical rule only as a sensitivity; RMS curve shown; no tau
  selected from the held-out set.
- D3: 0.1 floor with the full curve; the certified result is flat.
- D4: window 8 with the full curve; no claim of optimality.

---

<a id="doc-58"></a>
### 58. `paper/evidence/reevaluation/thresholds/parsimony.md`

**Path:** `paper/evidence/reevaluation/thresholds/parsimony.md`  
**Size:** 2131 bytes · **Lines:** 22 · **SHA-256:** `2b7da56bbfe1768df6678a87f5915c6d4dd8aaf7ce5b01f6535c11bc9fefa364`

# D4 — Parsimony-window sensitivity

| window | split | same top-1 | canonical label | class | median parameters | diffusion | identifiable |
| ---: | --- | --- | --- | --- | ---: | --- | --- |
| 0.0 | development | 87.8 % (2572/2928) | 49.3 % (645/1308) | 52.8 % (690/1308) | 9.0 | 35.3 % (1035/2928) | 44.9 % (1315/2928) |
| 0.0 | internal_held_out | 97.5 % (78/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 2.0 | development | 91.8 % (2687/2928) | 54.4 % (712/1308) | 57.0 % (745/1308) | 9.0 | 35.3 % (1035/2928) | 47.2 % (1383/2928) |
| 2.0 | internal_held_out | 97.5 % (78/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 4.0 | development | 94.7 % (2774/2928) | 56.3 % (737/1308) | 58.7 % (768/1308) | 9.0 | 35.3 % (1035/2928) | 47.9 % (1403/2928) |
| 4.0 | internal_held_out | 98.8 % (79/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 6.0 | development | 97.4 % (2852/2928) | 57.3 % (749/1308) | 59.4 % (777/1308) | 9.0 | 35.3 % (1035/2928) | 48.7 % (1427/2928) |
| 6.0 | internal_held_out | 98.8 % (79/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 8.0 | development | 100.0 % (2928/2928) | 58.4 % (764/1308) | 60.5 % (791/1308) | 9.0 | 35.3 % (1035/2928) | 49.5 % (1449/2928) |
| 8.0 | internal_held_out | 100.0 % (80/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 10.0 | development | 98.1 % (2872/2928) | 58.9 % (770/1308) | 60.7 % (794/1308) | 9.0 | 35.3 % (1035/2928) | 49.9 % (1460/2928) |
| 10.0 | internal_held_out | 100.0 % (80/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |
| 16.0 | development | 91.4 % (2676/2928) | 59.0 % (772/1308) | 60.8 % (795/1308) | 9.0 | 35.3 % (1035/2928) | 51.5 % (1508/2928) |
| 16.0 | internal_held_out | 100.0 % (80/80) | 16.2 % (13/80) | 20.0 % (16/80) | 9.0 | 5.0 % (4/80) | 61.3 % (49/80) |

The re-rank uses the stored AICc and parameter counts. The diffusion
protection forbids promoting a candidate with fewer diffusion elements
than the AICc leader, following the shipped rule.

---

<a id="doc-59"></a>
### 59. `paper/evidence/reevaluation/thresholds/rmse_floor.md`

**Path:** `paper/evidence/reevaluation/thresholds/rmse_floor.md`  
**Size:** 1473 bytes · **Lines:** 27 · **SHA-256:** `9dfa9b5d288c1763c850a9cc890a22f9c4531dd5c57717cafb041a82786553c5`

# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 80.2 % (2348/2928) | 67.3 % (1970/2928) |
| 0.005 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.01 | development | 88.4 % (2587/2928) | 73.0 % (2137/2928) |
| 0.01 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.02 | development | 89.8 % (2628/2928) | 73.6 % (2154/2928) |
| 0.02 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.03 | development | 93.3 % (2732/2928) | 76.1 % (2227/2928) |
| 0.03 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.05 | development | 95.7 % (2803/2928) | 76.9 % (2253/2928) |
| 0.05 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.075 | development | 96.3 % (2821/2928) | 77.2 % (2261/2928) |
| 0.075 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.1 | development | 97.2 % (2847/2928) | 77.3 % (2264/2928) |
| 0.1 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.15 | development | 97.3 % (2849/2928) | 77.3 % (2264/2928) |
| 0.15 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.2 | development | 97.3 % (2849/2928) | 77.3 % (2264/2928) |
| 0.2 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.

---

<a id="doc-60"></a>
### 60. `paper/evidence/robustness/candidates/README.md`

**Path:** `paper/evidence/robustness/candidates/README.md`  
**Size:** 672 bytes · **Lines:** 20 · **SHA-256:** `10440a738fc2049f2b205a079233bf4a7619a3f106fad21dcad0196b8ca08474`

# Candidate-set stability and aliases

> Generated by `scripts/evaluation/candidate_audit.py` from the
> 100 × 11 seed campaign. The canonical spelling is the evaluation
> canonicalizer, not a new circuit AST.

**Spectra:** 100  
**Raw canonical aliases:** 104  
**Spectra where canonicalization raises Jaccard:** 28

| metric | median |
| --- | ---: |
| raw candidate union | 26.0 |
| canonical candidate union | 24.5 |
| raw Jaccard | 1.000 |
| canonical Jaccard | 1.000 |

A non-zero alias count is expected: the generator can emit equivalent
series/parallel spellings. It is not a ranking error. The canonical
Jaccard is the fair overlap of the *models* in the pool.

---

<a id="doc-61"></a>
### 61. `paper/evidence/robustness/jacobian/README.md`

**Path:** `paper/evidence/robustness/jacobian/README.md`  
**Size:** 1884 bytes · **Lines:** 54 · **SHA-256:** `9cc3f66169656b9fe030d4fc296804822bb15fb7ba639625156613872feedea3`

# H3 — Jacobian verification

The audit compares the analytic Jacobian used by the optimizer with a
central-difference approximation. It is a diagnostic test, not a new
optimizer.

## Design

| item | value |
| --- | --- |
| circuits | `R0-p(R1,CPE1)`, two-arc, `...-W1`, inductive two-arc, nested corrosion ECM |
| parameter scales | 0.05, 0.5 and 0.95 of each log-range |
| steps | 1e-4, 1e-5, 1e-6, 1e-7 (relative) |
| entries | 32 472 |
| meaningful entries (`|J| >= 1e-2`) | 9 248 |
| near-zero entries | 23 224 |

Complex-step differentiation is **not applicable**: the residual is a
function of `|Z|` and the real/imaginary decomposition, so it is not an
analytic complex function of the parameter vector. The central difference is
the appropriate reference.

## Result

| statistic | relative error |
| --- | ---: |
| median | 1.60e-9 |
| p95 | 1.55e-7 |
| maximum | 4.86e-4 |

The maximum occurs on the nested corrosion circuit at the middle of its
parameter range and the smallest step; the analytic and numerical entries
agree to four significant figures. The near-zero entries are dominated by
finite-difference round-off and are counted separately, not scored as
relative failures.

## Command

```bash
scripts/mem-guard.sh cargo test -p eis-fit --lib \
    fitting::tests::jacobian_error_distribution -- --nocapture
```

The test asserts `max_rel < 5e-2` on the meaningful entries. The original
single-circuit test (`the_analytic_jacobian_matches_the_finite_difference`)
remains in the suite as the fast regression.

## Why the old test was not enough

The original test used one circuit, one parameter point and one step, and
asserted a maximum relative error below 1e-2. That passes, but it does not
show the distribution over elements, scales or steps. The new test does. It
also makes the near-zero issue explicit instead of hiding it behind a
one-number maximum.

---

<a id="doc-62"></a>
### 62. `paper/evidence/robustness/multistart/summary.md`

**Path:** `paper/evidence/robustness/multistart/summary.md`  
**Size:** 799 bytes · **Lines:** 15 · **SHA-256:** `524f83486a495852b4ff4e0757ac24f363a72622739798fb4cdc6b4f79421cd3`

# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 19 | 5/19 | 8.425e-06 | 1.786 | 6/19 | 90 |
| 32 | 19 | 7/19 | 5.809e-06 | 0.514 | 8/19 | 143 |
| 64 | 19 | 7/19 | 5.329e-06 | 0.2818 | 10/19 | 213 |
| 128 | 20 | 10/20 | 2.475e-06 | 0.08785 | 14/20 | 339 |
| 256 | 20 | 12/20 | 1.828e-06 | 8.711e-05 | 15/20 | 521 |
| 512 | 20 | 16/20 | 1.536e-06 | 5.103e-10 | 18/20 | 910 |
| 1024 | 20 | 20/20 | 8.452e-07 | 0 | 20/20 | 1602 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.

---

<a id="doc-63"></a>
### 63. `paper/evidence/robustness/seeds/README.md`

**Path:** `paper/evidence/robustness/seeds/README.md`  
**Size:** 1232 bytes · **Lines:** 36 · **SHA-256:** `e73c7f6e98011652baf9b22a43aff7fe010e2ebaa46ef3d8daca79abf3a486bf`

# Seed stability and diagnostic consensus

> Generated by `scripts/evaluation/stability_analysis.py` from the
> 100-spectrum × 11-seed campaign. The consensus is diagnostic; it does
> not replace the frozen seed-42 decision.

**Spectra:** 100  
**Runs:** 1100

## Transition causes

| cause | spectra |
| --- | ---: |
| same_class_topology_shift | 4 |
| same_topology_parameter_shift | 10 |
| stable | 25 |
| topology_change | 61 |

## Consensus comparison

| selector | exact vs seed 42 | class vs seed 42 | median relative RMSE | median complexity |
| --- | --- | --- | ---: | ---: |
| modal | 72/100 | 74/100 | 1.204e-06 | 5.0 |
| best_objective | 56/100 | 61/100 | 4.544e-07 | 5.0 |
| median_aicc | 50/100 | 57/100 | 4.831e-07 | 5.0 |
| frequency_prediction | 71/100 | 73/100 | 1.204e-06 | 5.0 |

## Reading

`same_class_topology_shift` means the selection changed to another
spelling or member of the same physical class. `same_topology_parameter_shift`
means the topology was stable but the parameter vector was not. The two
are different failures and are never collapsed into one stability score.

The independent confirmation set is not part of this campaign; the
consensus thresholds are diagnostic until that set exists.

---

<a id="doc-64"></a>
### 64. `paper/evidence/robustness/weighting/README.md`

**Path:** `paper/evidence/robustness/weighting/README.md`  
**Size:** 1583 bytes · **Lines:** 38 · **SHA-256:** `d2e0c8c5697c3cbbb940173a4d99d229faf99e964b7d23df61f390c7cd75fb3e`

# D1 — weighting sensitivity

The shipped weighting is modulus (`1/|Z|`). The screen reruns 30 spectra
(10 per split) with the unweighted complex residual (`--weighting unit`) and
compares the answers.

| quantity | modulus | unit |
| --- | ---: | ---: |
| same top-1 as modulus | 19/30 | - |
| same class as modulus | 19/30 | - |
| median relative RMSE shift | - | +1.77 % relative to modulus |
| median AICc shift | - | -170.6 (not comparable across error models) |
| CPR | 8/20 | 5/20 |

Decision transition matrix (rows modulus, columns unit):

| transition | count |
| --- | ---: |
| Qualified → Qualified | 9 |
| Qualified → Valid | 6 |
| Valid → Valid | 9 |
| Valid → Qualified | 4 |
| Qualified → Rejected | 2 |

The unit weighting is the closest available alternative to a
component-wise relative weighting with a numerical floor; the engine has no
per-component floor variant, and that limitation is stated. A change of
top-1 on 11/30 spectra is a scientific sensitivity, not a bug: the two
objectives answer different error models. The certified CPR moves from 8/20
to 5/20, so the choice of weighting is not neutral for the evidence claim.
The AICc shift is not a like-for-like comparison: the engine's AICc uses the
residual sum of squares of the active weighting, and the absolute RSS scale
changes with the weighting. It is reported only to show the scale change,
not to rank the two objectives.

The paper keeps modulus as the production weighting and reports this screen
as the sensitivity. It does not select the weighting that produces the
higher CPR.

---

<a id="doc-65"></a>
### 65. `paper/evidence/robustness/weighting/summary.md`

**Path:** `paper/evidence/robustness/weighting/summary.md`  
**Size:** 708 bytes · **Lines:** 25 · **SHA-256:** `772b6ae8fb278a97c80a9c1ca0bf49553dda4cf046249435df1be4655882800d`

# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 19/30
- same class: 19/30
- median relative RMSE shift (unit − modulus): 0.017672590744242746
- median AICc shift: -170.5970442192032
- CPR modulus: 8/20
- CPR unit: 5/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 9 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 6 |
| Valid->Qualified | 4 |
| Valid->Valid | 9 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.

---

<a id="doc-66"></a>
### 66. `paper/evidence/split_envelope_design/README.md`

**Path:** `paper/evidence/split_envelope_design/README.md`  
**Size:** 591 bytes · **Lines:** 13 · **SHA-256:** `f7a66d8cd48041da0e3ea32c49e1d89d985004548e24296a467c2908a92b31fc`

# Held-frequency prediction envelope

**Campaign:** `native-top5-envelope`. **Sample:** 300 design spectra, 6 split
schemes, 1,800 runs. **Starts:** 1,024. **Mode:** full.

The envelope is the minimum-to-maximum complex prediction of the
**raw AICc Top-5** models at each held-out frequency. It is a disagreement
envelope, not a calibrated predictive interval. The selected model is fitted on
the training indices only; the test indices never enter candidate generation,
fitting or selection.

`results.csv` is the per-run record; `summary.json` is the aggregate used by
Fig. 4 and Table 6.

---

<a id="doc-67"></a>
### 67. `paper/evidence/stability_100x20_full/README.md`

**Path:** `paper/evidence/stability_100x20_full/README.md`  
**Size:** 1453 bytes · **Lines:** 38 · **SHA-256:** `2ad911eb5970a9859990f9de9823d1c4c91bde71c5c959e331a59e737bcaaae9`

# Critical stability campaign — 100 spectra × 20 seeds

**Sample:** 100 spectra from `lg3500-cathode-eis` (72) and
`zenodo-21700-eis` (28).  
**Seeds:** 20. **Starts per fit:** 1,024. **Runs:** 2,000 evaluated, 0 rejected.  
**Mode:** quick (1,024 starts), no uncertainty.

## Stability

| metric | value |
| --- | ---: |
| production Top-1 stable in all seeds | 35/100 (35.0 %) |
| raw AICc Top-5 stable in all seeds | 14/100 (14.0 %) |
| production Top-5 stable in all seeds | 22/100 (22.0 %) |
| median modal frequency | 0.900 |
| median entropy (nats) | 0.325 |
| mean raw pairwise Jaccard | 0.834 |
| median raw Jaccard | 0.846 |
| mean production pairwise Jaccard | 0.892 |
| median production Jaccard | 0.907 |

`production Top-1` is the selected circuit. `raw Top-5` is the AICc order after
certification and canonical deduplication, before the parsimony policy.
`production Top-5` applies the frozen window-8 parsimony policy.

## Reading

This is a single-bank stress test, not a population estimate. The 300-spectrum,
11-seed, 15-bank design is the population estimate (53.0 % canonical Top-1,
13.3 % raw Top-5); the 100-spectrum `batterydev500` panel is a deliberately
hard-case sample (25/100 exact, 32/100 canonical, 29/100 class, quadrants
22/3/64/11). The three samples are never pooled.

## Limits

- one battery source (two related datasets);
- quick mode (1,024 starts), no uncertainty;
- rejected spectra stay in the denominator.

---

<a id="doc-68"></a>
### 68. `paper/evidence/stability_design/README.md`

**Path:** `paper/evidence/stability_design/README.md`  
**Size:** 610 bytes · **Lines:** 16 · **SHA-256:** `92f113f405c78e53ff4ee82de224aa0c45df180fc80f58feeb3e53eeaae935ad`

# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 144/300 (48.0 %) |
| canonical Top-1 stable | 159/300 (53.0 %) |
| class stable | 156/300 (52.0 %) |
| raw Top-5 set stable | 40/300 (13.3 %) |
| median Top-5 Jaccard | 0.667 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.

---

<a id="doc-69"></a>
### 69. `paper/evidence/stability_replication/README.md`

**Path:** `paper/evidence/stability_replication/README.md`  
**Size:** 413 bytes · **Lines:** 12 · **SHA-256:** `0298d1888d27d04093165c4a1cc5b6cfe5a701bf3b352412d131d02ded952fb2`

# Replication stability — 150 spectra × 11 seeds

**Sample:** 150 spectra, fresh draw of the same 15-bank frame. **Seeds:** 11.
**Runs:** 1,650. **Role:** descriptive replication.

| metric | value |
| --- | ---: |
| raw exact stable | 75/150 (50.0 %) |
| canonical Top-1 stable | 81/150 (54.0 %) |
| class stable | 80/150 (53.3 %) |
| raw Top-5 set stable | 25/150 (16.7 %) |
| median Top-5 Jaccard | 0.667 |

---

<a id="doc-70"></a>
### 70. `paper/evidence/top5_uncertainty_150/README.md`

**Path:** `paper/evidence/top5_uncertainty_150/README.md`  
**Size:** 580 bytes · **Lines:** 14 · **SHA-256:** `f8df8099e78694b2b4927a501fe273f0c9f32c520d937c2697d672279b2e442d`

# Per-model profile/bootstrap — raw AICc Top-5

**Campaign:** `top5-per-model-uncertainty-raw-aicc`. **Spectra:** 150.
**Models:** 750. **Parameters:** 5 956. **Starts:** 128. **Bootstrap:** 20
samples per parameter. **Profile points:** 11.

| quantity | value |
| --- | ---: |
| bootstrap success | 10 602/15 000 (70.7 %) |
| finite profiles | 5 782/5 956 (97.1 %) |

The campaign runs on the raw AICc Top-5 after certification and canonical
deduplication, before the parsimony policy. Seed sensitivity is not measured per
parameter in this 150-spectrum confirmation campaign.

---

<a id="doc-71"></a>
### 71. `paper/figures/final/README.md`

**Path:** `paper/figures/final/README.md`  
**Size:** 1366 bytes · **Lines:** 31 · **SHA-256:** `ffc4e5e4280131ae1e74001d3ef7e4c825d9a79fbc73c4abda5aef861f443eef`

# Figures

> Generated by `scripts/paper/figures.py` from frozen artefacts.
> SVG and PDF are the vector masters; PNG is at least 3 000 px wide.

| file | sha256 |
| --- | --- |
| `fig01_framework.svg` | `ddbfbbe4e47dc3cd…` |
| `fig01_framework.pdf` | `01cdcade3d5b7b2f…` |
| `fig01_framework.png` | `da7e1ecb82a1b5ac…` |
| `fig02_stability.svg` | `9f327208d8023f73…` |
| `fig02_stability.pdf` | `fcd6e54b86d2bdc9…` |
| `fig02_stability.png` | `dfd31adee3e41b90…` |
| `fig03_quadrant.svg` | `8eb8e4ef9dfb535c…` |
| `fig03_quadrant.pdf` | `1ba9061d495b7a9a…` |
| `fig03_quadrant.png` | `b9eb35372afc656d…` |
| `fig04_top5.svg` | `f24da7094c7b6d00…` |
| `fig04_top5.pdf` | `0919532025134c39…` |
| `fig04_top5.png` | `2fa3a03f9a3e44e7…` |
| `fig05_identifiability.svg` | `1719fe6fe4749883…` |
| `fig05_identifiability.pdf` | `00d5341a51abe10c…` |
| `fig05_identifiability.png` | `b58e32bbbaf60ce5…` |
| `fig06_external.svg` | `9cb518c144864f52…` |
| `fig06_external.pdf` | `b5810a689967312f…` |
| `fig06_external.png` | `de0cd60c5f4795ab…` |
| `fig07_drt.svg` | `92dcb65b1cf33ccd…` |
| `fig07_drt.pdf` | `e4946e82a322691f…` |
| `fig07_drt.png` | `9e3955e18d205dac…` |
| `fig08_confirmation.svg` | `203614e1a8c84b46…` |
| `fig08_confirmation.pdf` | `823e331299d7e639…` |
| `fig08_confirmation.png` | `1be242b5a5e9cacb…` |

---

<a id="doc-72"></a>
### 72. `paper/submission/author_contributions.md`

**Path:** `paper/submission/author_contributions.md`  
**Size:** 362 bytes · **Lines:** 8 · **SHA-256:** `191ab0588626593394807ad49dfa9503e130aad510a20d24f259fe1863a760bb`

# Author contributions

**José Iván González** — conceptualization, methodology, software, formal
analysis, data curation, writing (original draft), writing (review and
editing), visualization, project administration.

The template follows the CRediT taxonomy. A second author, if added, must have
their contribution stated explicitly; no ghost authorship.

---

<a id="doc-73"></a>
### 73. `paper/submission/checklist.md`

**Path:** `paper/submission/checklist.md`  
**Size:** 2013 bytes · **Lines:** 45 · **SHA-256:** `4c7a236d8ba9c33b5f5f7f308a2cba626d6d09abe9e54f82f08d75a29374d140`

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
- [ ] ORCID completed by the corresponding author (placeholder; no ORCID invented)
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required (JES/ECS template)

## Preflight

- [x] Headline tokens and registry entries resolve to `paper/results_registry.json`; tables read the frozen evidence.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 16 positive / 62 inconclusive / 2 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS described as executed, not blocked.
- [x] Identifiability limited to the local covariance warning.
- [x] Authors, affiliation and corresponding author added (PI confirmation pending).
- [x] Numeric reference system and dataset citations added; [ ] DOIs checked by a human.
- [x] Single normalized dataset DOI inserted in the manuscript, data availability, datasets README and CITATION.cff.
- [ ] Optional: ask Zenodo support to remove the seven superseded sector records (`corpus/legacy/DELETION-REQUEST.md`).
- [ ] Figures inspected at final resolution.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- Independent stability confirmation.
- External review and reproduction.
- Expert panel.

---

<a id="doc-74"></a>
### 74. `paper/submission/code_availability.md`

**Path:** `paper/submission/code_availability.md`  
**Size:** 599 bytes · **Lines:** 11 · **SHA-256:** `39b9e32be2b1b98a6f162c2af86e514dc421c0dcd369b438431fd036ad7af83a`

# Code availability

The Rust engine, the schemas, the paper scripts and the evaluation layer are in
the repository `https://github.com/jigonzalez930209/eis-infer`. The
repository is private during review and becomes public with the library
release; reviewers can request access. The reproduction capsule is
`reproduction/`; the smoke test is `make smoke`.
The exact evaluated inputs, labels and manifests are in `datasets/`. The final
artefacts are `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf`,
`paper/tables/final/` and `paper/figures/final/`. An archival release DOI is
assigned at acceptance.

---

<a id="doc-75"></a>
### 75. `paper/submission/conflict_of_interest.md`

**Path:** `paper/submission/conflict_of_interest.md`  
**Size:** 139 bytes · **Lines:** 4 · **SHA-256:** `45fc9a68c8fd1f40bef2076941ae4a8dd75cd88b0b291a9e4bc495d7a837b469`

# Conflict of interest

The author declares no competing financial interest or personal relationship
that could have influenced this work.

---

<a id="doc-76"></a>
### 76. `paper/submission/cover_letter.md`

**Path:** `paper/submission/cover_letter.md`  
**Size:** 3096 bytes · **Lines:** 57 · **SHA-256:** `91edf2e00f3fe2026a044dcf728a650507009f8f910217ecef9818b861508b54`

# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“Separating topological, predictive
and parametric uncertainty in automated equivalent-circuit analysis of
electrochemical impedance spectra”**, for publication in the *Journal of The
Electrochemical Society*.

Equivalent-circuit analysis of EIS requires a topology before any parameter can
be interpreted, and that topology is usually chosen by a human. The manuscript
presents an auditable, library-constrained framework that treats the candidate
set, the measurement quality, the training-subset sufficiency, the predictive
disagreement and the topology-conditioned identifiability as separate,
reportable objects rather than as a single number.

The evaluation reports seed dependence directly. On the 100 × 20 battery stress
test the selected Top-1 is stable on 35/100 spectra and the raw Top-5 on 14/100
(22/100 under the production parsimony policy). On the 300 × 11 multi-bank
design the canonical Top-1 is stable on 53.0/100 and the raw Top-5 on 13.3/100;
the 100 × 11 hard-case panel gives 25/100 exact, 32/100 canonical and 29/100
class stability. The multimodel report, not a forced top-1, is the honest
output.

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
sufficiency; its first 150-spectrum set exposed an over-strict
points-per-parameter clause and was NO-GO. A second, disjoint 150-spectrum set,
with that clause demoted to a warning, answered 96.0 % (144/150). A final test,
sealed before the confirmation and opened once after the set-B GO, answered
96.0 % (96/100) and passed the same gates. The first set is never reused; the
failures remain in the record.

The code, the schemas, the registry, the exact evaluated inputs, the final
tables and figures, and the reproduction capsule are in the repository
`https://github.com/jigonzalez930209/eis-infer` (private during review;
public with the library release). The per-spectrum campaign reports are
regenerable from the public banks and are not committed.

The manuscript is not under consideration elsewhere. The claim is limited to
library-constrained selection and response adequacy inside the measured band.

Yours sincerely,

José Iván González  
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina  
jigonzalez930209@gmail.com

---

<a id="doc-77"></a>
### 77. `paper/submission/data_availability.md`

**Path:** `paper/submission/data_availability.md`  
**Size:** 1406 bytes · **Lines:** 26 · **SHA-256:** `0d0c057db7a8d2af7da6b680249a641dba465a05b5fefd10132d9aa0eece827a`

# Data availability

The evaluation uses public EIS banks; the original instrument archives remain
under their source licences. The exact normalized spectra, labels and source
manifests used by the engine are in `datasets/`; the source identifiers and
licence notes are in `datasets/README.md` and `docs/DATA.md`. The frozen dataset
manifests, the confirmation and final-test opening records, the campaign
summaries and the final tables are in `paper/manifests/`, `paper/evidence/` and
`paper/tables/final/`. The canonical numeric record is
`paper/results_registry.json`.

Per-spectrum campaign reports are large and regenerable from the committed
inputs; they are not committed. The complete corpus is published as a single
normalized dataset in Zenodo:

| dataset | spectra | DOI |
| --- | ---: | --- |
| normalized complete corpus | 142 691 | [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930) |

The record contains the engine-ready spectra (`id,label,frequency_hz,z_re,z_im`),
the circuit labels where available, optional parameters/metadata, and a manifest
with the source DOI/URL, adapter and transformation for each of the 48 banks. It
also includes `FORMAT.md`, `PROVENANCE.md`, `LICENSE-NOTES.md`, validation tools
and one `CHECKSUMS.txt`. The raw source archives are not redistributed. `corpus/`
contains the build/upload metadata and `corpus/DOI.md` is the generated DOI
table.

---

<a id="doc-78"></a>
### 78. `paper/submission/graphical_abstract.md`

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

<a id="doc-79"></a>
### 79. `paper/submission/highlights.md`

**Path:** `paper/submission/highlights.md`  
**Size:** 631 bytes · **Lines:** 8 · **SHA-256:** `23bf91b8c23120d80e8a0662968a631b3bb5962b0e3f06538e6d7cc5911f8d21`

# Highlights

- A library-constrained EIS decision returns a topology, a qualified answer or an abstention.
- Certified reference comparisons replace an uncertified dominance headline.
- Corrected set B answered 96.0 % (144/150); the sealed final test answered 96.0 % (96/100).
- The three report layers stay separate: measurement quality, train sufficiency and held-out prediction.
- Seed dependence is reported: 35/100 selected top-1 and 14/100 raw Top-5 stability at 1 024 starts (22/100 under the production parsimony policy).
- The engine, schemas, registry, tables, figures and reproduction capsule are frozen and auditable.

---

<a id="doc-80"></a>
### 80. `paper/tables/final/README.md`

**Path:** `paper/tables/final/README.md`  
**Size:** 872 bytes · **Lines:** 19 · **SHA-256:** `494c69a285e5945207a309466d02a67abd4378eeca6e1342b991bd7e3dfee112`

# Tables

> Generated by `scripts/paper/tables.py` from frozen artefacts.
> Do not edit by hand; regenerate and compare hashes.

| table | sha256 | bytes |
| --- | --- | ---: |
| `table01_datasets.md` | `5e2615fcc2a623c3…` | 1348 |
| `table02_configuration.md` | `1971870a416cf976…` | 639 |
| `table03_evaluation_history.md` | `0662d3e91b266525…` | 459 |
| `table04_stability.md` | `bd8404c411ee8228…` | 595 |
| `table05_starts.md` | `ef82bc0bf1cb9a33…` | 875 |
| `table06_prediction.md` | `946a67e2b5462e25…` | 615 |
| `table07_confirmations.md` | `8f900c98a98c6694…` | 709 |
| `table08_identifiability.md` | `953a321eb181324d…` | 462 |
| `table09_drt.md` | `8ffd89b55e622554…` | 462 |
| `table10_external.md` | `b4cc204d2ccd4f1b…` | 608 |
| `table11_negative.md` | `aaebc12470cd2aee…` | 782 |
| `table12_claims.md` | `cde9ad2f16ad8070…` | 1465 |

---

<a id="doc-81"></a>
### 81. `paper/tables/final/table01_datasets.md`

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

<a id="doc-82"></a>
### 82. `paper/tables/final/table02_configuration.md`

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

<a id="doc-83"></a>
### 83. `paper/tables/final/table03_evaluation_history.md`

**Path:** `paper/tables/final/table03_evaluation_history.md`  
**Size:** 459 bytes · **Lines:** 9 · **SHA-256:** `0662d3e91b266525f193d1dd65162de47c8c3b2db942dafe4b03fdc0be5673da`

# Table 3 — evaluation and decision history

| set | spectra | answered | coverage | median RMSE | decision |
| --- | ---: | ---: | ---: | ---: | --- |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | NO-GO |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | not promotional |
| Corrected set A | 150 | 82 | 54.7 % | 7.52e-3 | NO-GO |
| Corrected set B | 150 | 144 | 96.0 % | 5.29e-3 | GO |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | GO |

---

<a id="doc-84"></a>
### 84. `paper/tables/final/table04_stability.md`

**Path:** `paper/tables/final/table04_stability.md`  
**Size:** 595 bytes · **Lines:** 9 · **SHA-256:** `bd8404c411ee822894769c29ea2989611f7cc974afa4c8b76dc11438e50b0dfa`

# Table 4 — multiseed stability

| campaign | spectra | seeds | starts | Top-1 selected | raw Top-5 | production Top-5 | median Jaccard raw | median Jaccard production | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 × 20 full budget | 100 | 20 | 1024 | 35.0 % (35/100) | 14.0 % (14/100) | 22.0 % (22/100) | 0.846 | 0.907 | 0.325 |

`Top-1 selected` is the production decision; `raw Top-5` is the AICc
order before the parsimony policy; `production Top-5` applies the frozen
window-8 policy. Stability is exact canonical stability in all seeds.

---

<a id="doc-85"></a>
### 85. `paper/tables/final/table05_starts.md`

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

<a id="doc-86"></a>
### 86. `paper/tables/final/table06_prediction.md`

**Path:** `paper/tables/final/table06_prediction.md`  
**Size:** 615 bytes · **Lines:** 13 · **SHA-256:** `946a67e2b5462e25f6a1fd0bfdd334099ce78ff55ede9b9bd1331bcb852f7908`

# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.61e-3 | 0.284 | 98.7 % | 2 |
| block | 300 | 3.39e-3 | 0.133 | 90.7 % | 26 |
| high-tail | 300 | 3.22e-2 | 0.295 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 0.890 | 98.3 % | 2 |
| random-log-frequency | 300 | 4.15e-3 | 0.176 | 93.3 % | 17 |
| leave-one-decade-out | 300 | 5.30e-3 | 0.172 | 90.3 % | 26 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.

---

<a id="doc-87"></a>
### 87. `paper/tables/final/table07_confirmations.md`

**Path:** `paper/tables/final/table07_confirmations.md`  
**Size:** 709 bytes · **Lines:** 12 · **SHA-256:** `8f900c98a98c6694905ca25c41c3aa5a157de09cf4ba92e120f1caee85ebdddb`

# Table 7 — confirmations and final test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | 100 % | NA | NA | 20 |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | 100 % | NA | NA | 20 |
| Corrected set A | 150 | 82 | 54.7 % | 7.52e-3 | 100 % | 0 | 68 | 9 |
| Corrected set B | 150 | 144 | 96.0 % | 5.29e-3 | 100 % | 0 | 5 | 10 |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | 100 % | 0 | 4 | 6 |

The diagnostic replay is not promotional. Denominators are the
full set; failures are never dropped.

---

<a id="doc-88"></a>
### 88. `paper/tables/final/table08_identifiability.md`

**Path:** `paper/tables/final/table08_identifiability.md`  
**Size:** 462 bytes · **Lines:** 19 · **SHA-256:** `953a321eb181324d02b168e0ac32fa6c80e37291861e03add50023f706b2e1bb`

# Table 8 — topology-conditioned identifiability

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2267 |
| `topology_dependent` | 2599 |
| `bound_limited` | 295 |
| `not_identifiable` | 795 |

| quantity | value |
| --- | ---: |
| spectra | 150 |
| models | 750 |
| parameters | 5956 |
| bootstrap samples | 10602/15000 |
| finite profiles | 5782/5956 |

Identifiability is local and conditioned on the model; it is not a
structural guarantee.

---

<a id="doc-89"></a>
### 89. `paper/tables/final/table09_drt.md`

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

<a id="doc-90"></a>
### 90. `paper/tables/final/table10_external.md`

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

<a id="doc-91"></a>
### 91. `paper/tables/final/table11_negative.md`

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

<a id="doc-92"></a>
### 92. `paper/tables/final/table12_claims.md`

**Path:** `paper/tables/final/table12_claims.md`  
**Size:** 1465 bytes · **Lines:** 18 · **SHA-256:** `cde9ad2f16ad807085c87b0e700099cd3a012fa0caf3895c6765c25590c1d549`

# Table 12 — claims matrix

| claim | evidence ID | value | scope | status |
| --- | --- | --- | --- | --- |
| Corrected set B confirmation coverage | `R-CORR2-COVERAGE` | 96.0 % (144/150) | corrected-confirmation-2 | certified |
| Corrected set B median train-only relative RMSE | `R-CORR2-RMSE` | 5.29e-3 | corrected-confirmation-2 | certified |
| Corrected set B Top-5 truth | `R-CORR2-TOP5` | 90.0 % (9/10) | corrected-confirmation-2 | certified |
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

<a id="doc-93"></a>
### 93. `reproduction/EXPECTED_OUTPUTS.md`

**Path:** `reproduction/EXPECTED_OUTPUTS.md`  
**Size:** 582 bytes · **Lines:** 14 · **SHA-256:** `a7155eb733aadac6de097a7aca6fc489b9c022326f257a50c31de2c09eb6cabf`

# Expected outputs

| path | content |
| --- | --- |
| `reproduction/manifest.json` | binary hash and three-spectrum artefact hashes |
| `reproduction/smoke/<name>/` | twelve artefacts plus `report.json` |
| `paper/tables/final/table01…table12.md` | final tables |
| `paper/figures/final/fig01…fig08.{svg,pdf,png}` | final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |

The commands are in `reproduction/README.md`; the full verification is
`make check`.

---

<a id="doc-94"></a>
### 94. `reproduction/README.md`

**Path:** `reproduction/README.md`  
**Size:** 1742 bytes · **Lines:** 53 · **SHA-256:** `ce21dd3a6162827008fd17285b2e44d792f719e485ab4c802bb76e08cba9e567`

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
| `paper/figures/final/` | eight final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |

---

<a id="doc-95"></a>
### 95. `scripts/corpus/legacy/README.md`

**Path:** `scripts/corpus/legacy/README.md`  
**Size:** 674 bytes · **Lines:** 17 · **SHA-256:** `734700d8f4a2087a9a5cc94eaa3a80384f17cbb876462a26eba94d781be2613e`

# Legacy corpus scripts

These scripts built the earlier raw+normalized bundle and the seven sector-level
Zenodo records. They are kept for provenance and are not part of the current
pipeline.

The current pipeline is:

| script | purpose |
| --- | --- |
| `../build_normalized_corpus.py` | build the single normalized archive, manifest, provenance and checksums |
| `../zenodo_upload_normalized.py` | upload the normalized record to Zenodo |
| `../collect_doi.py` | write `corpus/DOI.md` and the component table |
| `../zenodo_common.py` | shared Zenodo helpers |

The legacy uploaders still work for the old component metadata, but they are not
used by the paper release.

---

<a id="doc-96"></a>
### 96. `scripts/evaluation/README.md`

**Path:** `scripts/evaluation/README.md`  
**Size:** 2578 bytes · **Lines:** 70 · **SHA-256:** `6b05fc1d0fbf0e7c95293fb1059f7d921545e9df1c574471f84a978291a84857`

# Evaluation layer

This directory is the Python evaluation layer of the paper. It reads the
per-spectrum reports written by the frozen Rust engine and recomputes the
paper numbers; it never changes a stored decision. The scripts are included for
audit and for a full local reproduction.

## Public release layout

The public release ships:

- the exact input spectra under `datasets/`;
- the labels and source manifests under `datasets/`;
- the aggregate evidence under `paper/evidence/`;
- the paper tables and figures under `paper/tables/final/` and
  `paper/figures/final/`.

The per-spectrum campaign trees (one report directory per seed and spectrum)
are not committed; they are large and are regenerated from `datasets/`.

## Quick reproduction

```bash
cargo build --release -p eis-pipeline --bin eis
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/stability_100x20 --limit 2 --mode quick --starts 32
```

For the capsule:

```bash
make smoke
```

## Full evaluation tree

The full scripts expect a `paper-evaluation/` tree with the stored reports and
normalised tables. To rebuild that tree locally:

```bash
python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
python3 scripts/reproduce/run_campaign.py --campaign datasets/campaigns/sealed_final_test --mode full
# then point the evaluation scripts at the generated runs
```

The original working archive used `paper-evaluation/` as the parent. The
public release deliberately keeps the engine, the exact inputs and the
aggregate evidence small enough for GitHub; the full per-spectrum tree is a
local artefact.

## Scripts

| script | purpose |
| --- | --- |
| `run.py` | normalise stored reports and outcomes |
| `tables.py` | build the paper tables from normalised outcomes |
| `sensitivity.py` | recompute certified-reference sensitivity |
| `audit.py` | claim and denominator audit |
| `audit_consistency.py` | Group 2 consistency invariants |
| `capsule.py` | legacy capsule entry point (the public capsule is `scripts/paper/capsule.py`) |
| `figures.py` | historical figure builder |
| `reports.py` | stored-report reader and canonicaliser |
| `top5_analysis.py` | Top-5 aggregate/stability/envelope analysis |
| `identifiability.py` | parameter-state analysis |
| `stability_quadrants.py` | topology/parameter quadrants |
| `drt_*.py` | DRT solver and selector audits |
| `autoeis_*.py`, `harmonized.py` | external-tool tracks |

The exact commands used by the working archive are in
`docs/REPRODUCIBILITY.md` and `paper/SUPPLEMENT.md` S14.

---
