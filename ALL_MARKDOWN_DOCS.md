# EIS workspace — complete Markdown documentation

> One Markdown file with every non-artifact Markdown document.
> Each entry starts with its source path and integrity metadata,
> followed by the file content verbatim.

| field | value |
| --- | --- |
| repository | `eis-infer-paper` |
| branch | `main` |
| HEAD | `88b1225cd34f3a6c6b74f4028d5b08884734a005` |
| scope | `literal` |
| documents | 179 |
| total bytes | 648707 |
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
- [06. `docs/DIFFUSION_ENGINE.md`](#doc-06)
- [07. `docs/HANDOFF_ENGINE_REVISION.md`](#doc-07)
- [08. `docs/INDEX.md`](#doc-08)
- [09. `docs/LIMITATIONS.md`](#doc-09)
- [10. `docs/METHOD.md`](#doc-10)
- [11. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`](#doc-11)
- [12. `docs/PENDING_TASKS.md`](#doc-12)
- [13. `docs/REPRODUCIBILITY.md`](#doc-13)

### Other documents

- [14. `CONTRIBUTING.md`](#doc-14)
- [15. `corpus/DATASET-README.md`](#doc-15)
- [16. `corpus/DOI.md`](#doc-16)
- [17. `corpus/FORMAT.md`](#doc-17)
- [18. `corpus/LICENSE-NOTES.md`](#doc-18)
- [19. `corpus/PROVENANCE.md`](#doc-19)
- [20. `corpus/README.md`](#doc-20)
- [21. `corpus/ZENODO.md`](#doc-21)
- [22. `corpus/legacy/COMPONENTS.md`](#doc-22)
- [23. `corpus/legacy/DELETION-REQUEST.md`](#doc-23)
- [24. `corpus/legacy/DOIS-raw.md`](#doc-24)
- [25. `corpus/legacy/LICENSE-NOTES-raw.md`](#doc-25)
- [26. `corpus/legacy/README.md`](#doc-26)
- [27. `corpus/legacy/REASSEMBLE-raw.md`](#doc-27)
- [28. `corpus/legacy/zenodo/complete-readme.md`](#doc-28)
- [29. `datasets/README.md`](#doc-29)
- [30. `docs-site/README.md`](#doc-30)
- [31. `docs-site/algorithms/candidates.md`](#doc-31)
- [32. `docs-site/algorithms/circuit-dsl.md`](#doc-32)
- [33. `docs-site/algorithms/consensus.md`](#doc-33)
- [34. `docs-site/algorithms/decision.md`](#doc-34)
- [35. `docs-site/algorithms/drt.md`](#doc-35)
- [36. `docs-site/algorithms/identifiability.md`](#doc-36)
- [37. `docs-site/algorithms/index.md`](#doc-37)
- [38. `docs-site/algorithms/levenberg-marquardt.md`](#doc-38)
- [39. `docs-site/algorithms/lin-kk.md`](#doc-39)
- [40. `docs-site/algorithms/multistart.md`](#doc-40)
- [41. `docs-site/algorithms/neighbourhood.md`](#doc-41)
- [42. `docs-site/algorithms/nesting.md`](#doc-42)
- [43. `docs-site/algorithms/prediction.md`](#doc-43)
- [44. `docs-site/algorithms/quality.md`](#doc-44)
- [45. `docs-site/algorithms/ranking.md`](#doc-45)
- [46. `docs-site/api/cli-reference.md`](#doc-46)
- [47. `docs-site/api/cli.md`](#doc-47)
- [48. `docs-site/api/index.md`](#doc-48)
- [49. `docs-site/api/python.md`](#doc-49)
- [50. `docs-site/api/report-schema.md`](#doc-50)
- [51. `docs-site/api/rust/eis-core.md`](#doc-51)
- [52. `docs-site/api/rust/eis-fit.md`](#doc-52)
- [53. `docs-site/api/rust/eis-pipeline.md`](#doc-53)
- [54. `docs-site/api/rust/index.md`](#doc-54)
- [55. `docs-site/api/wasm.md`](#doc-55)
- [56. `docs-site/guide/configuration.md`](#doc-56)
- [57. `docs-site/guide/decision-states.md`](#doc-57)
- [58. `docs-site/guide/index.md`](#doc-58)
- [59. `docs-site/guide/input-formats.md`](#doc-59)
- [60. `docs-site/guide/installation.md`](#doc-60)
- [61. `docs-site/guide/limitations.md`](#doc-61)
- [62. `docs-site/guide/multiseed.md`](#doc-62)
- [63. `docs-site/guide/outputs.md`](#doc-63)
- [64. `docs-site/guide/quick-start.md`](#doc-64)
- [65. `docs-site/guide/reproducibility.md`](#doc-65)
- [66. `docs-site/guide/splits.md`](#doc-66)
- [67. `docs-site/guide/troubleshooting.md`](#doc-67)
- [68. `docs-site/index.md`](#doc-68)
- [69. `docs-site/playground/index.md`](#doc-69)
- [70. `evidence/v0.3/README.md`](#doc-70)
- [71. `evidence/v0.3/campaigns/candidates/README.md`](#doc-71)
- [72. `evidence/v0.3/campaigns/drt_ablation_frozen500_300/README.md`](#doc-72)
- [73. `evidence/v0.3/campaigns/equal_compute_14/README.md`](#doc-73)
- [74. `evidence/v0.3/campaigns/frequency_holdout/summary.md`](#doc-74)
- [75. `evidence/v0.3/campaigns/identifiability_states/README.md`](#doc-75)
- [76. `evidence/v0.3/campaigns/internal_baselines/stored_baselines.md`](#doc-76)
- [77. `evidence/v0.3/campaigns/large/README.md`](#doc-77)
- [78. `evidence/v0.3/campaigns/multistart/summary.md`](#doc-78)
- [79. `evidence/v0.3/campaigns/parsimony/README.md`](#doc-79)
- [80. `evidence/v0.3/campaigns/predictive_large_design/summary.md`](#doc-80)
- [81. `evidence/v0.3/campaigns/predictive_replication150/summary.md`](#doc-81)
- [82. `evidence/v0.3/campaigns/reevaluation/certified_references.md`](#doc-82)
- [83. `evidence/v0.3/campaigns/refit/summary.md`](#doc-83)
- [84. `evidence/v0.3/campaigns/refit_development_confirmation/summary.md`](#doc-84)
- [85. `evidence/v0.3/campaigns/refit_holdout/summary.md`](#doc-85)
- [86. `evidence/v0.3/campaigns/seeds/quadrants.md`](#doc-86)
- [87. `evidence/v0.3/campaigns/seeds/summary.md`](#doc-87)
- [88. `evidence/v0.3/campaigns/split_envelope_design/README.md`](#doc-88)
- [89. `evidence/v0.3/campaigns/stability_100x20_full/README.md`](#doc-89)
- [90. `evidence/v0.3/campaigns/stability_100x20_full_causal/README.md`](#doc-90)
- [91. `evidence/v0.3/campaigns/thresholds/indistinguishability.md`](#doc-91)
- [92. `evidence/v0.3/campaigns/thresholds/parsimony.md`](#doc-92)
- [93. `evidence/v0.3/campaigns/thresholds/rmse_floor.md`](#doc-93)
- [94. `evidence/v0.3/campaigns/top5_uncertainty_150/README.md`](#doc-94)
- [95. `evidence/v0.3/campaigns/v3_1_confirmation_r2_replay/README.md`](#doc-95)
- [96. `evidence/v0.3/campaigns/v3_1_confirmation_replay/README.md`](#doc-96)
- [97. `evidence/v0.3/campaigns/v3_1_final_test_replay/README.md`](#doc-97)
- [98. `evidence/v0.3/campaigns/v3_confirmation/README.md`](#doc-98)
- [99. `evidence/v0.3/campaigns/weighting/summary.md`](#doc-99)
- [100. `models/README.md`](#doc-100)
- [101. `paper/FINAL_NUMBERS.md`](#doc-101)
- [102. `paper/MANUSCRIPT.md`](#doc-102)
- [103. `paper/SUPPLEMENT.md`](#doc-103)
- [104. `paper/audits/CLAIM_MATRIX.md`](#doc-104)
- [105. `paper/audits/DENOMINATORS.md`](#doc-105)
- [106. `paper/audits/EQUATION_AUDIT.md`](#doc-106)
- [107. `paper/audits/RELEASE_AUDIT.md`](#doc-107)
- [108. `paper/evidence/development_large/README.md`](#doc-108)
- [109. `paper/evidence/external_controls/README.md`](#doc-109)
- [110. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`](#doc-110)
- [111. `paper/evidence/external_controls/equal_compute_14/README.md`](#doc-111)
- [112. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`](#doc-112)
- [113. `paper/evidence/identifiability_pilot/summary.md`](#doc-113)
- [114. `paper/evidence/identifiability_states/README.md`](#doc-114)
- [115. `paper/evidence/internal_baselines/refit/summary.md`](#doc-115)
- [116. `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`](#doc-116)
- [117. `paper/evidence/internal_baselines/refit_holdout/summary.md`](#doc-117)
- [118. `paper/evidence/negative/README.md`](#doc-118)
- [119. `paper/evidence/negative/abstention/README.md`](#doc-119)
- [120. `paper/evidence/negative/adaptive_budget/README.md`](#doc-120)
- [121. `paper/evidence/negative/calibration/README.md`](#doc-121)
- [122. `paper/evidence/negative/drt_alternatives/README.md`](#doc-122)
- [123. `paper/evidence/negative/drt_methods/README.md`](#doc-123)
- [124. `paper/evidence/negative/drt_selectors/README.md`](#doc-124)
- [125. `paper/evidence/negative/integrated/README.md`](#doc-125)
- [126. `paper/evidence/negative/risk_coverage/README.md`](#doc-126)
- [127. `paper/evidence/negative/topology_bootstrap/README.md`](#doc-127)
- [128. `paper/evidence/negative/topology_calibration/README.md`](#doc-128)
- [129. `paper/evidence/parsimony/README.md`](#doc-129)
- [130. `paper/evidence/reevaluation/README.md`](#doc-130)
- [131. `paper/evidence/reevaluation/certified_references.md`](#doc-131)
- [132. `paper/evidence/reevaluation/thresholds/README.md`](#doc-132)
- [133. `paper/evidence/reevaluation/thresholds/parsimony.md`](#doc-133)
- [134. `paper/evidence/reevaluation/thresholds/rmse_floor.md`](#doc-134)
- [135. `paper/evidence/robustness/candidates/README.md`](#doc-135)
- [136. `paper/evidence/robustness/jacobian/README.md`](#doc-136)
- [137. `paper/evidence/robustness/multistart/summary.md`](#doc-137)
- [138. `paper/evidence/robustness/seeds/README.md`](#doc-138)
- [139. `paper/evidence/robustness/weighting/README.md`](#doc-139)
- [140. `paper/evidence/robustness/weighting/summary.md`](#doc-140)
- [141. `paper/evidence/split_envelope_design/README.md`](#doc-141)
- [142. `paper/evidence/stability_100x20_full/README.md`](#doc-142)
- [143. `paper/evidence/stability_design/README.md`](#doc-143)
- [144. `paper/evidence/stability_replication/README.md`](#doc-144)
- [145. `paper/evidence/top5_uncertainty_150/README.md`](#doc-145)
- [146. `paper/figures/final/README.md`](#doc-146)
- [147. `paper/manifests/sealed-originals/README.md`](#doc-147)
- [148. `paper/protocols/test-3/DEVELOPMENT.md`](#doc-148)
- [149. `paper/protocols/test-3/DEVIATIONS.md`](#doc-149)
- [150. `paper/protocols/test-3/PROTOCOL.md`](#doc-150)
- [151. `paper/protocols/test-4/DEVIATIONS.md`](#doc-151)
- [152. `paper/protocols/test-4/PROTOCOL.md`](#doc-152)
- [153. `paper/submission/author_contributions.md`](#doc-153)
- [154. `paper/submission/checklist.md`](#doc-154)
- [155. `paper/submission/code_availability.md`](#doc-155)
- [156. `paper/submission/conflict_of_interest.md`](#doc-156)
- [157. `paper/submission/cover_letter.md`](#doc-157)
- [158. `paper/submission/data_availability.md`](#doc-158)
- [159. `paper/submission/graphical_abstract.md`](#doc-159)
- [160. `paper/submission/highlights.md`](#doc-160)
- [161. `paper/tables/final/README.md`](#doc-161)
- [162. `paper/tables/final/table01_datasets.md`](#doc-162)
- [163. `paper/tables/final/table02_configuration.md`](#doc-163)
- [164. `paper/tables/final/table03_evaluation_history.md`](#doc-164)
- [165. `paper/tables/final/table04_stability.md`](#doc-165)
- [166. `paper/tables/final/table05_starts.md`](#doc-166)
- [167. `paper/tables/final/table06_prediction.md`](#doc-167)
- [168. `paper/tables/final/table07_confirmations.md`](#doc-168)
- [169. `paper/tables/final/table08_identifiability.md`](#doc-169)
- [170. `paper/tables/final/table09_drt.md`](#doc-170)
- [171. `paper/tables/final/table10_external.md`](#doc-171)
- [172. `paper/tables/final/table11_negative.md`](#doc-172)
- [173. `paper/tables/final/table12_claims.md`](#doc-173)
- [174. `python/README.md`](#doc-174)
- [175. `reproduction/EXPECTED_OUTPUTS.md`](#doc-175)
- [176. `reproduction/README.md`](#doc-176)
- [177. `scripts/campaigns_v03/CAMPAIGN_PLAN.md`](#doc-177)
- [178. `scripts/corpus/legacy/README.md`](#doc-178)
- [179. `scripts/evaluation/README.md`](#doc-179)

## Workspace rules and overview

<a id="doc-01"></a>
### 01. `README.md`

**Path:** `README.md`  
**Size:** 6809 bytes · **Lines:** 155 · **SHA-256:** `3c7faf98f5d73f5c3926b091d8595acdf29a9fc79c2930972faf57bfb36a3ced`

# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the paper release (private during review, public with the
library release). It contains the Rust engine, the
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
  --input reproduction/data/spectrum-02.csv \
  --output runs/example \
  --mode full
```

The run writes the twelve report artefacts plus `report.json`. Use `--trace`
to add the decision trace and the researcher hints. `spectrum-01.csv` is a useful
abstention example: its sweep ends at 5 kHz before the ohmic intercept is
reached (the engine's own coverage hint), no library circuit fits it (best
relative RMSE about 0.2) and the engine returns `library_insufficient` instead
of forcing a circuit.

From Python (no extra dependencies; it drives the `eis` binary):

```python
import eis_infer   # pip install ./python
result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")
result.model_set_state, [m.circuit for m in result.top5]
result.write_html("report.html")   # self-contained Nyquist/Bode and Top-5 table
```

The compiled extension (`crates/eis-py`, built with `maturin`) runs the engine
in-process; without it the package drives the `eis` binary. See
`python/README.md`.

For a scientific consensus over a frozen seed panel:

```bash
./target/release/eis multiseed \
  --input reproduction/data/spectrum-02.csv \
  --output runs/multiseed \
  --panel standard
```

The command writes one report per seed and `multiseed_consensus.json`/`.md`.
Seed frequencies are descriptive, not probabilities.

## Engine v0.3 (unreleased)

The working tree carries the v0.3 engine on top of the paper engine; the
paper numbers are unchanged. By default it works with the classical
distributed elements (`W`, `Wo`, `Ws`, `G`); five extended ones (`Wog`,
`Wsg`, `Gf`, `Gs`, `Wsph`) are opt-in with `--extended-diffusion` (Python
`extended_diffusion=True`, WASM `"extended_diffusion": true`). It adds an
evidence-gated neighbourhood search around the best fitted models and a
synthetic-truth benchmark:

```bash
cargo run --release -p eis-pipeline --bin eis -- bench \
  --bank datasets/banks/eisbench-d --runs runs/bench/eisbench-d \
  --out runs/bench/eisbench-d.json --extended-diffusion
```

Top-1 on `frozen500` rises from 411/512 to 445/512, and on the
diffusion-complete `eisbench-d` from 117/384 to 324/384 with the extended
elements, at 1.30× the run time. A nesting-consistent fitting pass (no model
may fit worse than a model it contains) cuts the inverted nested fits on 172
development spectra from 24 % to 1.8 % and makes the decision more seed-stable than
v0.2 (129 against 120 stable spectra over three seeds); agreement with the
published labels stays slightly below v0.2. The changes, the evidence and the
regressions are in `docs/DIFFUSION_ENGINE.md`.

## The paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` | manuscript source |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.md` | supporting information |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/EIS-INFER-complete.pdf` | manuscript and supplement in one PDF (`make complete`) |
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
| `crates/eis-py` | PyO3 extension `eis_infer._eis_infer` (own workspace, built by maturin) |
| `python/` | `eis_infer` package: typed Python interface and HTML report |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations, runbook and the v0.3 engine (`DIFFUSION_ENGINE.md`) |
| `evidence/v0.3/` | scored benchmark runs of the v0.2 and v0.3 engines |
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
**Size:** 4618 bytes · **Lines:** 79 · **SHA-256:** `9ed94e6fa608978b55b3a06592bed6942cd565448638cdebca5acec369c76c62`

# Campaign map

**Status:** public release  
**Scope:** every evaluated sample, its role and its budget. The same table is
the guard against mixing a two-source battery stress test with a population estimate.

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
| external unlabeled | 7 unseen sources | 636 | 1 | 1 024 | coverage; 32 spectra in the tuning set | S4, S5 |
| synthetic truth | `frozen500` | 512 | 1 | 1 024 | exact generating circuit | S4, DRT ablation |
| critical stability | `lg3500-cathode-eis` (72) + `zenodo-21700-eis` (28) | 100 | 20 | 1 024 | two-source battery stress test | Fig. 2, Table 4 |
| hard-case stability | `batterydev500` | 100 | 11 | 1 024 | stratified hard cases; quadrants | Fig. 3, S10 |
| design stability | 15 banks | 300 | 11 | 1 024 | population estimate | Table 4, S10 |
| replication stability | 15 banks | 150 | 11 | 1 024 | fresh replication | Table 4, S10 |
| start budget | 15 banks | 50 | 20 | 32-1 024 | budget policy | Table 5 |
| optimizer pilot | 15 banks | 50 | 1 | 128 | start-generator pilot | Table 5 |
| prediction envelope | 15 banks | 300 | 1 | 1 024 | 6 split schemes, 1 800 runs | Fig. 4, Table 6 |
| frequency holdout | 10 banks | 24 | 1 | 1 024 | 9 split schemes, 216 runs | S11 |
| identifiability states | first confirmation set | 150 | 1 | 128 | 5 models, 5 956 parameters | Fig. 5, Table 8 |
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
**Size:** 10506 bytes · **Lines:** 187 · **SHA-256:** `0914e213d39091fd9e157d3dc143718a016b97568aa89312e9a9d6db81e92df1`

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
| full corpus quick pass | 142 691 | 132 763 answered / 9 928 abstained (6.96 %); 66 941 Valid, 65 822 Qualified, 9 928 Rejected |

The full-corpus quick pass is descriptive and is not used by the re-evaluation
or prospective evidence. The values are those of the final engine
(`paper/evidence/corpus_survey/summary.json`, registry `R-CORPUS-*`): 58 179 real
spectra (16.52 % abstained) and 84 512 synthetic spectra (0.37 % abstained);
Lin-KK fails on 7 570 spectra (5.31 %), all real.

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

The closed evaluation sets are never reused as confirmation. The decision column
is the build that opened each set; the last column is the final engine, under
which the four sets are re-evaluation sets (the first set, A, B and C of the
manuscript).

| set | n | state | decision when opened | final engine |
| --- | ---: | --- | --- | --- |
| First confirmation | 150 | `opened-first-confirmation` | NO-GO, coverage 86.7 % | 97.3 % (146/150) |
| Diagnostic replay | 150 | diagnostic only | not promotional, coverage 150/150 | – |
| Corrected set A | 150 | `opened-corrected-1` | NO-GO, coverage 54.7 % | 96.7 % (145/150) |
| Corrected set B | 150 | `opened-corrected-2` | GO, coverage 96.0 % | 96.7 % (145/150) |
| Sealed final test (set C) | 100 | `opened-sealed-final-test` | GO, coverage 96.0 % | 96.0 % (96/100) |
| First prospective sample | 100 | `prospective-test-opened` | NO-GO, coverage 70.0 % | replay 69.0 % (69/100) |
| Prospective sealed test | 100 | `prospective-test-2-opened` | NO-GO, coverage 72.0 % (final engine) | 72.0 % (72/100) |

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
| `paper/evidence/stability_100x20_full/summary.json` | 100 × 20 two-source battery stress test |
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
### 06. `docs/DIFFUSION_ENGINE.md`

**Path:** `docs/DIFFUSION_ENGINE.md`  
**Size:** 16634 bytes · **Lines:** 267 · **SHA-256:** `5826cca9f4d979e8814b231b0f649c35f0236540d74c83adbc1aff11bf0f810e`

# EIS-Infer v0.3: diffusion-complete engine

**Status:** development release on top of the paper engine (v0.2).
**Paper numbers:** unchanged. Every number in `paper/` was produced by the
v0.2 engine (commit `2a33ba3`) and is frozen; nothing here re-states them.

## 1. What changed

### 1.1 Distributed elements (`eis-core`)

The **default** engine works with the classical distributed elements `W`,
`Wo`, `Ws` and `G`. Five **extended** elements are available behind one
flag — `extended_diffusion` in `AnalysisConfig`, `--extended-diffusion` on
`eis analyze` and `eis bench`, `extended_diffusion=True` in Python and
`"extended_diffusion": true` in the WASM `fit` request. Without the flag the
extended elements are never proposed, and an explicit candidate, a reference
circuit or a WASM fit that uses one is rejected with a message naming the
flag (`AnalysisConfig::validate_elements`).

The five extended elements Each has a closed-form transfer
function and an analytic gradient (`crates/eis-core/src/diffusion.rs`,
`element.rs`, `derivative.rs`).

| token | element | `Z` | parameters | special cases |
|---|---|---|---|---|
| `Wog` | generalised finite Warburg, reflective | `R coth(x)/x`, `x = (jωτ)^φ` | `R`, `τ`, `φ` ∈ [0.2, 0.75] | `φ = ½` is `Wo`; the blocking transmission line with a CPE interface (Bisquert) |
| `Wsg` | generalised finite Warburg, transmissive | `R tanh(x)/x`, `x = (jωτ)^φ` | `R`, `τ`, `φ` ∈ [0.2, 0.75] | `φ = ½` is `Ws` |
| `Gf` | fractal Gerischer | `R/(1 + jωτ)^α` | `R`, `τ`, `α` ∈ [0.2, 1] | `α = ½` is `G`; `α = 1` is a parallel RC |
| `Gs` | finite-length Gerischer | `R/(s tanh(φ s))`, `s = √(1 + jωτ)` | `R`, `τ`, `φ` ∈ [0.05, 5] | `φ → ∞` is `G` |
| `Wsph` | bounded spherical diffusion | `R tanh(x)/(x − tanh x)`, `x = √(jωτ)` | `R`, `τ` | low frequency: `C = τ/(3R)` plus `R/5` |

The identities are tests (`crates/eis-core/tests/diffusion.rs`), and so is
the parity of every analytic gradient with a central difference
(`tests/derivative.rs`).

### 1.2 In-band identifiable form (`eis_core::limits`)

`in_band_form(circuit, values, band)` replaces every finite element whose
corner lies more than one decade outside the band by its limit (`R` or `C`
below the corner, `W` or a CPE above it) and a CPE of exponent ½ by `W`,
then merges the series resistors. Two circuits with the same form cannot be
told apart by any fit of that band. The benchmark scores against it
(`top1_identifiable`).

### 1.3 Candidate pool (`eis-pipeline`)

- The semi-infinite Randles circuit `R0-p(R1,CPE1)-W1` is now proposed for
  every spectrum (literature tier). Its old gate (low-frequency tail and an
  in-band DRT peak) kept the truth out of the pool on 19 of the 22
  `frozen500` `randles_w` misses.
- **Diffusion tier**: the Randles circuit with a Gerischer element
  (`R0-p(R1,CPE1)-G1`) joins the classical literature shapes; with
  `extended_diffusion`, every extended element in its canonical position,
  with reserved budget slots — after the charge-transfer arc
  (`R0-p(R1,CPE1)-X1`, `X` ∈ `Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`) and in series
  with the ohmic resistance (`R0-Wog1`, the blocking transmission line;
  `R0-Wsg1`; `R0-Gf1`). Without it a finite element's in-band shape is
  absorbed by a ladder of two or three RC arcs, from which the neighbourhood
  cannot reach the Randles form in one edit.
- **Neighbourhood search** (`candidates/neighbours.rs`,
  `pipeline/neighbourhood.rs`): after the library pass, the three best
  distinct models — and the best model carrying a diffusion element,
  wherever it ranks — are expanded by one edit: element limits and
  reductions, removal of a whole arc, exchanges inside the diffusion family along physical kinship
  (`W`↔`Wo`/`Ws`/`G`; with `extended_diffusion` also `Wo`→`Wog`, `Wsph`;
  `Ws`→`Wsg`; `G`→`Gf`, `Gs`),
  `C`→`CPE`, `±L`, `+W`. Neighbours are warm-started from the parent and
  fitted with 256 starts (the library keeps 1 024); a second round runs
  around a new leader; a library fit one edit away from a good model that
  is out of contention is refitted from the warm start (a local minimum of
  the multistart).
- A neighbour must earn its place on its own evidence, not on the policy
  written for the library:
  - a **reduction** is proposed only if, with the replaced element matched
    to the parent inside the band, it reproduces the parent within twice
    the parent's relative RMSE at every frequency;
  - every neighbour joins the pool only if its AICc beats its parent's by
    Akaike evidence (ΔAICc ≥ 2), and one that **adds a diffusion element**
    only if it beats the parent by more than the parsimony window;
  - at the end of the search a neighbour stays only if it beats the best
    **library** model by ΔAICc ≥ 2 too: the neighbourhood changes the answer
    only when it finds evidence beyond the library, never inside its tie.
  Without these rules the production parsimony window (ΔAICc 8) promotes
  simplifications the data reject, the diffusion protection keeps tails
  fitted to the noise, and seed-dependent equivalent variants (which arc
  becomes a capacitor) cost stability on real banks.
- `--no-neighbours` disables the search; `--candidates 'a;b;c'` fits and ranks
  exactly the given circuits (a harmonized comparison with another tool).

### 1.4 Diffusion protection (`eis_fit::stats::diffusion`)

The parsimony tie-break still never promotes a simpler model across a
diffusion drop, unless the data cannot tell the two fitted models apart:
when the simpler model reproduces the complex one within twice the complex
model's relative RMSE at every measured frequency
(`eis_core::impedance_discrepancy`), the dropped element is not evidence of
a process — a tail fitted to the noise, a finite element at its lumped
limit, a generalised element mimicking a capacitor or an RC arc. A simpler
model may carry more diffusion than the complex one (a CPE of exponent ½
replaced by `W`). The fractal Gerischer's exponent stops at 0.95: `α = 1` is
exactly `p(R, C)`, which the library already carries.

### 1.5 Nesting-consistent fitting (`pipeline::nesting_repair`)

A circuit `B` **contains** `A` when one edit — removing a leaf or a whole
arc, then merging the series resistors — turns `B` into `A`
(`candidates::nesting::contains`). At the global optimum `B` then fits at
least as well as `A`, and the weighted RSS of two fits of the same points is
directly comparable: `RSS(B) > RSS(A)` proves that the multistart missed
`B`'s optimum. On the real spectra a quarter of the nested library pairs were
inverted in v0.2 and v0.3 alike (median RMSE 35–59 % above the submodel's),
and the fits of circuits with eight or more parameters moved by more than 2
AICc between seeds in 40–94 % of the cases — the root of the seed
instability of the decision on real data.

After the library pass every model is refitted from the **embedding** of
its best submodel — the submodel's optimum on the shared elements, the
removed element at its null — and from three branches of it (the removed
element at three magnitudes of its box), with local refinement only and no
random start, so the continuation does not depend on the seed. Inverted
models are repaired the same way, from up to three inverted submodels,
until no fit improves; the new fit is kept only when its RSS is lower. Two
details make the embedding exact:

- the data-derived boxes depend on the circuit's structure (a leading
  inductance changes the series spine), so the embedding widens the outer
  model's boxes to contain the submodel's optimum;
- the boxes stop at the scales a fit needs, not at an element's negligible
  limit (a Warburg of `σ/10⁴` still dominates a milliohm spectrum), so the
  null of the removed element is searched up to 10⁶ beyond its box for the
  scale parameters (never for the exponents).

The library's own boxes and random starts are unchanged. The inversions that
survive (two fits equal within 10⁻⁶ relative plus 10⁻¹⁶ per point count as
equal) are reported as `nesting inversion` warnings: the invariant is
auditable. `--no-nesting-repair` disables the pass.

### 1.6 Benchmark (`eis bench`, `eis bench-stability`, `eis_pipeline::bench`)

`eis bench --bank <dir> --runs <dir> --out <json> [--compare <json>]`
analyses a bank with a `truth.csv`, resumes interrupted runs, and scores
`top1`, `top1_identifiable`, `top5`, `top5_identifiable`, `in_pool`,
`in_window` and `answered`, overall and per family; `--score-only` scores
stored runs of any engine version with the same definitions; `--seed`
changes the multistart root seed. `eis bench-stability --reports a.json
b.json …` compares scored runs of one bank under different seeds: the
spectra whose selected topology is identical under every seed, those that
are also correct, and the mean pairwise agreement.

`datasets/banks/eisbench-d` (384 spectra, 16 families × 24, 10 mHz – 100 kHz,
8 points per decade, 1 % noise, seeds disjoint from `frozen500`) is the
diffusion-complete held-out bank: every distributed element in its usual
circuit plus two non-diffusive controls. It is generated by
`cargo run --release -p eis-pipeline --example diffusion_bench`.

## 2. Results

### 2.1 Synthetic banks

| metric | `frozen500` v0.2 | `frozen500` v0.3 | `eisbench-d` v0.2 | `eisbench-d` v0.3 | `eisbench-d` v0.3 `--extended-diffusion` |
|---|---|---|---|---|---|
| Top-1 (exact topology) | 411/512 (80.3 %) | 445/512 (86.9 %) | 117/384 (30.5 %) | 179/384 (46.6 %) | 324/384 (84.4 %) |
| truth in the raw Top-5 | 458/512 (89.5 %) | 477/512 (93.2 %) | 125/384 (32.6 %) | 178/384 (46.4 %) | 326/384 (84.9 %) |
| truth fitted at all | 474/512 (92.6 %) | 504/512 (98.4 %) | 128/384 (33.3 %) | 182/384 (47.4 %) | 350/384 (91.1 %) |
| truth within ΔAICc 8 | 467/512 (91.2 %) | 492/512 (96.1 %) | 127/384 (33.1 %) | 181/384 (47.1 %) | 336/384 (87.5 %) |
| answered | 512/512 (100.0 %) | 512/512 (100.0 %) | 384/384 (100.0 %) | 384/384 (100.0 %) | 384/384 (100.0 %) |

Without the flag the eight `eisbench-d` families built on an extended element are unrepresentable by construction; on the classical families the default engine scores 179/216.

`top1_identifiable` equals `top1` on both banks: the finite elements are drawn with the corner inside the band.

Run time (`evidence/v0.3/timing.txt`): 77.0 s against 59.4 s on 48 `frozen500` spectra analysed sequentially, **1.30×**.

### 2.2 Per family

| family | `frozen500` v0.2 → v0.3 |
|---|---|
| blocking_c | 29 → 31/32 |
| blocking_cpe | 28 → 28/32 |
| debye | 31 → 30/32 |
| debye2 | 25 → 27/32 |
| gerischer | 30 → 32/32 |
| inductive | 30 → 29/32 |
| inductive_rc | 22 → 30/32 |
| mixed | 23 → 22/32 |
| randles_no_c | 23 → 29/32 |
| randles_w | 10 → 30/32 |
| randles_wo | 29 → 27/32 |
| randles_ws | 31 → 26/32 |
| ws_series | 31 → 31/32 |
| zarc | 28 → 32/32 |
| zarc2 | 22 → 26/32 |
| zarc2_w | 19 → 15/32 |

| family | `eisbench-d` v0.2 → v0.3 → v0.3 extended |
|---|---|
| debye | 23 → 24 → 22/24 |
| inductive_wo | 0 → 7 → 7/24 |
| randles_g | 0 → 24 → 24/24 |
| randles_gf | 0 → 0 → 23/24 |
| randles_gs | 0 → 0 → 23/24 |
| randles_w | 5 → 24 → 24/24 |
| randles_wo | 24 → 23 → 23/24 |
| randles_wog | 0 → 0 → 18/24 |
| randles_ws | 23 → 24 → 24/24 |
| randles_wsg | 0 → 0 → 22/24 |
| randles_wsph | 0 → 0 → 21/24 |
| tline_blocking | 0 → 0 → 18/24 |
| ws_series | 20 → 22 → 22/24 |
| wsg_series | 0 → 0 → 23/24 |
| zarc | 19 → 24 → 23/24 |
| zarc2_wo | 3 → 7 → 7/24 |

### 2.3 Real spectra: fit reliability and seed stability

`evidence/v0.3/real_truth.csv`: 172 development spectra — 108 with a published circuit (synthetic or noise-free, see `paper/SUPPLEMENT.md` S2) (72 BatteryDEV cells with the AutoECM label, 8 per circuit; 36 corrosion spectra of the Bayesian sets, 12 per circuit) and 64 without one (8 each from galeotti, leonardi, nrel, mustafa, buchicchio, single-dispersion, wisconsin and realhyfc), each analysed with the seeds 42, 1 and 2. A spectrum is *stable* when the three seeds select the same topology.

| metric | v0.2 | v0.3 |
|---|---|---|
| nested library pairs fitted inverted (`evidence/v0.3/nesting-inversions-real.json`) | 963/3974 (24.2 %) | 78/4380 (1.8 %) |
| stable topology across the 3 seeds | 120/172 | **129/172** |
| stable structural class across the 3 seeds | 121/169 | **130/169** |
| mean pairwise seed agreement | 0.781 | **0.810** |
| median relative RMSE of the selected model (seed 42) | 0.14 % | 0.11 % |
| `valid` / `qualified` decisions (seed 42) | 76 / 93 | 100 / 69 |
| agreement with the published circuit, mean of 3 seeds | 43.3/108 | 41.7/108 |
| published circuit within ΔAICc 8 of the selection, mean | 55.3/108 | 63.7/108 |
| answered | 169/172 | 169/172 |

The nesting-consistent fitting (§1.5) is what moves these numbers: it removes nine in ten inversions, halves the seed spread of the fits with five to eight parameters (AICc moving by more than 2 between seeds: 6.6 % against 13.3 % at six parameters, 16.9 % against 39.1 % at eight) and makes the decision more stable than v0.2. Above nine parameters the fits still move with the seed in 37–47 % of the cases (v0.2: 55–83 %); the instability that remains is the multistart's (in 41 of the 48 spectra that change with the seed the selected models differ by more than ΔAICc 2 across seeds).

Agreement with the published labels stays slightly below v0.2. With seed 42 v0.3 loses 6 label matches and gains 6; where it departs from a label, the label model trails the selection by ΔAICc 9.3 to 14.1, is promoted over by the parsimony window, or is not in the pool under that spelling — an inductance or a CPE the AutoECM label leaves out, not a worse fit.

### 2.4 Comparison with AutoEIS (147 spectra)

The 147 spectra are the first 21 of the seven `frozen500` families AutoEIS 0.0.44 can express (`evidence/v0.3/bank147_truth.csv`, the selection of `scripts/reproduce/native147_engine.py`). The AutoEIS side is the frozen v0.2 evidence (`paper/evidence/autoeis_native_147`, `paper/evidence/harmonized_150`); AutoEIS was not rerun.

| track | engine v0.2 | engine v0.3 | AutoEIS 0.0.44 |
|---|---|---|---|
| native workflow, exact topology | 121/147 | 126/147 | 11/147 |
| harmonized: the 7 shared circuits, each tool's own selection | — | 136/147 | 58/147 |

The paper's harmonized engine figure (34/147 with the final engine) is a different quantity: its harness selected the shared circuit with the lowest relative RMSE, not the engine's decision, which overfits every one-arc spectrum (`debye` 0/21). `eis bench --candidates` ranks the same seven circuits with the engine's own AICc and parsimony policy; the seven circuits carry no diffusion element and the neighbourhood is off with an explicit set.

The diffusive families have no AutoEIS counterpart in this comparison: the v0.2 AutoEIS evaluation treats the `W`, `Wo`, `Ws` and `G` families as unsupported (`docs/LIMITATIONS.md`), and no claim is made about AutoEIS on them or on the extended elements.

### 2.5 Regressions on `frozen500`

Three families lose exact Top-1 hits: `zarc2_w` (19 → 15), `randles_ws` (31 → 26) and `randles_wo` (29 → 27). They are ties, not misfits: a CPE whose arc is small against the diffusion element turned into a capacitor (ΔAICc ≈ 2.4, the saved parameter alone — the same move gives `inductive_rc` 22 → 30, where the truth *is* a capacitor), and a weak Warburg tail the data cannot tell from no tail. The diffusion-drop rule that costs two `zarc2_w` spectra fixes eight others.

## 3. Limits

- The synthetic banks have uniform 1 % noise; they measure recovery of the
  generating topology, not physical correctness on real cells.
- On real data the decision is more stable than v0.2 and the fits are
  better, but agreement with the published labels is slightly lower
  (§2.3). Fits above nine parameters still move with the seed in a third
  to a half of the cases: the multistart remains the limit there.
- Ties remain: at 1 % noise a CPE of `n ≈ 0.97` and a capacitor, or a weak
  Warburg tail and no tail, are often within ΔAICc 2. The exact `top1`
  counts such a tie as a miss; the decision's confidence set reports the
  alternatives.
- The diffusion protection is a policy, not a test: spurious and genuine
  diffusion tails contribute 1–7 % of `|Z|` alike, so no contribution
  threshold separates them; the rule uses fitted-model indistinguishability
  instead.
- The AutoEIS side of every comparison is the frozen v0.2 evidence.

---

<a id="doc-07"></a>
### 07. `docs/HANDOFF_ENGINE_REVISION.md`

**Path:** `docs/HANDOFF_ENGINE_REVISION.md`  
**Size:** 7641 bytes · **Lines:** 169 · **SHA-256:** `34111ee334db7b514e621cb1a58da3ffbe5460d0ad4de74666d9d9d95fc177f7`

# Handoff — engine revision and sealed test 3

How to continue the engine revision on another machine. Read first:
* `paper/protocols/test-3/PROTOCOL.md`: the pre-registered test;
* `paper/protocols/test-3/DEVIATIONS.md`;
* `paper/protocols/test-3/DEVELOPMENT.md`: results, decisions and rejected
  hypotheses.

## 1. Where things stand (2026-11-05)

* **The paper text** is corrected to what the evidence supports (commits
  `79e483d` to `c327efb`). It still describes the paper engine (binary
  `24fb7709…`).
* **Sealed test 3, phase 1** is done. The sample was frozen and pushed before
  any engine change (`d2ac27e` and `10bb29f`, pushed at 15:54:25 UTC).
* **Phase 2 is pending.** It binds the candidate binary hash and the analysis
  script in a separate commit, pushed before the opening.
* **The engine revision** is in progress on `main`:
  * c5 = `d6e7487`;
  * development tooling = `7db3061`;
  * these docs = the commit that adds this file.
* **The test baseline** is the frozen paper binary `24fb7709…`, which exists
  only on the evaluation machine (Xeon). It is not rebuilt.

## 2. Rules that must not be broken

`PROTOCOL.md` §4:
* **Never run any engine** on the sealed synthetic draw
  (`paper/manifests/test-3/synthetic/`), on **any** spectrum of the four new
  banks (`soec-graz-stack`, `pouch-wind-64ah`, `perovskite-urjc`,
  `metsupercap-edlc`, sampled or not), or on the sampled U spectra listed in
  `paper/manifests/test-3-manifest.json`.
* **Do not inspect their contents** beyond format checks.
* **Use the guarded tools.** `scripts/test3/dev_stability.py` refuses sealed
  spectra; `scripts/test3/synthetic.py --seed` refuses the sealed seed.
* **Record departures.** Any departure from the protocol goes to
  `DEVIATIONS.md` before the opening.
* **E5 stays as pre-registered** (author's decision). Do not change gates or
  populations.

## 3. Set up the new machine

```bash
git clone https://github.com/jigonzalez930209/eis-infer-paper.git
cd eis-infer-paper
scripts/setup_envs.sh                     # .venv/paper and .venv/autoeis (uv)
uv pip install --python .venv/autoeis/bin/python statsmodels openpyxl   # endpoint checks, one adapter
cargo build --release -p eis-pipeline --bin eis
cargo test --workspace                    # 488 tests on 2026-11-05
make check                                # paper gates
```

The working session used these versions:
* numpy 2.5.4 and scipy 1.18.1;
* pyimpspec 5.2.0, statsmodels 0.15.0 and openpyxl 3.1.5;
* the stable Rust toolchain.

The sealed synthetic draw regenerates byte-exact with them. It never has to
be regenerated, because the files and their SHA-256 are committed.

### The evaluation mirror

The scripts read the spectra from a mirror. On the original laptop it lives
at `~/eis-mirror-v03`, 5.1 GB, of which `benchmarks/` is 647 MB and
`data/real/` holds the raw sources.

Two ways to get it:

1. **Copy it** from the laptop (simplest):
   `rsync -a ~/eis-mirror-v03/ <new>:~/eis-mirror-v03/`.
2. **Rebuild it** from the v0.2 archive, following
   `scripts/campaigns_v03/CAMPAIGN_PLAN.md`
   (`setup_mirror.py --archive … --mirror …`). Then rebuild the four new banks:

   ```bash
   ln -s ~/eis-mirror-v03/data data                     # adapters read data/real
   python3 scripts/test3/fetch_sources.py               # checksummed downloads
   for b in soec-graz-stack pouch-wind-64ah perovskite-urjc metsupercap-edlc; do
     .venv/autoeis/bin/python -m scripts.adapters $b --out ~/eis-mirror-v03/benchmarks/$b
   done
   ```

   The adapters only parse and check signs; they run no engine. Every
   sampled spectrum carries the SHA-256 of its points in
   `test-3-manifest.json`. The opening script (still to be written, step 5)
   must verify them and refuse any mismatch, as `prospective_test.py` did.

Environment variables used by the development scripts:

```bash
export EIS_MIRROR=~/eis-mirror-v03
export EIS_DEV_WORK=~/eis-dev-work        # any scratch directory
```

### The development baseline

Build the paper engine's sources once, to compare the candidate against:

```bash
git worktree add /tmp/eis-baseline 10bb29f
(cd /tmp/eis-baseline && cargo build --release -p eis-pipeline --bin eis)
cp /tmp/eis-baseline/target/release/eis $EIS_DEV_WORK/eis-baseline
```

## 4. Reproduce the development results

```bash
cp target/release/eis $EIS_DEV_WORK/eis-c5
# synthetic endpoints (validation draw only)
.venv/autoeis/bin/python -I scripts/test3/synthetic.py --draw validation --out $EIS_DEV_WORK/s3val
python3 scripts/test3/runs.py dev-synthetic --binary $EIS_DEV_WORK/eis-c5 --name c5 \
  --draw $EIS_DEV_WORK/s3val --workers 4 --baseline baseline --baseline-binary $EIS_DEV_WORK/eis-baseline
# seed stability (dev-A, 11 seeds, full mode)
python3 scripts/test3/dev_stability.py run --binary $EIS_DEV_WORK/eis-c5 --name c5-A \
  --spectra paper/protocols/test-3/development/devA.txt --seeds 42,1,2,3,4,5,6,7,8,9,10 \
  --mode full --workers 4
python3 scripts/test3/dev_stability.py summary --name c5-A --aicc-tolerance 0.5
```

Run time on a 12-thread laptop:
* one full-mode run takes about 3 s;
* a 330-spectrum synthetic pass takes about 10 min;
* 50 × 11 stability runs take about 15 min.

## 5. Next steps, in order

1. ~~**Confirm c5 on a second synthetic draw** (seed 772201944).~~ Done
   2026-11-05: E1, E3, E4 and E8 hold. E3 has almost no margin (31/33);
   see `DEVELOPMENT.md`.
2. ~~**Target 1, seed stability (E2).**~~ Closed without a gain (S1 rejected;
   dev-B 25/50 for both engines). The notes below stay for later work.
   * Stronger neighbourhood search (`--neighbour-rounds 4 --neighbour-starts
     1024`) and 4 096 starts each gave 16/20, against 15/20, on dev-A20; that
     is not significant.
   * The remaining cause is a better circuit two edits away that only some
     seeds reach.
   * Candidates to try, on dev-A then dev-B:
     * deterministic multi-round exploration until the leader stops changing;
     * full-budget fits for second-round neighbours;
     * seeding the neighbourhood from every support-set model, not only the
       top 3.
   * Measure the CPU cost each time.
3. **Target 4, coverage.**
   * Check the Kramers–Kronig band on already-opened measured spectra: the
     replay of the first prospective sample (`paper/evidence/prospective-test-replay/`),
     whose 9 `zhu-zenodo` failures are low-frequency only.
   * Check that coverage on the measured development banks does not fall
     (E6/E7 non-inferiority).
4. ~~**Re-run dev-B**~~ Done: 25/50 for both engines.
5. **Phase 2 of the seal.** `scripts/test3/bind.py` and
   `scripts/test3/analyse.py` are written and dry-run tested on development
   data. Bind c5 in its own commit, push it, then open on the evaluation
   machine:
   `EIS_MIRROR=… python3 scripts/test3/analyse.py open --candidate <c5> --workers 14`.
6. **Update the paper** with the test-3 outcome, whichever way the gates go,
   and correct §2.2 (Randles).

## 6. Pitfalls already met

* MetSuperCap files use a decimal comma in some tables and lab-specific
  Im(Z) signs (INRIM −Im, WE +Im). The adapter asserts both; do not relax the
  assertions.
* The development harness used to compare selected circuits as raw strings
  outside the Top-5, which counted aliases (`L0-R0-…` versus `R0-L0-…`) as
  instability. It now uses `reports.canonical`, like E2.
* `synthetic.py` fails for some seeds (three separated arcs in a ~2-decade
  band). Pick another development seed; do not change the generator.
* Before acting on a hypothesis about the engine, verify it in the code.
  "Screening exhausts the budget" looked right and was false.

---

<a id="doc-08"></a>
### 08. `docs/INDEX.md`

**Path:** `docs/INDEX.md`  
**Size:** 7746 bytes · **Lines:** 124 · **SHA-256:** `9cddb3af6839e7f43c6eaabe13c0daa3a5ddf5b900276660489a3e915a136373`

# Project index

This page is a navigable map of the repository, with the entry points, the
verification gates and the review findings of the indexing pass of
2026-11-01. The authoritative content lives in the linked files; this index
only points to them and does not restate their numbers.

## 1. Entry points

| need | start here |
| --- | --- |
| what the project is and how to run it | `README.md` |
| run the engine on a spectrum | `docs/RUNBOOK.md` section 1 |
| method and frozen defaults | `docs/METHOD.md` |
| data, banks and splits | `docs/DATA.md`, `datasets/README.md` |
| what is and is not claimed | `docs/LIMITATIONS.md`, `paper/audits/CLAIM_MATRIX.md` |
| the published numbers | `paper/FINAL_NUMBERS.md`, `paper/results_registry.json` |
| the v0.3 engine (after the paper) | `docs/DIFFUSION_ENGINE.md`, `evidence/v0.3/` |
| reproduce a number | `docs/REPRODUCIBILITY.md`, `reproduction/README.md` |
| the public dataset | `corpus/README.md`, DOI 10.5281/zenodo.23835930 |
| all Markdown in one file | `ALL_MARKDOWN_DOCS.md` (generated) |

## 2. Code

Rust workspace (`Cargo.toml`, edition 2021, `forbid(unsafe_code)` in every crate; `crates/eis-py` is excluded and has its own workspace).

| crate | role | public entry points (`src/lib.rs`) |
| --- | --- | --- |
| `crates/eis-core` | spectra, circuit AST, impedance, ingestion, canonicalisation, split plans | `Circuit`, `Spectrum`, `ingest`, `canonicalize_series_time_constants`, `impedance_discrepancy` |
| `crates/eis-fit` | QC, Lin-KK, DRT, CNLS fitting, certification, ranking, uncertainty, decisions | `fit_circuit`, `certify_fit`, `drt`, `decide`, `covariance_from_fit` |
| `crates/eis-ml` | synthetic generation, features, MLP training and inference, OOD, calibration | `Dataset`, `Model`, `Train`, `features`, `fit_temperature`, `fit_ood` |
| `crates/eis-pipeline` | orchestration, reports, multiseed consensus, `eis` CLI | `analyze`, `analyze_path`, `generate_candidates`, `run_multiseed`, `write_artifacts` |
| `crates/eis-py` | PyO3 extension (module `eis_infer._eis_infer`), own Cargo workspace, built by maturin | `analyze_arrays`, `analyze_file`, `engine_version` |
| `python/` | `eis_infer` package: native or CLI backend, typed report, HTML report | `analyze`, `analyze_file`, `render_html` |
| `crates/eis-wasm` | WebAssembly surface for the D4.2 annotator (JSON in, JSON out) | `parse_circuit`, `fit` |

Module-level layout: `crates/<crate>/src/` (sub-directories such as
`fitting/`, `decision/`, `drt/`, `report/`, `multiseed/`, `trace/`) and
`crates/<crate>/tests/` (integration suites per concern, e.g.
`crates/eis-fit/tests/certification.rs`, `crates/eis-pipeline/tests/top5_*.rs`).

CLI binary: `eis` (crate `eis-pipeline`, `src/main.rs`); subcommands `analyze`
and `multiseed`. Build: `cargo build --release -p eis-pipeline --bin eis`.

## 3. Schemas and configuration

- `schemas/` — JSON Schema contracts: result, quality report, frequency split,
  Top-5 (and external comparison, analysis), decision state (and extended),
  model-set decision, multiseed consensus, confidence set.
- `configs/seeds-critical.json`, `configs/seeds-confirmation.json` — frozen seed panels.
- `Cargo.toml` — workspace members and the `test`, `release` and `eval` profiles.
- `rust-toolchain.toml`, `.cargo/config.toml`, `requirements.txt` — toolchain and Python deps.

## 4. Data

| path | content |
| --- | --- |
| `datasets/banks/<bank>/` | evaluated spectra, `truth.csv`, `params.csv` or `labels.csv`, `manifest.json` (17 banks) |
| `datasets/CHECKSUMS.txt`, `datasets/README.md` | checksums and dataset guide |
| `corpus/` | normalized engine-ready corpus guide: format, provenance, licence notes, manifest, checksums, DOI |
| `corpus/legacy/` | superseded upload and archive scripts, kept for provenance |
| `reproduction/data/spectrum-0{1,2,3}.csv` | smoke inputs for the quick start |
| `models/eis-model.json`, `models/eis-model-cpu.json` | trained model artifacts (format v2); see `models/README.md` |

## 5. Paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` / `.pdf` | manuscript source and compiled PDF |
| `paper/SUPPLEMENT.md` / `.pdf` | supporting information |
| `paper/complete.tex` | single-file LaTeX build (manuscript + supplement) |
| `paper/tables/final/`, `paper/figures/final/` | final tables and figures, regenerated from evidence |
| `paper/evidence/<study>/` | frozen evidence per study (`summary.json`, CSVs, READMEs) |
| `paper/results_registry.json` | canonical source of every `{{R-...}}` token |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, highlights, availability statements, checklist |
| `paper/manifests/` | sealed and opened manifests for confirmation and final test |
| `paper/CHECKSUMS.json` | checksums of the paper artefacts |

## 6. Scripts

| path | responsibility |
| --- | --- |
| `scripts/paper/` | `verify.py` (gate), `tables.py`, `figures.py`, `make_pdf.py`, `checksums.py`, `registry_tokens.py`, `capsule.py`, `consistency.py` (registry/evidence/reference cross-checks) |
| `scripts/evaluation/` | evaluation layer (runner, baselines, audits, denominators, multiseed, figures, registry) |
| `scripts/reproduce/` | campaign and identifiability re-runs, `native147_engine.py`, `class_agreement.py` |
| `scripts/adapters/` | one adapter per source bank, shared logic in `common.py` |
| `scripts/corpus/` | normalized corpus build and Zenodo upload |
| `scripts/tests/` | Python unit tests (`test_paper.py`) |
| `scripts/verify.sh`, `scripts/check-file-size.sh`, `scripts/mem-guard.sh` | full verification, 500-line budget, memory-guarded heavy runs |

## 7. Verification

| gate | command | state at this pass |
| --- | --- | --- |
| paper gate (tokens, tables, references, schemas, checksums) | `make check` | PASS |
| file-size budget (≤ 500 lines per `.rs`) | `scripts/check-file-size.sh` | PASS |
| Python unit tests (6) | `python3 -m unittest discover -s scripts/tests -t . -q` | PASS |
| formatting, clippy, Rust tests | `scripts/verify.sh` | not run in this pass (heavy) |

## 8. Review findings

Two review passes (2026-11-01). The first pass items 1-3 below are resolved; the
second pass corrected parsimony denominators, the class metric, reference
metadata and several text contradictions (see the commit history).

1. **Resolved.** The `benchmarks/expert-100/` reference in `crates/eis-wasm/src/lib.rs` now says the benchmark is external; `scripts/evaluation/consolidate_docs.py` still lists it as an optional path.
2. **Resolved.** `scripts/check-file-size.sh` now cites `CONTRIBUTING.md`.
3. **Resolved.** `paper/EIS-INFER-complete.pdf` is listed in the README paper table.
4. **Local credential in the working tree.** `.env` holds a Zenodo API key. It
   is gitignored and has never been committed. Rotate the key if the working
   copy is ever shared.
5. **Generated and local-only trees.** `target/`, `runs/` and `__pycache__/`
   are gitignored and are not part of the release.
6. **Resolved.** Class stability is 34/100 (alias-normalised) and the DRT-ablation class agreement is 231/304; both are recomputed from committed per-run rows by `scripts/reproduce/class_agreement.py`.
7. **Resolved.** The B0/B6/B7 rows and `R-B7-DEV-CPR` are backed by `paper/evidence/internal_baselines/stored_baselines.json`; the 1 316 denominator is the 1 308 answered plus 8 labelled abstentions.

## 9. Conventions

- Numbers come from `paper/results_registry.json`; tables and figures are
  regenerated from `paper/evidence/` and never retyped.
- Claims are bounded by `docs/LIMITATIONS.md`; new claims need a matching row
  in `paper/audits/CLAIM_MATRIX.md`.
- Source files stay at or under 500 lines (`scripts/check-file-size.sh`).

---

<a id="doc-09"></a>
### 09. `docs/LIMITATIONS.md`

**Path:** `docs/LIMITATIONS.md`  
**Size:** 7657 bytes · **Lines:** 142 · **SHA-256:** `7eec5824dfcab4baf4e9314710c3c38011a576ff66a1b9ef59dc4a3a2659bd18`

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
All values below are from the final engine (`paper/results_registry.json`).

- The production Top-1 is stable on 47/100 of the critical 100 × 20 spectra and
  the raw Top-5 on 17/100 at 1 024 starts. This is a measured limitation.
- The 100 × 20 causal audit classifies 19 000/19 000 seed pairs: 76.5 %
  stable, 23.0 % candidate-set change, 0.4 % AICc-order change and 19 alias-only pairs.
- The 1 024-start budget is retained. 512 starts reproduce the 1 024-start Top-1
  on 87.7 % of 1 000 spectrum–seed pairs; no adaptive policy reached the 95 % gate
  (the adaptive replay was run on an earlier build).
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- The full Top-5 per-model campaign reports 750/750 models, 64.5 % bootstrap
  success and 98.5 % finite profiles.
- `TopologyDependent` is a native state for a mixed Top-5.
- DRT is useful for candidate generation: on 304 synthetic spectra, Top-5 recall
  228 vs 200 and Top-1 truth 222 vs 195 without DRT.
- L-curve is the production DRT selector; GCV/mGCV/LOO over-resolve on this
  grid.
- Track C and Track D are controls, not a leaderboard. Track D native workflow:
  workspace 126/147 canonical vs AutoEIS 11/147 on the supported sample, where
  AutoEIS cannot express the W, Wo, Ws and Gerischer families (not a comparison of
  accuracy); the
  equal-CPU subset answers 14/14 vs 0/14 at 60 CPU-seconds per spectrum.
- The integrated 300-spectrum matrix shows no candidate that dominates the
  baseline.
- Re-evaluation set B answers 96.7 % (145/150) and set C 96.0 % (96/100), with
  median held-out relative RMSE 5.24e-3 and 6.14e-3; both sets were opened during
  development and used to choose the final configuration
  (`paper/evidence/engine_comparison.json`), so they are development estimates.
- The prospective sealed test (100 spectra, 19 banks outside every partition, whose
  earlier sample informed the Lin-KK rule) answers 72.0 %
  (72/100) with median held-out relative RMSE 6.67e-3: it fails the coverage gate.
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
- "Equivalent-circuit selection is unstable in general": the instability was
  measured with one engine and is mainly seed-dependent candidate discovery.
- "Sets B and C confirm the engine": the final configuration was chosen with them.
- "`LibraryInsufficient` shows that the circuit is missing from the library": it
  means no acceptable fit within the library.
- Any reading of the BatteryDEV or `corrosion-bayesian-sets` results as results on
  measured spectra.
- "The decision states are correct": they were never checked against spectra of
  known circuit.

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

The record is deliberately reported including its failures. The values in this
section are those of the builds that opened each set at the time, not of the final
engine:

- First confirmation: 150 spectra, coverage 86.7 % (130/150), NO-GO.
- Diagnostic replay: coverage 150/150; the 20 `data_invalid` cases were a
  quality-report artefact of the split; not promotional.
- Corrected set A: QC-before-split plus a strict ratio gate; 54.7 % (82/150), NO-GO.
  Sixty-three of the 68 abstentions came from a 4-points-per-parameter clause
  frozen without calibration.
- Corrected set B (disjoint from set A): the ratio clause became a warning; coverage 96.0 % (144/150), GO.
- Sealed final test: 96.0 % (96/100), GO. Disjoint from A and B; opened once after the set-B GO.
- First prospective sealed test (23-bank pool): 70.0 % (70/100), opened once with an
  earlier build; replayed with the final engine at 69.0 % (69/100).
- Final engine: every campaign rerun; the four sets above become re-evaluation sets
  (set B 96.7 %, set C 96.0 %), and a second prospective sealed test, frozen before
  its run, answers 72.0 % (72/100), NO-GO on coverage.

The first corrected NO-GO remains published. The re-evaluation and sealed sets are
closed and are never reused as confirmation.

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
- The critical 100 × 20 stability campaign ran in quick mode (four base library
  candidates, no structural enumeration); it was not repeated in full mode.
- 1 316 of the 2 969 development spectra and the whole held-out front are synthetic
  or noise-free (BatteryDEV fits below 1e-6 relative RMSE; corrosion sets generated
  with 2 % noise); the tuning set holds 108 such spectra of 172.
- The internal held-out front and two rules of the decision cascade were
  development-exposed (commit `02ea22a`, `engine_comparison.json`).
- The validity states have not been validated against the synthetic banks of known
  circuit.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- the full development history and historical tags;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

Those are either in the private archive, in the manuscript/supplement, or in
the published evidence record.

---

<a id="doc-10"></a>
### 10. `docs/METHOD.md`

**Path:** `docs/METHOD.md`  
**Size:** 12267 bytes · **Lines:** 259 · **SHA-256:** `d3d7d35e86db11a0dd11611d3be5d99631a493aa26d2a46b109db07c77e8c4cf`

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
  -> candidate generation (library)
  -> CNLS fitting and certification
  -> nesting-consistent continuation and repair
  -> neighbourhood search (evidence-gated)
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
| distributed elements | W, Wo, Ws, G (default); Wog, Wsg, Gf, Gs, Wsph opt-in |
| nesting-consistent fitting | on: no model fits worse than a model it contains |
| neighbourhood search | on: 3 best + best diffusion model; ΔAICc ≥ 2 over parent and library |
| neighbour / continuation starts | 256 random + warm / warm only |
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

The 304-spectrum ablation (final engine) reports Top-5 recall 228/304 with DRT
vs 200/304 without it, Top-1 truth 222 vs 195, at +6.9 % median time. This is a
candidate-generation effect.

## 10. Fitting, certification and ranking

Each candidate is fitted with LM. The fit records convergence, certification,
parameter intervals, Jacobian rank and relative covariance. The raw AICc ranking is the reference. The production policy applies the frozen
parsimony window and is reported separately from the raw order. `LibraryInsufficient` is an absolute-fit and
certification gate evaluated before information criteria.

The library pass is followed by the nesting-consistent continuation: a model
`B` that contains `A` (one edit away) must satisfy `RSS_B ≤ RSS_A`; every model
is refitted from the embedding of its best submodel, one nesting level at a
time, by local refinement only, and surviving inversions are reported as
warnings. The evidence-gated neighbourhood search then fits one-edit variants of
the best models; a neighbour is kept only if it beats its parent and the best
library model by ΔAICc ≥ 2 (`docs/DIFFUSION_ENGINE.md`).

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

<a id="doc-11"></a>
### 11. `docs/MULTISEED_CONSENSUS_PROTOCOL.md`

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

<a id="doc-12"></a>
### 12. `docs/PENDING_TASKS.md`

**Path:** `docs/PENDING_TASKS.md`  
**Size:** 5040 bytes · **Lines:** 47 · **SHA-256:** `163ee0c574d28717659db351b62fa48084a62629bca683393a1376631c18cc8f`

# Pending tasks

Items that the manuscript cannot close with the data available in this
repository. Each one names what blocks it and how it will be checked, so that
a later session can pick it up without re-deriving the context. The manuscript
marks every open item with `xxxx`; `grep -n xxxx paper/MANUSCRIPT.md` finds them.

Status key: **open** (needs work), **blocked** (needs data or a decision that is
not in the repository), **done** (kept for the record).

## Manuscript values

| # | item | where | status | what it needs | how it is checked |
| --- | --- | --- | --- | --- | --- |
| 1 | Identity, Nyquist/Bode and parameter states of the case-study spectrum (Figure 2) | Results 3.2 | done | `scripts/paper/case_study.py`; `paper/evidence/case_study/case.json`; Figure 2 built (galeotti-lipo LiPO_1-c045-s019) | `scripts/paper/case_study.py` (to write); the figure is built by `make figures` |
| 2 | AICc re-scoring of the harmonised set: 115/147 is a post-hoc reanalysis | Results 3.4 | done | `scripts/evaluation/harmonized_aicc.py` reproduces 115/147 and 34/147 with the final engine (`paper/evidence/harmonized_150/aicc_rescore.json`) | the script's output must reproduce 115/147 and 34/147 |
| 3 | Share of the 115/147 → 126/147 gap due to candidates outside the seven shared circuits, and to the parsimony window | Results 3.4 | done | full-pool AICc 100/147 (outside candidates −15), parsimony window +26 → 126/147 | a table with the two contributions summing to the gap |
| 4 | Count of spectra that pass every earlier gate and reach `StableSelection` in the 20-seed critical sample | Results 3.7 | done | 7/100 reach the last check (88 PNI, 5 TD); `scripts/evaluation/aggregate_decisions.py`, `paper/evidence/stability_100x20_full/decision_states.json` | count from the stored decisions, or re-run the decision with `from_aggregate` |
| 5 | Source of the RMSE limit (8.9 × 10⁻³) in Figure 7B | Figure 7 | done | 1.5 × design median 5.93e-3 in the archived `v3_1_confirmation.py` GATES; `paper/evidence/confirmation-set-b/gates.json` | a file under `paper/manifests/` with the value and its date |
| 6 | Meaning of "rank" in Figure 6B (assumed: position in the AICc order) | Results 3.5 | open | the code of `top5_uncertainty_150` | a line in `paper/evidence/top5_uncertainty_150/README` or a code reference |
| 7 | Status of the v0.3 campaigns (fraction of queues complete) | Methods 2.14, Limitations | done | all queues complete (`scripts/campaigns_v03/CAMPAIGN_PLAN.md`) | the status line in Methods 2.14, updated from the queue logs |
| 8 | v0.3 results (Table of the separate version) | Methods 2.14 | done | Results 3.11 and Table S19; registry `R-V03-*` (`scripts/paper/v03_registry.py`) | a separate results section; never pooled with v0.2 |

## Decisions

| # | decision | status | owner |
| --- | --- | --- | --- |
| D1 | The harmonised track keeps the minimum-RMSE rule as its registered endpoint (34/147). The AICc result is post hoc. | decided (editorial) | author |
| D2 | Envelope presence rates come from `paper/evidence/split_envelope_design/results.csv` (1 763 of 1 800 valid). | decided (editorial) | author |
| D3 | The 90 % coverage line was removed from Figure 7 because it has no source in the repository. | decided (editorial) | author |

## Reproducibility

| # | item | status | what it needs |
| --- | --- | --- | --- |
| R1 | The paper pipeline (figures, tables, PDF, registry, references, checksums) reads only from inside the repository. Checked by `scripts/paper/selfcontained.py`. | done | — |
| R2 | Python environments live in `.venv/` (gitignored), built by `scripts/setup_envs.sh` with `uv`. `.venv/paper` rebuilds the paper; verified. | done | the script has to finish on a clean machine and `.venv/paper` has to rebuild the figures |
| R3 | The AutoEIS environment is `.venv/autoeis` (it was `~/.cache/eis-autoeis-venv`). `setup_autoeis.py --check` reports EquivalentCircuits 0.3.1 and Optim 1.7.0; verified. | done | same as R2 |
| R4 | The v0.2 archive (`~/Downloads/eis-infer-rs-v0.2`, 9.4 GB: `benchmarks/` 3.2 GB and `data/` 6.2 GB) is not in the repository. The campaign harness (`scripts/campaigns_v03/setup_mirror.py`) reads it. | blocked | the archive is large and mostly regenerable outputs. The inputs that the paper uses are already in `datasets/` (25 MB). The raw data should come from `scripts/fetch_datasets.py` with the checksums in `datasets/CHECKSUMS.txt`. |
| R5 | Campaign outputs are not committed (`mirror`, `results/`, `runs/`). Only the summaries in `paper/evidence/` are. | done | — |
| R6 | `CHECKSUMS.json` and `EIS-INFER-complete.pdf` are out of date. | done | run `make paper`, then `python3 scripts/paper/checksums.py --write`, then rebuild the combined PDF |

## Notes for the next session

- Running `scripts/setup_envs.sh` takes several minutes (Julia for AutoEIS).
- Figures are regenerated with `make figures` using `.venv/paper`. The matplotlib
  version changes the bytes of every PNG and SVG, so commit the figures in one batch.

---

<a id="doc-13"></a>
### 13. `docs/REPRODUCIBILITY.md`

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

<a id="doc-14"></a>
### 14. `CONTRIBUTING.md`

**Path:** `CONTRIBUTING.md`  
**Size:** 1666 bytes · **Lines:** 48 · **SHA-256:** `63a4e42a0c2446e85ea4a4c486fd7dca2d60530cc28565d3a8beef2499614998`

# Contributing

This is the paper release repository (private during review). Changes should preserve the frozen results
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

<a id="doc-15"></a>
### 15. `corpus/DATASET-README.md`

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

<a id="doc-16"></a>
### 16. `corpus/DOI.md`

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

<a id="doc-17"></a>
### 17. `corpus/FORMAT.md`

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

<a id="doc-18"></a>
### 18. `corpus/LICENSE-NOTES.md`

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

<a id="doc-19"></a>
### 19. `corpus/PROVENANCE.md`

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

<a id="doc-20"></a>
### 20. `corpus/README.md`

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

<a id="doc-21"></a>
### 21. `corpus/ZENODO.md`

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

<a id="doc-22"></a>
### 22. `corpus/legacy/COMPONENTS.md`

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

<a id="doc-23"></a>
### 23. `corpus/legacy/DELETION-REQUEST.md`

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

<a id="doc-24"></a>
### 24. `corpus/legacy/DOIS-raw.md`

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

<a id="doc-25"></a>
### 25. `corpus/legacy/LICENSE-NOTES-raw.md`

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

<a id="doc-26"></a>
### 26. `corpus/legacy/README.md`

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

<a id="doc-27"></a>
### 27. `corpus/legacy/REASSEMBLE-raw.md`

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

<a id="doc-28"></a>
### 28. `corpus/legacy/zenodo/complete-readme.md`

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

<a id="doc-29"></a>
### 29. `datasets/README.md`

**Path:** `datasets/README.md`  
**Size:** 4525 bytes · **Lines:** 92 · **SHA-256:** `24f47326502d257cb1ee21adc3163fbdd21398df02fdd40e1502cf8ef1aed584`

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

`banks/eisbench-d` is not used by the paper: it is the diffusion-complete
synthetic bank of the v0.3 engine (`docs/DIFFUSION_ENGINE.md`), generated by
`crates/eis-pipeline/examples/diffusion_bench.rs`.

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

<a id="doc-30"></a>
### 30. `docs-site/README.md`

**Path:** `docs-site/README.md`  
**Size:** 1415 bytes · **Lines:** 31 · **SHA-256:** `cfbff4d6d99930a9c3ae3e356ea7ba890a1c0ff72395df9b1cb70e9ec3b2f5b1`

# EIS-Infer documentation site

VitePress + Tailwind. Three sections: **Guide** (installation, configuration,
outputs), **Algorithms** (every stage of the pipeline, with animated SVG
figures) and **API** (WebAssembly, Python, CLI and the Rust crates).

```bash
npm install
npm run wasm      # build the WebAssembly module for the playground (needs wasm-bindgen-cli 0.2.129)
npm run dev       # live preview
npm run build     # regenerate the references, then build .vitepress/dist
```

## Generated pages

Never edit these by hand; `npm run gen` rewrites them:

| page | generator | source |
| --- | --- | --- |
| `api/cli-reference.md` | `scripts/gen_cli.py` | `eis <command> --help` (`EIS_BIN`, else `target/release/eis`) |
| `api/rust/eis-*.md` | `scripts/gen_rust_api.py` | the `pub use` items of each crate's `lib.rs` |
| `public/icons/*.svg`, `logo.svg`, `favicon.svg` | `scripts/gen-icons.mjs` | `.vitepress/theme/icons.mjs` |

## Layout

| path | content |
| --- | --- |
| `.vitepress/config.mts` | navigation, sidebar, search, Tailwind plugin |
| `.vitepress/theme/components/anim/` | one animated SVG per algorithm (`<AnimFrame>` pauses them off-screen and offers a replay) |
| `.vitepress/theme/components/WasmPlayground.vue` | the live WebAssembly playground (module in `public/wasm/`, fit in a worker) |
| `.vitepress/theme/icons.mjs` | the icon set, single source for the inline icons and the files |

---

<a id="doc-31"></a>
### 31. `docs-site/algorithms/candidates.md`

**Path:** `docs-site/algorithms/candidates.md`  
**Size:** 2672 bytes · **Lines:** 50 · **SHA-256:** `3f7e99d69b905ad6c6446fe0967f8812ceef0bd5f5f4ca739b3b524ab4efee43`

# Candidate generation

The engine does not search every circuit. It fits a **declared library**,
gated and sized by the data, and then explores the one-edit neighbourhood of
the best fits.

<AnimFrame caption="Each tier contributes circuits to one pool; canonical duplicates are merged and every survivor gets data-derived boxes.">
  <AnimCandidates />
</AnimFrame>

## Tiers

| tier | proposes | when |
| --- | --- | --- |
| literature | the published circuits of the development banks: Randles with W, Wo, Ws; series Ws, G; two Gerischers; corrosion coatings; the two-arc finite-diffusion cell circuit | always |
| heuristic | one- and two-arc ZARC families, mixed CPE/C | always |
| inductive | `L0-R0` with one, two or three ZARCs | always; diffusion-tailed variants when the DRT sees an inductance |
| data-gated | blocking electrode (`R0-C1`, `R0-CPE1`), parallel-first ladders, the low-frequency adsorption loop `R0-p(CPE1,R1-p(R2,L1))` | when the spectrum shows the signature |
| DRT structural | one arc per persistent in-band peak, up to `--max-elements` | full mode |
| diffusion tier | Randles with a Gerischer; with `--extended-diffusion` the generalised elements | always / opt-in |
| ML | the top-k classes of a trained model | with `--model` |

The pool is deduplicated by `commutative_signature` and capped by
`--max-candidates` (16 in full mode); the literature and data-gated shapes
have reserved slots, so a tight budget never drops them.

## Parameter boxes

Every candidate gets one box per parameter (`eis_fit::fitting::data_ranges`),
derived from the spectrum's scales (`DataScale`) and the relaxation blocks the
DRT resolved inside the band; unresolved blocks get a seed from the scale. The
multistart draws its starts inside these boxes. The WebAssembly `fit` uses the
same function, so the browser and the engine fit with the same boxes.

When a fit ends with a free parameter on a bound and a relative RMSE above
the widening gate, only the active edge opens (scale parameters by three
decades, CPE exponents to [0.05, 1]) and the fit is polished again.

## Data signatures

| signature | test |
| --- | --- |
| inductive (high frequency) | the DRT fits a positive series inductance |
| low-frequency loop | a capacitive arc and ≥ 2 of the lowest-frequency fifth with Z'' > 1 % of the largest capacitive \|Z''\| |
| blocking | low-frequency phase below −60° and \|Z\| still rising |
| diffusion | low-frequency phase below −40° with a growing \|Z''\| |
| parallel-first | min Z' ≤ 3 % of max \|Z\| |

`eis_pipeline::candidates::generate_candidates` · `CandidateOptions` ·
`--candidates` replaces the library with an explicit list.

---

<a id="doc-32"></a>
### 32. `docs-site/algorithms/circuit-dsl.md`

**Path:** `docs-site/algorithms/circuit-dsl.md`  
**Size:** 3261 bytes · **Lines:** 73 · **SHA-256:** `cd72e1efcb88ce5ed2a1fb319fc4463216a5ea7cdd260d994608c70f16bb4273`

# Circuit language

Every circuit is a code such as `R0-p(R1,CPE1)-Wo1`: `-` is series, `p(…,…)`
is parallel, and each element is a kind followed by an identifier.

<AnimFrame caption="Parsing: tokens become schematic elements, and the parameters come out in depth-first order.">
  <AnimCircuitDsl />
</AnimFrame>

## Grammar

```text
circuit  := series
series   := term ('-' term)*
term     := element | parallel
parallel := 'p' '(' series (',' series)+ ')'
element  := kind identifier
```

`identifier` is alphanumeric or `_`; whitespace around symbols is allowed.
The parser rejects empty codes, unknown elements, duplicate identifiers,
unbalanced parentheses, a parallel block with one branch, and circuits deeper
or larger than `MAX_DEPTH` / `MAX_ELEMENTS`.

## Elements

| token | element | impedance | parameters |
| --- | --- | --- | --- |
| `R` | resistor | R | `R` |
| `C` | capacitor | 1 / (jωC) | `C` |
| `L` | inductor | jωL | `L` |
| `CPE` | constant-phase element | 1 / (Q (jω)ⁿ) | `Q`, `n` |
| `W` | semi-infinite Warburg | σ (1 − j) / √ω | `σ` |
| `Wo` | finite Warburg, reflective | R coth(√(jωτ)) / √(jωτ) | `R`, `τ` |
| `Ws` | finite Warburg, transmissive | R tanh(√(jωτ)) / √(jωτ) | `R`, `τ` |
| `G` | Gerischer | R / √(1 + jωτ) | `R`, `τ` |

Opt-in with `extended_diffusion`:

| token | element | impedance | parameters |
| --- | --- | --- | --- |
| `Wog` | anomalous finite Warburg, reflective (blocking transmission line) | R coth(x)/x, x = (jωτ)^φ | `R`, `τ`, `φ` |
| `Wsg` | anomalous finite Warburg, transmissive | R tanh(x)/x, x = (jωτ)^φ | `R`, `τ`, `φ` |
| `Gf` | fractal Gerischer | R / (1 + jωτ)^α | `R`, `τ`, `α` |
| `Gs` | finite-length Gerischer | R / (√(1+jωτ) · tanh(φ √(1+jωτ))) | `R`, `τ`, `φ` |
| `Wsph` | bounded spherical diffusion | R tanh(x) / (x − tanh(x)), x = √(jωτ) | `R`, `τ` |

## Parameter order

Parameters are numbered depth-first, left to right, and named
`<element>.<parameter>` for multi-parameter elements:
`R0-p(R1,CPE1)-Wo1` → `[R0, R1, CPE1.Q, CPE1.n, Wo1.R, Wo1.tau]`. Every
interface (reports, Python, WebAssembly) uses this order.

## Canonical signatures

Two codes can describe the same model: `p(R1,C1)` and `p(C2,R2)` differ only
in names and branch order. The engine compares circuits by signature:

| signature | ignores | keeps | used for |
| --- | --- | --- | --- |
| `commutative_signature` | names, series and parallel order | the exact element kinds | deduplicating candidates (the report's `canonical`) |
| `equivalence_signature` | also the exact kind inside a class (C ≈ CPE, every diffusion element is `D`) | the structural class | grouping variants (the report's `class`) |
| `index_free_signature` | identifiers | kinds, per subtree | structural comparisons |

Two circuits with the same `commutative_signature` are the same model. Two
circuits with the same `equivalence_signature` are **variants** of one
structure (for example `…-W1`, `…-Wo1`, `…-Ws1`): the fit can separate them
only through their extra degrees of freedom, so the report shows the class
next to the winner.

`parse_circuit` in WebAssembly returns the equivalence signature, for
example `s(R-p(R,C)-D)` for `R0-p(R1,CPE1)-Wo1`.

---

<a id="doc-33"></a>
### 33. `docs-site/algorithms/consensus.md`

**Path:** `docs-site/algorithms/consensus.md`  
**Size:** 1854 bytes · **Lines:** 44 · **SHA-256:** `c759aeb2a46fed098019747f0d0158cac2f790280aa4d79b589cf07c10918cc5`

# Multiseed consensus

A single seed's answer can be an accident of the starting points. The
multiseed protocol runs the complete analysis over a frozen panel of seeds and
aggregates the results by canonical signature.

<AnimFrame caption="Eleven seeds vote; the modal model is chosen by 8 of 11 (0.73): AmbiguousSelection.">
  <AnimConsensus />
</AnimFrame>

## Protocol

1. Run the analysis with each seed of the panel (standard: 42, 1, …, 10;
   critical: 42, 1, …, 19), each at the full multistart budget.
2. Aggregate the raw Top-K of every seed by canonical signature: per model,
   the seed frequency, top-1 and top-3 counts, mean and median rank, AICc
   statistics, certification and identifiability counts.
3. Classify every pair of consecutive seeds: stable, a change of the
   candidate set, an AICc reorder of the same set, or an unresolved
   transition.
4. Report the modal top-1, its frequency, the pairwise Jaccard overlap of the
   Top-5 sets and Kendall's τ of their orders.

## Reading the frequencies

The frequency of a model is the fraction of seeds whose top-1 it is. It is
**descriptive**: it measures reproducibility under the protocol, not the
probability that the circuit is the true mechanism.

| modal frequency | state |
| --- | --- |
| ≥ 0.80 | `StableSelection` |
| ≥ 0.50, or several structural classes | `AmbiguousSelection` |
| < 0.50 | `NoConsensus` |

## Where instability comes from

Seed-to-seed changes are mostly changes of the **candidate set**: a
neighbour that one seed admits and another does not, because its evidence
over the library sits near the admission threshold. Reorders of an unchanged
set are rare, thanks to the nesting-consistent fitting.

`eis multiseed` · `eis_pipeline::multiseed::{run_multiseed, consensus_from_evidence}` ·
`eis_pipeline::report::model::analysis::AggregatedTop5`

---

<a id="doc-34"></a>
### 34. `docs-site/algorithms/decision.md`

**Path:** `docs-site/algorithms/decision.md`  
**Size:** 1958 bytes · **Lines:** 45 · **SHA-256:** `7ac1537f24cbb62edf26524d62acf93d44264ca2e4d5b27e195c971a1a7759db`

# Decision cascade

The decision state summarises the evidence of the whole model set. The rules
are evaluated in a fixed order and the first match wins.

<AnimFrame caption="Three spectra fall through the cascade and stop at different rules.">
  <AnimDecision />
</AnimFrame>

## Order

1. **Validity of the data** — `DataInvalid`, `TrainSubsetInsufficient`.
2. **Adequacy of the library** — `LibraryInsufficient` (no certified model,
   or best relative RMSE above 0.10).
3. **Optimisation** — `OptimizationUnresolved` (more than 5 % of seed
   transitions unresolved).
4. **Prediction** — `PredictionUnstable` (envelope spread > 0.20).
5. **Parameters** — `ParametersNotIdentifiable` (primary model),
   `TopologyDependent` (mixed identifiability within ΔAICc ≤ 8).
6. **Competition** — `PredictivelyEquivalent` (competitors agree).
7. **Consensus** — `NoConsensus` (< 0.50), `AmbiguousSelection` (< 0.80 or
   several structural classes), `StableSelection` (≥ 0.80).

The order is deliberate: invalid data dominate everything; an empty library
dominates the model questions; instability of the optimisation or of the
prediction dominates a nominal selection; parameter warnings dominate a
topology consensus.

## Two axes

The **validity axis** (rules 1–8) can be evaluated on a single run. The
**consensus axis** (rules 9–11) needs the top-1 of several seeds; in a single
run the aggregate has one seed. A spectrum is reported as stable only when
it passes every validity check *and* the seeds agree.

## Not calibrated

Every state carries `calibrated: false`. The thresholds are explicit and
configurable (`DecisionCriteria`); they describe the evidence, they do not
estimate the probability that a circuit is true.

The full table with reason codes and recommended actions is in the guide:
[Decision states](/guide/decision-states).

`eis_pipeline::report::model::analysis::{ModelSetDecision, DecisionCriteria, DecisionState}`

---

<a id="doc-35"></a>
### 35. `docs-site/algorithms/drt.md`

**Path:** `docs-site/algorithms/drt.md`  
**Size:** 1845 bytes · **Lines:** 51 · **SHA-256:** `f0948c51a7e342701a8017c85eb4c93dfe3c5ad5636305a9d81663196855e68c`

# Distribution of relaxation times

The DRT writes the polarisation part of the impedance as a continuous sum of
RC elements, γ(ln τ). In EIS-Infer it is an **auxiliary**: its peaks propose
arcs and set the parameter boxes of the candidates. It is not evidence of a
mechanism.

<AnimFrame caption="The regularisation sweep: over-smoothed, the L-curve corner (two resolved peaks), over-fitted. The persistent in-band peaks become parameter boxes.">
  <AnimDrt />
</AnimFrame>

## Formulation

```text
Z(ω) ≈ R∞ + jωL + Σᵢ γᵢ / (1 + jωτᵢ),   γᵢ ≥ 0
min ‖W (A γ − Z)‖² + λ ‖γ‖²
```

The grid has 10 points per decade of τ (at most 200), weighted by 1/|Z|, with
an optional series inductance. The non-negative, Tikhonov-regularised problem
(TR-NNLS) is solved over a grid of λ, and the L-curve corner chooses λ.

## Peaks

A peak is kept when it

- reaches 5 % of the largest γ (`--drt-peak-threshold`);
- persists across the regularisation grid in at least 80 % of the solutions
  (`--drt-min-persistence`);
- lies **inside the measured band**: a peak beyond the band describes a
  process the measurement cannot see.

## What the DRT feeds

- the number of in-band peaks drives the structural enumeration (one arc per
  peak);
- the peak positions and areas set data-derived boxes for the time constants
  and resistances (`data_ranges`);
- the inductance flag gates the inductive library variants.

A 304-spectrum ablation found that removing the DRT source lowers the Top-1
truth on synthetic spectra from 73.4 % to 64.8 %: the gain is in candidate
generation.

## Alternatives

`--drt-method tr-rbf` (Gaussian radial basis functions) is an audit solver.
GCV, modified GCV and leave-one-out were evaluated as λ selectors and not
adopted.

`eis_fit::drt::drt` · `DrtConfig` · `DrtReport` · `DrtPeak`

---

<a id="doc-36"></a>
### 36. `docs-site/algorithms/identifiability.md`

**Path:** `docs-site/algorithms/identifiability.md`  
**Size:** 2518 bytes · **Lines:** 60 · **SHA-256:** `61c880c5b4738f8499deb7f1b87012024e9445f194ca0728976153b030fec774`

# Identifiability

A well-fitting circuit can still have parameters that the data do not
determine. EIS-Infer decides identifiability with the **profile likelihood**
for every model that competes (ΔAICc ≤ 8, at most five), and reads every
parameter inside its own circuit.

<AnimFrame caption="Left: the profile rises above the 95 % threshold within a factor of two on both sides. Right: a one-sided valley — the local standard error can miss it, the profile does not.">
  <AnimIdentifiability />
</AnimFrame>

## The profile check

For each parameter θⱼ of a fit with residual sum of squares RSS:

1. fix θⱼ at θ̂ⱼ / 2 and refit the other parameters (warm start plus three
   random starts);
2. fix θⱼ at 2 θ̂ⱼ and refit likewise;
3. θⱼ is identifiable when both refits exceed

```text
RSS + 3.84 · σ²,   σ² = RSS / (2N − k)
```

— the 95 % likelihood-ratio threshold for one parameter: the data determine
θⱼ within a factor of two. A side that the box clamps onto θ̂ⱼ, or a refit that
fails, counts as not determined; a parameter at a bound is never identifiable.
A model is identifiable when all its parameters are.

## Why not the local standard error

The local criterion (relative standard error from the covariance below 0.5)
is a quadratic approximation at the optimum. A flat or one-sided valley — a
resistance that can grow without bound, an exponent pinned near 1 — defeats
it. The local value is still reported (and used by single fits, such as the
WebAssembly `fit`); the decision uses the profile.

## Parameters across circuits

| state | meaning |
| --- | --- |
| `within_model_stable` | determined, and the same physical quantity in competing circuits |
| `topology_dependent` | determined inside its circuit, but a competing circuit gives it another value |
| `bound_limited` | at a box bound |
| `not_identifiable` | not determined by the data |

Positional names (`R1`, `CPE1`) do not guarantee that two circuits describe
the same process. Parameters are never averaged across non-homologous models.

## Effect on the decision

- the primary model not identifiable → `ParametersNotIdentifiable`;
- identifiable and non-identifiable models within ΔAICc ≤ 8 →
  `TopologyDependent`.

The bootstrap, the full profile curves (`--profile-points`) and the
sensitivity variants (weighting, truncation, robust loss) are reported in
`uncertainty/report.json` in full mode.

`eis_fit::uncertainty::{profile_identifiability, profile_likelihood, bootstrap}`

---

<a id="doc-37"></a>
### 37. `docs-site/algorithms/index.md`

**Path:** `docs-site/algorithms/index.md`  
**Size:** 2378 bytes · **Lines:** 44 · **SHA-256:** `60e5c8bbd733aa159c8665da3e75676ad1a878bd3823c1b9aab34cef4fd10d2d`

# The pipeline

`eis_pipeline::analyze` runs ten stages. Each one either adds evidence to the
report or stops the analysis with a reason code; a stopped spectrum stays in
every denominator.

<AnimFrame caption="The token visits the ten stages; each stage is a page of this section.">
  <AnimPipeline />
</AnimFrame>

| # | stage | question | page |
| ---: | --- | --- | --- |
| 1 | Ingest | what was measured, in which convention? | [Ingestion and quality](./quality) |
| 2 | Quality | is this a valid measurement? | [Ingestion and quality](./quality) |
| 3 | Lin-KK | is it consistent with a causal, linear, stable system? | [Lin-KK](./lin-kk) |
| 4 | DRT | which time constants are present? | [DRT](./drt) |
| 5 | Candidates | which circuits are worth fitting? | [Candidate generation](./candidates) |
| 6 | Multistart | what is each circuit's best fit? | [Multistart](./multistart), [LM](./levenberg-marquardt) |
| 7 | Nesting | does every model fit at least as well as its submodels? | [Nesting repair](./nesting) |
| 8 | Neighbours | is there evidence one edit away? | [Neighbourhood search](./neighbourhood) |
| 9 | Rank | which models compete, in which order? | [Certification and ranking](./ranking) |
| 10 | Decision | what can be concluded? | [Identifiability](./identifiability), [Prediction](./prediction), [Decision](./decision) |

## Principles

- **The measurement is never modified.** Corrections (sign convention,
  duplicates) are recorded transformations; outliers are reported, not removed.
- **Two scopes.** Quality and Lin-KK judge the full measurement; a predictive
  split restricts only the modelling to the training frequencies.
- **Every rate keeps its denominator.** Failures carry a reason code and are
  never silently dropped.
- **Determinism.** Same input, configuration and seed → same report, with any
  number of threads.

## Code map

| stage | crate · module |
| --- | --- |
| ingest, circuit language, impedance | `eis_core::{ingest, circuit, element, canonical}` |
| quality, Lin-KK, DRT | `eis_fit::{quality, kk, drt}` |
| fitting, certification, ranking | `eis_fit::{fitting, stats}` |
| identifiability, uncertainty | `eis_fit::uncertainty` |
| candidates, nesting, neighbours | `eis_pipeline::{candidates, pipeline::nesting_repair, pipeline::neighbourhood}` |
| decision states, envelope | `eis_pipeline::report::model::analysis` |

---

<a id="doc-38"></a>
### 38. `docs-site/algorithms/levenberg-marquardt.md`

**Path:** `docs-site/algorithms/levenberg-marquardt.md`  
**Size:** 1963 bytes · **Lines:** 54 · **SHA-256:** `d12533ff04bb3351468e99eda6871fb5c1041ace7c7eaf024dfecb12434a8923`

# Levenberg–Marquardt

Each start is refined by a damped Gauss–Newton method in a transformed,
unbounded parameter space.

<AnimFrame caption="Accepted steps shrink the damping (÷ 3); rejected trials grow it (× 5) and shrink the trust region.">
  <AnimLevenbergMarquardt />
</AnimFrame>

## Bounded transform

Every parameter is positive and lives in a box [lo, hi]. The optimiser works
on an unbounded u:

```text
p = exp( ln lo + (ln hi − ln lo) · σ(u) ),   σ(u) = 1 / (1 + e⁻ᵘ)
```

Every evaluation stays strictly inside the box, and the steps are taken in
log-scale, where impedance parameters spanning decades behave evenly.

## Iteration

```text
(JᵀJ + λ · diag(JᵀJ)) δ = −Jᵀr
```

- **Jacobian.** Analytic: the circuit returns its value and its derivatives
  in one traversal, so a Jacobian costs one evaluation.
- **Damping.** Marquardt scaling by the diagonal of JᵀJ; λ starts at 10⁻³.
- **Solve.** By QR (`lstsq_qr`), not normal equations.
- **Trust region.** The step is bounded by a radius that follows the iterate.
- **Accept** if the cost decreases: λ ← max(λ / 3, 10⁻¹²).
- **Reject** otherwise: λ ← 5 λ and the trust radius shrinks; up to 12
  trials per iteration.

## Termination

| outcome | condition |
| --- | --- |
| converged | an accepted step below the step tolerance, or a relative cost change below 10⁻¹² |
| converged (stationary) | a negligible step that does not improve the cost |
| stalled | no improving step at any damping: a stationary point that cannot be certified |
| cut | the iteration cap or the evaluation budget |

A stalled fit competes in the ranking like a converged one; a fit cut by the
cap is kept only if no converged fit matches it.

## Robust losses

`RobustLoss` supports least squares (production) and Huber/IRLS variants for
the sensitivity analysis; the weights are recomputed at each accepted step.

`eis_fit::fitting` (`lm.rs`, `trust.rs`, `jacobian.rs`)

---

<a id="doc-39"></a>
### 39. `docs-site/algorithms/lin-kk.md`

**Path:** `docs-site/algorithms/lin-kk.md`  
**Size:** 2553 bytes · **Lines:** 65 · **SHA-256:** `0f8d5f083c9bb5f6a2391f58d75880db4b5c296ebdf63ae51f7c2ff565ad2242`

# Lin-KK validation

A causal, linear and stable system obeys the Kramers–Kronig relations. The
linear Kramers–Kronig test (Schönleber et al.) fits a model that satisfies
them by construction and reads the residuals.

<AnimFrame caption="Phase 1: residuals above the threshold but random in sign — noise, conditional pass. Phase 2: two long runs of one sign — a systematic inconsistency, fail.">
  <AnimLinKK />
</AnimFrame>

## The model

```text
Z_KK(ω) = R₀ + jωL + 1/(jωC) + Σₖ Rₖ / (1 + jωτₖ)
```

The time constants τₖ are fixed and log-spaced over the measured band, so the
fit is **linear** in R₀, L, 1/C and Rₖ. It is solved by weighted least squares
(weights 1/|Z|) with a light Tikhonov term (10⁻¹⁰). The number of terms
defaults to the number of points, capped at 200.

## Reading the residuals

```text
r(ω) = |Z − Z_KK| / |Z|
```

| quantity | meaning |
| --- | --- |
| relative RMS | overall size of r |
| low / mid / high band RMS | r in each third of the log-frequency window |
| suspected drift | low band > 2 × mid band and > 0.02 |
| sensitivity to terms | the fit repeated with M/2 and M/4 terms |
| Schönleber M, μ | the smallest ladder whose resistances carry enough negative mass (cutoff 0.85) |
| runs z | Wald–Wolfowitz runs test on the signs of Re r and Im r in frequency order |

## Status

| status | rule |
| --- | --- |
| `pass` | RMS ≤ 0.02, low band ≤ 0.03, high band ≤ 0.05 |
| `conditional_pass` | RMS ≤ 0.05; or above, but approximation-limited or noise-dominated |
| `fail` | otherwise |

**Approximation-limited**: the residual still falls clearly with more terms
(CPE-dominated spectra floor near 5 % even at 2 % noise). **Noise-dominated**:
the residual is large but its signs alternate like noise (runs z > −1.96).
Neither applies when drift is suspected.

A large random residual is a noisy measurement, which the fit's error model
handles; a structured residual is a violation of the assumptions every circuit
fit makes, and the spectrum is `DataInvalid`.

## Scope

Lin-KK, like quality control, judges the **full** measurement, also when a
predictive split restricts the modelling to the training frequencies.

## Noise-floor estimate

The report also carries `noise_floor_ohm`: the additive floor b/a of the error
model σ² = a²|Z|² + b², fitted to the squared absolute residuals. It is
informative; the fit uses it only when `FitConfig::modulus_floor_ohm` is set.

`eis_fit::kk::lin_kk` · `KkConfig` · `KkReport` · CLI `--kk-robust` (Huber IRLS)

---

<a id="doc-40"></a>
### 40. `docs-site/algorithms/multistart.md`

**Path:** `docs-site/algorithms/multistart.md`  
**Size:** 2453 bytes · **Lines:** 59 · **SHA-256:** `dcf165516c40e4d992d3475c1ad131ff601a2463d8d162f6c20ec1061c789844`

# Multistart fitting

A circuit's fit is a non-convex least-squares problem: several arcs,
exponents and diffusion lengths create local minima. The engine fits every
candidate from many starting points, in two phases.

<AnimFrame caption="Starts inside the boxes; each start screened briefly; the best basins refined; the best refined fit kept.">
  <AnimMultistart />
</AnimFrame>

## Objective

```text
min_θ  Σᵢ wᵢ² |Zᵢ − Ẑ(ωᵢ; θ)|²,   wᵢ = 1 / |Zᵢ|
```

Real and imaginary parts are separate residuals (2N observations). The
modulus weighting makes the residual relative: the error model is
proportional noise.

## Phases

1. **Starts.** `multistarts` points (1 024 in production; 32 in quick mode),
   drawn log-uniformly inside the parameter boxes from a seeded stream
   (root seed 42), plus the explicit guesses (the boxes' geometric mean and
   any warm starts).
2. **Screening.** Each start runs up to 32 Levenberg–Marquardt iterations,
   so the basins can be ranked cheaply.
3. **Refinement.** The 16 lowest-cost basins are refined with up to 100
   iterations each. Both phases share one budget of 100 000 objective
   evaluations per candidate.
4. **Selection and polish.** The best refined solution is kept. If a free
   parameter ends on a bound with a poor fit, the active edge of its box is
   widened and the fit polished.
5. **Basins.** The screened solutions are clustered into basins, reported in
   `multistarts` (`starts_observed`, `basin_count`, `supported_basins`) as
   evidence of multimodality.

::: tip Reading `starts_observed`
`report.json → multistarts` describes the fit of the **selected** model. When
that model came from the nesting continuation (a few local starts) or from the
neighbourhood search (256 random starts plus the warm start), the counters
describe that refit, not the 1 024-start library fit.
:::

## Seeds

The default `RootStream` draws all starts from one stream. With
`--derived-seeds` (`SeedPolicy::PerStart`) each start has its own stream
derived from the root seed, the spectrum and the candidate, so adding or
removing a candidate does not change the starts of the others.

## Alternatives

`--start-strategy` offers Latin hypercube, Halton, Sobol, differential
evolution, basin hopping and CMA-ES. They were evaluated and not adopted;
log-uniform sampling is the production strategy.

`eis_fit::fitting::fit_circuit` · `FitConfig` · `FitResult` · `FitDiagnostics`

---

<a id="doc-41"></a>
### 41. `docs-site/algorithms/neighbourhood.md`

**Path:** `docs-site/algorithms/neighbourhood.md`  
**Size:** 1900 bytes · **Lines:** 44 · **SHA-256:** `bd8c2cd9cb674ee4356ae170082e1da3dc711b5d993c4f8927d7cb977ecf1ea2`

# Neighbourhood search

The library may lack the exact circuit, while a circuit **one edit away**
from a good fit explains the data better. After the library pass, the engine
fits the one-edit neighbours of the best models and keeps only those with
evidence.

<AnimFrame caption="One-edit moves around the leader; teal neighbours earn their place by Akaike evidence, the rest leave no trace.">
  <AnimNeighbourhood />
</AnimFrame>

## Moves

Element substitutions within a class (C ↔ CPE, Wo ↔ Ws ↔ W), additions
(a series L, R or diffusion element, a parallel RC/RCPE block), and
reductions (removing an element). With `--extended-diffusion` the moves
include the generalised elements.

## Search

1. Rank the library fits. The parents are the leader and the runners-up
   among the three best distinct models; the leader contributes every move,
   the others their reductions. The best model with a diffusion element is
   explored with every move, wherever it ranks.
2. Fit each neighbour warm-started from the parent's solution
   (256 random starts plus the warm start), at most 16 per round.
3. A second round runs only around a neighbour that took the lead.
4. A neighbour already in the library is not fitted twice unless its fit is
   out of contention — then it is refitted from the warm start and the better
   fit kept.

## Admission

A neighbour joins the pool only when

- it beats its **parent** by ΔAICc ≥ 2 (a saved parameter alone is worth
  about 2.2, so a reduction that costs no fit qualifies), and by more than the
  parsimony window if it **adds a diffusion element**;
- at the end, it beats the **best library model** by ΔAICc ≥ 2.

A neighbour inside the tie of the library answer would change nothing but the
stability: which equivalent variant the search reaches depends on the seed.

`eis_pipeline::pipeline::neighbourhood` · `--no-neighbours` disables it.

---

<a id="doc-42"></a>
### 42. `docs-site/algorithms/nesting.md`

**Path:** `docs-site/algorithms/nesting.md`  
**Size:** 1616 bytes · **Lines:** 35 · **SHA-256:** `d7f75f3d10eddd642e0d1aadf26ed6949adcdbea910538ef65731ef838da08dc`

# Nesting repair

If circuit B contains circuit A (B is A plus one element), B can reproduce A
exactly, so its global optimum fits **at least as well**:
RSS(B) ≤ RSS(A), over the same points with the same weights. A violation
proves that the multistart missed B's optimum.

<AnimFrame caption="B fits worse than its submodel A; refitted from A's embedding, it ends at or below RSS_A.">
  <AnimNesting />
</AnimFrame>

## Why it matters

On real banks about a quarter of the nested library pairs were inverted,
with a median 35–59 % higher RMSE, and those misses drove the seed
instability of the decision. A missed optimum is not evidence against a
model.

## Algorithm

1. **Continuation.** Every model is first continued from its best submodel,
   one nesting level at a time (a model continues from submodels already
   continued). The start is the **embedding**: the submodel's fitted values
   on the shared elements and the added element at the value inside its box
   that makes B reproduce A, plus branches with the added element at three
   magnitudes of its box. The refinement is local, with no random starts, so
   it reaches the same optimum whatever the seed.
2. **Repair.** Every inverted B is refitted from the embedding of its best
   inverted submodels, inside B's boxes widened to contain the embedding.
   The new fit is kept only when it is better.
3. **Passes** repeat until no fit improves: an improved A may expose a new
   inversion above it.
4. **Audit.** Inversions that survive are reported as warnings.

`eis_pipeline::pipeline::nesting_repair` · `--no-nesting-repair` disables it.

---

<a id="doc-43"></a>
### 43. `docs-site/algorithms/prediction.md`

**Path:** `docs-site/algorithms/prediction.md`  
**Size:** 1681 bytes · **Lines:** 46 · **SHA-256:** `9d350a5119ba25d691f77673c8a5144b977a9b4fd9289bbd17eb5625d56c4dec`

# Prediction envelope

Two circuits can fit the same points and still predict different impedances
elsewhere. With a [frequency split](/guide/splits), the Top-5 models are
fitted on the training frequencies only and compared on the held-out ones.

<AnimFrame caption="In band the competitors agree; held out at the low-frequency tail — an extrapolation — they fan out.">
  <AnimPrediction />
</AnimFrame>

## The envelope

At each held-out frequency, over the five models:

```text
ΔRe = max Re Ẑ − min Re Ẑ,   ΔIm = max Im Ẑ − min Im Ẑ
spread = √(ΔRe² + ΔIm²) / |Z_median|
```

`Z_median` is the component-wise median prediction. The decision quantity is
the largest spread over the held-out points.

| max spread | state |
| --- | --- |
| > 0.20 | `PredictionUnstable`: the competitors disagree |
| ≤ 0.20 with several structural classes | `PredictivelyEquivalent`: they predict alike |

The envelope also stores the per-component ratios (spread / |median| of each
part) as descriptive fields. They are not used for the decision: where the
imaginary part crosses zero they diverge even when the models agree to a
fraction of a percent of |Z|.

## What it is not

The envelope measures **disagreement among competitive models**. It is not a
calibrated predictive interval: split-conformal, combined and parametric
intervals were tested and none held its nominal coverage on both split
schemes.

## Reading it

Report in-band schemes and tails separately: a tail is an extrapolation, and
disagreement there says that the measured band cannot arbitrate between the
circuits beyond its edge.

`eis_pipeline::report::model::analysis::Top5PredictionEnvelope`

---

<a id="doc-44"></a>
### 44. `docs-site/algorithms/quality.md`

**Path:** `docs-site/algorithms/quality.md`  
**Size:** 1911 bytes · **Lines:** 51 · **SHA-256:** `57118e080f92772804c3b7e8aab2c222ebb40546218d1cd66aa73728c7d6c17f`

# Ingestion and quality control

<AnimFrame caption="A positive-convention file is detected and flipped; an outlier is reported and kept; the checks run on the full spectrum.">
  <AnimQuality />
</AnimFrame>

## Ingestion

`eis_core::ingest` reads the table (delimiter and header detection, units,
modulus/phase), applies the `SignConvention` (detected by default), resolves
duplicated frequencies (`DuplicatePolicy::Average` by default), and records
every transformation in the report's provenance. The result is an
`ImportedSpectrum`: the `Spectrum`, its provenance and its metadata.

## Measurement quality

`eis_fit::quality::assess_imported` judges the **full** ingested spectrum,
before any split. Its score is a descriptive penalty sum, not a probability:

| check | threshold |
| --- | ---: |
| points | ≥ 10 |
| density | ≥ 3 points per decade |
| span | ≥ 1 decade |
| robust outliers | reported by index, never removed |
| usability score | ≥ 0.50 |

The report (`quality_report.json`, `QualityReport`) carries
`usable_for_fitting`, the score, the outlier indices and the warnings.

## Why before the split

A frequency split removes points by design. Assessed on the training subset,
the removed frequencies looked like acquisition gaps and the decimation like
outliers, so valid measurements were rejected. Quality therefore describes the
measurement, and the training subset gets a separate report.

## Training sufficiency

With a split, `assess_train_sufficiency` checks the training indices:

| check | threshold |
| --- | ---: |
| training points | ≥ 10 |
| training density | ≥ 3 per decade (5 recommended) |
| training span | ≥ 1 decade (< 2 is marginal) |
| training fraction | ≥ 0.5 |
| points per fitted parameter | ≥ 4 (a warning only) |

States: `sufficient`, `marginal` (warnings, the analysis continues) and
`insufficient` (`TrainSubsetInsufficient`, no selection).

---

<a id="doc-45"></a>
### 45. `docs-site/algorithms/ranking.md`

**Path:** `docs-site/algorithms/ranking.md`  
**Size:** 2403 bytes · **Lines:** 61 · **SHA-256:** `d9f843b8ed0d8682487402b09e982bd8697999d1295382b5ad1b30fe41bc538f`

# Certification and ranking

<AnimFrame caption="Uncertified fits leave; the rest are sorted by AICc; the raw Top-5 and the production choice inside the parsimony window are both reported.">
  <AnimRanking />
</AnimFrame>

## Certification

A fit is **certified** when it has

- a finite objective, finite residuals and at least one evaluation;
- every parameter finite and away from its bounds (not within 0.1 %);
- a converged optimiser (a stalled fit is explicitly uncertified, not failed);
- a relative RMSE ≤ 0.10.

Certification is an internal acceptance check of the numerical fit. It is not
a physical validation of the circuit.

## Information criteria

With n = 2N real observations (real and imaginary parts), k parameters and
the weighted RSS:

```text
AIC  = n ln(RSS / n) + 2k
AICc = AIC + 2k(k + 1) / (n − k − 1)
ΔAICcᵢ = AICcᵢ − min AICc
wᵢ = exp(−ΔAICcᵢ / 2) / Σⱼ exp(−ΔAICcⱼ / 2)      (Akaike weight)
```

BIC is reported beside them. Fits with too many parameters for AICc
(n − k − 1 ≤ 0), non-finite RSS, or clearly worse non-converged fits are
discarded with a reason.

## Orders

| view | rule |
| --- | --- |
| raw Top-5 | certified, canonically unique models by AICc |
| production choice | the simplest model with ΔAICc ≤ 8 (`DecisionConfig::parsimony_delta_aicc`) |
| policy Top-5 | the production choice first, then the raw order |
| confidence set | certified models within ΔAICc 8, with identifiability warnings |

The parsimony policy never promotes a simpler model across an **evidenced
diffusion drop** (it keeps at least as many diffusion elements, unless the
two fits are indistinguishable): without that guard, no-diffusion models
displaced published two-arc-plus-diffusion truths.

The window of 8 is a policy choice, not a calibrated threshold: on the
development banks the recall rose from 41 % (window 0) to 43 % (2) and
48 % (8) without a plateau. The neighbourhood admission uses the Akaike
convention of 2, a different question (evidence resolution versus selection).

## Absolute fit gate

Before any information criterion, the decision requires a certified model
whose relative RMSE is within the absolute limit (0.10). Otherwise the state
is `LibraryInsufficient`: no circuit of the library describes the data.

`eis_fit::fitting::certify_fit` · `eis_fit::stats::rank_candidates` ·
`eis_fit::decision::DecisionConfig`

---

<a id="doc-46"></a>
### 46. `docs-site/api/cli-reference.md`

**Path:** `docs-site/api/cli-reference.md`  
**Size:** 14949 bytes · **Lines:** 203 · **SHA-256:** `114317351aead28d0c8781305735ebba54bbcd3d367317514c215c2e1b1903b8`

# CLI reference

<!-- Generated by docs-site/scripts/gen_cli.py from `eis --help`; do not edit. -->

Every subcommand of the `eis` binary, generated from its own help text.
See the [CLI overview](./cli) for recipes.

| command | purpose |
| --- | --- |
| [`eis analyze`](#eis-analyze) | Runs the full analysis pipeline on an instrument file |
| [`eis aggregate-top5`](#eis-aggregate-top5) | Aggregates stored `report.json` Top-5 evidence across seeds |
| [`eis multiseed`](#eis-multiseed) | Fits a frozen seed panel and writes the deterministic consensus |
| [`eis topology-bootstrap`](#eis-topology-bootstrap) | Runs a topology-switching residual bootstrap from a stored report |
| [`eis bench`](#eis-bench) | Runs and scores a synthetic-truth bank (`eis_pipeline::bench`) |
| [`eis bench-stability`](#eis-bench-stability) | Seed stability of scored banks (`eis_pipeline::bench::stability`) |
| [`eis diagnose`](#eis-diagnose) | Runs quality control, Lin-KK and DRT only |
| [`eis watch`](#eis-watch) | Watches a directory for new instrument exports and analyzes them |

## `eis analyze`

Runs the full analysis pipeline on an instrument file.

```text
eis analyze [OPTIONS] --input <INPUT> --output <OUTPUT>
```

| option | description | default |
| --- | --- | --- |
| `--input <INPUT>` | Input file (CSV or instrument export) |  |
| `--output <OUTPUT>` | Output directory for `final_report.json` and `final_report.md` |  |
| `--model <MODEL>` | Optional trained model artifact |  |
| `--metadata <METADATA>` | Optional metadata sidecar JSON (auto-detected as `<input>.metadata.json`) |  |
| `--reference-expression <REFERENCE_EXPRESSION>` | Reference circuit to compare the measurement against (for example a published model). It is fitted with the same protocol and reported with its ΔAICc and its impedance discrepancy against the selection |  |
| `--split-scheme <SPLIT_SCHEME>` | Deterministic frequency-split scheme. When set, the pipeline fits only the training indices and evaluates the selected model on the held-out frequencies; the split never enters candidate generation or the selection rule<br>`interleaved` — Every `1/fraction`-th point<br>`block` — A contiguous block in the middle<br>`high-tail` — The highest-frequency tail<br>`low-tail` — The lowest-frequency tail<br>`random-log-frequency` — Deterministic random holdout over the log-spaced index grid<br>`leave-one-decade-out` — Hold out every point of one populated frequency decade |  |
| `--split-fraction <SPLIT_FRACTION>` | Held-out fraction for `--split-scheme` (default: 0.2) | `0.2` |
| `--split-seed <SPLIT_SEED>` | Seed of `--split-scheme random-log-frequency` (default: 0) | `0` |
| `--kk-robust` | Use Huber IRLS reweighting in the Lin-KK validation |  |
| `--mode <MODE>` | Execution mode<br>`diagnose` — Quality, Lin-KK and DRT only<br>`quick` — Reduced top-K and few multistarts<br>`full` — Full catalogue and complete ranking | `full` |
| `--no-uncertainty` | Skip bootstrap, profile-likelihood and sensitivity analyses |  |
| `--top5-uncertainty` | Run profile/bootstrap for every raw Top-5 model, not only the selected model. Sensitivities and the multiseed block stay off |  |
| `--bootstrap-samples <BOOTSTRAP_SAMPLES>` | Residual-bootstrap samples for the uncertainty analysis (default: 50) |  |
| `--profile-points <PROFILE_POINTS>` | Profile-likelihood points per parameter (default: 21) |  |
| `--stability-seeds <STABILITY_SEEDS>` | Independent multistart runs for the stability analysis (default: 8) |  |
| `--no-sensitivity` | Skip the weighting/truncation/robust-loss sensitivity variants |  |
| `--drt-terms-per-decade <DRT_TERMS_PER_DECADE>` | DRT grid density in points per decade (default: 10) |  |
| `--drt-method <DRT_METHOD>` | DRT solver family (default: tr-nnls)<br>`tr-nnls` — Historical Tikhonov-regularized grid solver<br>`tr-rbf` — Tikhonov-regularized Gaussian RBF solver |  |
| `--drt-rbf-centers-per-decade <DRT_RBF_CENTERS_PER_DECADE>` | RBF centers per decade for TR-RBF (default: 5) |  |
| `--drt-rbf-width-decades <DRT_RBF_WIDTH_DECADES>` | Gaussian RBF width in decades of tau for TR-RBF (default: 0.4) |  |
| `--drt-peak-threshold <DRT_PEAK_THRESHOLD>` | DRT minimum peak height relative to the largest gamma (default: 0.05) |  |
| `--drt-min-persistence <DRT_MIN_PERSISTENCE>` | DRT minimum persistence across the regularization grid (default: 0.8) |  |
| `--drt-no-inductance` | Do not fit a series inductance together with the DRT |  |
| `--drt-regularization <DRT_REGULARIZATION>` | Explicit DRT regularization grid, comma-separated (default: internal grid) |  |
| `--trace` | Record the decision trace and write `trace.json` next to the report |  |
| `--artifacts <ARTIFACTS>` | Artifact set to write<br>`full` — The twelve artifacts of gate D5.1<br>`report` — Only `final_report.json`/`md` (plus `trace.json` when tracing) | `full` |
| `--manifest <MANIFEST>` | Previous `run_manifest.json` (or its run directory): re-runs the analysis and verifies that the fitted parameters and residuals reproduce the reference `final_report.json` within 1e-12 |  |
| `--parsimony-delta-aicc <PARSIMONY_DELTA_AICC>` | ΔAICc window of the parsimony tie-break: within it, the simplest candidate is preferred over the AICc winner (never across an evidenced diffusion drop). The default (8.0) answers with the most parsimonious model the measurement cannot separate from the best one; 2.0 is the Akaike convention |  |
| `--drt-tau-extension <DRT_TAU_EXTENSION>` | Widening of the DRT's time-constant grid beyond the measured band, in decades (0 = the grid stops at the band's edges). A band cannot represent a relaxation slower than its slowest frequency: the distribution then piles its mass up on the boundary cell, which reads as a distribution with no resolved structure . | `0` |
| `--multistarts <MULTISTARTS>` | Number of multistarts per candidate (production default: 1024 in full mode, 32 in quick mode). Exposed for the multistart-budget and baseline experiments; the default keeps the production value |  |
| `--start-strategy <START_STRATEGY>` | Multistart generation strategy (default: the frozen log-uniform stream). The research alternatives are `latin-hypercube`, `halton`, `sobol`, `differential-evolution`, `basin-hopping` and `cma-es`<br>`log-uniform` — Independent log-uniform draws (production)<br>`latin-hypercube` — Stratified Latin-hypercube draws<br>`halton` — Low-discrepancy Halton sequence<br>`sobol` — Low-discrepancy Sobol sequence with a seeded digital shift<br>`differential-evolution` — Differential evolution followed by the LM refinement<br>`basin-hopping` — Perturb-and-accept basin-hopping proposals followed by the LM refinement<br>`cma-es` — Deterministic diagonal-covariance CMA-ES followed by the LM refinement |  |
| `--seed <SEED>` | Seed of the log-uniform multistart sampling (default: 42) |  |
| `--derived-seeds` | Derive one stream per multistart from the root seed, spectrum and candidate identifiers. Off by default to preserve the frozen v1 sequence |  |
| `--weighting <WEIGHTING>` | Residual weighting (default: modulus)<br>`unit` — Real and imaginary parts weigh the same<br>`modulus` — Each point weighs `1/\|Z\|` (relative residual) |  |
| `--identifiability-ratio <IDENTIFIABILITY_RATIO>` | Maximum relative standard error for a parameter to be called identifiable (default: 0.5) |  |
| `--no-structural` | Disable the DRT-driven structural enumeration while keeping the heuristics, the literature entries and the ML proposals |  |
| `--no-neighbours` | Disable the neighbourhood search (the one-edit neighbours of the best-ranked models fitted after the library pass) |  |
| `--candidates <CANDIDATES>` | Fit and rank exactly these circuits (`;`-separated codes; the codes themselves contain commas) instead of the library: a harmonized comparison with another tool |  |
| `--extended-diffusion` | Enable the extended distributed elements (Wog, Wsg, Gf, Gs, Wsph) |  |
| `--no-nesting-repair` | Disable the nesting repair (no model may fit worse than a model it contains) |  |
| `--max-elements <MAX_ELEMENTS>` | Maximum number of elements in structurally generated circuits |  |
| `--top-k <TOP_K>` | Number of ML proposals kept |  |
| `--max-candidates <MAX_CANDIDATES>` | Maximum number of fitted candidates |  |
| `--no-drt-source` | Disable the DRT candidate source (evaluation ablation B3) |  |
| `--no-heuristic-source` | Disable the heuristic candidate source (evaluation ablation B4) |  |

## `eis aggregate-top5`

Aggregates stored `report.json` Top-5 evidence across seeds.

The command is offline: it reads the reports, does not refit and does not touch the production decision path.

```text
eis aggregate-top5 [OPTIONS] --input <INPUT> --output <OUTPUT>
```

| option | description | default |
| --- | --- | --- |
| `--input <INPUT>` | A `report.json` file or a directory tree that contains them |  |
| `--output <OUTPUT>` | Output directory for `top5_analysis.json` and `.md` |  |
| `--k <K>` | Number of Top-K models per run (default: 5) | `5` |

## `eis multiseed`

Fits a frozen seed panel and writes the deterministic consensus.

The command is the scientific entry point for DMCF: 11 seeds by default, 20 for a critical audit, each at the requested multistart budget. Seed frequencies are descriptive, not probabilities.

```text
eis multiseed [OPTIONS] --input <INPUT> --output <OUTPUT>
```

| option | description | default |
| --- | --- | --- |
| `--input <INPUT>` | Input spectrum file (CSV or instrument export) |  |
| `--output <OUTPUT>` | Output directory for per-seed reports and `multiseed_consensus.*` |  |
| `--mode <MODE>` | Execution mode<br>`diagnose` — Quality, Lin-KK and DRT only<br>`quick` — Reduced top-K and few multistarts<br>`full` — Full catalogue and complete ranking | `full` |
| `--panel <PANEL>` | Frozen seed panel<br>`standard` — Eleven frozen seeds for scientific consensus<br>`critical` — Twenty frozen seeds for a critical audit | `standard` |
| `--seeds <SEEDS>` | Explicit comma-separated seeds; overrides the panel |  |
| `--starts <STARTS>` | Multistart budget per seed | `1024` |
| `--model <MODEL>` | Optional trained model artifact |  |
| `--no-uncertainty` | Skip the selected-candidate uncertainty analysis |  |
| `--split-scheme <SPLIT_SCHEME>` | Deterministic frequency-split scheme<br>`interleaved` — Every `1/fraction`-th point<br>`block` — A contiguous block in the middle<br>`high-tail` — The highest-frequency tail<br>`low-tail` — The lowest-frequency tail<br>`random-log-frequency` — Deterministic random holdout over the log-spaced index grid<br>`leave-one-decade-out` — Hold out every point of one populated frequency decade |  |
| `--split-fraction <SPLIT_FRACTION>` | Held-out fraction for `--split-scheme` | `0.2` |
| `--split-seed <SPLIT_SEED>` | Seed of `--split-scheme random-log-frequency` | `0` |
| `--top-k <TOP_K>` | Number of Top-K models per seed | `5` |

## `eis topology-bootstrap`

Runs a topology-switching residual bootstrap from a stored report.

The command is offline: it reuses the stored ranking, DRT and fit parameters, and recomputes the deterministic parameter ranges. It does not rerun candidate generation or the production decision.

```text
eis topology-bootstrap [OPTIONS] --report <REPORT> --input <INPUT> --output <OUTPUT>
```

| option | description | default |
| --- | --- | --- |
| `--report <REPORT>` | Stored `final_report.json` (the legacy report) that carries the ranking and DRT |  |
| `--input <INPUT>` | Original spectrum file, used for the frequency grid and hash check |  |
| `--output <OUTPUT>` | Output JSON file for the bootstrap report |  |
| `--top-k <TOP_K>` | Number of Top-K candidates to include (default: 5) | `5` |
| `--samples <SAMPLES>` | Bootstrap replicas (default: 100) | `100` |
| `--reference <REFERENCE>` | Reference candidate index whose residuals are resampled (default: 0) | `0` |
| `--seed <SEED>` | Root seed of the bootstrap (default: 42) | `42` |

## `eis bench`

Runs and scores a synthetic-truth bank (`eis_pipeline::bench`).

```text
eis bench [OPTIONS] --bank <BANK> --runs <RUNS> --out <OUT>
```

| option | description | default |
| --- | --- | --- |
| `--bank <BANK>` | Bank directory (`spectra/` and `truth.csv`) |  |
| `--runs <RUNS>` | Directory of the per-spectrum runs (reused when present) |  |
| `--out <OUT>` | Output JSON file of the scored bank |  |
| `--score-only` | Only score the stored runs (no analysis) |  |
| `--families <FAMILIES>` | Restrict the bank to these families (comma-separated) |  |
| `--quick` | Analyse in `quick` mode instead of `full` |  |
| `--no-neighbours` | Disable the neighbourhood search (the v0.2 candidate pool) |  |
| `--candidates <CANDIDATES>` | Fit and rank exactly these circuits (`;`-separated codes) |  |
| `--extended-diffusion` | Enable the extended distributed elements (Wog, Wsg, Gf, Gs, Wsph) |  |
| `--no-nesting-repair` | Disable the nesting repair |  |
| `--seed <SEED>` | Root seed of the multistart (default: the production seed) |  |
| `--compare <COMPARE>` | A previous scored bank to compare against |  |

## `eis bench-stability`

Seed stability of scored banks (`eis_pipeline::bench::stability`).

```text
eis bench-stability [OPTIONS] --reports <REPORTS> <REPORTS>...
```

| option | description | default |
| --- | --- | --- |
| `--reports <REPORTS> <REPORTS>...` | Scored banks (`eis bench --out`), one per seed |  |
| `--out <OUT>` | Optional JSON output |  |

## `eis diagnose`

Runs quality control, Lin-KK and DRT only.

```text
eis diagnose [OPTIONS] --input <INPUT>
```

| option | description | default |
| --- | --- | --- |
| `--input <INPUT>` | Input file (CSV or instrument export) |  |
| `--output <OUTPUT>` | Optional output directory for the diagnostic report |  |
| `--metadata <METADATA>` | Optional metadata sidecar JSON |  |

## `eis watch`

Watches a directory for new instrument exports and analyzes them.

```text
eis watch [OPTIONS] --input-dir <INPUT_DIR> --output-dir <OUTPUT_DIR>
```

| option | description | default |
| --- | --- | --- |
| `--input-dir <INPUT_DIR>` | Directory with instrument exports |  |
| `--output-dir <OUTPUT_DIR>` | Output directory for the per-file reports |  |
| `--model <MODEL>` | Optional trained model artifact |  |
| `--mode <MODE>` | Execution mode<br>`diagnose` — Quality, Lin-KK and DRT only<br>`quick` — Reduced top-K and few multistarts<br>`full` — Full catalogue and complete ranking | `full` |
| `--trace` | Record the decision trace of every analyzed file |  |
| `--artifacts <ARTIFACTS>` | Artifact set to write for every file<br>`full` — The twelve artifacts of gate D5.1<br>`report` — Only `final_report.json`/`md` (plus `trace.json` when tracing) | `full` |
| `--once` | Analyze the files present once and exit |  |
| `--interval-seconds <INTERVAL_SECONDS>` | Seconds between scans when not in `--once` mode | `10` |

---

<a id="doc-47"></a>
### 47. `docs-site/api/cli.md`

**Path:** `docs-site/api/cli.md`  
**Size:** 2317 bytes · **Lines:** 90 · **SHA-256:** `471a18d706d12f410cc7191564d3183b421a535793569e25bf50da5835cf4c08`

# Command line

```text
eis <COMMAND> [OPTIONS]
```

| command | purpose |
| --- | --- |
| `analyze` | the full analysis of one spectrum |
| `multiseed` | the analysis over a frozen seed panel, with the consensus |
| `diagnose` | quality control, Lin-KK and DRT only |
| `aggregate-top5` | aggregate stored reports across seeds, offline |
| `topology-bootstrap` | residual bootstrap that lets the topology switch, from a stored report |
| `bench` | run and score a synthetic-truth bank |
| `bench-stability` | seed stability of scored banks |
| `watch` | analyse new files as they appear in a directory |

Every option of every command: [CLI reference](./cli-reference).

## Recipes

### Analyse a file

```bash
eis analyze --input cell.csv --output runs/cell
```

### A first look, fast

```bash
eis analyze --input cell.csv --output runs/cell --mode quick --artifacts report
```

### Compare with a published circuit

```bash
eis analyze --input cell.csv --output runs/cell \
  --reference-expression "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1"
```

The reference is fitted with the same protocol, outside the ranking, and
reported with its ΔAICc and its impedance discrepancy against the selection.

### Fit only some circuits

```bash
eis analyze --input cell.csv --output runs/cell \
  --candidates "R0-p(R1,CPE1);R0-p(R1,CPE1)-Wo1;R0-p(R1,CPE1)-p(R2,CPE2)"
```

Codes are separated by `;` because they contain commas.

### Check prediction on held-out frequencies

```bash
eis analyze --input cell.csv --output runs/split --split-scheme low-tail
```

### Stability across seeds

```bash
eis multiseed --input cell.csv --output runs/seeds --panel standard
```

### Only check the data

```bash
eis diagnose --input cell.csv --output runs/diag
```

### Re-run and verify a previous run

```bash
eis analyze --input cell.csv --output runs/again --manifest runs/cell
```

### Watch an instrument folder

```bash
eis watch --input-dir /data/potentiostat --output-dir runs/live --mode quick
```

`--once` analyses the files present and exits; otherwise the folder is
scanned every `--interval-seconds` (10).

## Exit status

`0` when the analysis ran — including an abstention, which is a result. A
non-zero status means the command could not run: unreadable input, invalid
options, or a failed verification with `--manifest`.

---

<a id="doc-48"></a>
### 48. `docs-site/api/index.md`

**Path:** `docs-site/api/index.md`  
**Size:** 2209 bytes · **Lines:** 48 · **SHA-256:** `3825dbaff7cab624a5fdf33091d09d5757fb718cf5937df32d39cb674a361330`

# API overview

One Rust engine, four ways to call it. The **WebAssembly** module is the
recommended entry point for applications that run in a browser or need a
zero-install fit; the **CLI** and **Python** interfaces run the complete
analysis.

<CardGrid>
  <Card title="WebAssembly" icon="wasm" link="/api/wasm">
    <code>parse_circuit</code> and <code>fit</code>: the circuit language and the production fit, JSON in and out, with a live playground.
  </Card>
  <Card title="Python" icon="python" link="/api/python">
    <code>analyze</code>, <code>analyze_file</code> and a typed <code>Analysis</code> with the Top-5, the decision and an HTML report.
  </Card>
  <Card title="Command line" icon="terminal" link="/api/cli">
    Eight subcommands: analysis, multiseed consensus, diagnostics, benchmarks and a directory watcher.
  </Card>
  <Card title="Rust crates" icon="rust" link="/api/rust/">
    <code>eis-core</code>, <code>eis-fit</code> and <code>eis-pipeline</code>: every public function and type.
  </Card>
  <Card title="Report schema" icon="json" link="/api/report-schema">
    The JSON contracts every interface returns.
  </Card>
</CardGrid>

## What each interface can do

| capability | WebAssembly | Python | CLI | Rust |
| --- | :---: | :---: | :---: | :---: |
| parse and validate a circuit code | ✓ | — | — | ✓ |
| fit one chosen circuit | ✓ | — | ✓ (`--candidates`) | ✓ |
| full analysis (QC, Lin-KK, DRT, library, ranking, decision) | — | ✓ | ✓ | ✓ |
| decision state and reason codes | — | ✓ | ✓ | ✓ |
| predictive split | — | ✓ (`extra_args`) | ✓ | ✓ |
| multiseed consensus | — | — | ✓ | ✓ |
| HTML report | — | ✓ | — | — |
| report artifacts on disk | — | ✓ (binary backend) | ✓ | ✓ |
| runs without installation | ✓ | — | — | — |

## Conventions shared by every interface

- Frequencies in hertz, impedance in ohms, **capacitive arcs with
  `Z'' < 0`**.
- Parameters in the depth-first order of the
  [circuit language](/algorithms/circuit-dsl), named `R0`, `CPE1.Q`,
  `CPE1.n`, `Wo1.R`, `Wo1.tau`, …
- The same seed gives the same result.
- An abstention is a result with a reason, never an exception.

---

<a id="doc-49"></a>
### 49. `docs-site/api/python.md`

**Path:** `docs-site/api/python.md`  
**Size:** 5459 bytes · **Lines:** 146 · **SHA-256:** `04bc0a90f151d321563d13655a7296a3707a848336c85844186f3c0376d41c20`

# Python API

```python
import eis_infer
```

The package (Python ≥ 3.9, no dependencies) returns the same typed result
whichever backend runs the engine:

| backend | selected when | notes |
| --- | --- | --- |
| `native` | the extension `eis_infer._eis_infer` is installed | in-process; nothing written to disk |
| `cli` | otherwise, or when `output`/`extra_args` are given | runs the `eis` binary; keeps the run directory |

`backend="auto"` (the default) prefers the native extension; force one with
`backend="native"` or `backend="cli"`.

## `analyze`

```python
eis_infer.analyze(
    frequency_hz: Iterable[float],
    impedance: Iterable[complex],
    *,
    mode: str = "quick",                 # "diagnose" | "quick" | "full"
    backend: str = "auto",               # "auto" | "native" | "cli"
    multistarts: int | None = None,      # starts per candidate (mode default)
    seed: int | None = None,             # root seed (42)
    extended_diffusion: bool = False,    # allow Wog, Wsg, Gf, Gs, Wsph
    output: str | os.PathLike | None = None,   # keep the run directory (cli)
    binary: str | os.PathLike | None = None,   # path to `eis` (cli)
    extra_args: Sequence[str] = (),      # extra CLI flags (cli)
    timeout: float | None = None,        # seconds (cli)
) -> Analysis
```

Frequencies in Hz; impedance as complex numbers in ohms with capacitive arcs
at `Z'' < 0`. Arrays go through the same ingestion as a CSV file.

```python
import math
f = [10 ** (-2 + 7 * i / 49) for i in range(50)]
z = [10 + 100 / (1 + 1j * 2 * math.pi * x * 100 * 1e-5) for x in f]

result = eis_infer.analyze(f, z, mode="quick", seed=42)
result.top5[0].circuit     # 'R0-p(R1,C1)'
```

NumPy arrays work as any iterable.

## `analyze_file`

```python
eis_infer.analyze_file(path, *, mode="quick", backend="auto", multistarts=None,
                       seed=None, extended_diffusion=False, output=None,
                       binary=None, extra_args=(), timeout=None) -> Analysis
```

Analyses a CSV or instrument export with the [ingestion rules](/guide/input-formats)
of the CLI, including the `<file>.metadata.json` sidecar.

```python
result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")
```

Flags without a keyword argument go through `extra_args` (binary backend):

```python
result = eis_infer.analyze_file(
    "data.csv", mode="full", backend="cli", output="runs/split",
    extra_args=["--split-scheme", "low-tail", "--reference-expression", "R0-p(R1,CPE1)-Wo1"],
)
```

## `Analysis`

| attribute | type | meaning |
| --- | --- | --- |
| `decision_status` | `str` | `valid`, `qualified` or `rejected` |
| `abstained` | `bool` | the engine withheld a selection |
| `selected_circuit` | `str \| None` | the production choice |
| `reason` | `str \| None` | why the decision is qualified or rejected |
| `model_set_state` | `str` | the [decision state](/guide/decision-states), snake case |
| `reason_codes` | `list[str]` | reason codes of the state |
| `top5` | `list[ModelEntry]` | the raw Top-5 in AICc order |
| `report` | `dict` | the full result contract (`report.json`) |
| `backend` | `str` | `native` or `cli` |
| `run_dir` | `Path \| None` | the run directory (binary backend) |

| method | returns |
| --- | --- |
| `write_html(path)` | writes a self-contained HTML report (decision, Top-5, Nyquist and Bode) and returns the path |
| `spectrum()` | the normalised spectrum as `[(frequency_hz, complex)]` |
| `fitted_curve(circuit=None)` | the model impedance of a raw Top-5 circuit (default: the first) at the measured frequencies, or `None` |

::: tip `selected_circuit` and `top5[0]`
`top5[0]` is the raw AICc winner; `selected_circuit` is the production choice,
the simplest model inside the parsimony window. They can differ, and both are
part of the answer.
:::

## `ModelEntry`

| attribute | type |
| --- | --- |
| `rank` | `int` |
| `circuit` | `str` |
| `canonical` | `str` |
| `delta_aicc` | `float` |
| `relative_rmse` | `float` |
| `parameters` | `int` |
| `certified` | `bool` |
| `identifiable` | `bool` |

## Helpers

| function | purpose |
| --- | --- |
| `render_html(result) -> str` | the HTML of `write_html`, as a string |
| `find_binary(binary=None) -> Path` | locate `eis`: the argument, `EIS_BIN`, the repository build, `PATH` |
| `native_module()` | the compiled extension, or `None` |

## Exceptions

| exception | raised when |
| --- | --- |
| `EisBinaryNotFound` | the binary backend is needed and no `eis` executable was found |
| `EisRunError` | the engine failed (invalid input, unreadable file, analysis error) |
| `ValueError` | an unknown `mode` or `backend` |
| `ImportError` | `backend="native"` without the compiled extension |

`EisBinaryNotFound` and `EisRunError` derive from `RuntimeError`. An abstention is **not** an exception: it is
a result with `abstained = True` and a reason.

## The native module

`eis_infer._eis_infer` is the PyO3 extension (`crates/eis-py`). The package
wraps it; direct use is rarely needed.

| function | returns |
| --- | --- |
| `analyze_arrays(frequency_hz, z_re, z_im, mode="quick", multistarts=None, seed=None, extended_diffusion=False)` | a JSON string with `report`, `spectrum` and `curves` |
| `analyze_file(path, mode="quick", multistarts=None, seed=None, extended_diffusion=False)` | the same JSON |
| `engine_version()` | the engine version string |

Invalid arguments raise `ValueError`; analysis failures `RuntimeError`.

---

<a id="doc-50"></a>
### 50. `docs-site/api/report-schema.md`

**Path:** `docs-site/api/report-schema.md`  
**Size:** 1865 bytes · **Lines:** 35 · **SHA-256:** `22aae1f1c8e4ec994d21f957dda98ad588b5b437c07af22afd25e5505675b9e4`

# Report schema

The JSON contracts live in `schemas/` (JSON Schema). Every interface returns
data that validates against them.

| schema | title | describes |
| --- | --- | --- |
| `result.schema.json` | Result contract | `report.json`: candidates, fits, ranking, decision, multistarts, split, confidence set, model-set decision |
| `top5.schema.json` | TopKModels | the raw and policy Top-K of the ranking |
| `decision-state.schema.json` | ModelSetDecision | the native decision state |
| `decision-state-extended.schema.json` | ModelSetDecision | the model-set states plus `TrainSubsetInsufficient` |
| `model-set-decision.schema.json` | ModelSetDecision | the research contract of a model-set answer (11 states) |
| `confidence-set.schema.json` | ConfidenceSet | the descriptive Top-5 confidence set |
| `frequency-split.schema.json` | FrequencySplitEvidence | the split plan, training sufficiency and data scopes |
| `quality-report.schema.json` | MeasurementQualityReport | the two quality layers: full measurement and training subset |
| `multiseed-consensus.schema.json` | DeterministicMultiseedConsensus | the consensus of a frozen seed panel |
| `top5-analysis.schema.json` | Top5AnalysisReport | the offline aggregation of stored runs |
| `top5-external-comparison.schema.json` | Top5ExternalComparison | overlap between the engine's Top-K and another tool's |

## Validating

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/result.schema.json runs/example/report.json
```

## Stability of the contract

`report.json` carries `schema_version`. Fields may be added within a
version; a field never changes meaning. Descriptive objects (confidence set,
decision states, consensus) are explicitly **not calibrated**, and the
schemas say so.

The field-by-field reading of `report.json` is in
[Reading the report](/guide/outputs).

---

<a id="doc-51"></a>
### 51. `docs-site/api/rust/eis-core.md`

**Path:** `docs-site/api/rust/eis-core.md`  
**Size:** 14777 bytes · **Lines:** 477 · **SHA-256:** `874161477d81a8fe6b2d4f8eea6a2335a213d6cfdb6c440ef545baa716eeb3ba`

# eis-core

<!-- Generated by docs-site/scripts/gen_rust_api.py from the crate source; do not edit. -->

Spectra, ingestion, the circuit language, impedance and canonical signatures.

```toml
[dependencies]
eis-core = { git = "https://github.com/jigonzalez930209/eis-infer" }
```

The items below are re-exported at the crate root (`use eis_core::…`).

## Functions

### `block_time_constant`

Characteristic time constant of a `p(R,C)` or `p(R,CPE)` block, in seconds.

Returns `None` when the subtree is not one of those two signatures or when
a parameter is non-positive.

```rust
pub fn block_time_constant(node: &Node, params: &[f64]) -> Option<f64>
```

<small>`eis_core::canonical` · `crates/eis-core/src/canonical.rs:99`</small>

### `canonicalize_series_time_constants`

Permutes parameter sub-vectors of contiguous identical series blocks so
that their time constants are non-decreasing.

Impedance is invariant under the permutation. Parameter names stay tied to
depth-first positions (`R1` is always the faster of two swapped Debye
arcs). Does nothing when `params.len()` does not match the circuit.

```rust
pub fn canonicalize_series_time_constants(circuit: &Circuit, params: &mut [f64])
```

<small>`eis_core::canonical` · `crates/eis-core/src/canonical.rs:117`</small>

### `commutative_signature`

Commutative structural signature: like `index_free_signature`, but the
children of a series or a parallel node are sorted, so two circuits that
differ only in the order of their series/parallel elements share it.

Element kinds stay exact: an ideal capacitor and a CPE are different
models, and so are the diffusion elements. Use `equivalence_signature`
when the physical class (not the exact element) is what matters.

```rust
pub fn commutative_signature(node: &Node) -> String
```

<small>`eis_core::canonical` · `crates/eis-core/src/canonical.rs:64`</small>

### `equivalence_signature`

Structural equivalence signature: like `index_free_signature` but with
element kinds collapsed to their physical class — ideal `C` and `CPE` are
capacitive, every diffusion element (`ElementKind::is_diffusion`) is `D`. Two circuits
with the same signature are variants of one another: the free fit can
separate them only through their extra degrees of freedom, so the decision
reports the class alongside the winner (`docs/DATA.md`, the
`galeotti-lipo` `...-W1` / `...-Wo1` / `...-Ws1` split).

```rust
pub fn equivalence_signature(node: &Node) -> String
```

<small>`eis_core::canonical` · `crates/eis-core/src/canonical.rs:35`</small>

### `index_free_signature`

Index-free structural signature of a subtree (kinds only, no identifiers).

```rust
pub fn index_free_signature(node: &Node) -> String
```

<small>`eis_core::canonical` · `crates/eis-core/src/canonical.rs:6`</small>

### `impedance_discrepancy`

Discrepancy between two circuits evaluated at their fitted parameters.

Returns `None` when the frequency list is empty, when a parameter vector
does not match its circuit's parameter count, or when the reference
response is not finite and non-zero over the window (a degenerate model
cannot be a reference).

```rust
pub fn impedance_discrepancy(
    a: &Circuit,
    a_parameters: &[f64],
    b: &Circuit,
    b_parameters: &[f64],
    frequencies: &[f64],
) -> Option<ImpedanceDiscrepancy>
```

<small>`eis_core::discrepancy` · `crates/eis-core/src/discrepancy.rs:43`</small>

### `is_indistinguishable`

Whether a discrepancy stays below the given tolerance.

The tolerance is the reference model's own modulus-relative RMSE: a
candidate that never departs from the reference by more than the
reference's residual cannot be distinguished from it by the data.

```rust
pub fn is_indistinguishable(discrepancy: &ImpedanceDiscrepancy, tolerance: f64) -> bool
```

<small>`eis_core::discrepancy` · `crates/eis-core/src/discrepancy.rs:106`</small>

### `in_band_form`

The in-band identifiable form of `circuit` at `values` over `band`, with
the matching values. The form is `circuit` itself when no element is at
a limit. `None` when the values do not match the circuit or the band is
not a positive interval.

```rust
pub fn in_band_form(circuit: &Circuit, values: &[f64], band: Band) -> Option<(Circuit, Vec<f64>)>
```

<small>`eis_core::limits` · `crates/eis-core/src/limits.rs:41`</small>

### `complex_tanh`

Numerically stable complex `tanh`.

`Complex64::tanh` computes `sinh/cosh` and overflows to `inf/inf = NaN`
when the real part is large (typical of the finite Warburg element at high
frequency). For `|Re z| > 300` the result is indistinguishable from
`sign(Re z)` in f64.

```rust
pub fn complex_tanh(z: Complex64) -> Complex64
```

<small>`eis_core::math` · `crates/eis-core/src/math.rs:11`</small>

### `has_leading_series_resistance`

True when the circuit starts with a series resistance (root `R` or series
whose first child is an `R` leaf).

```rust
pub fn has_leading_series_resistance(circuit: &Circuit) -> bool
```

<small>`eis_core::scale` · `crates/eis-core/src/scale.rs:293`</small>

### `series_spine`

Per-element flag in depth-first order: true when the element sits on the
series spine of the root (a path from the root through series nodes
only). Spine elements are the series resistors and inductances; elements
inside a parallel block are the arc elements, so the range heuristic can
tell a small series resistor (ohms, near the high-frequency intercept)
from a large arc resistor (near the polarization resistance) even when
the series resistor is not the first element (e.g. the passivating
`p(CPE1,CPE2-R0)-R1`, `docs/DATA.md`).

```rust
pub fn series_spine(circuit: &Circuit) -> Vec<bool>
```

<small>`eis_core::scale` · `crates/eis-core/src/scale.rs:312`</small>

### `strip_leading_series_resistance`

Circuit obtained by dropping a leading series `R`, when the root is a
series with at least two children.

```rust
pub fn strip_leading_series_resistance(circuit: &Circuit) -> Option<Circuit>
```

<small>`eis_core::scale` · `crates/eis-core/src/scale.rs:335`</small>

## Structs

### `Circuit`

Equivalent circuit declared in notation `R0-p(R1,CPE1)-Wo1`.

| field | description |
| --- | --- |
| `code: String` | Trimmed original code. |
| `root: Node` | AST root. |

<small>`eis_core::circuit` · `crates/eis-core/src/circuit.rs:140`</small>

### `Element`

Element with a unique identifier inside the circuit (e.g. `CPE1`).

| field | description |
| --- | --- |
| `kind: ElementKind` |  |
| `name: String` |  |

<small>`eis_core::circuit` · `crates/eis-core/src/circuit.rs:15`</small>

### `ImpedanceDiscrepancy`

Discrepancy between two circuits over a frequency window.

| field | description |
| --- | --- |
| `max_relative: f64` | Largest relative discrepancy over the window: `max \|Z_a - Z_b\| / \|Z_b\|`. |
| `rms_relative: f64` | Root-mean-square of the relative discrepancy over the window. |
| `frequency_hz: f64` | Frequency (Hz) where the relative discrepancy peaks (the `ω*` of gate D3.2, computed for this pair). |

<small>`eis_core::discrepancy` · `crates/eis-core/src/discrepancy.rs:20`</small>

### `ImportedSpectrum`

Spectrum plus its metadata and provenance.

| field | description |
| --- | --- |
| `spectrum: Spectrum` |  |
| `metadata: SpectrumMetadata` |  |
| `provenance: Provenance` |  |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/mod.rs:95`</small>

### `IngestConfig`

Ingestion configuration.

| field | description |
| --- | --- |
| `sign: SignConvention` | Imaginary-part sign convention. |
| `duplicates: DuplicatePolicy` | Duplicate-frequency policy. |
| `duplicate_relative_tolerance: f64` | Relative tolerance to consider two frequencies equal. |
| `sort: bool` | Sort points by frequency. |
| `max_rows: usize` | Maximum number of data rows. |
| `max_file_bytes: u64` | Maximum input size in bytes. |
| `frequency_unit_override: Option<f64>` | Explicit frequency unit scale; replaces the header-detected scale when set (and applies to headerless tables). |
| `impedance_unit_override: Option<f64>` | Explicit impedance unit scale; replaces the header-detected scale when set (and applies to headerless tables). |
| `metadata: SpectrumMetadata` | Metadata attached to the imported spectrum. |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/mod.rs:54`</small>

### `Provenance`

Origin and integrity information of an imported file.

| field | description |
| --- | --- |
| `file_name: String` |  |
| `imported_at: String` | Import timestamp in ISO 8601 UTC. |
| `parser: String` | Parser identifier and version. |
| `schema_version: String` | Internal schema version. |
| `source_hash: String` | SHA-256 of the raw input bytes. |
| `transformations: Vec<Transformation>` |  |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/metadata.rs:58`</small>

### `SpectrumMetadata`

Experimental metadata; every field is optional.

| field | description |
| --- | --- |
| `experiment_id: Option<String>` |  |
| `sample_id: Option<String>` |  |
| `laboratory_id: Option<String>` |  |
| `instrument_id: Option<String>` |  |
| `operator_id: Option<String>` |  |
| `campaign_id: Option<String>` |  |
| `technique: Option<String>` |  |
| `dc_bias_v: Option<f64>` |  |
| `ac_amplitude_v: Option<f64>` |  |
| `temperature_c: Option<f64>` |  |
| `frequency_start_hz: Option<f64>` |  |
| `frequency_end_hz: Option<f64>` |  |
| `points_per_decade: Option<f64>` |  |
| `sweep_direction: Option<String>` |  |
| `electrode_area_cm2: Option<f64>` |  |
| `cell_geometry: Option<String>` |  |
| `reference_electrode: Option<String>` |  |
| `electrolyte: Option<String>` |  |
| `material: Option<String>` |  |
| `state_of_charge: Option<f64>` |  |
| `timestamp_start: Option<String>` |  |
| `timestamp_end: Option<String>` |  |
| `replicate_id: Option<String>` |  |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/metadata.rs:8`</small>

### `Transformation`

A transformation recorded during ingestion.

| field | description |
| --- | --- |
| `operation: String` |  |
| `original_index: Option<usize>` |  |
| `frequency_hz: Option<f64>` |  |
| `reason: String` |  |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/metadata.rs:49`</small>

### `Band`

The measured band, in Hz.

| field | description |
| --- | --- |
| `low_hz: f64` |  |
| `high_hz: f64` |  |

<small>`eis_core::limits` · `crates/eis-core/src/limits.rs:32`</small>

### `ParameterOrder`

Ordered parameter vector in the depth-first order of `Circuit::elements`.

The type is the compile-time contract for D1.2: a raw `Vec` cannot be
stored on a fitter configuration without going through `ParameterOrder`.
Length is still checked when `ParameterOrder::bind` or the fitter runs.

<small>`eis_core::parameters` · `crates/eis-core/src/parameters.rs:13`</small>

### `DataScale`

Characteristic scales of a spectrum (ohms, seconds, siemens·√s, henries).

| field | description |
| --- | --- |
| `r0: f64` | High-frequency real intercept (ohms). |
| `r0_min: f64` | Minimum high-frequency real value (ohms). |
| `r_pol: f64` | Polarization resistance (ohms). |
| `tau_min: f64` | Fastest time constant from `f_max` (seconds). |
| `tau_max: f64` | Slowest time constant from `f_min` (seconds). |
| `sigma: f64` | Warburg coefficient scale (ohm · √(rad/s)). |
| `lf_imag: f64` | Low-frequency imaginary magnitude `\|Z''(f_min)\|` (ohms): the scale of the blocking capacitor (or CPE) of a spectrum. |
| `inductance: f64` | High-frequency inductance scale (henries). |

<small>`eis_core::scale` · `crates/eis-core/src/scale.rs:8`</small>

### `Point`

Experimental point of a spectrum: frequency and complex impedance.

Convention: frequencies in Hz and capacitive arcs with `z_im < 0`.

| field | description |
| --- | --- |
| `frequency_hz: f64` |  |
| `z_re: f64` |  |
| `z_im: f64` |  |

<small>`eis_core::spectrum` · `crates/eis-core/src/spectrum.rs:11`</small>

### `Spectrum`

Impedance spectrum with at least 4 valid points.

| field | description |
| --- | --- |
| `points: Vec<Point>` |  |

<small>`eis_core::spectrum` · `crates/eis-core/src/spectrum.rs:26`</small>

### `FrequencySplitPlan`

One reproducible frequency split.

| field | description |
| --- | --- |
| `scheme: SplitScheme` |  |
| `fraction_bits: u64` |  |
| `seed: u64` | Seed of the deterministic random-holdout scheme; zero for the geometric schemes. |
| `train_indices: Vec<usize>` |  |
| `test_indices: Vec<usize>` |  |
| `split_hash: String` |  |

<small>`eis_core::split` · `crates/eis-core/src/split.rs:50`</small>

## Enums

### `Node`

Circuit AST: leaf (element), series connection or parallel connection.

| variant | description |
| --- | --- |
| `Element` |  |
| `Series` | Series connection: impedances add. |
| `Parallel` | Parallel connection: admittances add. |

<small>`eis_core::circuit` · `crates/eis-core/src/circuit.rs:30`</small>

### `DuplicatePolicy`

Policy for duplicated frequencies.

| variant | description |
| --- | --- |
| `KeepFirst` | Keep the first occurrence. |
| `Average` | Average all occurrences (default). |
| `Error` | Reject the file. |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/mod.rs:43`</small>

### `SignConvention`

How to interpret the sign of the imaginary part.

| variant | description |
| --- | --- |
| `Auto` | Detect the convention from the data (default). |
| `CapacitiveNegative` | Capacitive arcs stored with `Z'' < 0`; kept as-is. |
| `CapacitivePositive` | Capacitive arcs stored with `Z'' > 0`; flipped on import. |

<small>`eis_core::ingest` · `crates/eis-core/src/ingest/mod.rs:32`</small>

### `SplitScheme`

Supported deterministic frequency-split schemes.

| variant | description |
| --- | --- |
| `Interleaved` | Every `1/fraction`-th point, evenly spaced. |
| `Block` | A contiguous block in the middle. |
| `HighTail` | The highest-frequency tail. |
| `LowTail` | The lowest-frequency tail. |
| `RandomLogFrequency` | A deterministic pseudo-random holdout over the stored index grid. |
| `LeaveOneDecadeOut` | Every point of one frequency decade is held out. |

<small>`eis_core::split` · `crates/eis-core/src/split.rs:12`</small>

## Types

### `Gradient`

The partial derivatives of an impedance with respect to its parameters,
in the depth-first order of the circuit.

```rust
pub type Gradient = Vec<Complex64>;
```

<small>`eis_core::derivative` · `crates/eis-core/src/derivative.rs:23`</small>

## Constants

### `MAX_DEPTH`

Maximum AST nesting depth (safety); a leaf counts as 1.

```rust
pub const MAX_DEPTH: usize = 16;
```

<small>`eis_core::circuit` · `crates/eis-core/src/circuit.rs:9`</small>

### `MAX_ELEMENTS`

Maximum number of elements per circuit.

```rust
pub const MAX_ELEMENTS: usize = 64;
```

<small>`eis_core::circuit` · `crates/eis-core/src/circuit.rs:11`</small>

---

<a id="doc-52"></a>
### 52. `docs-site/api/rust/eis-fit.md`

**Path:** `docs-site/api/rust/eis-fit.md`  
**Size:** 41186 bytes · **Lines:** 1044 · **SHA-256:** `33703381bf17c84e1ba71e6a8baa7f0738889f12fa2795a57d0e8584eb141672`

# eis-fit

<!-- Generated by docs-site/scripts/gen_rust_api.py from the crate source; do not edit. -->

Quality control, Lin-KK, DRT, fitting, certification, ranking, uncertainty and decisions.

```toml
[dependencies]
eis-fit = { git = "https://github.com/jigonzalez930209/eis-infer" }
```

The items below are re-exported at the crate root (`use eis_fit::…`).

## Functions

### `covariance_from_fit`

Rebuilds the natural-unit parameter covariance of a stored fit.

This is the fallback for reports written before `FitResult::covariance`
was exported. It recovers the same matrix from the fit's parameters, its
weighted residual sum of squares and the measured points:

```text
Cov(θ) = σ² · (JᵀWJ)⁻¹,   σ² = RSS / (2n − k),   W = 1 / |Z_measured|²
```

which is the local covariance the fitter published as the marginal
standard errors. The inversion runs on the correlation matrix (unit
diagonal) so parameters spanning many orders of magnitude stay well
conditioned; a rank-deficient matrix is damped by `1e-9` on the diagonal,
as the fitter does.

`points` are `(frequency_hz, z_re, z_im)` of the measured spectrum and
`weighted_rss` is `FitResult::rss` of the same fit. Returns `None` when the
inputs are inconsistent, when the residual degrees of freedom are
exhausted, or when a parameter column is identically zero.

```rust
pub fn covariance_from_fit(
    circuit: &Circuit,
    parameters: &[f64],
    points: &[(f64, f64, f64)],
    weighted_rss: f64,
) -> Option<Vec<Vec<f64>>>
```

<small>`eis_fit::covariance` · `crates/eis-fit/src/covariance.rs:137`</small>

### `impedance_covariance`

Propagates a parameter covariance to the impedance at `frequency_hz`.

`covariance` is the natural-unit matrix exported by the fit (`k × k`,
symmetric, zero rows and columns for fixed parameters).

Returns `None` when the parameter count does not match the circuit, the
matrix is not square, or any input or output is not finite.

```rust
pub fn impedance_covariance(
    circuit: &Circuit,
    parameters: &[f64],
    covariance: &[Vec<f64>],
    frequency_hz: f64,
) -> Option<ImpedanceCovariance>
```

<small>`eis_fit::covariance` · `crates/eis-fit/src/covariance.rs:58`</small>

### `is_positive_semidefinite`

True when `matrix` is symmetric positive semidefinite within tolerance.

A covariance built from a near-singular normal matrix can keep a positive
diagonal while having negative curvature along some direction; Cholesky
detects that where a diagonal-only check cannot. The tolerance scales with
the largest diagonal entry, so a matrix in Ω² and one in F⁻² are judged by
the same relative criterion.

```rust
pub fn is_positive_semidefinite(matrix: &[Vec<f64>]) -> bool
```

<small>`eis_fit::covariance` · `crates/eis-fit/src/covariance.rs:234`</small>

### `active_frequencies`

Frequencies where the two leading valid, identifiable hypotheses differ
most, sorted by decreasing impedance difference.

The candidates are simulated with their fitted parameters at every
measured frequency; a candidate that cannot be parsed or simulated is
skipped. Returns an empty vector when fewer than two usable candidates
exist or the frequency list is empty.

```rust
pub fn active_frequencies(
    candidates: &[Candidate<'_>],
    ranked: &[RankedCandidate],
    frequencies: &[f64],
    count: usize,
) -> Vec<f64>
```

<small>`eis_fit::decision` · `crates/eis-fit/src/decision/design.rs:82`</small>

### `decide`

Applies the graduated decision rules to a ranking.

Rules: no valid candidate, all candidates non-identifiable or a best
identifiable fit too poor produce `Rejected`; a fit within the acceptance
threshold but with marginal quality, a skipped non-identifiable AICc
winner or statistically tied hypotheses produces `Qualified`; otherwise
`Valid`. Non-identifiable candidates are skipped when an identifiable one
exists; external evidence (quality control, Lin-KK, OOD) must be combined
by the caller.

```rust
pub fn decide(ranked: &[RankedCandidate], config: &DecisionConfig) -> Decision
```

<small>`eis_fit::decision` · `crates/eis-fit/src/decision/mod.rs:183`</small>

### `drt`

Computes the DRT of a spectrum.

**Errors**

Fails if the configuration is invalid or the regularized linear systems
cannot be solved.

```rust
pub fn drt(spectrum: &Spectrum, config: &DrtConfig) -> anyhow::Result<DrtReport>
```

<small>`eis_fit::drt` · `crates/eis-fit/src/drt/mod.rs:216`</small>

### `certify_fit`

Certifies one fit under the result contract rules.

A certified fit must have a finite objective, finite residuals, parameters
inside their ranges, a converged optimizer and a relative RMSE within the
configured acceptance threshold. A stalled fit is explicitly uncertified,
not failed: it reached a stationary point but the optimizer could not
certify it.

```rust
pub fn certify_fit(fit: &FitResult, config: &CertificationConfig) -> FitCertification
```

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/certification.rs:61`</small>

### `fit_circuit`

Fits a circuit to a spectrum with multistart and local refinement.

Every parameter range must be strictly positive and ordered. Initial
guesses are interpreted in parameter space and clamped into the ranges.
The evaluation budget in `config` is shared by all multistarts, in both
phases.

**Errors**

Fails if the number of ranges does not match the circuit parameter count,
if an initial guess or the fixed list has the wrong length, if a range is
invalid, or if no multistart could be evaluated.

```rust
pub fn fit_circuit(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    config: &FitConfig,
) -> anyhow::Result<FitResult>
```

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/mod.rs:124`</small>

### `lin_kk`

Runs the Lin-KK validation on a spectrum.

**Errors**

Returns an error if the thresholds in `config` are inconsistent or if the
linear system cannot be solved.

```rust
pub fn lin_kk(spectrum: &Spectrum, config: &KkConfig) -> anyhow::Result<KkReport>
```

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/mod.rs:242`</small>

### `apply_parameter_ratio`

Applies the parameter-ratio clause once the selected topology is known.

A fit with `parameter_count` parameters needs at least
`config.min_points_per_parameter` training points per parameter. The clause
is a **warning**, not an abstention: below the ratio the subset is downgraded
to `TrainSufficiencyState::Marginal` and the reason code is recorded, but
the fit and the selection continue. Parameter reliability is handled by the
identifiability layer, not by the coverage gate.

The clause only downgrades: it never upgrades a report and never turns a
marginal or insufficient subset into something else.

```rust
pub fn apply_parameter_ratio(
    report: &mut TrainSufficiencyReport,
    parameter_count: usize,
    config: &TrainSufficiencyConfig,
)
```

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/train.rs:246`</small>

### `assess`

Assesses a spectrum without ingestion context.

```rust
pub fn assess(spectrum: &Spectrum, config: &QualityConfig) -> QualityReport
```

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/mod.rs:92`</small>

### `assess_imported`

Assesses an imported spectrum, taking duplicates from its provenance.

```rust
pub fn assess_imported(imported: &ImportedSpectrum, config: &QualityConfig) -> QualityReport
```

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/mod.rs:97`</small>

### `assess_train_sufficiency`

Assesses the training subset left by `plan` on `spectrum`.

`spectrum` is the full ingested spectrum: the training points are selected
with `plan.train_indices`, so the caller cannot pass an already-decimated
series and lose the split provenance. Frequencies are in Hz and the
densities are points per decade.

The check is structural: it does not know the selected topology, so the
parameter-ratio clause (`train_parameter_ratio_insufficient`) is applied
later, once the model is known.

```rust
pub fn assess_train_sufficiency(
    spectrum: &Spectrum,
    plan: &FrequencySplitPlan,
    config: &TrainSufficiencyConfig,
) -> TrainSufficiencyReport
```

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/train.rs:119`</small>

### `derive_seed`

Derives one start seed from the root and the start context.

The result is a pure function of the five inputs: two runs with the same
inputs produce the same seed regardless of thread count or scheduling.

```rust
pub fn derive_seed(
    root: u64,
    spectrum_id: &str,
    candidate_id: &str,
    start_index: usize,
    phase: &str,
) -> u64
```

<small>`eis_fit::rng_policy` · `crates/eis-fit/src/rng_policy.rs:42`</small>

### `start_seed`

Returns the seed a start uses under the selected policy.

Under `SeedPolicy::RootStream` every start reports the root seed because
that is the stream that actually generated the sequence. Under
`SeedPolicy::PerStart` the result is the derived per-start seed.

```rust
pub fn start_seed(
    policy: SeedPolicy,
    root: u64,
    spectrum_id: &str,
    candidate_id: &str,
    start_index: usize,
) -> u64
```

<small>`eis_fit::rng_policy` · `crates/eis-fit/src/rng_policy.rs:65`</small>

### `rank_candidates`

Ranks candidates by AICc.

Discards clearly-worse non-converged fits, non-finite RSS, fits with too
many parameters for AICc, and (optionally) fits with non-identifiable
parameters. Akaike weights are computed only among the valid candidates;
discarded candidates keep `weight = 0`.

A non-converged fit that is *better* than every converged fit is kept
rankable: on the ill-conditioned real families (overlapping arcs,
saturated CPE exponents) the optimizer stops at a boundary optimum that
LM cannot certify, and hard-discarding it removed the best available
topology from the ranking (docs/DATA.md). Non-converged fits
that a converged fit already matches or beats are discarded as before.

A fit that **stalled** at a stationary point — the optimizer could not
reduce the cost any further, but could not certify the convergence —
competes like a converged one: it is a candidate optimum, not an
incomplete fit. A fit merely *cut* by the
iteration cap keeps the treatment above.

```rust
pub fn rank_candidates(
    candidates: &[Candidate<'_>],
    require_identifiability: bool,
    parsimony_delta_aicc: f64,
) -> Vec<RankedCandidate>
```

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:154`</small>

### `analyze_uncertainty`

Runs the configured uncertainty analyses on a fitted circuit.

The refits inherit `config.weighting` and `config.robust`, so the
uncertainty objective matches the objective used for the nominal fit.

**Errors**

Fails when the nominal fit has no parameters, when `ranges` or the nominal
parameters do not match `circuit.param_count()`, or when a configuration
is inconsistent. Individual sub-analyses degrade gracefully and record
warnings.

```rust
pub fn analyze_uncertainty(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<UncertaintyReport>
```

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:149`</small>

## Structs

### `ImpedanceCovariance`

Covariance of the complex impedance at one frequency.

The real and imaginary parts are correlated through the shared parameters,
so the off-diagonal term is as important as the variances.

| field | description |
| --- | --- |
| `variance_re: f64` | `Var(Z')` in Ω². |
| `variance_im: f64` | `Var(Z'')` in Ω². |
| `covariance_re_im: f64` | `Cov(Z', Z'')` in Ω². |

<small>`eis_fit::covariance` · `crates/eis-fit/src/covariance.rs:28`</small>

### `Decision`

Outcome of the abstention analysis.

| field | description |
| --- | --- |
| `status: DecisionStatus` | Graduated status. |
| `abstain: bool` | Legacy binary flag: `true` exactly when the status is `Rejected`. |
| `reason: Option<String>` |  |
| `selected: Option<String>` | Name of the selected candidate when the system does not abstain. |
| `selected_circuit: Option<String>` | Circuit code of the selected candidate. |
| `recommended_actions: Vec<String>` |  |
| `warnings: Vec<String>` | Explicit metrological warnings of a `Qualified` decision. |
| `equivalent_variants: Vec<String>` | Shortlist members that are structural variants of the selected candidate (same [`eis_core::equivalence_signature`]: `C`/`CPE` capacitive, `W`/`Wo`/`Ws`/`Gerischer` diffusion). The ranking stays fit-quality-first; this field tells the reader that the top-1 label is one member of a class the data cannot separate (`docs/DATA.md`). |
| `active_frequencies: Vec<f64>` | Frequencies (Hz) where the two leading hypotheses differ most; filled for tied evidence (`Qualified`). |
| `evidence_band: Option<EvidenceBand>` | Evidence band of the top ΔAICc (gate D3.2), when two usable identifiable candidates exist. |
| `frequency_directive: Option<FrequencyDirective>` | Next-measurement directive when the two leading hypotheses are statistically indistinguishable (gate D3.2). |
| `hypotheses: Vec<Hypothesis>` | The hypothesis table: every fitted candidate with its evidence (ΔAICc, Akaike weight, identifiability and the impedance discrepancy against the selected model). A candidate whose discrepancy stays below the selection's own residual is *indistinguishable* — the measurement cannot separate the two, so the choice between them is a convention. |

<small>`eis_fit::decision` · `crates/eis-fit/src/decision/mod.rs:125`</small>

### `DecisionConfig`

Decision thresholds.

| field | description |
| --- | --- |
| `min_delta_aicc: f64` | Minimum AICc difference between the best two candidates. |
| `resolved_delta_aicc: f64` | AICc difference above which the leading hypothesis is accepted unambiguously (gate D3.2: `delta AICc >= 6.0`, `w_1 > 0.95`). |
| `max_relative_rmse: f64` | Maximum relative RMSE accepted for the best candidate. |
| `warn_relative_rmse: f64` | Relative RMSE above which a selected candidate is reported as marginal. |
| `noise_factor: f64` | Factor of the spectrum's noise scale within which a fit is acceptable even above `max_relative_rmse`. |
| `parsimony_delta_aicc: f64` | ΔAICc window of the parsimony tie-break: within it, the *simplest* candidate is promoted over the AICc winner. |

<small>`eis_fit::decision` · `crates/eis-fit/src/decision/mod.rs:17`</small>

### `DrtConfig`

DRT configuration.

| field | description |
| --- | --- |
| `method: DrtMethod` | Solver family. |
| `terms_per_decade: usize` | Grid density in points per decade of relaxation time. |
| `max_terms: usize` | Hard cap on the number of grid terms. |
| `include_inductance: bool` | Fit a series inductance `jωL` together with the distribution. |
| `weighting: Weighting` | Residual weighting of the linear system. |
| `peak_threshold: f64` | Minimum peak height relative to the largest `γ`. |
| `min_persistence: f64` | Minimum persistence across the regularization grid for a peak to be reported. |
| `tau_extension_decades: f64` | Widening of the time-constant grid beyond the measured band, in decades (0 = the grid stops at the band's edges). |
| `regularization_grid: Option<Vec<f64>>` | Explicit regularization grid; `None` uses a default logarithmic grid. |
| `rbf_centers_per_decade: usize` | RBF centers per decade of relaxation time (TR-RBF only). |
| `rbf_width_decades: f64` | Gaussian RBF width in decades of τ (TR-RBF only). |

<small>`eis_fit::drt` · `crates/eis-fit/src/drt/mod.rs:46`</small>

### `DrtPeak`

A persistent peak of the distribution.

| field | description |
| --- | --- |
| `tau_s: f64` | Relaxation time of the peak (s). |
| `frequency_hz: f64` | Characteristic frequency `1 / (2πτ)` (Hz). |
| `amplitude: f64` | Peak density `γ` (Ω). |
| `width_decades: f64` | Full width at half maximum in decades of `τ`. |
| `persistence: f64` | Fraction of the regularization grid where a peak appears nearby. |
| `amplitude_std: f64` | Standard deviation of the amplitude across the regularization grid (regularization uncertainty, not a statistical confidence interval). |

<small>`eis_fit::drt` · `crates/eis-fit/src/drt/mod.rs:109`</small>

### `DrtReport`

Full DRT result.

| field | description |
| --- | --- |
| `method: DrtMethod` | Solver family that produced this report. |
| `tau_s: Vec<f64>` | Relaxation time axis (s), logarithmic and ascending. |
| `gamma: Vec<f64>` | Density `γ(ln τ)` in Ω per natural log unit. |
| `regularization: f64` | Regularization strength selected at the L-curve corner. |
| `regularization_grid: Vec<f64>` | Evaluated regularization grid. |
| `residual_rms: f64` | Relative RMS residual of the selected solution. |
| `polarization_resistance_ohm: f64` | Polarization resistance `∫ γ d ln τ` (Ω). |
| `series_resistance_ohm: f64` | Series resistance fitted together with the distribution (Ω). |
| `inductance_h: f64` | Series inductance fitted together with the distribution (H). |
| `inductive: bool` | True when the measured spectrum has inductive points (`Z'' > 0`). |
| `peaks: Vec<DrtPeak>` |  |
| `discarded_peaks: Vec<DiscardedPeak>` | The peaks the persistence criterion rejected, with their persistence. |
| `warnings: Vec<String>` |  |

<small>`eis_fit::drt` · `crates/eis-fit/src/drt/mod.rs:159`</small>

### `BasinClustering`

Result of one basin clustering.

| field | description |
| --- | --- |
| `threshold: f64` | Normalized-distance threshold used by the clustering. |
| `basins: Vec<BasinSummary>` | Basins sorted by their cheapest cost. |
| `supported_basins: usize` | Basins whose mass reaches [`SUPPORTED_MASS`]. |
| `multimodal: bool` | More than one basin; the candidate is multimodal. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/basins.rs:59`</small>

### `BasinSummary`

One cluster of screening solutions.

| field | description |
| --- | --- |
| `id: usize` | Stable zero-based identifier; basin `0` contains the cheapest start. |
| `starts: usize` | Screening starts assigned to the basin. |
| `mass: f64` | `starts / valid starts`. |
| `best_cost: f64` | Lowest screening cost in the basin. |
| `mean_cost: f64` | Mean screening cost of the basin. |
| `representative: Vec<f64>` | Parameters of the cheapest member, in DSL units. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/basins.rs:42`</small>

### `BasinThresholdCount`

One row of the diagnostic threshold sweep.

| field | description |
| --- | --- |
| `threshold: f64` |  |
| `basins: usize` |  |
| `supported_basins: usize` |  |
| `multimodal: bool` |  |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/basins.rs:72`</small>

### `CertificationConfig`

Certification configuration.

| field | description |
| --- | --- |
| `max_relative_rmse: f64` | Maximum acceptable relative RMSE. |
| `require_covariance: bool` | Require a finite, exported covariance. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/certification.rs:26`</small>

### `FitCertification`

Explicit certification result.

| field | description |
| --- | --- |
| `status: CertificationStatus` |  |
| `reasons: Vec<String>` |  |
| `finite_objective: bool` |  |
| `residual_evaluable: bool` |  |
| `parameters_in_bounds: bool` |  |
| `no_numerical_failure: bool` |  |
| `optimizer_terminated: bool` |  |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/certification.rs:44`</small>

### `FitConfig`

Fitting configuration.

| field | description |
| --- | --- |
| `multistarts: usize` | Number of multistarts, including the explicit initial guesses. |
| `seed: u64` | Seed for the log-uniform multistart sampling. |
| `spectrum_id: String` | Stable spectrum identifier used by the per-start seed derivation. |
| `candidate_id: String` | Stable candidate identifier used by the per-start seed derivation. |
| `seed_policy: SeedPolicy` | Root-stream (frozen behaviour) or per-start derived streams. |
| `max_evaluations: usize` | Global evaluation budget shared by all multistarts. |
| `max_iterations: usize` | Maximum Levenberg-Marquardt iterations per multistart. |
| `screening_iterations: usize` | Iterations of the **screening phase**: every multistart is refined this far, cheaply, before the basins are ranked. |
| `refine_starts: usize` | Number of starts the **refinement phase** deepens. |
| `start_strategy: StartStrategy` | Multistart generation strategy. The default is omitted from the serialized config so the frozen config hash is preserved. |
| `weighting: Weighting` | Residual weighting. |
| `modulus_floor_ohm: Option<f64>` | Additive noise floor (ohm) for `Weighting::Modulus`: each point weighs `1 / sqrt(\|Z\|^2 + floor^2)`, the error model `sigma^2 = a^2 \|Z\|^2 + b^2` with `floor = b / a`. `None` (or zero) keeps the purely proportional model, the default; the Lin-KK report carries an estimate of the floor. |
| `robust: RobustLoss` | Robust loss. |
| `initial_guesses: Vec<ParameterOrder<f64>>` | Extra initial guesses in depth-first [`ParameterOrder`]. |
| `fixed: ParameterOrder<Option<f64>>` | Optional fixed values per parameter (`None` = free). |
| `tolerance: f64` | Relative step tolerance for convergence. |
| `cost_tolerance: f64` | Relative cost improvement below which an accepted step counts as convergence. |
| `identifiability_ratio: f64` | Maximum relative standard error for a parameter to be identifiable. |
| `correlation_threshold: f64` | Absolute correlation above which two parameters are reported as correlated. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/config.rs:53`</small>

### `FitDiagnostics`

Per-candidate multistart diagnostics.

| field | description |
| --- | --- |
| `circuit: String` |  |
| `starts_requested: usize` |  |
| `starts_observed: usize` |  |
| `starts_valid: usize` |  |
| `starts_converged: usize` |  |
| `unique_solutions: usize` | Starts with a distinct parameter vector after screening. |
| `approximate_basins: usize` | Legacy approximation: one basin per unique screening solution. |
| `basin_count: usize` | Clusters of screening solutions at the normalized-distance threshold. |
| `supported_basins: usize` | Basins with at least 10 % of the valid starts. |
| `multimodal: bool` | More than one basin; the multistart found a multimodal cost. |
| `basin_threshold: f64` | Normalized-distance threshold used by the clustering. |
| `basins: Vec<BasinSummary>` | Basin membership and mass, sorted by cheapest cost. |
| `basin_sweep: Vec<BasinThresholdCount>` | Cluster count at the diagnostic threshold sweep. |
| `jacobian_rank: Option<usize>` | Numerical rank of the weighted Jacobian over the free parameters, reconstructed from the fitted response at the measured points. |
| `relative_covariance: Option<Vec<Vec<f64>>>` | Parameter covariance in relative units: entry `[i][j]` approximates `Cov(ln θ_i, ln θ_j)`. Fixed parameters keep a zero row and column. |
| `gradient_norm: Option<f64>` | Gradient norm at the winning iterate when the optimizer recorded it. |
| `step_norm: Option<f64>` | Last step norm at the winning iterate. |
| `objective_delta: Option<f64>` | Last accepted objective decrease at the winning iterate. |
| `starts: Vec<StartSummary>` |  |
| `note: String` |  |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/diagnostics.rs:38`</small>

### `FitResult`

Result of fitting one circuit candidate.

| field | description |
| --- | --- |
| `circuit: String` |  |
| `parameters: Vec<ParameterEstimate>` |  |
| `converged: bool` |  |
| `stalled: bool` | The optimizer reached a **stationary point it could not certify**: no step improved the cost at any damping level. |
| `evaluations: usize` | Objective evaluations consumed by the whole multistart (the screening phase and the refinement phase share the budget). |
| `iterations: usize` | Levenberg-Marquardt iterations of the refinement phase's best multistart. |
| `rss: f64` | Weighted residual sum of squares over the `2n` scalar residuals. |
| `rmse: f64` | `sqrt(rss / 2n)`. |
| `relative_rmse: f64` | RMS of the relative complex residuals. |
| `residuals: Vec<ResidualPoint>` |  |
| `condition_estimate: Option<f64>` | Approximate condition number of `JᵀJ` at the optimum. |
| `covariance: Option<Vec<Vec<f64>>>` | Parameter covariance in natural units at the optimum: entry `[i][j]` is `Cov(θ_i, θ_j)` in the units of the DSL parameters. |
| `warnings: Vec<String>` |  |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/mod.rs:72`</small>

### `ParameterEstimate`

Estimate of one circuit parameter.

| field | description |
| --- | --- |
| `name: String` |  |
| `value: f64` |  |
| `std_error: Option<f64>` | Standard error from the local covariance, when computable. |
| `ci95: Option<(f64, f64)>` | 95 % confidence interval from the local covariance, when computable. |
| `identifiable: bool` | Relative standard error below the threshold and away from the bounds. |
| `at_bound: bool` | Value within 0.1 % of a bound. |
| `correlated_with: Vec<String>` | Names of parameters with absolute correlation above the threshold. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/mod.rs:45`</small>

### `ResidualPoint`

Residuals of one measured point.

| field | description |
| --- | --- |
| `frequency_hz: f64` |  |
| `residual_re: f64` |  |
| `residual_im: f64` |  |
| `relative: f64` | `\|Z - Ẑ\| / \|Z\|`. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/mod.rs:62`</small>

### `StartSummary`

One screening start of a multistart fit.

| field | description |
| --- | --- |
| `start_index: usize` | Zero-based position in the deterministic start sequence. |
| `root_seed: u64` | Root seed of the stream that generated the starts. |
| `start_seed: u64` | Seed used by this start under the configured policy. |
| `screening_cost: f64` | Cost after the screening phase. |
| `final_cost: f64` | Cost after refinement for a refined start; the screening cost otherwise. |
| `refined: bool` | The start was among the `refine_starts` deepest basins. |
| `converged: bool` |  |
| `stalled: bool` |  |
| `iterations: usize` |  |
| `initial_parameters: Option<Vec<f64>>` | Initial parameters for the first few starts, in DSL units. |
| `final_parameters: Option<Vec<f64>>` | Final parameters for the first few starts, in DSL units. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/diagnostics.rs:14`</small>

### `KkConfig`

Lin-KK validation configuration.

| field | description |
| --- | --- |
| `max_terms: Option<usize>` | Number of RC terms; `None` uses the number of points (capped at 200). |
| `weighting: Weighting` | Residual weighting. |
| `with_inductance: bool` | Include the inductive term `jωL`. |
| `with_capacitance: bool` | Include the capacitive term `1/(jωC)` (blocking electrodes). |
| `pass_rms: f64` | `relative_rms` threshold for `pass`. |
| `pass_low_rms: f64` | Low-band residual threshold for `pass` (gate D3.1: a global pass with a drifting low band downgrades to `conditional_pass`). |
| `conditional_rms: f64` | `relative_rms` threshold for `conditional_pass`. |
| `tikhonov: f64` | Tikhonov regularization applied to the normalized design matrix. |
| `schoenleber_cutoff: f64` | Schönleber cutoff for the reduced ladder (the scan stops at `mu < cutoff`; the Schönleber et al. heuristic is 0.85). |
| `schoenleber_max_terms: usize` | Maximum ladder size scanned for the Schönleber criterion. |
| `robust: bool` | Robust IRLS reweighting of the measurement model. |
| `robust_delta: f64` | Huber threshold on the relative residual when `robust` is set. |
| `robust_iterations: usize` | Maximum IRLS iterations when `robust` is set. |

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/mod.rs:29`</small>

### `KkPoint`

Residual and fitted impedance of a single point.

| field | description |
| --- | --- |
| `frequency_hz: f64` |  |
| `relative_residual: f64` |  |
| `z_fit_re: f64` |  |
| `z_fit_im: f64` |  |

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/mod.rs:105`</small>

### `KkReport`

Full result of the Lin-KK validation.

| field | description |
| --- | --- |
| `status: String` | `pass`, `conditional_pass` or `fail`. |
| `relative_rms: f64` | RMS of the relative residual of the main model. |
| `high_frequency_residual: f64` |  |
| `mid_frequency_residual: f64` |  |
| `low_frequency_residual: f64` |  |
| `suspected_drift: bool` | Probable drift: low-band residual much larger than the mid band. |
| `approximation_limited: bool` | The residual keeps decreasing with the ladder size: the finite RC approximation limits it, not a physical inconsistency. Such a spectrum is classified `conditional_pass` even above the conditional threshold and is never downgraded when drift is suspected. |
| `terms: usize` | Number of RC terms of the main model. |
| `relative_rms_by_terms: Vec<(usize, f64)>` | RMS for each evaluated number of terms (sensitivity). |
| `points: Vec<KkPoint>` |  |
| `problematic_frequencies_hz: Vec<f64>` | Frequencies with residuals well above the global noise floor. |
| `warnings: Vec<String>` |  |
| `schoenleber_m: Option<usize>` | Schönleber ladder size: the first `M` whose `mu` is below the cutoff (`None` when the scan was disabled). |
| `schoenleber_mu: Option<f64>` | Schönleber under/over-fitting measure at [`KkReport::schoenleber_m`] (`1 - negative mass / positive mass` of the ladder resistances). |
| `robust: bool` | The report used the robust IRLS reweighting. |
| `residual_runs_z: Option<f64>` | Runs-test z-score of the signs of the real and imaginary residuals in frequency order (the more negative of the two). |
| `noise_dominated: bool` | The residual is above the conditional threshold but its signs are consistent with random noise: the spectrum is noisy, not Kramers–Kronig inconsistent, and is classified `conditional_pass`. |
| `noise_floor_ohm: Option<f64>` | Additive noise floor (ohm) of the error model `sigma^2 = a^2 \|Z\|^2 + b^2`, estimated from the Lin-KK residuals as `b / a` (`None` when the residuals show no additive component). |

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/mod.rs:114`</small>

### `QualityConfig`

Quality-control configuration.

| field | description |
| --- | --- |
| `min_points: usize` | Minimum number of points to consider the spectrum usable. |
| `min_points_per_decade: f64` | Minimum point density for fitting (points per decade). |
| `training_points_per_decade: f64` | Minimum point density for training (points per decade). |
| `outlier_threshold: f64` | Robust z-score above which a point is an outlier. |
| `gap_factor: f64` | A logarithmic gap larger than this factor times the median is a gap. |
| `noise_training_limit: f64` | Maximum relative noise accepted for training. |
| `max_phase_jump: f64` | Maximum phase jump between consecutive points (rad). |
| `max_magnitude_jump: f64` | Maximum `log10 \|Z\|` jump between consecutive points. |

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/mod.rs:22`</small>

### `QualityReport`

Quality report for one spectrum.

| field | description |
| --- | --- |
| `quality_score: f64` | Overall score in `[0, 1]`. |
| `usable_for_fitting: bool` |  |
| `usable_for_training: bool` |  |
| `point_count: usize` |  |
| `frequency_decades: f64` |  |
| `points_per_decade: f64` |  |
| `duplicate_count: usize` | Duplicated frequencies consolidated during ingestion. |
| `missing_frequency_count: usize` | Estimated missing points from anomalous logarithmic gaps. |
| `outlier_indices: Vec<usize>` | Indices (in the input order) of robust outliers. |
| `estimated_noise: f64` | Estimated relative noise of `log10 \|Z\|`. |
| `inductive_fraction: f64` | Fraction of points with `Z'' > 0`. |
| `dominant_sign: String` | `capacitive`, `inductive` or `mixed`. |
| `phase_continuity: f64` | Largest phase jump between consecutive points (rad). |
| `magnitude_continuity: f64` | Largest `log10 \|Z\|` jump between consecutive points. |
| `suspected_drift: bool` | Heuristic low-frequency drift suspicion. |
| `saturation: bool` | Repeated identical values in a row (possible saturation). |
| `abrupt_change_indices: Vec<usize>` | Indices (in the input order) of abrupt changes. |
| `warnings: Vec<String>` |  |

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/mod.rs:58`</small>

### `TrainSufficiencyConfig`

Thresholds of the training-subset check.

The defaults are the current contract frozen values: they mirror the measurement
thresholds of `super::QualityConfig` but apply to the train indices only.

| field | description |
| --- | --- |
| `min_points: usize` | Minimum number of training points. |
| `min_points_per_decade: f64` | Minimum training density, in points per decade. |
| `marginal_points_per_decade: f64` | Density below which the subset is only marginal, in points per decade. |
| `min_decades: f64` | Minimum training frequency span, in decades. |
| `marginal_decades: f64` | Span below which the subset is only marginal, in decades. |
| `min_train_fraction: f64` | Minimum fraction of the ingested points kept for training. |
| `min_points_per_parameter: f64` | Minimum training points per fitted parameter. |

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/train.rs:47`</small>

### `TrainSufficiencyReport`

Result of the training-subset check.

| field | description |
| --- | --- |
| `state: TrainSufficiencyState` |  |
| `point_count: usize` | Number of training points. |
| `frequency_decades: f64` | Training frequency span, in decades. |
| `points_per_decade: f64` | Training density, in points per decade. |
| `frequency_min_hz: f64` | Lowest training frequency, in Hz. |
| `frequency_max_hz: f64` | Highest training frequency, in Hz. |
| `train_fraction: f64` | Fraction of the ingested points kept for training. |
| `disjoint: bool` | Train and test index sets do not overlap and cover the spectrum. |
| `reason_codes: Vec<String>` | Stable reason codes; empty only for `Sufficient`. |
| `warnings: Vec<String>` | Human-readable warnings, aligned with the reason codes. |

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/train.rs:80`</small>

### `Candidate`

A named fit offered to the ranking.

| field | description |
| --- | --- |
| `name: &'a str` |  |
| `fit: &'a FitResult` |  |

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:84`</small>

### `ModelStatistics`

Information criteria for a fitted model.

| field | description |
| --- | --- |
| `observations: usize` | Scalar observations (`2 ×` number of complex points). |
| `parameters: usize` | Free parameters. |
| `rss: f64` | Weighted residual sum of squares. |
| `aic: f64` |  |
| `aicc: f64` | AICc; `inf` when undefined. Non-finite values serialize as JSON `null` and deserialize back to `f64::INFINITY`. |
| `bic: f64` |  |

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:39`</small>

### `RankedCandidate`

Ranked candidate; discarded entries have `weight = 0` and a reason.

| field | description |
| --- | --- |
| `name: String` |  |
| `circuit: String` | Circuit code of the fitted model. |
| `statistics: ModelStatistics` |  |
| `relative_rmse: f64` |  |
| `converged: bool` |  |
| `identifiable: bool` |  |
| `weight: f64` | Akaike weight from the AICc differences, normalized among valid entries. |
| `discarded: Option<String>` | Reason the candidate was excluded from the ranking. |

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:91`</small>

### `BootstrapReport`

Residual-bootstrap report.

| field | description |
| --- | --- |
| `requested: usize` |  |
| `successful: usize` |  |
| `parameters: Vec<ParameterDistribution>` |  |
| `warnings: Vec<String>` |  |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:74`</small>

### `ParameterDistribution`

Distribution of one parameter from bootstrap.

| field | description |
| --- | --- |
| `name: String` |  |
| `nominal: f64` |  |
| `mean: f64` |  |
| `std_error: f64` |  |
| `ci95: Option<(f64, f64)>` | Percentile interval (2.5 %, 97.5 %); `None` with too few samples. |
| `samples: usize` |  |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:62`</small>

### `ProfileReport`

Profile likelihood of one parameter.

| field | description |
| --- | --- |
| `name: String` |  |
| `nominal: f64` |  |
| `points: Vec<ProfilePoint>` |  |
| `threshold: f64` | RSS threshold used for the 95 % interval. |
| `ci95: Option<(f64, f64)>` | Interval bracketed by points below the threshold (`None` if unbounded). |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:90`</small>

### `SensitivityReport`

Sensitivity of the parameters to the analysis choices.

| field | description |
| --- | --- |
| `baseline: Vec<f64>` |  |
| `variants: Vec<SensitivityVariant>` |  |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:112`</small>

### `StabilityReport`

Stability across independent initializations.

| field | description |
| --- | --- |
| `runs: usize` |  |
| `converged: usize` |  |
| `near_best_fraction: f64` | Fraction of runs whose RSS is within 1 % of the best run. |
| `parameter_spread: Vec<f64>` | Relative parameter spread among near-best runs. |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:119`</small>

### `UncertaintyConfig`

Uncertainty configuration.

| field | description |
| --- | --- |
| `bootstrap_samples: usize` | Residual-bootstrap samples (0 disables it). |
| `profile_points: usize` | Profile-likelihood points per parameter (0 disables it). |
| `sensitivities: bool` | Run weighting, truncation and robust-loss sensitivity variants. |
| `stability_seeds: usize` | Number of independent multistart runs for stability (0 disables it). |
| `seed: u64` |  |
| `weighting: Weighting` | Weighting used by every refit in the uncertainty analyses. |
| `robust: RobustLoss` | Robust loss used by every refit in the uncertainty analyses. |
| `modulus_floor_ohm: Option<f64>` | Additive noise floor of the modulus weighting (see `FitConfig::modulus_floor_ohm`), shared with the nominal fit. |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:23`</small>

### `UncertaintyReport`

Complete uncertainty report.

| field | description |
| --- | --- |
| `bootstrap: Option<BootstrapReport>` |  |
| `profiles: Vec<ProfileReport>` |  |
| `sensitivity: Option<SensitivityReport>` |  |
| `stability: Option<StabilityReport>` |  |
| `warnings: Vec<String>` |  |

<small>`eis_fit::uncertainty` · `crates/eis-fit/src/uncertainty/mod.rs:130`</small>

## Enums

### `DecisionStatus`

Graduated decision status.

| variant | description |
| --- | --- |
| `Valid` | Excellent fit, fully identifiable parameters and separated hypotheses. |
| `Qualified` | The model captures the spectrum shape but explicit warnings are reported (marginal fit, tied hypotheses, skipped AICc winner). |
| `Rejected` | Severe failure: no convergent, identifiable candidate with an acceptable fit. |

<small>`eis_fit::decision` · `crates/eis-fit/src/decision/mod.rs:112`</small>

### `CertificationStatus`

Certification outcome.

| variant | description |
| --- | --- |
| `Certified` | Every criterion passed. |
| `Uncertified` | The fit is numerically usable but did not meet a scientific criterion. |
| `Failed` | The objective or a residual is invalid. |
| `Unknown` | The input does not carry enough information to decide. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/certification.rs:13`</small>

### `RobustLoss`

Robust loss applied to the weighted residuals.

| variant | description |
| --- | --- |
| `LeastSquares` | Plain least squares. |
| `Huber` | Huber loss with threshold `delta` on the weighted residual. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/config.rs:10`</small>

### `TrainSufficiencyState`

Coarse state of the training subset.

| variant | description |
| --- | --- |
| `Sufficient` | The subset supports fitting without caveats. |
| `Marginal` | The subset supports fitting with warnings (density or band). |
| `Insufficient` | The subset cannot support a reliable fit. |

<small>`eis_fit::quality` · `crates/eis-fit/src/quality/train.rs:22`</small>

### `SeedPolicy`

Whether starts share one stream or receive derived streams.

| variant | description |
| --- | --- |
| `RootStream` | One stream from the root seed, preserving the frozen initial sequence. |
| `PerStart` | One derived stream per start. |

<small>`eis_fit::rng_policy` · `crates/eis-fit/src/rng_policy.rs:22`</small>

### `Weighting`

Weighting of the residuals during a least-squares fit.

| variant | description |
| --- | --- |
| `Unit` | Real and imaginary parts weigh the same. |
| `Modulus` | Each point weighs `1/\|Z\|` (relative residual). |

<small>`eis_fit::weighting` · `crates/eis-fit/src/weighting.rs:7`</small>

## Constants

### `CONFIRMATION_SEEDS`

Official 11-seed confirmation set.

```rust
pub const CONFIRMATION_SEEDS: [u64; 11] = [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
```

<small>`eis_fit::rng_policy` · `crates/eis-fit/src/rng_policy.rs:12`</small>

### `CRITICAL_SEEDS`

Official 20-seed set for critical spectra.

```rust
pub const CRITICAL_SEEDS: [u64; 20] = [
```

<small>`eis_fit::rng_policy` · `crates/eis-fit/src/rng_policy.rs:15`</small>

---

<a id="doc-53"></a>
### 53. `docs-site/api/rust/eis-pipeline.md`

**Path:** `docs-site/api/rust/eis-pipeline.md`  
**Size:** 31973 bytes · **Lines:** 874 · **SHA-256:** `16f5051a16be066497e645870ecd557f63853d84b2646eb379a8c274a55ede36`

# eis-pipeline

<!-- Generated by docs-site/scripts/gen_rust_api.py from the crate source; do not edit. -->

The analysis pipeline, candidate generation, multiseed consensus, reports and the CLI.

```toml
[dependencies]
eis-pipeline = { git = "https://github.com/jigonzalez930209/eis-infer" }
```

The items below are re-exported at the crate root (`use eis_pipeline::…`).

## Functions

### `max_deviation`

Maximum absolute deviation between the fitted parameters and the residual
points of two runs (the gate's `<= 1e-12` reproducibility check).

Fits are matched by their circuit expression; a circuit missing from the
candidate run is skipped.

```rust
pub fn max_deviation(reference: &AnalysisReport, candidate: &AnalysisReport) -> f64
```

<small>`eis_pipeline::artifacts` · `crates/eis-pipeline/src/artifacts.rs:190`</small>

### `write_artifacts`

Writes the auditable artifact set of `report` into `output`.

`spectrum` is the ingested (sorted, unit- and sign-normalized) spectrum the
run analyzed; it becomes `normalized_spectrum.csv`. A physics rejection
(Lin-KK `fail`, gate D3.1) exports only `kk_residuals.csv` plus the
diagnosis (`final_report.json`/`md`). `config.artifacts` selects the full
set or the report pair; `--trace` adds `trace.json` in both cases.

**Errors**

Fails when a file or directory cannot be created or serialized.

```rust
pub fn write_artifacts(
    report: &AnalysisReport,
    spectrum: &Spectrum,
    output: &Path,
    config: &AnalysisConfig,
) -> anyhow::Result<()>
```

<small>`eis_pipeline::artifacts` · `crates/eis-pipeline/src/artifacts.rs:46`</small>

### `generate_candidates`

Builds candidate circuits from heuristics, DRT peaks, ML top-K and the
structural search.

The heuristic set is always present; DRT adds a second arc, an inductance
or diffusion terms when the data supports them; ML proposals are appended
in probability order; the structural search enumerates topologies with up
to `max_elements` elements. Duplicates by circuit code are merged.

The budget (`max_candidates` plus the room granted to the evidence-gated
entries) is a *priority* cut, not a prefix cut: the specific circuits —
parallel-first Zarcs, corrosion ECMs, plain inductive variants and the
researcher diffusion tails — keep their reserved slots first, and the
remaining slots go to the generic heuristics, the ML proposals and the
structural search in generation order. A prefix cut would drop the
specific entries because they are appended last.

```rust
pub fn generate_candidates(
    spectrum: &Spectrum,
    drt: &DrtReport,
    model: Option<&Model>,
    options: &CandidateOptions,
) -> Vec<Candidate>
```

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:125`</small>

### `consensus_from_evidence`

Builds a consensus from already collected seed evidence.

This is the pure aggregation entry point used by the tests and by
retrospective analyses of stored reports.

```rust
pub fn consensus_from_evidence(
    spectrum_id: &str,
    dataset_hash: &str,
    seeds: &[u64],
    evidence: &[SeedEvidence],
    failures: &[SeedFailure],
    starts_per_seed: usize,
    k: usize,
    panel: &str,
) -> MultiseedConsensus
```

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/run.rs:102`</small>

### `run_multiseed`

Runs the frozen panel and writes the per-seed reports and the consensus.

```rust
pub fn run_multiseed(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
    seeds: &[u64],
    output: &Path,
) -> Result<MultiseedReport>
```

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/run.rs:17`</small>

### `analyze`

Runs the analysis pipeline on an already imported spectrum.

**Errors**

Fails if a sub-analysis (Lin-KK, DRT, fitting setup) cannot run. Fitting
failures of individual candidates are recorded as warnings, not errors.

```rust
pub fn analyze(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport>
```

<small>`eis_pipeline::pipeline` · `crates/eis-pipeline/src/pipeline.rs:148`</small>

### `analyze_path`

Loads an instrument file and runs the analysis pipeline.

**Errors**

Fails if the file cannot be ingested, a sub-analysis fails or the model
artifact (when given) is invalid.

```rust
pub fn analyze_path(
    path: impl AsRef<Path>,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport>
```

<small>`eis_pipeline::pipeline` · `crates/eis-pipeline/src/pipeline.rs:51`</small>

### `load_imported`

Loads an instrument file and the metadata sidecar (explicit path or
`<input>.metadata.json` next to the data).

**Errors**

Fails if the file cannot be ingested or the sidecar JSON is invalid.

```rust
pub fn load_imported(
    path: impl AsRef<Path>,
    config: &AnalysisConfig,
) -> anyhow::Result<ImportedSpectrum>
```

<small>`eis_pipeline::pipeline` · `crates/eis-pipeline/src/pipeline.rs:28`</small>

### `topology_bootstrap_from_report`

Runs a topology-switching bootstrap from a stored the legacy report.

The report must have been produced from `spectrum_path`; the input hash is
checked before any fit. Candidates are the first `top_k` non-discarded
entries of the stored ranking, and their nominal parameters come from the
stored fits. The result is descriptive, not a calibrated probability.

**Errors**

Fails when the report or spectrum cannot be read, the input hash differs,
fewer than two candidates are available, a candidate has no stored fit, or
the ranges/nominal vectors do not match the circuit.

```rust
pub fn topology_bootstrap_from_report(
    report_path: impl AsRef<std::path::Path>,
    spectrum_path: impl AsRef<std::path::Path>,
    options: TopologyBootstrapOptions,
) -> anyhow::Result<TopologyBootstrapReport>
```

<small>`eis_pipeline::topology` · `crates/eis-pipeline/src/topology.rs:42`</small>

## Structs

### `Candidate`

A candidate circuit with its parameter ranges and origin.

| field | description |
| --- | --- |
| `name: String` |  |
| `circuit: Circuit` |  |
| `ranges: Vec<(f64, f64)>` | Parameter ranges in the depth-first order of the circuit. |
| `sources: Vec<String>` | Evidence that proposed this candidate, as a **tier**: `heuristic` (a generic shape), `drt` (the DRT evidence of the spectrum), `literature` (a published equivalent circuit, proposed for every spectrum), `structural` (the DRT-driven enumeration) and `ml` (the classifier's proposal). A candidate can carry several tiers; the run manifest publishes the tally (`docs/LIMITATIONS.md`). |

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:58`</small>

### `CandidateOptions`

Candidate generation options.

| field | description |
| --- | --- |
| `top_k: usize` | Number of ML proposals kept. |
| `max_candidates: usize` | Maximum number of fitted candidates. |
| `structural_search: bool` | Enumerate additional topologies from the DRT evidence. |
| `max_elements: usize` | Maximum number of elements in structurally generated circuits. |
| `disabled_sources: Vec<String>` | Candidate sources disabled for an evaluation ablation. |
| `extended_diffusion: bool` | Propose the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`). |

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:74`</small>

### `AnalysisConfig`

Complete analysis configuration.

| field | description |
| --- | --- |
| `mode: AnalysisMode` |  |
| `ingest: IngestConfig` |  |
| `quality: QualityConfig` |  |
| `kk: KkConfig` |  |
| `drt: DrtConfig` |  |
| `fitting: FitConfig` |  |
| `decision: DecisionConfig` |  |
| `uncertainty: UncertaintyConfig` |  |
| `run_uncertainty: bool` | Run the uncertainty analyses on the selected candidate. |
| `trace: bool` | Record the decision trace: every stage, the alternatives and the evidence behind each choice. The trace is written to `trace.json` and embedded in the report. |
| `derived_seeds: bool` | Use one derived stream per multistart instead of the frozen root-seed stream. Off by default: the frozen initial decisions stay reproducible. |
| `artifacts: ArtifactLevel` | Which artifact set the run writes. |
| `top_k: usize` | Number of ML proposals kept. |
| `max_candidates: usize` | Maximum number of fitted candidates. |
| `structural_search: bool` | Enumerate additional topologies from the DRT evidence. |
| `neighbour_search: bool` | Fit the one-edit neighbours of the best-ranked models after the library pass (`crate::candidates::neighbours`). |
| `nesting_repair: bool` | Refit every library model that fits worse than a model it contains, from the embedding of the submodel's fit (`pipeline::nesting_repair`). |
| `profile_primary: bool` | Decide the identifiability of the models within 8 AICc units of the best by the profile likelihood instead of the local standard error (`eis_fit::uncertainty::profile_identifiability`). |
| `extended_diffusion: bool` | Enable the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`): their library tier, their neighbourhood moves, and their use in the explicit candidate set and the reference circuit. Off by default: the default engine works with `W`, `Wo`, `Ws` and `G`. |
| `candidates: Vec<String>` | An explicit candidate set (circuit codes). When non-empty it replaces the library and the neighbourhood search: exactly these circuits are fitted and ranked (`crate::candidates::fixed_candidates`). |
| `max_elements: usize` | Maximum number of elements in structurally generated circuits. |
| `disabled_sources: Vec<String>` | Candidate sources disabled for an evaluation ablation. Empty in production; the B3/B4 ablations pass `drt` or `heuristic`. |
| `abstain_on_ml_disagreement: bool` | Abstain when a confident ML top-K excludes the selected circuit. |
| `model_path: Option<PathBuf>` | Optional trained model artifact. |
| `metadata_path: Option<PathBuf>` | Optional metadata sidecar JSON; auto-detected as `<input>.metadata.json`. |
| `reference_expression: Option<String>` | Optional reference circuit to compare the measurement against (a published model, a literature circuit, the truth of a labelled bank). |
| `split: Option<SplitConfig>` | Optional deterministic frequency split. `None` keeps the production full-spectrum path and omits the field from the serialized config, so the frozen config hashes are not perturbed. |
| `top5_uncertainty: bool` | Run profile/bootstrap for each raw Top-5 model. Off by default; the field is omitted from the serialized config so the frozen config hash is preserved. |

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:54`</small>

### `RunManifest`

Reproducibility manifest of one run.

| field | description |
| --- | --- |
| `run_id: String` | Deterministic identifier: source, configuration and model hashes. |
| `library_version: String` |  |
| `engine_commit: Option<String>` | Commit recorded at compile time when `EIS_GIT_COMMIT` is set. |
| `parser: String` |  |
| `taxonomy_hash: String` |  |
| `model_hash: Option<String>` |  |
| `config_hash: String` |  |
| `seeds: Vec<u64>` |  |
| `seed: Option<u64>` | Root seed of the fit when the report records it. |
| `multistarts: Option<usize>` | Multistart budget requested for this run. |
| `spectrum_id: Option<String>` | Stable spectrum identifier (the source file name in the legacy report). |
| `backend: String` |  |
| `started_at: String` |  |
| `duration_ms: u64` |  |
| `source_hash: String` |  |
| `file_name: String` |  |
| `reference: Option<String>` | The comparison model the caller supplied, if any. |
| `candidates: CandidateManifest` | Tally of the candidate pool by source tier. |

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:241`</small>

### `SplitConfig`

Frequency-split experiment configuration.

When present, the pipeline fits only the training indices and evaluates
the selected model on the held-out frequencies. The plan never enters the
candidate generation or the selection rule.

| field | description |
| --- | --- |
| `scheme: SplitScheme` |  |
| `fraction: f64` |  |
| `seed: u64` | Seed of the deterministic random-holdout scheme; zero for the geometric schemes and omitted from serialized older configs. |

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:43`</small>

### `DirectorySource`

Directory connector: yields files with the configured extensions exactly
once, in alphabetical order per scan.

<small>`eis_pipeline::connector` · `crates/eis-pipeline/src/connector.rs:21`</small>

### `Hint`

One actionable observation about the measurement or the analysis.

| field | description |
| --- | --- |
| `code: String` | Stable identifier (`QC_NOISE`, `DESIGN_NEXT_MEASUREMENT`, ...). |
| `severity: HintSeverity` |  |
| `stage: String` | Pipeline stage that produced it. |
| `priority: u8` | 1 is the most urgent. |
| `title: String` |  |
| `detail: String` |  |
| `action: String` | What to change in the next measurement or analysis. |
| `expected_effect: String` | What the change is expected to improve. |
| `frequencies_hz: Vec<f64>` | Frequencies the hint refers to, when it has a specific band. |
| `evidence: Vec<TraceEvidence>` |  |

<small>`eis_pipeline::hints` · `crates/eis-pipeline/src/hints/mod.rs:38`</small>

### `HintReport`

The hint list of one analysis, with the recommended next step.

| field | description |
| --- | --- |
| `hints: Vec<Hint>` |  |
| `summary: String` | Human-readable count by severity. |
| `next_measurement: Option<String>` | The highest-priority actionable hint, phrased as the next measurement. |

<small>`eis_pipeline::hints` · `crates/eis-pipeline/src/hints/mod.rs:71`</small>

### `ConsensusDecision`

Descriptive decision for the consensus.

| field | description |
| --- | --- |
| `state: DecisionState` |  |
| `reason_codes: Vec<String>` |  |
| `primary_model: Option<String>` |  |
| `calibrated_probability: bool` |  |
| `note: String` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:70`</small>

### `ConsensusModel`

One canonical model in the consensus.

| field | description |
| --- | --- |
| `canonical: String` |  |
| `class: String` |  |
| `circuit: String` |  |
| `parameters: usize` |  |
| `top1_frequency: f64` |  |
| `top5_frequency: f64` |  |
| `median_rank: Option<f64>` |  |
| `median_aicc: Option<f64>` |  |
| `aicc_iqr: Option<f64>` |  |
| `certification_rate: f64` |  |
| `test_rmse_median: Option<f64>` |  |
| `parameter_interpretation: String` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:53`</small>

### `MultiseedConsensus`

Consensus block of one spectrum.

| field | description |
| --- | --- |
| `protocol: String` |  |
| `panel: String` |  |
| `seeds: Vec<u64>` |  |
| `starts_per_seed: usize` |  |
| `runs_requested: usize` |  |
| `runs_successful: usize` |  |
| `runs_failed: usize` |  |
| `failures: Vec<SeedFailure>` |  |
| `primary_model: Option<String>` |  |
| `primary_is_unique_claim: bool` |  |
| `modal_frequency: f64` |  |
| `modal_margin: f64` |  |
| `entropy: Option<f64>` |  |
| `normalized_entropy: Option<f64>` |  |
| `top5_jaccard_median: Option<f64>` |  |
| `candidate_set_stability: Option<f64>` |  |
| `aicc_order_stability: Option<f64>` |  |
| `causes: BTreeMap<String, f64>` |  |
| `prediction_class: Option<String>` |  |
| `models: Vec<ConsensusModel>` |  |
| `decision: ConsensusDecision` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:80`</small>

### `MultiseedReport`

Complete JSON/Markdown document.

| field | description |
| --- | --- |
| `schema_version: String` |  |
| `protocol: String` |  |
| `spectrum_id: String` |  |
| `dataset_hash: String` |  |
| `consensus: MultiseedConsensus` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:106`</small>

### `SeedFailure`

One failed seed run.

| field | description |
| --- | --- |
| `seed: u64` |  |
| `error: String` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:46`</small>

### `CandidateDefinition`

One candidate as generated, before fitting.

| field | description |
| --- | --- |
| `name: String` |  |
| `circuit: String` |  |
| `sources: Vec<String>` | Source tiers (`heuristic`, `drt`, `literature`, `structural`, `ml`). |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:17`</small>

### `DecisionResult`

Final decision and its abstention metadata.

| field | description |
| --- | --- |
| `status: String` |  |
| `abstain: bool` |  |
| `selected: Option<String>` |  |
| `selected_circuit: Option<String>` |  |
| `reason: Option<String>` |  |
| `warnings: Vec<String>` |  |
| `equivalent_variants: Vec<String>` |  |
| `active_frequencies: Vec<f64>` |  |
| `data_valid: Option<bool>` | Whether the spectrum passed the QC and Lin-KK gates. |
| `effective_max_relative_rmse: Option<f64>` | Effective absolute relative-RMSE limit used by the decision. |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:186`</small>

### `FitAttempt`

One fit attempt and its diagnostics.

| field | description |
| --- | --- |
| `circuit: String` |  |
| `termination_reason: TerminationReason` |  |
| `optimizer_terminated: bool` | The optimizer stopped for a known numerical reason. |
| `fit_certified: bool` | The fit is certified under the strict criterion (not merely stopped). |
| `certification: String` | the result contract certification status (`certified`, `uncertified`, `failed`, `unknown`). |
| `certification_reasons: Vec<String>` | Human-readable reasons behind the certification status. |
| `iteration_count: Option<usize>` |  |
| `function_evaluation_count: Option<usize>` |  |
| `gradient_norm: Option<f64>` |  |
| `step_norm: Option<f64>` |  |
| `objective_delta: Option<f64>` |  |
| `active_bound_count: usize` |  |
| `active_bound_parameters: Vec<String>` |  |
| `normal_matrix_condition_estimate: Option<f64>` |  |
| `jacobian_rank: Option<usize>` | Rank of the weighted Jacobian reconstructed at the fitted parameters. |
| `nan_or_overflow: bool` |  |
| `singular_normal_matrix: bool` |  |
| `line_search_failure: bool` |  |
| `rss: Option<f64>` |  |
| `relative_rmse: Option<f64>` |  |
| `warnings: Vec<String>` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:45`</small>

### `FittedCandidate`

A fitted candidate ready for ranking.

| field | description |
| --- | --- |
| `name: String` |  |
| `circuit: String` |  |
| `sources: Vec<String>` |  |
| `parameters: Vec<ParameterEstimate>` |  |
| `covariance_available: bool` |  |
| `warnings: Vec<String>` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:77`</small>

### `RankingResult`

Ranking result, including the winner at each stage.

| field | description |
| --- | --- |
| `raw_objective_winner: Option<String>` | Candidate with the smallest fitted RSS. |
| `raw_aicc_winner: Option<String>` | Candidate at the top of the AICc ranking. |
| `post_parsimony_winner: Option<String>` | Candidate after the parsimony/decision policy. |
| `returned_decision: Option<String>` | Name or circuit returned to the caller (`None` on abstention). |
| `candidate_set_hash_raw: Option<String>` | SHA-256 of the sorted raw candidate spellings. |
| `candidate_set_hash_canonical: Option<String>` | SHA-256 of the sorted canonical candidate signatures. |
| `raw_top5: TopKModels` | Statistical Top-5, before any policy adjustment. |
| `policy_top5: TopKModels` | Top-5 after the parsimony/decision policy. |
| `entries: Vec<RankingEntry>` |  |
| `stage_changes: Vec<StageChange>` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:159`</small>

### `ResultSchema`

Complete the result contract report.

| field | description |
| --- | --- |
| `schema_version: String` |  |
| `engine_commit: Option<String>` |  |
| `library_version: String` |  |
| `config_hash: String` |  |
| `dataset_hash: String` |  |
| `run_id: String` |  |
| `spectrum_id: String` |  |
| `seed: Option<u64>` |  |
| `candidate: CandidateSection` |  |
| `fit: FitSection` |  |
| `ranking: RankingResult` |  |
| `decision: DecisionResult` |  |
| `multistarts: MultistartSummary` |  |
| `stability: StabilitySummary` |  |
| `split: Option<SplitEvidence>` | Frequency-split evidence, present only when the run used a split. |
| `top5_uncertainty: Option<Top5Uncertainty>` | Per-model uncertainty, present only when requested. |
| `confidence_set: Option<ConfidenceSet>` | Descriptive confidence set over the stored raw Top-K. |
| `model_set_decision: Option<ModelSetDecision>` | Descriptive multimodel decision state. |
| `error: Option<super::TypedError>` |  |
| `migration: MigrationInfo` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:297`</small>

### `StabilitySummary`

Stability summary over repeated seeds. A single the legacy report run cannot fill it.

| field | description |
| --- | --- |
| `available: bool` |  |
| `runs: usize` |  |
| `modal_top1: Option<String>` |  |
| `modal_top1_frequency: Option<f64>` |  |
| `modal_class: Option<String>` |  |
| `modal_class_frequency: Option<f64>` |  |
| `topology_entropy: Option<f64>` |  |
| `normalized_entropy: Option<f64>` |  |
| `modal_margin: Option<f64>` |  |
| `production_seed_matches_modal: Option<bool>` |  |
| `note: String` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:260`</small>

### `StageChange`

A recorded change between two ranking stages.

| field | description |
| --- | --- |
| `stage: String` |  |
| `from: Option<String>` |  |
| `to: Option<String>` |  |
| `reason: String` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:104`</small>

### `TypedError`

Machine-readable scientific error.

| field | description |
| --- | --- |
| `code: ErrorCode` |  |
| `message: String` |  |
| `context: Vec<ErrorContext>` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/error.rs:30`</small>

### `AnalysisReport`

Complete analysis report.

| field | description |
| --- | --- |
| `run_id: String` |  |
| `input: InputSummary` |  |
| `metadata: SpectrumMetadata` | Experimental metadata from the sidecar. |
| `quality: QualityReport` | Quality of the ingested measurement. |
| `lin_kk: KkReport` |  |
| `drt: DrtReport` |  |
| `ml: Option<MlProposal>` |  |
| `ranked: Vec<RankedCandidate>` | Ranked candidates (valid first, then discarded). |
| `fits: Vec<FitResult>` | Fits that converged, in candidate-generation order (failed candidates are omitted and reported as warnings). |
| `fit_diagnostics: Vec<Option<FitDiagnostics>>` | Per-candidate multistart diagnostics, index-aligned with `fits`. |
| `uncertainty: Option<UncertaintyReport>` | Uncertainty analysis of the selected candidate (full mode). |
| `ml_agreement: Option<bool>` | Whether the physics-selected circuit appears in the ML top-K. |
| `decision: Decision` |  |
| `manifest: RunManifest` |  |
| `warnings: Vec<String>` |  |
| `hints: HintReport` | Researcher hints derived from this run: what limited the measurement and what to change next. |
| `trace: Option<Trace>` | Decision trace, present only when the run was started with `--trace`. |
| `split: Option<SplitEvidence>` | Frequency-split evidence, present only when the run used a split. |
| `top5_uncertainty: Option<Top5Uncertainty>` | Per-model uncertainty, present only when requested. |

<small>`eis_pipeline::report` · `crates/eis-pipeline/src/report.rs:151`</small>

### `ModelPredictionMetrics`

Prediction metrics of one raw Top-K model on the held-out frequencies.

| field | description |
| --- | --- |
| `model: String` | Candidate name, as emitted in `RankedModel::name`. |
| `canonical: Option<String>` | Commutative canonical signature of the model, when the writer knew it. |
| `metrics: PredictionMetrics` |  |

<small>`eis_pipeline::report` · `crates/eis-pipeline/src/report.rs:137`</small>

### `SplitEvidence`

Split plan and its held-out evaluation for one run.

The selected model is fitted on `plan.train_indices` only. The test points
are used after the decision to report `test_relative_rmse`; they never
enter candidate generation, fitting or selection.

| field | description |
| --- | --- |
| `plan: FrequencySplitPlan` |  |
| `train_points: usize` |  |
| `test_points: usize` |  |
| `strict_train_only: bool` | The fit used the training indices only. |
| `test_evaluated: bool` | The selected model was evaluated on the held-out frequencies. |
| `test_relative_rmse: Option<f64>` | `sqrt(mean(\|Z_pred - Z_obs\|^2 / \|Z_obs\|^2))` on the test points. |
| `top5_prediction: Option<Top5PredictionEnvelope>` | Pointwise envelope of the raw Top-K models on the test frequencies. |
| `prediction: Option<PredictionMetrics>` | Per-model pointwise metrics on the held-out frequencies. |
| `top5_metrics: Vec<ModelPredictionMetrics>` | Metrics of each raw Top-K model, when available. |
| `test_relative_residuals: Vec<f64>` | Pointwise absolute relative residuals of the selected model on the test points, in stored order. |
| `top5_best_relative_rmse: Option<f64>` | Best relative RMSE among the raw Top-K models on the held-out points. |
| `top5_median_relative_rmse: Option<f64>` | Median relative RMSE among the raw Top-K models. |
| `top5_worst_relative_rmse: Option<f64>` | Worst relative RMSE among the raw Top-K models. |
| `top1_advantage: Option<f64>` | Median Top-K RMSE minus the selected model RMSE. |
| `train_sufficiency: Option<TrainSufficiencyReport>` | Structural sufficiency of the training subset (the current contract). |
| `qc_scope: String` | Scope of the quality report (the current contract marker). |
| `modeling_scope: String` | Scope of candidate generation, fitting and selection (the current contract marker). |

<small>`eis_pipeline::report` · `crates/eis-pipeline/src/report.rs:55`</small>

### `TopologyBootstrapOptions`

Options of the offline topology bootstrap.

| field | description |
| --- | --- |
| `top_k: usize` | Number of stored Top-K candidates to include. |
| `samples: usize` | Bootstrap replicas; zero returns an empty report. |
| `reference: usize` | Index of the reference candidate whose residuals are resampled. |
| `seed: u64` | Root seed of the residual bootstrap. |

<small>`eis_pipeline::topology` · `crates/eis-pipeline/src/topology.rs:19`</small>

### `Trace`

Complete decision trace of one spectrum.

| field | description |
| --- | --- |
| `run_id: String` |  |
| `file_name: String` |  |
| `mode: AnalysisMode` |  |
| `stages: Vec<TraceStage>` |  |
| `candidates: Vec<TraceCandidate>` | Every generated candidate with its fitting and ranking outcome. |
| `hints: HintReport` | The researcher hints derived from the same run. |

<small>`eis_pipeline::trace` · `crates/eis-pipeline/src/trace/mod.rs:96`</small>

### `TraceCandidate`

One candidate as it travelled through generation, fitting and ranking.

| field | description |
| --- | --- |
| `name: String` |  |
| `circuit: String` |  |
| `sources: Vec<String>` | Source tiers of the candidate (`heuristic`, `drt`, `literature`, `structural`, `ml`). |
| `rank: Option<usize>` | 1-based position in the ranking; `None` when the fit failed or the candidate was collapsed into an equivalent spelling. |
| `aicc: Option<f64>` |  |
| `delta_aicc: Option<f64>` |  |
| `weight: Option<f64>` |  |
| `relative_rmse: Option<f64>` |  |
| `parameters: Option<usize>` |  |
| `converged: Option<bool>` |  |
| `stalled: Option<bool>` |  |
| `identifiable: Option<bool>` |  |
| `discarded: Option<String>` | Why the ranking excluded it (`did not converge`, `non-identifiable`, ...); `None` when it remains a valid candidate. |
| `collapsed_into: Option<String>` | The surviving spelling of the same network when the equivalence collapse removed this candidate. |
| `at_bound: Vec<String>` | Parameters pinned at a bound. |
| `correlated: Vec<String>` | Parameters correlated above the threshold. |

<small>`eis_pipeline::trace` · `crates/eis-pipeline/src/trace/mod.rs:65`</small>

### `TraceDecision`

A choice taken at one stage, with the alternatives and the evidence.

| field | description |
| --- | --- |
| `choice: String` | What was decided (a stable, short label). |
| `reason: String` | The rule or measurement that decided it. |
| `alternatives: Vec<String>` | The options that were available but not chosen. |
| `evidence: Vec<TraceEvidence>` | Numeric or textual evidence supporting the choice. |

<small>`eis_pipeline::trace` · `crates/eis-pipeline/src/trace/mod.rs:39`</small>

### `TraceEvidence`

One key/value evidence item of a decision.

| field | description |
| --- | --- |
| `key: String` |  |
| `value: String` |  |

<small>`eis_pipeline::trace` · `crates/eis-pipeline/src/trace/mod.rs:32`</small>

### `TraceStage`

One stage of the analysis.

| field | description |
| --- | --- |
| `stage: String` | Stable stage identifier. |
| `status: String` | `ok`, `warning`, `rejected` or `skipped`. |
| `summary: String` | One-line description of what happened. |
| `decisions: Vec<TraceDecision>` | The decisions taken at this stage, in execution order. |

<small>`eis_pipeline::trace` · `crates/eis-pipeline/src/trace/mod.rs:52`</small>

## Enums

### `AnalysisMode`

Execution mode.

| variant | description |
| --- | --- |
| `Diagnose` | Quality, Lin-KK and DRT only; no fitting. |
| `Quick` | Reduced top-K, few multistarts and strict limits. |
| `Full` | Full catalogue, global optimization and complete ranking. |

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:28`</small>

### `ArtifactLevel`

Artifact set written by one run.

| variant | description |
| --- | --- |
| `Full` | The twelve artifacts of gate D5.1 (plus `trace.json` when tracing). |
| `Report` | Only the report pair and, when tracing, `trace.json`. Intended for corpus-wide evaluations, where twelve artifacts per spectrum would dominate the disk cost. |

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:16`</small>

### `HintSeverity`

How urgent a hint is.

| variant | description |
| --- | --- |
| `Critical` |  |
| `Warning` |  |
| `Info` |  |

<small>`eis_pipeline::hints` · `crates/eis-pipeline/src/hints/mod.rs:30`</small>

### `SeedPanel`

Seed panel selector.

| variant | description |
| --- | --- |
| `Standard` |  |
| `Critical` |  |

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:21`</small>

### `TerminationReason`

Numeric termination taxonomy of the optimizer.

| variant | description |
| --- | --- |
| `ConvergedGradient` |  |
| `ConvergedStep` |  |
| `ConvergedObjective` |  |
| `MaxIterations` |  |
| `MaxEvaluations` |  |
| `Stalled` |  |
| `BoundStuck` |  |
| `Singular` |  |
| `InvalidObjective` |  |
| `NumericalError` |  |
| `UserTimeout` |  |
| `Unknown` | the legacy report did not preserve enough information to classify the stop. |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:27`</small>

## Traits

### `SpectrumSource`

A source of imported spectra.

<small>`eis_pipeline::connector` · `crates/eis-pipeline/src/connector.rs:14`</small>

## Constants

### `CRITICAL_SEEDS`

Frozen critical/audit panel.

```rust
pub const CRITICAL_SEEDS: [u64; 20] = [
```

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:12`</small>

### `PROTOCOL`

Protocol identifier written into every consensus document.

```rust
pub const PROTOCOL: &str = "dmcf";
```

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:16`</small>

### `STANDARD_SEEDS`

Frozen standard scientific panel.

```rust
pub const STANDARD_SEEDS: [u64; 11] = [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10];
```

<small>`eis_pipeline::multiseed` · `crates/eis-pipeline/src/multiseed/types.rs:10`</small>

---

<a id="doc-54"></a>
### 54. `docs-site/api/rust/index.md`

**Path:** `docs-site/api/rust/index.md`  
**Size:** 1839 bytes · **Lines:** 51 · **SHA-256:** `6cf69ad3c78d35ab40212ffaa64172d415580cfb00749a2b5389970cb2cd75e8`

# Rust crates

| crate | depends on | role |
| --- | --- | --- |
| [`eis-core`](./eis-core) | — | spectra, ingestion, the circuit language, impedance, canonical signatures |
| [`eis-fit`](./eis-fit) | `eis-core` | quality control, Lin-KK, DRT, fitting, certification, ranking, uncertainty |
| [`eis-pipeline`](./eis-pipeline) | `eis-core`, `eis-fit`, `eis-ml` | the pipeline, candidates, multiseed, reports, the `eis` binary |
| `eis-ml` | `eis-core` | synthetic generation, features, the MLP proposer |
| `eis-wasm` | `eis-core`, `eis-fit` | the [WebAssembly](../wasm) surface |
| `eis-py` | `eis-pipeline` | the [Python](../python) extension (own workspace, built by maturin) |

The crate pages list every item re-exported at the crate root, generated
from the source (`npm run gen`). `cargo doc --open` renders the complete
documentation, including private modules.

## A complete analysis

```rust
use eis_pipeline::{analyze_path, AnalysisConfig, AnalysisMode};

let config = AnalysisConfig::for_mode(AnalysisMode::Full);
let report = analyze_path("cell.csv", &config)?;
println!("{:?}", report.decision.status);
```

## One fit

```rust
use eis_core::{Circuit, Spectrum};
use eis_fit::{drt, fit_circuit, DrtConfig, FitConfig};
use eis_fit::fitting::data_ranges;

let circuit: Circuit = "R0-p(R1,CPE1)-Wo1".parse()?;
let drt = drt(&spectrum, &DrtConfig::default())?;
let ranges = data_ranges(&circuit, &spectrum, &drt);
let fit = fit_circuit(&spectrum, &circuit, &ranges, &FitConfig {
    multistarts: 1024,
    max_evaluations: 100_000,
    ..FitConfig::default()
})?;
```

## The data checks

```rust
use eis_fit::{lin_kk, KkConfig, assess, QualityConfig};

let quality = assess(&spectrum, &QualityConfig::default());
let kk = lin_kk(&spectrum, &KkConfig::default())?;
println!("{} {}", quality.usable_for_fitting, kk.status);
```

---

<a id="doc-55"></a>
### 55. `docs-site/api/wasm.md`

**Path:** `docs-site/api/wasm.md`  
**Size:** 10323 bytes · **Lines:** 278 · **SHA-256:** `ca32e961d2ef4f77bc2df4e36637e66cafa3812d2fca7aef7edb8c106f4aeb00`

# WebAssembly API

The `eis-wasm` crate exposes the engine's circuit language and its
**production fitting path** to JavaScript. Two functions, both JSON in /
JSON out, so the JavaScript side stays thin and the contract is the same in a
browser, a worker and Node.

| function                                | input                      | output                                        |
| --------------------------------------- | -------------------------- | --------------------------------------------- |
| [`parse_circuit(code)`](#parse-circuit) | a circuit code             | a verdict: valid?, parameter count, signature |
| [`fit(request_json)`](#fit)             | a spectrum and one circuit | fitted parameters, curves, residuals          |

::: info What runs in WebAssembly
`fit` performs, for **one circuit you choose**, exactly the computation the
pipeline performs for every candidate: the DRT-derived parameter boxes, the
two-phase multistart (1 024 log-uniform starts by default) and the Levenberg–Marquardt refinement. Candidate generation,
ranking and the decision states run in the [CLI](./cli) and
[Python](./python) interfaces.
:::

## Try it

The playground below loads the real module, checks the circuit with
`parse_circuit` as you type and runs `fit` in a Web Worker on the example
spectrum (`reproduction/data/spectrum-02.csv`). Edit either one.

<ClientOnly>
  <WasmPlayground />
</ClientOnly>

## Build

```bash
rustup target add wasm32-unknown-unknown
cargo install wasm-bindgen-cli --version 0.2.129   # must match Cargo.lock

cargo build --release --target wasm32-unknown-unknown -p eis-wasm
wasm-bindgen --target web --out-dir pkg \
  target/wasm32-unknown-unknown/release/eis_wasm.wasm
```

| `--target` | for                         | load with                        |
| ---------- | --------------------------- | -------------------------------- |
| `web`      | browsers, native ES modules | `await init()` then call         |
| `bundler`  | Vite, webpack, Rollup       | `import { fit } from 'eis-wasm'` |
| `nodejs`   | Node (CommonJS)             | `require('./pkg/eis_wasm.js')`   |

The output is `eis_wasm.js`, `eis_wasm_bg.wasm` (about 1 MB) and the
TypeScript declarations `eis_wasm.d.ts`.

## Loading

::: code-group

```js [Browser (ES module)]
import init, { parse_circuit, fit } from "./pkg/eis_wasm.js";

await init(); // fetches and instantiates eis_wasm_bg.wasm
const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

```js [Vite / bundler]
// wasm-bindgen --target bundler; Vite needs vite-plugin-wasm
import { parse_circuit, fit } from "./pkg/eis_wasm.js";

const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

```js [Node]
// wasm-bindgen --target nodejs
const { parse_circuit, fit } = require("./pkg/eis_wasm.js");

const verdict = JSON.parse(parse_circuit("R0-p(R1,CPE1)"));
```

:::

## `parse_circuit` {#parse-circuit}

```ts
function parse_circuit(code: string): string; // JSON CircuitVerdict
```

Parses a code of the [circuit language](/algorithms/circuit-dsl) with the same
grammar and canonical signature as the pipeline. An invalid code is **not an
exception**: it is a verdict with `ok: false`, so an editor can show the error
inline while the user types.

```ts
interface CircuitVerdict {
  ok: boolean;
  error: string | null; // parser message with the position, when !ok
  parameters: number; // depth-first parameter count (0 when !ok)
  signature: string; // physical equivalence signature
  code: string; // canonical code (the parsed node's display form)
  extended: boolean; // uses Wog, Wsg, Gf, Gs or Wsph
}
```

```js
parse_circuit("R0-p(R1,CPE1)-Wo1");
// {"ok":true,"error":null,"parameters":6,"signature":"s(R-p(R,C)-D)",
//  "code":"R0-p(R1,CPE1)-Wo1","extended":false}

parse_circuit("R0-p(R1)");
// {"ok":false,"error":"`p(...)` needs at least two branches (position 9 of 'R0-p(R1)')",
//  "parameters":0,"signature":"","code":"","extended":false}
```

The `signature` is the **structural class**: it ignores element names and
branch order, and maps C and CPE to one class and every diffusion element to
`D`. Two codes with the same signature are variants of one structure (for
example `…-Wo1` and `…-Ws1`), not necessarily the same model. `code` is the display form of the parse, so
it still depends on element names and branch order.

## `fit` {#fit}

```ts
function fit(request_json: string): string; // JSON FitResponse
```

### Request

```ts
interface FitRequest {
  frequencies: number[]; // Hz, > 0, finite
  z_re: number[]; // Ω
  z_im: number[]; // Ω, capacitive arcs negative
  circuit: string; // a valid circuit code
  multistarts?: number; // default 1024
  max_evaluations?: number; // default 100000 (refinement and polish)
  seed?: number; // default 42
  extended_diffusion?: boolean; // default false: allow Wog, Wsg, Gf, Gs, Wsph
}
```

The three arrays must have the same length. Point order is free; the engine
sorts by frequency. A circuit that uses an extended element needs
`extended_diffusion: true`.

### Response

```ts
interface FitResponse {
  ok: boolean;
  error: string | null;
  circuit: string;
  parameters: Parameter[]; // depth-first order of the circuit
  converged: boolean; // the refinement converged
  stalled: boolean; // stationary point the optimiser could not certify
  iterations: number; // LM iterations of the best refinement
  evaluations: number; // objective evaluations of the whole multistart
  relative_rmse: number | null; // RMS of |Z − Ẑ| / |Z|
  rss: number | null; // weighted residual sum of squares
  simulated: CurvePoint[]; // fitted Z at the measured frequencies
  curve: CurvePoint[]; // fitted Z on a dense log grid, for plotting
  residuals: Residual[]; // per measured point
  warnings: string[]; // e.g. "5 parameters are strongly correlated"
  ranges: [number, number][]; // the data-derived box of each parameter
}

interface Parameter {
  name: string; // 'R0', 'CPE1.Q', 'CPE1.n', 'Wo1.R', 'Wo1.tau', …
  value: number;
  std_error: number | null; // from the local covariance
  identifiable: boolean; // relative standard error below 0.5, away from bounds
  at_bound: boolean; // within 0.1 % of its box
}

interface CurvePoint {
  frequency_hz: number;
  z_re: number;
  z_im: number;
}
interface Residual {
  frequency_hz: number;
  relative: number;
}
```

`identifiable` here is the **local** criterion of a single fit. The pipeline's
decision uses the [profile-likelihood](/algorithms/identifiability) check.

### Errors

Every failure returns a response with `ok: false` and an `error` message;
`fit` never throws for bad input. Metrics that do not exist are `null`.

```js
fit("{bad json");
// {"ok":false,"error":"invalid request: key must be a string at line 1 column 2",
//  "circuit":"","parameters":[],"relative_rmse":null, …}
```

| `error` starts with                                            | cause                                                                 |
| -------------------------------------------------------------- | --------------------------------------------------------------------- |
| `invalid request:`                                             | malformed JSON or a missing field                                     |
| `the frequency and impedance arrays must have the same length` | array lengths differ                                                  |
| `the spectrum needs at least three points`                     | fewer than three points                                               |
| `invalid circuit:`                                             | the code does not parse (same message as `parse_circuit`)             |
| `the circuit uses an extended diffusion element`               | `Wog`, `Wsg`, `Gf`, `Gs` or `Wsph` without `extended_diffusion: true` |
| `invalid spectrum:`                                            | a non-finite value or a non-positive frequency                        |
| `the DRT failed:` / `the fit failed:`                          | numerical failure of the auxiliary DRT or the optimiser               |

### Example

```js
const request = {
  frequencies,
  z_re,
  z_im,
  circuit: "R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)",
};
const result = JSON.parse(fit(JSON.stringify(request)));
if (!result.ok) throw new Error(result.error);

result.relative_rmse; // 0.00163
result.parameters[0]; // { name: 'R0', value: 166.0, std_error: 0.51,
//   identifiable: true, at_bound: false }
result.curve.length; // 257 points for the Nyquist and Bode plots
result.warnings; // ['5 parameters are strongly correlated']
```

## Performance

Measured with `reproduction/data/spectrum-02.csv` (36 points, seven-parameter
three-arc circuit) in Node, single thread:

|   `multistarts` |   time | relative RMSE |
| --------------: | -----: | ------------: |
| 1 024 (default) |  3.1 s |   1.63 × 10⁻³ |
|              64 | 0.33 s |   3.12 × 10⁻² |

The 64-start fit is ten times faster and ends in a worse minimum: on circuits
with several arcs, fewer starts can miss the optimum. Use a small budget for
interactive previews and the default for results.

::: warning Run `fit` off the main thread
`fit` is synchronous. A 1 024-start fit blocks the calling thread for
seconds, so in a browser call it from a Web Worker.
:::

### Web Worker

```js
// fit.worker.js
import init, { fit } from "./pkg/eis_wasm.js";

const ready = init();
self.onmessage = async ({ data }) => {
  await ready;
  self.postMessage(JSON.parse(fit(JSON.stringify(data))));
};
```

```js
// main.js
const worker = new Worker(new URL("./fit.worker.js", import.meta.url), {
  type: "module",
});
worker.onmessage = ({ data }) =>
  data.ok ? draw(data.curve) : showError(data.error);
worker.postMessage({ frequencies, z_re, z_im, circuit: "R0-p(R1,CPE1)-Wo1" });
```

## Determinism

The same request (including `seed`) gives the same result on every platform:
the start stream is seeded and the computation has no data-dependent
parallelism in WebAssembly. Change `seed` to check the stability of a fit
across starts.

## Versioning

The JSON contract is the stable interface. Fields may be added; existing
fields keep their meaning. Rebuild the `pkg/` directory after updating the
engine, and keep `wasm-bindgen-cli` at the version of the `wasm-bindgen`
crate in `Cargo.lock`.

---

<a id="doc-56"></a>
### 56. `docs-site/guide/configuration.md`

**Path:** `docs-site/guide/configuration.md`  
**Size:** 4791 bytes · **Lines:** 77 · **SHA-256:** `34d1cf33c151205d2473bd41f3140e6fdcf42ae305bbf58d6cf0bd7a3c2e1a76`

# Configuration

## Modes

| mode       | multistarts per candidate |            candidates | uncertainty | use                          |
| ---------- | ------------------------: | --------------------: | ----------- | ---------------------------- |
| `diagnose` |                         — |                     — | —           | quality, Lin-KK and DRT only |
| `quick`    |                        32 |               up to 4 | off         | a first look                 |
| `full`     |                     1 024 | up to 16 + neighbours | on          | results you report           |

The CLI defaults to `full`; Python defaults to `quick`.

## Frozen defaults

These values define the scientific configuration. Changing one is a new
analysis protocol, not a tuning detail.

| component               | default                                                         |
| ----------------------- | --------------------------------------------------------------- |
| optimiser               | Levenberg–Marquardt multistart                                  |
| starts                  | 1 024, log-uniform inside data-derived boxes, root seed 42      |
| screening | 32 iterations per start |
| refinement              | the 16 best basins, up to 100 iterations                        |
| evaluation budget | 100 000 per candidate, shared by both phases |
| weighting               | modulus (`1/\|Z\|`, proportional noise)                         |
| ranking                 | AICc; raw order and production policy reported separately       |
| parsimony window        | ΔAICc 8 (simplest model, never across a diffusion drop)         |
| neighbour admission     | ΔAICc ≥ 2 over the parent and the best library model            |
| certification           | finite, in bounds, converged, relative RMSE ≤ 0.10              |
| identifiability         | profile likelihood, factor 2, 95 %, models within ΔAICc 8       |
| prediction spread limit | 0.20 of \|Z\|                                                   |
| Lin-KK                  | pass < 0.02, conditional < 0.05, runs test at z = −1.96         |
| distributed elements    | `W`, `Wo`, `Ws`, `G`; `Wog`, `Wsg`, `Gf`, `Gs`, `Wsph` opt-in   |

## Common options

| need              | CLI                           | Python                    | WASM                         |
| ----------------- | ----------------------------- | ------------------------- | ---------------------------- |
| mode              | `--mode full`                 | `mode="full"`             | — (always the fit only)      |
| starts            | `--multistarts 256`           | `multistarts=256`         | `"multistarts": 256`         |
| seed              | `--seed 7`                    | `seed=7`                  | `"seed": 7`                  |
| extended elements | `--extended-diffusion`        | `extended_diffusion=True` | `"extended_diffusion": true` |
| skip uncertainty  | `--no-uncertainty`            | —                         | —                            |
| fixed candidates  | `--candidates "A;B"`          | `extra_args=[...]`        | the `circuit` field          |
| reference circuit | `--reference-expression CODE` | `extra_args=[...]`        | —                            |
| predictive split  | `--split-scheme low-tail`     | `extra_args=[...]`        | —                            |

`extra_args` passes CLI flags through the binary backend of the Python
package; it is not available with the native extension.

## Groups of CLI options

- **Fitting:** `--multistarts`, `--start-strategy`, `--seed`,
  `--derived-seeds`, `--weighting`, `--identifiability-ratio`.
- **Candidates:** `--candidates`, `--extended-diffusion`, `--no-structural`,
  `--no-neighbours`, `--no-nesting-repair`, `--max-elements`,
  `--max-candidates`, `--top-k`, `--model`.
- **Decision:** `--parsimony-delta-aicc`, `--reference-expression`.
- **DRT:** `--drt-method`, `--drt-terms-per-decade`, `--drt-peak-threshold`,
  `--drt-min-persistence`, `--drt-regularization`, `--drt-tau-extension`,
  `--drt-no-inductance`.
- **Uncertainty:** `--no-uncertainty`, `--top5-uncertainty`,
  `--bootstrap-samples`, `--profile-points`, `--stability-seeds`,
  `--no-sensitivity`.
- **Validation:** `--split-scheme`, `--split-fraction`, `--split-seed`,
  `--kk-robust`.
- **Output:** `--artifacts`, `--trace`, `--manifest`.

Every flag is listed in the [CLI reference](/api/cli-reference).

## Research options

The start strategies `latin-hypercube`, `halton`, `sobol`,
`differential-evolution`, `basin-hopping` and `cma-es`, the `tr-rbf` DRT
solver, and the ablation switches (`--no-drt-source`,
`--no-heuristic-source`) exist for experiments. They were evaluated and not
adopted; the defaults above are the production configuration.

---

<a id="doc-57"></a>
### 57. `docs-site/guide/decision-states.md`

**Path:** `docs-site/guide/decision-states.md`  
**Size:** 4669 bytes · **Lines:** 43 · **SHA-256:** `e92c165c4fadfa8941f13f4c7b48f18fae6e7af41599c7596cc9f23dd41ed512`

# Decision states

Every analysis ends in one state. The rules are tried in order and **the first
that matches wins**. States are descriptive; `calibrated` is always `false`.

<AnimFrame caption="Three spectra fall through the cascade: one stops at the data check, one at the topology check, one reaches a stable selection.">
  <AnimDecision />
</AnimFrame>

|   # | state                       | condition                                                      | reason code                                                                       | what to do                                                        |
| --: | --------------------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
|   1 | `DataInvalid`               | quality unusable or Lin-KK `fail`                              | `data_invalid`                                                                    | inspect drift, stationarity and the sweep; re-measure             |
|   2 | `TrainSubsetInsufficient`   | a split left too few points, too narrow a band or overlap      | `train_subset_insufficient`                                                       | use a smaller fraction or another scheme                          |
|   3 | `LibraryInsufficient`       | no candidate, none certified, or best relative RMSE > 0.10     | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` | the library lacks the shape: supply `--candidates` or a reference |
|   4 | `OptimizationUnresolved`    | seed transitions unresolved in > 5 %                           | `optimization_unresolved`                                                         | more starts or a multiseed run                                    |
|   5 | `PredictionUnstable`        | Top-5 spread on held-out points > 0.20 of \|Z\|                | `prediction_spread_above_limit`                                                   | report the model set; do not extrapolate                          |
|   6 | `ParametersNotIdentifiable` | the primary model fails the profile check                      | `primary_not_identifiable`                                                        | keep the topology, not the values; extend the band                |
|   7 | `TopologyDependent`         | inside ΔAICc ≤ 8, identifiable and non-identifiable models mix | `topology_dependent_identifiability`                                              | read parameters inside each circuit                               |
|   8 | `PredictivelyEquivalent`    | competitors agree within the spread limit                      | `prediction_spread_within_limit`                                                  | report the set; any member predicts alike                         |
|   9 | `NoConsensus`               | modal top-1 frequency < 0.50                                   | `no_modal_consensus`                                                              | the seeds disagree: report the set                                |
|  10 | `AmbiguousSelection`        | modal top-1 frequency < 0.80, or several structural classes    | `weak_modal_top1`, `multiple_structural_classes`                                  | report the modal model with its frequency                         |
|  11 | `StableSelection`           | modal top-1 frequency ≥ 0.80                                   | `stable_modal_top1`                                                               | the selection is reproducible                                     |

States 9–11 are the _consensus axis_: they need several seeds
([`eis multiseed`](./multiseed)). A single run that passes every check reports
the consensus state of its one-seed aggregate.

## Parameter vectors

No parameter vector is reported for `DataInvalid`,
`TrainSubsetInsufficient` or `LibraryInsufficient`. For
`ParametersNotIdentifiable` and `TopologyDependent` the values are reported
with their flags; read them as conditional on the circuit.

## Why `Resolved` (states 9–11) is rare

The checks are conservative by construction. A spectrum reaches the consensus
axis only when the data are valid, a certified model fits, the competitors do
not disagree, and every supported model's parameters are determined. On real
data the parameter checks stop most spectra. Two rules of the cascade (the
normalisation of the prediction spread and the scope of the topology check) were
changed after their effect on the re-evaluation sets was seen; the paper reports
this (Section 2.8).

---

<a id="doc-58"></a>
### 58. `docs-site/guide/index.md`

**Path:** `docs-site/guide/index.md`  
**Size:** 2990 bytes · **Lines:** 71 · **SHA-256:** `2299076fe5441249149ae783bc7e4985bc1d8615f0adedb5238b1a511674c249`

# Introduction

EIS-Infer analyses electrochemical impedance spectra inside a declared library
of equivalent circuits. It fits every candidate thoroughly, ranks them, and
then reports **what the data can and cannot decide**: which circuits compete,
whether the choice survives a different random seed, whether the competitors
predict the same impedance where they were not fitted, and which parameters
are determined.

## Why a model set

Most fitting tools return one circuit. On real spectra that answer is often
not unique:

- several circuits fit within the measurement noise;
- the circuit that wins can change with the optimiser's random seed;
- a well-determined parameter in one circuit can take a different value in an
  equally good circuit;
- the competitors can agree inside the measured band and disagree outside it.

EIS-Infer makes these facts part of the result instead of hiding them behind
a single selection.

<CardGrid>
  <Card title="Candidate set and Top-5" icon="rank">
    The raw AICc order, the production choice and the parsimony window.
  </Card>
  <Card title="Stability" icon="seeds">
    The same analysis over a frozen panel of seeds, with a descriptive consensus.
  </Card>
  <Card title="Identifiability" icon="target">
    Profile-likelihood checks, conditioned on the circuit.
  </Card>
  <Card title="Prediction" icon="envelope">
    Disagreement of the Top-5 on held-out frequencies.
  </Card>
  <Card title="Decision state" icon="decision">
    One of eleven states, with reason codes, including principled abstentions.
  </Card>
  <Card title="Audit trail" icon="report">
    Twelve artifacts per run, a decision trace and a reproducibility manifest.
  </Card>
</CardGrid>

## What it does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It searches a declared library and its one-edit neighbourhood, not every
  possible circuit.
- Seed frequencies and decision states are descriptive; they are not
  calibrated probabilities.
- It does not produce calibrated predictive intervals.

See [Limitations](./limitations) for the complete boundary.

## The pieces

| piece       | what it is                                                     |
| ----------- | -------------------------------------------------------------- |
| `eis`       | the command-line tool (crate `eis-pipeline`)                   |
| `eis_infer` | the Python package, native extension or binary driver          |
| `eis-wasm`  | the WebAssembly module: circuit parsing and the production fit |
| `eis-core`  | spectra, ingestion, the circuit language, impedance            |
| `eis-fit`   | quality control, Lin-KK, DRT, fitting, ranking, uncertainty    |
| `eis-ml`    | optional candidate proposals from a trained model              |

## Next steps

- [Install](./installation) the interface you need.
- Run the [quick start](./quick-start) on the example spectra.
- Read [the pipeline](/algorithms/) to see what happens to a spectrum.

---

<a id="doc-59"></a>
### 59. `docs-site/guide/input-formats.md`

**Path:** `docs-site/guide/input-formats.md`  
**Size:** 3324 bytes · **Lines:** 90 · **SHA-256:** `1b71a3307e44e4f1204fbf9d60464e3ef0705a93f3f85704fcc1cd3de9e399a1`

# Input formats

## The canonical CSV

```text
frequency_hz,z_re,z_im
10,489.3966,-16.72006
12.9155,487.8833,-14.51436
```

Frequencies in hertz, impedance in ohms, capacitive arcs with **`z_im < 0`**.
Any point order is accepted; the engine sorts by frequency.

## Instrument exports

The reader is a generic table scanner, not a list of vendor formats. It:

- detects the delimiter (comma, semicolon, tab or whitespace) from the data;
- skips preamble lines until it finds a header followed by numeric rows,
  including a units line under the header;
- recognises the columns by name, case- and punctuation-insensitively:

| role           | recognised headers (examples)                 |
| -------------- | --------------------------------------------- |
| frequency      | `f`, `freq`, `Frequency (Hz)`, `freq/kHz`     |
| real part      | `Z'`, `Zre`, `Re(Z)`, `real`, `Z1`            |
| imaginary part | `Z''`, `Zim`, `Im(Z)`, `-Im(Z)`, `imag`, `Z2` |
| modulus        | `\|Z\|`, `Zmod`, `Zabs`, `magnitude`          |
| phase          | `phase`, `angle`, `theta` (degrees, or `rad`) |

- reads units in the header and scales them: `mHz` (exact case) is
  millihertz, `kHz`, `MHz`, `GHz`; `kΩ`, `MΩ`, `GΩ` (`Ω` is read as `ohm`);
- accepts modulus and phase instead of real and imaginary parts;
- takes the sign from the header (`-Im(Z)` is negated).

::: warning Milliohm headers
`mohm` (and `mΩ`, which normalises to it) is ambiguous between milli- and
mega-ohm, and the reader interprets it as **mega-ohm**. Battery testers often
export milliohms: convert such files to ohms, or rename the header, before
the analysis.
:::

## Sign convention

Files differ in how they store the imaginary part. The default convention is
detected from the data: a capacitive spectrum stored with `Z'' > 0` is flipped
on import, and the transformation is recorded in the report. The convention
can be forced with `SignConvention` (`Auto`, `CapacitiveNegative`,
`CapacitivePositive`) in the Rust `IngestConfig`.

<AnimFrame caption="Import: a positive-convention file is detected and flipped; an outlier is reported by index and kept; the quality checks run on the full spectrum.">
  <AnimQuality />
</AnimFrame>

## Duplicates and outliers

Repeated frequencies follow a `DuplicatePolicy`: `Average` (the default)
averages all occurrences, `KeepFirst` keeps the first and `Error` rejects the
file. Robust outliers are **reported by index and never removed**: the
fit sees the measurement as it is.

## Metadata sidecar

A JSON file next to the spectrum, `<input>.metadata.json`, is picked up
automatically (or passed with `--metadata`). Every field is optional:

```json
{
  "experiment_id": "cell-07",
  "sample_id": "NMC-A",
  "laboratory_id": "lab-1",
  "instrument_id": "potentiostat-2",
  "dc_bias_v": 3.7
}
```

Metadata does not change the analysis. It is carried into the trace and the
hints so that runs can be compared.

## Minimum data

| requirement |                 value |
| ----------- | --------------------: |
| points      |                  ≥ 10 |
| density     | ≥ 3 points per decade |
| span        |            ≥ 1 decade |

Spectra below these limits get `DataInvalid` (or `TrainSubsetInsufficient`
when a split leaves too little) with a reason code; see
[quality control](/algorithms/quality).

---

<a id="doc-60"></a>
### 60. `docs-site/guide/installation.md`

**Path:** `docs-site/guide/installation.md`  
**Size:** 3118 bytes · **Lines:** 99 · **SHA-256:** `56856b9ac4309da26aaaa9b20030fb00b4446ef45696e9b4cbf1c4f6686c0b84`

# Installation

All three interfaces are built from the same Rust workspace.

```bash
git clone https://github.com/jigonzalez930209/eis-infer.git
cd eis-infer
```

The toolchain is pinned by `rust-toolchain.toml` (stable, with `rustfmt` and
`clippy`). Install Rust with [rustup](https://rustup.rs); the first `cargo`
command downloads the right toolchain.

## Command line <Icon name="terminal" />

```bash
cargo build --release -p eis-pipeline --bin eis
./target/release/eis --help
```

The binary has no runtime dependencies. Copy `target/release/eis` anywhere on
your `PATH`.

::: tip Evaluation profile
The published results were produced with the `eval` profile
(`scripts/build-eval.sh`), which records the engine commit in every report.
For everyday use `--release` is equivalent.
:::

## Python <Icon name="python" />

The package `eis_infer` (Python ≥ 3.9, no runtime dependencies) works in two
modes:

| backend    | how                                           | runs                                 |
| ---------- | --------------------------------------------- | ------------------------------------ |
| **native** | the compiled extension `eis_infer._eis_infer` | in-process, no files                 |
| **binary** | the `eis` executable                          | a subprocess, writes a run directory |

Install with the native extension (needs `maturin`):

```bash
pip install maturin
pip install ./python          # builds crates/eis-py through maturin
```

For development, build the extension in place:

```bash
cd python && maturin develop --release
```

Without the extension the package drives the binary. It looks for it in this
order: the `binary=` argument, the `EIS_BIN` environment variable, the
repository build (`target/release/eis`), then `PATH`.

```bash
export EIS_BIN=$PWD/target/release/eis
```

Check which backend is active:

```python
import eis_infer
print(eis_infer.native_module() is not None)   # True: native extension
print(eis_infer.find_binary())                 # the binary fallback
```

## WebAssembly <Icon name="wasm" />

The module is built for `wasm32-unknown-unknown` and bound with
`wasm-bindgen`. The CLI version **must match** the `wasm-bindgen` crate in
`Cargo.lock` (currently `0.2.129`).

```bash
rustup target add wasm32-unknown-unknown
cargo install wasm-bindgen-cli --version 0.2.129

cargo build --release --target wasm32-unknown-unknown -p eis-wasm
wasm-bindgen --target web --out-dir web/pkg \
  target/wasm32-unknown-unknown/release/eis_wasm.wasm
```

`web/pkg/` then contains `eis_wasm.js` (an ES module), `eis_wasm_bg.wasm` and
TypeScript declarations. Use `--target bundler` for Vite or webpack and
`--target nodejs` for Node. See the [WebAssembly API](/api/wasm) for loading
and calling it.

## Verify the installation

```bash
make python-test           # Python package tests
scripts/verify.sh          # formatting, lints and the Rust test suite
./target/release/eis analyze --input reproduction/data/spectrum-02.csv \
  --output runs/check --mode quick
```

A successful run writes `final_report.json` and `final_report.md` to
`runs/check`.

---

<a id="doc-61"></a>
### 61. `docs-site/guide/limitations.md`

**Path:** `docs-site/guide/limitations.md`  
**Size:** 1437 bytes · **Lines:** 29 · **SHA-256:** `24b2c30903968833091b97ee87cd48658d0f144038d90bfd3abfef96840fb01f`

# Limitations

The engine supports claims about **auditable, library-constrained,
topology-conditioned** analysis. It does not support:

- **a unique physical mechanism** from a single spectrum: several circuits
  can fit within the noise, and a better fit is not, by itself, a better
  mechanism;
- **exhaustive search**: the candidates are a declared library, data-gated
  shapes, DRT-derived structures and their one-edit neighbourhood;
- **calibrated probabilities**: decision states and seed frequencies are
  descriptive; split-conformal and parametric intervals were tested and not
  adopted;
- **a universal abstention threshold**: the thresholds are explicit and
  configurable, not calibrated across measurement domains;
- **structural identifiability**: identifiability is practical (profile
  likelihood on the measured band), conditioned on the circuit;
- **transfer guarantees**: coverage and error rates measured on battery,
  corrosion and synthetic data do not automatically transfer to other
  domains.

## Error model

The ranking assumes proportional Gaussian noise (modulus weighting) and
independent real and imaginary residuals; AICc counts the real and imaginary
parts as 2N observations. Under a different noise structure the ranking can
change. An additive noise floor can be applied explicitly
(`FitConfig::modulus_floor_ohm`); it is not the default because it lowered
the synthetic top-1 truth in validation.

---

<a id="doc-62"></a>
### 62. `docs-site/guide/multiseed.md`

**Path:** `docs-site/guide/multiseed.md`  
**Size:** 1653 bytes · **Lines:** 50 · **SHA-256:** `0a8c3b4dd1c3bec100b16c5ef1a6a998301c7e71e6f61ced878896bb1194aab7`

# Multiseed consensus

One run answers "which circuit fits best with this seed". A multiseed run
answers "does the answer survive a different seed".

```bash
eis multiseed \
  --input reproduction/data/spectrum-02.csv \
  --output runs/multiseed \
  --panel standard
```

| panel | seeds | use |
| --- | --- | --- |
| `standard` | 11: 42, 1, 2, …, 10 | scientific consensus |
| `critical` | 20: 42, 1, 2, …, 19 | critical audit |

`--seeds 7,8,9` overrides the panel; `--starts` sets the multistart budget
per seed (1 024 by default).

<AnimFrame caption="Each seed runs the whole analysis; the raw top-1 of each seed is counted by canonical signature.">
  <AnimConsensus />
</AnimFrame>

## Output

The run writes one report per seed and `multiseed_consensus.json` / `.md`
(schema `multiseed-consensus.schema.json`): the per-model frequency across
seeds, the modal top-1 and its frequency, and the consensus state.

| modal top-1 frequency | state |
| --- | --- |
| ≥ 0.80 | `StableSelection` |
| 0.50 – 0.80, or several structural classes | `AmbiguousSelection` |
| < 0.50 | `NoConsensus` |

The validity checks of the [decision cascade](./decision-states) apply before
the consensus: a spectrum whose parameters are not identifiable reports that
state, whatever its seed frequency.

::: warning Frequencies are not probabilities
A model chosen by 9 of 11 seeds is reproducible under this protocol. It is
not 82 % likely to be the true mechanism.
:::

## Aggregating stored runs

`eis aggregate-top5 --input DIR --output OUT` reads every `report.json` under
`DIR` and aggregates their Top-5 by canonical signature, offline, without
refitting.

---

<a id="doc-63"></a>
### 63. `docs-site/guide/outputs.md`

**Path:** `docs-site/guide/outputs.md`  
**Size:** 5689 bytes · **Lines:** 84 · **SHA-256:** `c1654910eb01d05816961ffd0f2a8464206d55b59432f5854ad2e213b6986e4f`

# Reading the report

## The run directory

`eis analyze --output DIR` writes, with the default `--artifacts full`:

| file                      | content                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------- |
| `report.json`             | **the result contract**: ranking, Top-5, decision state (schema `result.schema.json`) |
| `final_report.json`       | the full analysis report, every stage                                                 |
| `final_report.md`         | the human summary, researcher hints and ranked candidates                             |
| `normalized_spectrum.csv` | the spectrum as the engine used it (sorted, sign-corrected)                           |
| `quality_report.json`     | measurement quality on the full spectrum                                              |
| `kk_residuals.csv`        | Lin-KK residual per frequency                                                         |
| `drt.json`                | the distribution of relaxation times and its peaks                                    |
| `candidates.json`         | every fitted candidate with its statistics                                            |
| `fits/`                   | the fit of each candidate (parameters, residuals, diagnostics)                        |
| `ml_predictions.json`     | proposals of the optional trained model                                               |
| `uncertainty/report.json` | bootstrap, profile, sensitivity and stability (full mode)                             |
| `run_config.yaml`         | the exact configuration                                                               |
| `run_manifest.json`       | identity of the run: engine commit, seeds, hashes, timing                             |
| `trace.json`              | the decision trace (only with `--trace`)                                              |

`--artifacts report` keeps only `final_report.json`, `final_report.md` and
`report.json`.

## The result contract: `report.json`

```text
schema_version, engine_commit, library_version, config_hash, dataset_hash,
run_id, spectrum_id, seed,
candidate        the candidate definitions and their sources
fit              every fit attempt and the fitted candidates
ranking          raw_top5, policy_top5, the winners of each stage, all entries
decision         status, abstain, selected circuit, data_valid, warnings
multistarts      starts requested / observed / converged, basins
stability        seed stability (multiseed runs)
split            train/test plan, held-out error, Top-5 prediction envelope
confidence_set   certified models inside the ΔAICc window
model_set_decision   state, reason_codes, primary_model, alternatives
```

### Ranking entries

Each model of `ranking.raw_top5.models` carries:

| field                                                       | meaning                                                                         |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `rank_raw`, `rank_policy`                                   | position in the AICc order and in the production order                          |
| `circuit`, `canonical`, `class`                             | code, canonical signature, structural class                                     |
| `parameters`, `rss`, `relative_rmse`                        | size and fit                                                                    |
| `aic`, `aicc`, `bic`, `delta_aicc`, `weight`                | information criteria and Akaike weight                                          |
| `certified`                                                 | passed the [certification](/algorithms/ranking) checks                          |
| `identifiable`                                              | every parameter passed the [identifiability](/algorithms/identifiability) check |
| `sources`                                                   | which tier proposed it (literature, heuristic, drt, neighbour, …)               |
| `diffusion_elements`, `inductance_elements`, `cpe_elements` | composition                                                                     |

### Raw, policy and production

- **Raw Top-5**: certified, canonically unique models in AICc order.
- **Policy Top-5**: the production selection moved first, the rest in raw order.
- The **production** choice is the simplest model inside the parsimony window
  (ΔAICc ≤ 8), never across an evidenced diffusion drop.

Both orders are reported because they answer different questions.

## The decision

`decision.status` is the report status of the selected circuit:

| status      | meaning                                                                      |
| ----------- | ---------------------------------------------------------------------------- |
| `valid`     | the selection stands with no metrological warning                            |
| `qualified` | the topology stands, with warnings (for example non-identifiable parameters) |
| `rejected`  | no selection: the engine abstains (`abstain: true`)                          |

`model_set_decision.state` is the [decision state](./decision-states) of the
whole model set, with `reason_codes`.

## Researcher hints

`final_report.md` ends each analysis with prioritised hints: what limits the
evidence (coverage, drift, outliers, correlation) and the next measurement
that would help most. They are read from the evidence, not from a template.

---

<a id="doc-64"></a>
### 64. `docs-site/guide/quick-start.md`

**Path:** `docs-site/guide/quick-start.md`  
**Size:** 3657 bytes · **Lines:** 108 · **SHA-256:** `709af4d6baa3226ea2ddc07a70004a38202adb07bf4937317ee44ef9d93f05cf`

# Quick start

The repository ships two small spectra in `reproduction/data/`.
`spectrum-02.csv` is a three-arc measurement (36 points, 10 Hz – 77 kHz);
`spectrum-01.csv` is an abstention example.

## From the command line <Icon name="terminal" />

```bash
eis analyze \
  --input reproduction/data/spectrum-02.csv \
  --output runs/example \
  --mode full
```

A full run takes a few seconds and writes the [twelve artifacts](./outputs)
to `runs/example/`. The human-readable summary is `final_report.md`:

```text
- input: spectrum-02.csv (36 points, 10.000–77426.4 Hz)
- quality: score 0.700; usable for fitting: true
- Lin-KK: pass (relative RMS 0.0014)
- DRT: 1 peak(s); R_pol 342.606 Ω; R0 168.677 Ω
- decision: qualified (metrological alert) — selected struct_3_mixed
  - warning: the AICc winner has non-identifiable parameters; its topology is
    selected, the individual parameter values are unreliable
```

and the ranked candidates (raw Top-5 of `report.json`):

|   # | circuit                               | ΔAICc | rel. RMSE | identifiable |
| --: | ------------------------------------- | ----: | --------: | ------------ |
|   1 | `R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)`   |  0.00 |   1.63e-3 | no           |
|   2 | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` |  2.65 |   1.62e-3 | no           |
|   3 | `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`        | 23.63 |   1.92e-3 | no           |
|   4 | `R0-p(CPE1,R1-p(CPE2,R2-CPE3))`       | 30.04 |   2.00e-3 | no           |
|   5 | `R0-p(R1,CPE1)-p(R2,CPE2)-W1`         | 93.22 |   3.16e-3 | no           |

The decision state is `ParametersNotIdentifiable`: the three-arc topology is
clearly preferred, but the band (it stops at 10 Hz) cannot determine every
parameter. The report says so, and its hints suggest extending the sweep to
lower frequencies.

::: tip Quick mode
`--mode quick` fits fewer candidates with 32 starts each. It is useful for a
first look; use `full` for results you report.
:::

## From Python <Icon name="python" />

```python
import eis_infer

result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")

result.model_set_state          # 'parameters_not_identifiable'
result.decision_status          # 'qualified'
result.selected_circuit         # 'R0-p(R1,CPE1)-p(R2,C2)-p(R3,CPE3)'
for model in result.top5:
    print(model.rank, model.circuit, model.delta_aicc, model.identifiable)

result.write_html("report.html")   # Nyquist, Bode and the Top-5 table
```

From arrays — frequencies in Hz, complex impedance in ohms, capacitive arcs
with `Z'' < 0`:

```python
import numpy as np
f = np.logspace(-2, 5, 50)
z = 10 + 100 / (1 + 1j * 2 * np.pi * f * 100 * 1e-5)
result = eis_infer.analyze(f, z, mode="quick", seed=42)
```

## From WebAssembly <Icon name="wasm" />

The browser module fits a circuit **you choose** with the production fitting
path:

```js
import init, { parse_circuit, fit } from "./pkg/eis_wasm.js";

await init();
JSON.parse(parse_circuit("R0-p(R1,CPE1)-Wo1"));
// { ok: true, parameters: 6, code: 'R0-p(R1,CPE1)-Wo1', ... }

const result = JSON.parse(
  fit(
    JSON.stringify({
      frequencies,
      z_re,
      z_im,
      circuit: "R0-p(R1,CPE1)",
      multistarts: 256,
    }),
  ),
);
result.parameters; // [{ name: 'R0', value: …, std_error: …, identifiable: true }, …]
result.curve; // dense fitted curve for plotting
```

See the [WebAssembly API](/api/wasm) for the full contract.

## What to read next

- [Reading the report](./outputs): every artifact and field.
- [Decision states](./decision-states): what each state means and what to do.
- [Multiseed consensus](./multiseed): stability across seeds.

---

<a id="doc-65"></a>
### 65. `docs-site/guide/reproducibility.md`

**Path:** `docs-site/guide/reproducibility.md`  
**Size:** 1273 bytes · **Lines:** 37 · **SHA-256:** `17e6c43291de747d87f8255ab918e39d72323ba783859350230dced42d10cd9c`

# Reproducibility

## Determinism

Every analysis is a pure function of the input, the configuration and the
seed. The same binary gives the same report on every run and with any
number of threads: the start streams are seeded, parallel work is collected
in a fixed order, and ties are broken by explicit keys.

- `--seed` sets the root seed of the start stream (default 42).
- `--derived-seeds` derives one stream per start from the root seed, the
  spectrum and the candidate, so adding a candidate does not shift the
  starts of the others.

## Verifying a run

Every run writes `run_manifest.json` (engine commit, configuration hash,
input hash, seeds) and `run_config.yaml`. To re-run an analysis and check
that it reproduces:

```bash
eis analyze --input data.csv --output runs/again --manifest runs/original
```

The run fails unless the fitted parameters and residuals match the
reference `final_report.json` within 1e-12.

## Engine identity

Build with `scripts/build-eval.sh` to record the engine commit in every
report (`engine_commit`). A plain `cargo build` leaves the field empty rather
than guessing.

## What is volatile

Timing fields (`duration_ms`, `started_at`) and the run identifier differ
between runs by design; everything scientific is identical.

---

<a id="doc-66"></a>
### 66. `docs-site/guide/splits.md`

**Path:** `docs-site/guide/splits.md`  
**Size:** 1610 bytes · **Lines:** 37 · **SHA-256:** `3f05eada04aa46371d57986e2a28c3b1b7df5fdb62456295fe8ce13526c053d8`

# Predictive splits

A fit is evaluated where it was fitted. A **frequency split** holds part of
the spectrum out, fits on the rest, and measures how well the selected model
and its competitors predict the held-out frequencies.

```bash
eis analyze --input data.csv --output runs/split \
  --split-scheme random-log-frequency --split-fraction 0.2 --split-seed 7
```

<AnimFrame caption="The six schemes on a 30-point sweep. Filled points are fitted; hollow points are held out.">
  <AnimSplit />
</AnimFrame>

| scheme | holds out | measures |
| --- | --- | --- |
| `interleaved` | every 1/fraction-th point | in-band interpolation |
| `block` | a contiguous block in the middle | interpolation across a gap |
| `random-log-frequency` | a seeded random draw on the log grid | in-band interpolation |
| `leave-one-decade-out` | every point of one decade | interpolation across a decade |
| `low-tail` | the lowest frequencies | **extrapolation** |
| `high-tail` | the highest frequencies | **extrapolation** |

## What the split never touches

The held-out points never enter candidate generation, fitting or selection.
Quality control and Lin-KK still judge the **full** measurement; the
training subset gets its own sufficiency report (points, density, span,
fraction), and a subset that cannot support a fit stops the analysis with
`TrainSubsetInsufficient`.

## Reading the result

`report.json → split` carries the plan, the held-out relative RMSE of the
selection and the [prediction envelope](/algorithms/prediction) of the Top-5.
Tails are extrapolations: report them separately from in-band schemes.

---

<a id="doc-67"></a>
### 67. `docs-site/guide/troubleshooting.md`

**Path:** `docs-site/guide/troubleshooting.md`  
**Size:** 1675 bytes · **Lines:** 42 · **SHA-256:** `b0e2c61f226985405b629443509332782bf90e638d7c3074b08d04ef3d5f4c21`

# Troubleshooting

## `DataInvalid` on a spectrum that looks fine

- **Lin-KK fail.** Read `quality_report.json` and `kk_residuals.csv`. A long
  run of same-sign residuals at low frequency is drift (non-stationary
  cell); at high frequency, cable or reference-electrode artefacts. Re-measure
  after the cell stabilises.
- **Too few points or too narrow.** At least 10 points, 3 per decade and one
  decade are required.
- **Units.** A header in `mΩ` is read as mega-ohm; see
  [input formats](./input-formats#instrument-exports).

## `LibraryInsufficient`

No certified fit reached a relative RMSE of 0.10. The process is outside the
library: try `--extended-diffusion`, pass the circuit you expect with
`--candidates` or `--reference-expression`, or check that the spectrum is
not two measurements concatenated.

## Results change between seeds

That is the instability the engine reports. Run [`eis multiseed`](./multiseed)
and report the consensus state instead of one seed's circuit.

## The run is slow

A full run fits up to 16 library candidates and their neighbours with 1 024
starts each. For a first look use `--mode quick`, `--multistarts 256`, or
`--no-uncertainty`. Do not report results at a reduced budget: fewer starts
can miss the optimum of multi-arc circuits.

## Python: `EisBinaryNotFound`

The native extension is not installed and no `eis` binary was found. Build
the binary and set `EIS_BIN`, or install the extension with
`pip install ./python` (needs `maturin`).

## WebAssembly: `wasm-bindgen` version mismatch

The `wasm-bindgen` CLI must have the same version as the crate in
`Cargo.lock`: `cargo install wasm-bindgen-cli --version 0.2.129`.

---

<a id="doc-68"></a>
### 68. `docs-site/index.md`

**Path:** `docs-site/index.md`  
**Size:** 2708 bytes · **Lines:** 71 · **SHA-256:** `1ce15042c82e327856179ecf8395c165ac5dd00e73dd44c45e93f0c56b11e9d9`

---
layout: home

hero:
  name: EIS-Infer
  text: Equivalent circuits you can audit
  tagline: A multimodel engine for electrochemical impedance spectra. It reports the competing circuits, how stable they are across seeds, where they disagree and which parameters the data actually determine — or why it abstains.
  image:
    src: /logo.svg
    alt: EIS-Infer
  actions:
    - theme: brand
      text: Get started
      link: /guide/
    - theme: alt
      text: Algorithms
      link: /algorithms/
    - theme: alt
      text: WebAssembly API
      link: /api/wasm

features:
  - icon:
      src: /icons/layers.svg
    title: A model set, not a single answer
    details: The raw Top-5 by AICc, the production choice, the parsimony window and a decision state with reason codes — every number with its denominator.
  - icon:
      src: /icons/shield.svg
    title: Data checked before it is fitted
    details: Quality control and Lin-KK run on the full spectrum; a runs test separates noise from Kramers–Kronig inconsistency.
  - icon:
      src: /icons/dice.svg
    title: Thorough, reproducible fitting
    details: 1 024 log-uniform Levenberg–Marquardt starts per candidate, nesting-consistent fits, and the same result for the same seed.
  - icon:
      src: /icons/target.svg
    title: Parameters read inside their circuit
    details: Profile-likelihood identifiability for every supported model, and an explicit flag when the interpretation depends on the topology.
  - icon:
      src: /icons/envelope.svg
    title: Prediction where the model was not fitted
    details: Deterministic frequency splits measure how far the competing circuits disagree on held-out frequencies.
  - icon:
      src: /icons/wasm.svg
    title: Rust core, three front doors
    details: A command-line tool, a Python package and a WebAssembly module — the same engine and the same defaults behind each.
---

<div class="mx-auto max-w-[1152px] px-6 pb-16 sm:px-12 lg:px-16">

## Choose your interface

<CardGrid>
  <Card title="WebAssembly" icon="wasm" link="/api/wasm">
    Parse circuit codes and run the production fit in the browser or in Node. JSON in, JSON out.
  </Card>
  <Card title="Python" icon="python" link="/api/python">
    <code>eis_infer.analyze(f, Z)</code> returns a typed result, a Top-5 and an HTML report.
  </Card>
  <Card title="Command line" icon="terminal" link="/api/cli">
    <code>eis analyze</code>, <code>eis multiseed</code>, <code>eis diagnose</code> and the benchmark tools.
  </Card>
</CardGrid>

## How a spectrum is analysed

<AnimFrame caption="The ten stages of one analysis. Each stage is described in the Algorithms section.">
  <AnimPipeline />
</AnimFrame>

</div>

---

<a id="doc-69"></a>
### 69. `docs-site/playground/index.md`

**Path:** `docs-site/playground/index.md`  
**Size:** 40 bytes · **Lines:** 5 · **SHA-256:** `5e367e63537a7d76d461781efcd6df59fa172827852c9984a62adb49f807da2c`

---
layout: page
---

<LabPlayground />

---

<a id="doc-70"></a>
### 70. `evidence/v0.3/README.md`

**Path:** `evidence/v0.3/README.md`  
**Size:** 1205 bytes · **Lines:** 18 · **SHA-256:** `ea86a086c799fc8ce0b2f0e41a0d63ca7e982f46c730ca3089a0a650c5df74ab`

# Engine-specific evidence (diffusion-complete engine)

Scored benchmark runs of the paper engine before (`*-v0.2.json`, commit
`2a33ba3`) and after the diffusion-complete, nesting-consistent revision
(`*-v0.3.json`), produced by `eis bench` and `eis bench-stability`
(`crates/eis-pipeline/src/bench`):

| file | content |
| --- | --- |
| `frozen500-*.json` | 512 synthetic spectra with exact generating circuits |
| `eisbench-d-*.json` | 384 synthetic spectra, every distributed element (`datasets/banks/eisbench-d`); `-extended` with the opt-in elements |
| `native147-*.json`, `harmonized147-v0.3.json` | the 147-spectrum AutoEIS comparison subset (`bank147_truth.csv`); harmonized = the 7 shared circuits ranked by the engine's own policy |
| `real-*-seed{42,1,2}.json`, `stability-real-*.json` | 172 development spectra (`real_truth.csv`: 108 synthetic or noise-free, 64 measured), three seeds; seed stability |
| `nesting-inversions-real.json` | nested library pairs fitted inverted on the real spectra |
| `timing.txt` | sequential wall time on 48 `frozen500` spectra |

The spectra of `real_truth.csv` were used while the revision was developed;
they are a development sample, not a confirmation.

---

<a id="doc-71"></a>
### 71. `evidence/v0.3/campaigns/candidates/README.md`

**Path:** `evidence/v0.3/campaigns/candidates/README.md`  
**Size:** 672 bytes · **Lines:** 20 · **SHA-256:** `df34a10bb1f203ff55557912aabd2252718f4152836d1214759fbe4a69550bbc`

# Candidate-set stability and aliases

> Generated by `scripts/evaluation/candidate_audit.py` from the
> 100 × 11 seed campaign. The canonical spelling is the evaluation
> canonicalizer, not a new circuit AST.

**Spectra:** 100  
**Raw canonical aliases:** 127  
**Spectra where canonicalization raises Jaccard:** 33

| metric | median |
| --- | ---: |
| raw candidate union | 29.0 |
| canonical candidate union | 28.0 |
| raw Jaccard | 0.966 |
| canonical Jaccard | 1.000 |

A non-zero alias count is expected: the generator can emit equivalent
series/parallel spellings. It is not a ranking error. The canonical
Jaccard is the fair overlap of the *models* in the pool.

---

<a id="doc-72"></a>
### 72. `evidence/v0.3/campaigns/drt_ablation_frozen500_300/README.md`

**Path:** `evidence/v0.3/campaigns/drt_ablation_frozen500_300/README.md`  
**Size:** 852 bytes · **Lines:** 16 · **SHA-256:** `08e4ff7caa5d099f68e64f3a6c642cd0c5dd3323811c9d8f5c2613afb69b4790`

# DRT candidate-source ablation

**Sample:** 304 design spectra; **starts:** 128; **successful:** 608/608

| arm | runs | median candidates | median best AICc | median RMSE | median duration | abstentions | labelled | top-5 recall | median test RMSE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 17 | -900.23 | 5.513e-03 | 375 ms | 0 | 304 | 229 | — |
| no-drt | 304 | 14 | -899.59 | 5.514e-03 | 348 ms | 0 | 304 | 202 | — |

Selected agreement: 81.9 % (canonical 90.5 %, class 85.2 %).
Paired best AICc (no-DRT vs default): 7 better, 38 worse, 259 tie.
Paired Top-5 recall: default 229/304 vs no-DRT 202/304.
Paired test RMSE: default better 0, no-DRT better 0, ties 0.

The no-DRT arm removes the DRT candidate source and the structural
enumeration; it does not remove DRT from the diagnostic report.

---

<a id="doc-73"></a>
### 73. `evidence/v0.3/campaigns/equal_compute_14/README.md`

**Path:** `evidence/v0.3/campaigns/equal_compute_14/README.md`  
**Size:** 588 bytes · **Lines:** 19 · **SHA-256:** `332e34d3bffeb4a1ddf74518867bba90935948b57818825b091f33b472f3af52`

# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 14/14 | 0/14 |
| canonical truth | 12/14 | 0/14 |
| median CPU seconds | 12.97 | 60.22 |
| CPU timeouts | 0 | 14 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.

---

<a id="doc-74"></a>
### 74. `evidence/v0.3/campaigns/frequency_holdout/summary.md`

**Path:** `evidence/v0.3/campaigns/frequency_holdout/summary.md`  
**Size:** 1110 bytes · **Lines:** 19 · **SHA-256:** `34651f9f567a6beb686b2c824fafa54e404fbb0465c427041a51405e4ef64ac9`

# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 24 | 19 | 0.001245 | 0.001161 | 0.001463 | 0.0008316 |
| high_tail | 24 | 24 | 0.03445 | 0.01933 | 0.05146 | 0.0007223 |
| interleaved | 24 | 24 | 0.004607 | 0.0008371 | 0.00125 | 0.002018 |
| low_tail | 24 | 24 | 0.02284 | 0.01169 | 0.0213 | 0.002828 |
| random-1 | 24 | 23 | 0.00152 | 0.001198 | 0.001902 | 0.00124 |
| random-2 | 24 | 21 | 0.002402 | 0.00124 | 0.001924 | 0.00227 |
| random-3 | 24 | 23 | 0.00143 | 0.001082 | 0.001655 | 0.00133 |
| random-4 | 24 | 18 | 0.001158 | 0.0007174 | 0.00157 | 0.0008359 |
| random-5 | 24 | 22 | 0.00191 | 0.001079 | 0.001942 | 0.002355 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.

---

<a id="doc-75"></a>
### 75. `evidence/v0.3/campaigns/identifiability_states/README.md`

**Path:** `evidence/v0.3/campaigns/identifiability_states/README.md`  
**Size:** 622 bytes · **Lines:** 20 · **SHA-256:** `55ca419bc6ba06b190eeea135dc3ab484cab489c3509514075bb7ac5a9a470aa`

# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6096

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2906 |
| `topology_dependent` | 2113 |
| `bound_limited` | 300 |
| `not_identifiable` | 777 |

Spectra with at least one topology-dependent parameter: **140/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.

---

<a id="doc-76"></a>
### 76. `evidence/v0.3/campaigns/internal_baselines/stored_baselines.md`

**Path:** `evidence/v0.3/campaigns/internal_baselines/stored_baselines.md`  
**Size:** 1338 bytes · **Lines:** 21 · **SHA-256:** `875d31156a323c5b3924ce4f12b4152ea4a6977f5de6121b649fbf7f9af705ff`

# F2 — internal baselines (stored)

B0 fixed model: `R0-p(R1,CPE1)`

| baseline | split | coverage | canonical label | class | CPR |
| --- | --- | --- | --- | --- | --- |
| B0_fixed_model | development | 100.0 % | 10.0 % (132/1315) | - | - |
| B0_fixed_model | internal_held_out | 100.0 % | 0.0 % (0/80) | - | - |
| B6_pure_aicc | development | 98.9 % (2928/2962) | 49.2 % (647/1315) | 49.2 % (647/1315) | - |
| B6_pure_aicc | internal_held_out | 100.0 % (80/80) | 31.2 % (25/80) | 31.2 % (25/80) | - |
| B7_no_abstention | development | 100.0 % | 60.7 % (798/1315) | 60.7 % (798/1315) | 84.0 % (2487/2962) |
| B7_no_abstention | internal_held_out | 100.0 % | 30.0 % (24/80) | 30.0 % (24/80) | 32.5 % (26/80) |
| B8_production | development | 98.9 % (2928/2962) | 60.7 % (794/1309) | 60.7 % (794/1309) | 84.5 % (2474/2928) |
| B8_production | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 30.0 % (24/80) | 32.5 % (26/80) |

B0 is a context baseline, not a method. B6 re-ranks stored candidates
with a zero parsimony window. B7 answers every spectrum with the stored
selection or, on an abstention, the AICc winner; its coverage is 100 %
by construction and its risk is the point. B8 is the stored production
answer. B1/B2/B5 need refits and are in `baseline_runner.py`; B3/B4
have no engine switch and are reported as blocked.

---

<a id="doc-77"></a>
### 77. `evidence/v0.3/campaigns/large/README.md`

**Path:** `evidence/v0.3/campaigns/large/README.md`  
**Size:** 6695 bytes · **Lines:** 137 · **SHA-256:** `24f922debdf31cc0147dd50b2c22a78e9f8b7d0deb99bd13cd534ab41d1e21b5`

# Large V2 campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no V2 policy is frozen or promoted on this branch.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 47.0 % | 53.0 % | 53.0 % | 24.7 % | 0.667 |
| replication | 150 | 1650 | 44.0 % | 48.0 % | 50.7 % | 20.0 % | 0.667 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 42.8 % | 17.3 % |
| design | conservation | 4 | 0.0 % | 0.0 % |
| design | corrosion | 26 | 84.6 % | 42.3 % |
| design | fuel-cells | 3 | 100.0 % | 33.3 % |
| design | sensors | 3 | 33.3 % | 33.3 % |
| design | synthetic | 56 | 78.6 % | 44.6 % |
| replication | batteries | 105 | 40.0 % | 13.3 % |
| replication | conservation | 2 | 0.0 % | 0.0 % |
| replication | corrosion | 13 | 53.8 % | 46.2 % |
| replication | fuel-cells | 2 | 50.0 % | 50.0 % |
| replication | sensors | 1 | 100.0 % | 0.0 % |
| replication | synthetic | 27 | 77.8 % | 33.3 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 58.9 % | 70.5 % | 82.1 % | 0.668 | 0 |
| replication | 56 | 55.4 % | 67.9 % | 71.4 % | 0.615 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.196e-03 | 3.601e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 2.330e-02 | 3.394e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.3 % | 5.541e-03 | 4.335e-03 | 3.778e-03 |
| design | low_tail | 300 | 99.3 % | 1.671e-02 | 1.884e-02 | 2.898e-03 |
| design | random-1 | 300 | 96.7 % | 4.574e-03 | 5.005e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.190e-03 | 4.595e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.107e-03 | 6.522e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.025e-03 | 2.778e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 3.803e-03 | 4.268e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.144e-03 | 2.315e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 2.580e-02 | 4.083e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.558e-03 | 4.340e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.482e-02 | 1.758e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 3.458e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.274e-03 | 4.032e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 5.044e-03 | 6.470e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 2.913e-03 | 2.349e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.231e-03 | 3.430e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.262e-03 |
| design | conservation | 33 | 3.834e-02 |
| design | corrosion | 216 | 9.024e-02 |
| design | fuel-cells | 26 | 1.298e-02 |
| design | sensors | 27 | 1.097e-02 |
| design | synthetic | 498 | 5.883e-03 |
| replication | batteries | 905 | 3.121e-03 |
| replication | conservation | 18 | 2.032e-02 |
| replication | corrosion | 107 | 6.568e-02 |
| replication | fuel-cells | 18 | 1.369e-02 |
| replication | sensors | 9 | 6.455e-03 |
| replication | synthetic | 241 | 5.793e-03 |

### Selected-model prediction failures

- design: 2700 runs, 104 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.782e-03 | 5.362e-03 | 6.573e-03 | 9.124e-03 | 43.4 % | 57.6 % |
| replication | 1350 | 5.625e-03 | 5.120e-03 | 6.408e-03 | 8.386e-03 | 43.8 % | 56.2 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 17/50 | 0.825 | 0.509 |
| 128 | 50 | 1000 | 17/50 | 0.875 | 0.447 |
| 512 | 50 | 1000 | 26/50 | 1.000 | -0.000 |
| 1024 | 50 | 1000 | 25/50 | 0.975 | 0.099 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 57.4 % | 1000 | 479 |
| 128 | 69.0 % | 1000 | 826 |
| 512 | 88.5 % | 1000 | 1541 |
| 1024 | 100.0 % | 1000 | 2551 |

## Reading

- Stability replicates: canonical stability is 53.0 % on design and 48.0 % on replication, a gap of 5.0 points.
- The Top-5 set does not stabilize: it is identical across seeds on 24.7 % of design spectra and 20.0 % of replication spectra; the median Jaccard is 0.667.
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
replication. No V2 policy is promoted by these campaigns.

---

<a id="doc-78"></a>
### 78. `evidence/v0.3/campaigns/multistart/summary.md`

**Path:** `evidence/v0.3/campaigns/multistart/summary.md`  
**Size:** 817 bytes · **Lines:** 15 · **SHA-256:** `294d36515e646d2f5e24306f58fa109155865dc58ea861f2d281d6af0088f7e5`

# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 20 | 8/20 | 7.601e-08 | 0.09065 | 13/20 | 372.5 |
| 32 | 20 | 8/20 | 6.639e-08 | 0.09065 | 13/20 | 294 |
| 64 | 20 | 10/20 | 6.148e-08 | 0.009489 | 13/20 | 363.5 |
| 128 | 20 | 14/20 | 3.083e-08 | 5.856e-08 | 13/20 | 564.5 |
| 256 | 20 | 16/20 | 3.45e-08 | 0 | 13/20 | 765 |
| 512 | 20 | 15/20 | 5.156e-08 | 1.083e-09 | 18/20 | 1168 |
| 1024 | 20 | 14/20 | 5.156e-08 | 8.221e-09 | 20/20 | 1780 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.

---

<a id="doc-79"></a>
### 79. `evidence/v0.3/campaigns/parsimony/README.md`

**Path:** `evidence/v0.3/campaigns/parsimony/README.md`  
**Size:** 1303 bytes · **Lines:** 27 · **SHA-256:** `0d1669a07b73e3465264dc5929ff895fe2326570030fdfa82ddbe2ee6bd39ef5`

# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 3 | 60.8 % | 63.9 % | 42.0 % | 61.1 % | 73.0 % |
| aicc-w8-d0-l1 | 32 | 60.1 % | 64.0 % | 41.9 % | 62.1 % | 72.7 % |
| aicc-w8-d1-l0 | 268 | 58.8 % | 62.0 % | 40.0 % | 61.1 % | 69.5 % |
| aicc-w8-d1-l1 | 296 | 58.1 % | 62.0 % | 40.0 % | 62.1 % | 69.2 % |
| bic-w8-d0-l0 | 134 | 62.9 % | 65.9 % | 42.7 % | 60.9 % | 74.1 % |
| bic-w8-d0-l1 | 138 | 62.4 % | 65.8 % | 42.6 % | 61.5 % | 74.0 % |
| bic-w8-d1-l0 | 228 | 62.5 % | 65.5 % | 41.1 % | 60.9 % | 72.4 % |
| bic-w8-d1-l1 | 232 | 62.0 % | 65.5 % | 41.1 % | 61.5 % | 72.4 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.

---

<a id="doc-80"></a>
### 80. `evidence/v0.3/campaigns/predictive_large_design/summary.md`

**Path:** `evidence/v0.3/campaigns/predictive_large_design/summary.md`  
**Size:** 1125 bytes · **Lines:** 19 · **SHA-256:** `6b35db811228168abb905ea0b537cbf2f7e9aa17e2afeab4db9fe84b21bae4fd`

# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 300 | 274 | 0.003196 | 0.002927 | 0.003601 | 0.001641 |
| high_tail | 300 | 300 | 0.0233 | 0.01424 | 0.03394 | 0.0046 |
| interleaved | 300 | 298 | 0.005541 | 0.002203 | 0.004335 | 0.003778 |
| low_tail | 300 | 298 | 0.01671 | 0.01047 | 0.01884 | 0.002898 |
| random-1 | 300 | 290 | 0.004574 | 0.00227 | 0.005005 | 0.003775 |
| random-2 | 300 | 294 | 0.00519 | 0.002336 | 0.004595 | 0.003363 |
| random-3 | 300 | 299 | 0.005107 | 0.002589 | 0.006522 | 0.004639 |
| random-4 | 300 | 268 | 0.003025 | 0.001933 | 0.002778 | 0.0022 |
| random-5 | 300 | 275 | 0.003803 | 0.00305 | 0.004268 | 0.003119 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.

---

<a id="doc-81"></a>
### 81. `evidence/v0.3/campaigns/predictive_replication150/summary.md`

**Path:** `evidence/v0.3/campaigns/predictive_replication150/summary.md`  
**Size:** 1127 bytes · **Lines:** 19 · **SHA-256:** `673dbfce299f5c860436af39abca60aaeb66f015a8d541916877d8615e334e3c`

# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 150 | 134 | 0.002144 | 0.002003 | 0.002315 | 0.001314 |
| high_tail | 150 | 150 | 0.0258 | 0.01576 | 0.04083 | 0.003601 |
| interleaved | 150 | 150 | 0.005558 | 0.001707 | 0.00434 | 0.003146 |
| low_tail | 150 | 150 | 0.01482 | 0.008767 | 0.01758 | 0.003224 |
| random-1 | 150 | 147 | 0.003923 | 0.001889 | 0.003458 | 0.00326 |
| random-2 | 150 | 143 | 0.005274 | 0.0021 | 0.004032 | 0.003303 |
| random-3 | 150 | 150 | 0.005044 | 0.002658 | 0.00647 | 0.004625 |
| random-4 | 150 | 138 | 0.002913 | 0.001423 | 0.002349 | 0.001424 |
| random-5 | 150 | 136 | 0.003231 | 0.002225 | 0.00343 | 0.002587 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.

---

<a id="doc-82"></a>
### 82. `evidence/v0.3/campaigns/reevaluation/certified_references.md`

**Path:** `evidence/v0.3/campaigns/reevaluation/certified_references.md`  
**Size:** 1381 bytes · **Lines:** 19 · **SHA-256:** `86a50b4f9e10a1c91da86e19bbcdb2f4ffc5b2ccb2b0896fcd239a6557aefde5`

# Certified-reference reanalysis (C2)

| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| `batterydev-all` | 80 | 12 | 26 | 98.8 % (79/80) | 32.5 % (26/80) | 96.3 % (26/27) | 53 |
| `batterydev500` | 499 | 242 | 274 | 96.6 % (487/504) | 54.9 % (274/499) | 95.8 % (274/286) | 213 |
| `corrosion-bayesian-sets` | 298 | 259 | 258 | 96.0 % (287/299) | 86.6 % (258/298) | 95.6 % (258/270) | 28 |
| `frozen500` | 512 | 506 | 507 | 99.0 % (507/512) | 99.0 % (507/512) | 99.0 % (507/512) | 0 |
| `galeotti-lipo` | 549 | 548 | 526 | 99.8 % (548/549) | 95.8 % (526/549) | 99.8 % (526/527) | 22 |
| `leonardi-18650q` | 500 | 449 | 453 | 99.6 % (498/500) | 90.6 % (453/500) | 99.6 % (453/455) | 45 |
| `nrel-capacity-eis` | 398 | 242 | 317 | 98.5 % (396/402) | 79.6 % (317/398) | 98.4 % (317/322) | 76 |
| `single-dispersion` | 172 | 159 | 139 | 92.3 % (181/196) | 80.8 % (139/172) | 100.0 % (139/139) | 33 |

A is the historical rule and reproduces the published per-bank
number. B is the primary analysis: an uncertified reference is not
evidence and counts as a failure. C is conditional on the comparison
being conclusive; it must never be quoted without the inconclusive
count. The certified classes are the exclusive partition inside the
certified subset.

---

<a id="doc-83"></a>
### 83. `evidence/v0.3/campaigns/refit/summary.md`

**Path:** `evidence/v0.3/campaigns/refit/summary.md`  
**Size:** 2307 bytes · **Lines:** 24 · **SHA-256:** `5e36c685653c9c7e52c06d29312ea24656f769f27a1ef48d329474686bef6045`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 65.0 % (13/20) | 338.5 | 23 | 15.0 % (3/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 151.5 | 21 | 25.0 % (5/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 95.0 % (19/20) | 0.0 % (0/20) | 0.0 % (0/20) | 319.5 | 22 | 36.8 % (7/19) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 75.0 % (15/20) | 2284 | 22.5 | 25.0 % (5/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2042 | 21 | 25.0 % (5/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 15.0 % (3/20) | 1991 | 21.5 | 35.0 % (7/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3487 | 26 | 15.0 % (3/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2687 | 29 | 25.0 % (5/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3193 | 26.5 | 35.0 % (7/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 72.7 % (8/11) | 80.0 % (16/20) | 3642 | 25 | 25.0 % (5/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2569 | 29 | 25.0 % (5/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 30.0 % (6/20) | 3407 | 26 | 40.0 % (8/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3396 | 26 | 25.0 % (5/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2572 | 29 | 25.0 % (5/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3270 | 26.5 | 35.0 % (7/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-84"></a>
### 84. `evidence/v0.3/campaigns/refit_development_confirmation/summary.md`

**Path:** `evidence/v0.3/campaigns/refit_development_confirmation/summary.md`  
**Size:** 863 bytes · **Lines:** 12 · **SHA-256:** `55d9dd8ec5183754e776765e153f09811b912cdacaf457eb302a4b66bcaf26c6`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 140 | 100.0 % (140/140) | 45.0 % (27/60) | 45.0 % (63/140) | 370.5 | 23 | 41.4 % (58/140) |
| B2_multistart_no_structural | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 2434 | 24 | 24.3 % (34/140) |
| B5_full_pipeline | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 3144 | 27 | 28.6 % (40/140) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-85"></a>
### 85. `evidence/v0.3/campaigns/refit_holdout/summary.md`

**Path:** `evidence/v0.3/campaigns/refit_holdout/summary.md`  
**Size:** 857 bytes · **Lines:** 12 · **SHA-256:** `679101cf36b9b49a0c2992bf36f64e77b22cf8224818ca344e45edf66f1fc9bc`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 97.5 % (78/80) | 6.2 % (5/80) | 6.2 % (5/80) | 261 | 22 | 24.4 % (19/78) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 22.5 % (18/80) | 25.0 % (20/80) | 2578 | 22 | 23.8 % (19/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 30.0 % (24/80) | 32.5 % (26/80) | 3562 | 26 | 23.8 % (19/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-86"></a>
### 86. `evidence/v0.3/campaigns/seeds/quadrants.md`

**Path:** `evidence/v0.3/campaigns/seeds/quadrants.md`  
**Size:** 825 bytes · **Lines:** 24 · **SHA-256:** `0bf66612c55b138d85d1c84f0388ef8812a6fc451733fd4979e84c24819ec8d2`

# E3 — topology vs parameter stability

100 spectra × 11 seeds. Topology stable = same selected circuit on
all runs. Parameters stable = median coefficient of variation within
the majority circuit ≤ 0.5.

| quadrant | spectra |
| --- | ---: |
| stable/stable | 39 |
| stable/unstable | 0 |
| unstable/stable | 57 |
| unstable/unstable | 4 |

| category | stable/stable | stable/unstable | unstable/stable | unstable/unstable |
| --- | ---: | ---: | ---: | ---: |
| bound | 8 | 0 | 17 | 0 |
| degenerate | 12 | 0 | 12 | 1 |
| identifiable | 12 | 0 | 12 | 1 |
| non_identifiable | 7 | 0 | 16 | 2 |

A stable/unstable answer is a valid topology with an uninformative
parameter vector. An unstable/stable answer is a warning about the
selection, not about the fit. The two axes are never collapsed into
one stability score.

---

<a id="doc-87"></a>
### 87. `evidence/v0.3/campaigns/seeds/summary.md`

**Path:** `evidence/v0.3/campaigns/seeds/summary.md`  
**Size:** 794 bytes · **Lines:** 14 · **SHA-256:** `90758e2189d1b1cae55522575a0308941648ba0aae7be11418710ecb9d094371`

# H1 — seed stability

Seeds: [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. Sample: stratified by stored category.

| category | spectra | same top-1 | same class | median top-3 Jaccard | median objective spread | median parameter CV | seed 42 best | median seed-42 rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bound | 25 | 8 | 8 | 0.822 | 1.74 | 0.00413 | 3 | 7 |
| degenerate | 25 | 12 | 12 | 0.836 | 5.28e-08 | 3.67e-14 | 4 | 4 |
| identifiable | 25 | 12 | 12 | 0.782 | 0.468 | 1.21e-11 | 3 | 6 |
| non_identifiable | 25 | 7 | 8 | 0.573 | 1 | 2.16e-08 | 3 | 6 |

A same top-1 count is over the spectra that converged under at least
two seeds. The small sample is a screen, not the 100-spectrum design;
the latter is the confirmation run if the screen shows instability.

---

<a id="doc-88"></a>
### 88. `evidence/v0.3/campaigns/split_envelope_design/README.md`

**Path:** `evidence/v0.3/campaigns/split_envelope_design/README.md`  
**Size:** 733 bytes · **Lines:** 14 · **SHA-256:** `ae9fbedbc7f12d8975b0b56ede2886f989cf7930679351f508aafbd2d52c77d2`

# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.606e-03 | 1.083e-02 | 2.418e-01 | 5 |
| block | 300 | 4.450e-03 | 2.161e-02 | 8.977e-02 | 5 |
| high-tail | 300 | 2.330e-02 | 5.434e-02 | 1.583e+00 | 5 |
| low-tail | 300 | 1.746e-02 | 1.116e-01 | 1.317e+00 | 5 |
| random-log-frequency | 300 | 4.311e-03 | 9.795e-03 | 1.887e-01 | 5 |
| leave-one-decade-out | 300 | 6.141e-03 | 2.603e-02 | 1.434e-01 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.

---

<a id="doc-89"></a>
### 89. `evidence/v0.3/campaigns/stability_100x20_full/README.md`

**Path:** `evidence/v0.3/campaigns/stability_100x20_full/README.md`  
**Size:** 1259 bytes · **Lines:** 43 · **SHA-256:** `bdad1c30e02eecda623b65a703dabcea4d595a5e95d025efe251f4d29d3cb4da`

# Stability campaign — 100 spectra × 20 seeds (quick)

**Spectra:** 100  
**Seeds:** 20  
**Starts per fit:** 1024  
**Runs:** 2000 evaluated / 0 rejected  
**Complete spectra:** 100 / 100  
**Source:** `data/real/lg3500-cathode-eis` (72) + `data/real/zenodo-21700-eis` (28)  
**Mode:** quick (1024 starts), no uncertainty

## Stability

| metric | value |
| --- | ---: |
| Top-1 stable in all seeds | 46/100 (46.0 %) |
| Top-5 set stable in all seeds | 17/100 (17.0 %) |
| Median modal frequency | 0.950 |
| Median entropy (nats) | 0.199 |
| Mean pairwise Jaccard | 0.757 |

## Reading

At the 1 024-start budget the 20-seed surface is more stable than
the 32-start quick campaign (10.0 % Top-1 / 0.0 % Top-5), but it
remains below the 300 × 11 design (53.0 % Top-1). Eleven seeds
still overstate stability on this bank; the 20-seed full-budget
surface is the honest one for the next policy design.

## Basin sweep

| threshold | median clusters | median supported |
| ---: | ---: | ---: |
| 0.001 | 256 | 0 |
| 0.005 | 256 | 0 |
| 0.01 | 256 | 0 |
| 0.05 | 256 | 0 |
| 0.1 | 254 | 0 |

## Limits

- quick mode (1024 starts), no uncertainty.
- One bank; the campaign is a stability design, not a confirmation.
- Rejected spectra stay in the denominator.

---

<a id="doc-90"></a>
### 90. `evidence/v0.3/campaigns/stability_100x20_full_causal/README.md`

**Path:** `evidence/v0.3/campaigns/stability_100x20_full_causal/README.md`  
**Size:** 1293 bytes · **Lines:** 33 · **SHA-256:** `8426bc5f6820aedaed48c44166a825b209be77796b4e11863c2650139fc6b9ec`

# Seed-transition causal taxonomy

> Generated from the full 100 × 20 campaign at paper-evaluation/development/stability_100x20_full; no refit. Each pair of seeds for one
> spectrum receives one cause. The candidate-set hashes are computed
> from the stored `candidates.json`, or from `ranked` when the run did
> not preserve a separate candidate file; the winner chain is read from
> `ranked` and `decision`.

**Spectra:** 100  
**Pairs:** 19000  
**Classified:** 19000 (100.0 %)  
**Unclassified:** 0

| cause | pairs | share |
| --- | ---: | ---: |
| stable | 14491 | 76.3 % |
| candidate_set_change | 4352 | 22.9 % |
| aicc_order_change | 103 | 0.5 % |
| alias_only | 54 | 0.3 % |

## Reading

`alias_only` means the canonical topology did not change. A
`candidate_set_change` means the generator itself changed the pool.
`different_basins` keeps the same pool but reaches a different local
objective. `aicc_order_change` and `parsimony_promotion_change`
separate the statistical ranking from the policy pass. An
`unresolved_multimodel` pair has different canonical topologies with
no single dominant cause in the stored fields; it is a genuine
multimodel case, not a residual bucket to hide.

The taxonomy is diagnostic. It does not promote a selector or change
the production decision.

---

<a id="doc-91"></a>
### 91. `evidence/v0.3/campaigns/thresholds/indistinguishability.md`

**Path:** `evidence/v0.3/campaigns/thresholds/indistinguishability.md`  
**Size:** 682 bytes · **Lines:** 14 · **SHA-256:** `5b09bdce5b88bfc41b6c6d74b38abada4772c1fd00f72c5981fb524a7d52e652`

# D2 — Indistinguishability rules

Selected fit versus the next distinct topology, from stored parameters.

| split | n | historical max <= selected RMS | RMS <= 1 % | RMS <= 2 % | RMS <= 5 % |
| --- | ---: | --- | --- | --- | --- |

The historical rule compares a maximum absolute difference with a
root-mean-square residual; it has no noise model and no uncertainty.
The RMS-vs-RMS columns are the homogeneous alternative. The
noise-normalized columns depend on the QC noise estimate and are in
the JSON companion.

The comparison is selected vs next distinct topology from the same stored report. The predictive alternative is the frequency-holdout experiment, not this table.

---

<a id="doc-92"></a>
### 92. `evidence/v0.3/campaigns/thresholds/parsimony.md`

**Path:** `evidence/v0.3/campaigns/thresholds/parsimony.md`  
**Size:** 2143 bytes · **Lines:** 22 · **SHA-256:** `19f4b92059cab1627338c63b24cbfb579c6d3d2d861985a1caea3fb8f8337d5d`

# D4 — Parsimony-window sensitivity

| window | split | same top-1 | canonical label | class | median parameters | diffusion | identifiable |
| ---: | --- | --- | --- | --- | ---: | --- | --- |
| 0.0 | development | 80.3 % (2350/2928) | 49.1 % (643/1309) | 54.4 % (712/1309) | 9.0 | 40.0 % (1171/2928) | 64.9 % (1900/2928) |
| 0.0 | internal_held_out | 92.5 % (74/80) | 31.2 % (25/80) | 46.2 % (37/80) | 10.0 | 11.2 % (9/80) | 73.8 % (59/80) |
| 2.0 | development | 83.8 % (2453/2928) | 53.9 % (705/1309) | 57.8 % (757/1309) | 9.0 | 40.0 % (1171/2928) | 67.1 % (1965/2928) |
| 2.0 | internal_held_out | 95.0 % (76/80) | 31.2 % (25/80) | 45.0 % (36/80) | 10.0 | 11.2 % (9/80) | 75.0 % (60/80) |
| 4.0 | development | 86.6 % (2536/2928) | 56.5 % (739/1309) | 60.0 % (786/1309) | 9.0 | 40.0 % (1171/2928) | 68.1 % (1993/2928) |
| 4.0 | internal_held_out | 96.2 % (77/80) | 31.2 % (25/80) | 45.0 % (36/80) | 10.0 | 11.2 % (9/80) | 75.0 % (60/80) |
| 6.0 | development | 89.0 % (2605/2928) | 57.7 % (755/1309) | 61.2 % (801/1309) | 9.0 | 40.0 % (1171/2928) | 69.0 % (2019/2928) |
| 6.0 | internal_held_out | 97.5 % (78/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 75.0 % (60/80) |
| 8.0 | development | 90.8 % (2660/2928) | 58.8 % (770/1309) | 62.0 % (812/1309) | 9.0 | 40.0 % (1171/2928) | 69.5 % (2035/2928) |
| 8.0 | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 76.2 % (61/80) |
| 10.0 | development | 89.5 % (2620/2928) | 59.7 % (782/1309) | 62.9 % (823/1309) | 9.0 | 40.0 % (1171/2928) | 69.9 % (2047/2928) |
| 10.0 | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 76.2 % (61/80) |
| 16.0 | development | 84.7 % (2480/2928) | 60.3 % (789/1309) | 63.3 % (828/1309) | 9.0 | 40.0 % (1171/2928) | 71.5 % (2093/2928) |
| 16.0 | internal_held_out | 96.2 % (77/80) | 30.0 % (24/80) | 42.5 % (34/80) | 10.0 | 11.2 % (9/80) | 76.2 % (61/80) |

The re-rank uses the stored AICc and parameter counts. The diffusion
protection forbids promoting a candidate with fewer diffusion elements
than the AICc leader, following the shipped rule.

---

<a id="doc-93"></a>
### 93. `evidence/v0.3/campaigns/thresholds/rmse_floor.md`

**Path:** `evidence/v0.3/campaigns/thresholds/rmse_floor.md`  
**Size:** 1473 bytes · **Lines:** 27 · **SHA-256:** `f9d8345a731a71e37109658427526544e7959d9f68421e752b28407f84c65de7`

# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 81.6 % (2388/2928) | 72.8 % (2133/2928) |
| 0.005 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.01 | development | 89.2 % (2613/2928) | 79.2 % (2319/2928) |
| 0.01 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.02 | development | 90.6 % (2653/2928) | 79.9 % (2339/2928) |
| 0.02 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.03 | development | 94.4 % (2763/2928) | 82.7 % (2421/2928) |
| 0.03 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.05 | development | 96.6 % (2828/2928) | 83.8 % (2453/2928) |
| 0.05 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.075 | development | 97.5 % (2854/2928) | 84.3 % (2469/2928) |
| 0.075 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.1 | development | 98.6 % (2887/2928) | 84.5 % (2474/2928) |
| 0.1 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.15 | development | 98.7 % (2891/2928) | 84.5 % (2474/2928) |
| 0.15 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.2 | development | 98.7 % (2891/2928) | 84.5 % (2474/2928) |
| 0.2 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.

---

<a id="doc-94"></a>
### 94. `evidence/v0.3/campaigns/top5_uncertainty_150/README.md`

**Path:** `evidence/v0.3/campaigns/top5_uncertainty_150/README.md`  
**Size:** 601 bytes · **Lines:** 15 · **SHA-256:** `d659e5b0116cc770d804ef86a9f41d1453a6df8c83b8defcd88a695f9077f11f`

# Top-5 per-model profile/bootstrap

**Campaign:** top5-per-model-uncertainty  
**Spectra:** 150; **models:** 750; **bootstrap:** 15000 requested; **profiles:** 6096 points.

| rank | models | with report | bootstrap success | profile finite |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 150 | 79.9 % | 98.3 % |
| 2 | 150 | 150 | 66.9 % | 99.1 % |
| 3 | 150 | 150 | 62.2 % | 96.0 % |
| 4 | 150 | 150 | 61.0 % | 98.4 % |
| 5 | 150 | 150 | 56.8 % | 97.7 % |

The per-model block is available behind `--top5-uncertainty` and is
not enabled by default. The production selector remains the AICc path.

---

<a id="doc-95"></a>
### 95. `evidence/v0.3/campaigns/v3_1_confirmation_r2_replay/README.md`

**Path:** `evidence/v0.3/campaigns/v3_1_confirmation_r2_replay/README.md`  
**Size:** 498 bytes · **Lines:** 24 · **SHA-256:** `a171e0fd501568d768ea268dc5c5403a6a467939996a6aa75c392a511c29e296`

# V3.1 prospective confirmation

**Sample:** 150  
**Answered:** 144 (96.0 %)  
**Labelled synthetic:** 10 (Top-5 is secondary: fewer than 20 labels)

| metric | value |
| --- | ---: |
| Top-1 truth | 5/10 |
| Top-3 truth | 9/10 |
| Top-5 truth | 9/10 |
| MRR | 0.667 |
| median train-only RMSE | 5.103e-03 |
| reason-code completeness | 100.0 % |
| `data_invalid` | 0 |
| `train_subset_insufficient` | 5 |

## Gates

- PASS: `coverage`
- PASS: `prediction`
- PASS: `reason_codes`

Overall: **GO**

---

<a id="doc-96"></a>
### 96. `evidence/v0.3/campaigns/v3_1_confirmation_replay/README.md`

**Path:** `evidence/v0.3/campaigns/v3_1_confirmation_replay/README.md`  
**Size:** 494 bytes · **Lines:** 24 · **SHA-256:** `4fbc20b28e0b463e1bd29f29728fba6aa0c9cb9e8f6f6e07b8ae903cead08230`

# V3.1 prospective confirmation

**Sample:** 150  
**Answered:** 145 (96.7 %)  
**Labelled synthetic:** 9 (Top-5 is secondary: fewer than 20 labels)

| metric | value |
| --- | ---: |
| Top-1 truth | 9/9 |
| Top-3 truth | 9/9 |
| Top-5 truth | 9/9 |
| MRR | 1.000 |
| median train-only RMSE | 4.884e-03 |
| reason-code completeness | 100.0 % |
| `data_invalid` | 0 |
| `train_subset_insufficient` | 5 |

## Gates

- PASS: `coverage`
- PASS: `prediction`
- PASS: `reason_codes`

Overall: **GO**

---

<a id="doc-97"></a>
### 97. `evidence/v0.3/campaigns/v3_1_final_test_replay/README.md`

**Path:** `evidence/v0.3/campaigns/v3_1_final_test_replay/README.md`  
**Size:** 445 bytes · **Lines:** 24 · **SHA-256:** `4e49cfa9b37102a48706735e764a7a56ec3e7f0fd3c6daabfc90a98b75a03e31`

# V3.1 internal final test

**Sample:** 100  
**Answered:** 96 (96.0 %)  
**Labelled synthetic:** 6

| metric | value |
| --- | ---: |
| Top-1 truth | 6/6 |
| Top-3 truth | 6/6 |
| Top-5 truth | 6/6 |
| MRR | 1.000 |
| median train-only RMSE | 6.143e-03 |
| reason-code completeness | 100.0 % |
| `data_invalid` | 0 |
| `train_subset_insufficient` | 4 |

## Gates

- PASS: `coverage`
- PASS: `prediction`
- PASS: `reason_codes`

Overall: **GO**

---

<a id="doc-98"></a>
### 98. `evidence/v0.3/campaigns/v3_confirmation/README.md`

**Path:** `evidence/v0.3/campaigns/v3_confirmation/README.md`  
**Size:** 830 bytes · **Lines:** 38 · **SHA-256:** `5361151206d6a9f446ede3ec86a97816d49172ad2800fddaa678847aadef47ca`

# V3 internal confirmation (150 spectra)

**Sample:** 150  
**Answered:** 146 (97.3 %)  
**Labelled synthetic:** 20

| metric | value |
| --- | ---: |
| Top-1 truth | 17/20 |
| Top-3 truth | 19/20 |
| Top-5 truth | 19/20 |
| MRR | 0.900 |
| design Top-5 rate | 87.8 % |
| median test RMSE | 4.695e-03 |
| reason-code completeness | 100.0 % |
| median duration | 2702 ms |

## Gates

- PASS: `coverage`
- PASS: `top5_recall`
- PASS: `prediction`
- PASS: `reason_codes`

Overall: **PASS**

## States

| state | spectra |
| --- | ---: |
| `parameters_not_identifiable` | 25 |
| `prediction_unstable` | 49 |
| `predictively_equivalent` | 10 |
| `topology_dependent` | 62 |
| `train_subset_insufficient` | 4 |

No threshold is selected on this set. Failures stay in the
denominator. The final test is separate and must be opened once.

---

<a id="doc-99"></a>
### 99. `evidence/v0.3/campaigns/weighting/summary.md`

**Path:** `evidence/v0.3/campaigns/weighting/summary.md`  
**Size:** 711 bytes · **Lines:** 25 · **SHA-256:** `2924dedd56e63fb9e63caf607350471305b215f1265bdfe17ff203cfbc3d1c63`

# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 13/30
- same class: 15/30
- median relative RMSE shift (unit − modulus): 0.034647520017522374
- median AICc shift: -169.84284004288753
- CPR modulus: 10/20
- CPR unit: 9/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 8 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 5 |
| Valid->Qualified | 5 |
| Valid->Valid | 10 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.

---

<a id="doc-100"></a>
### 100. `models/README.md`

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

<a id="doc-101"></a>
### 101. `paper/FINAL_NUMBERS.md`

**Path:** `paper/FINAL_NUMBERS.md`  
**Size:** 15744 bytes · **Lines:** 247 · **SHA-256:** `eb5d0644ce183f766b67694e425eecfa73f45cea11f4240679b284ad56a57b45`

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
| R-DEV-COVERAGE | Development coverage | 98.7 % (2 931/2 969); 95 % CI 98.2–99.1 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 97.8 % (2 905/2 969); 95 % CI 97.3–98.3 |
| R-DEV-CPR | Development certified positive relation | 84.5 % (2 477/2 931); 95 % CI 83.2–85.8 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 14.2 % (417/2 931); 95 % CI 13.0–15.5 |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 98.8 % (79/80); 95 % CI 93.3–99.8 |
| R-HELD-CPR | Held-out certified positive relation | 32.5 % (26/80); 95 % CI 23.2–43.4 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 66.2 % (53/80); 95 % CI 55.4–75.7 |
| R-EXT-COVERAGE | External unlabeled coverage | 98.4 % (626/636); 95 % CI 97.1–99.1 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 41.2 % (1 208/2 931); 95 % CI 39.4–43.0 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 53.8 % (43/80); 95 % CI 42.9–64.3 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 58.1 % (364/626); 95 % CI 54.2–62.0 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 44.4 % (1 615/3 637); 95 % CI 42.8–46.0 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 39.0 % (39/100); 95 % CI 30.0–48.8 |
| R-SEED-CANONICAL | Seed-stable canonical topology | 49.0 % (49/100); 95 % CI 39.4–58.7 |
| R-SEED-CLASS | Seed-stable class | 50.0 % (50/100); 95 % CI 40.4–59.6 |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 13.0 % (13/100); 95 % CI 7.8–21.0 |
| R-ALIAS-ONLY | Alias-only stability transitions | 10 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 18 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 127 |
| R-QUADRANT-SS | Stable topology and stable parameters | 39 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 0 |
| R-QUADRANT-US | Unstable topology and stable parameters | 57 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 4 |

## Critical 100 × 20 battery stress test

| ID | quantity | value |
| --- | --- | --- |
| R-STAB-20-TOP1 | Critical 100x20 production Top-1 stable | 47/100 |
| R-STAB-20-RAW-TOP5 | Critical 100x20 raw Top-5 stable | 17/100 |
| R-STAB-20-PROD-TOP5 | Critical 100x20 production Top-5 stable | 17/100 |
| R-STAB-20-JACCARD-RAW | Critical 100x20 median raw Top-5 Jaccard | 0.774 |
| R-STAB-20-JACCARD-PROD | Critical 100x20 median production Top-5 Jaccard | 0.761 |
| R-STAB-20-ENTROPY | Critical 100x20 median seed entropy | 0.199 |
| R-STAB-20-MODAL | Critical 100x20 median modal frequency | 0.95 |

## Design and replication stability (11 seeds)

| ID | quantity | value |
| --- | --- | --- |
| R-DESIGN-300-CANONICAL | 300x11 design canonical Top-1 stable | 52.7 % (158/300); 95 % CI 47.0–58.2 |
| R-DESIGN-300-TOP5 | 300x11 design raw Top-5 stable | 23.7 % (71/300); 95 % CI 19.2–28.8 |
| R-DESIGN-300-JACCARD | 300x11 design median Top-5 Jaccard | 0.667 |
| R-REPLICATION-150-CANONICAL | 150x11 replication canonical Top-1 stable | 46.7 % (70/150); 95 % CI 38.9–54.6 |
| R-REPLICATION-150-TOP5 | 150x11 replication raw Top-5 stable | 19.3 % (29/150); 95 % CI 13.8–26.4 |
| R-REPLICATION-150-JACCARD | 150x11 replication median Top-5 Jaccard | 0.667 |

## Full corpus descriptive pass

Descriptive `quick` pass over all 142,691 spectra. Not used by the
confirmation or final-test primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-CORPUS-SPECTRA | Full-corpus descriptive pass: spectra | 142 691 |
| R-CORPUS-ANSWERED | Full-corpus descriptive pass: answered | 132 763 |
| R-CORPUS-ABSTAINED | Full-corpus descriptive pass: abstained | 6.96 % (9 928/142 691); 95 % CI 6.8–7.1 |
| R-CORPUS-VALID | Full-corpus descriptive pass: Valid | 66 941 |
| R-CORPUS-QUALIFIED | Full-corpus descriptive pass: Qualified | 65 822 |
| R-CORPUS-REJECTED | Full-corpus descriptive pass: Rejected | 9 928 |
| R-CORPUS-REAL-ABSTAINED | Full-corpus descriptive pass: real abstained | 16.52 % (9 612/58 179); 95 % CI 16.2–16.8 |
| R-CORPUS-SYNTHETIC-ABSTAINED | Full-corpus descriptive pass: synthetic abstained | 0.37 % (316/84 512); 95 % CI 0.3–0.4 |
| R-CORPUS-KK-FAIL | Full-corpus descriptive pass: Lin-KK failures | 5.31 % (7 570/142 691); 95 % CI 5.2–5.4 |
| R-CORPUS-ERRORS | Full-corpus descriptive pass: errors | 0 |


## Identifiability (raw AICc Top-5)

| ID | quantity | value |
| --- | --- | --- |
| R-IDENT-SPECTRA | Spectra in the per-model campaign | 150 |
| R-IDENT-MODELS | Models in the per-model campaign | 750 |
| R-IDENT-PARAMS | Parameters in the per-model campaign | 6 214 |
| R-IDENT-STABLE | Within-model stable parameters | 2 813 |
| R-IDENT-TOPOLOGY | Topology-dependent parameters | 2 061 |
| R-IDENT-BOUND | Bound-limited parameters | 310 |
| R-IDENT-NONID | Not-identifiable parameters | 1 030 |
| R-IDENT-BOOTSTRAP | Bootstrap success | 64.5 % (9 669/15 000); 95 % CI 63.7–65.2 |
| R-IDENT-PROFILES | Finite profile likelihoods | 98.5 % (6 121/6 214); 95 % CI 98.2–98.8 |
| R-IDENT-TOPO-SPECTRA | Spectra with at least one topology-dependent parameter | 139/150 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 4.61e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 79.2 % (19/24); 95 % CI 59.5–90.8 |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 1.24e-3 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.44e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 2.28e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 95.8 % (23/24); 95 % CI 79.8–99.3 |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24); 95 % CI 74.2–97.7 |
| R-FH-PROD-EVALUATED | Frequency holdout production evaluated | 198/216 |
| R-FH-AICC-EVALUATED | Frequency holdout AICc-winner evaluated | 216/216 |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 2.36e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 3.41e-3 |

## Evaluation history

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First re-evaluation set coverage | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-FIRST-RMSE | First re-evaluation set median held-out relative RMSE (train-only fit) | 4.70e-3 |
| R-FIRST-TOP5 | First re-evaluation set Top-5 truth on the labelled subset | 95.0 % (19/20); 95 % CI 76.4–99.1 |
| R-CORR1-COVERAGE | Re-evaluation set A confirmation coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR1-RMSE | Re-evaluation set A median held-out relative RMSE (train-only fit) | 4.88e-3 |
| R-CORR1-TRAIN | Re-evaluation set A train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-CORR2-COVERAGE | Re-evaluation set B confirmation coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR2-RMSE | Re-evaluation set B median held-out relative RMSE (train-only fit) | 5.24e-3 |
| R-CORR2-TOP1 | Re-evaluation set B Top-1 truth | 50.0 % (5/10); 95 % CI 23.7–76.3 |
| R-CORR2-TOP5 | Re-evaluation set B Top-5 truth | 90.0 % (9/10); 95 % CI 59.6–98.2 |
| R-CORR2-MRR | Re-evaluation set B mean reciprocal rank | 0.667 |
| R-CORR2-TRAIN | Re-evaluation set B train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-FINAL-COVERAGE | Re-evaluation set C coverage | 96.0 % (96/100); 95 % CI 90.2–98.4 |
| R-FINAL-RMSE | Re-evaluation set C median held-out relative RMSE (train-only fit) | 6.14e-3 |
| R-FINAL-TOP5 | Re-evaluation set C Top-5 truth | 100.0 % (6/6); 95 % CI 61.0–100.0 |
| R-FINAL-TRAIN | Re-evaluation set C train-subset-insufficient spectra | 4.0 % (4/100); 95 % CI 1.6–9.8 |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 47.5 % (38/80); 95 % CI 36.9–58.3 |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 83.8 % (2 488/2 969); 95 % CI 82.4–85.1 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 0.1 % (4/2 931); 95 % CI 0.1–0.4 |
| R-PARSIMONY-CANONICAL-ON | Development canonical agreement with diffusion protection | 58.5 % (767/1 310); 95 % CI 55.9–61.2 |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 60.6 % (794/1 310); 95 % CI 57.9–63.2 |
| R-PARSIMONY-CLASS-ON | Development class agreement with diffusion protection | 61.8 % (809/1 310); 95 % CI 59.1–64.3 |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 63.8 % (836/1 310); 95 % CI 61.2–66.4 |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 40.2 % (1 177/2 931); 95 % CI 38.4–41.9 |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 42.1 % (1 233/2 931); 95 % CI 40.3–43.9 |

## External controls

| ID | quantity | value |
| --- | --- | --- |
| R-AUTOEIS-SAME-RMSE | AutoEIS same-topology median RMSE | 5.59e-3 |
| R-AUTOEIS-SAME-ORACLE | Workspace oracle same-topology median RMSE | 5.45e-3 |
| R-AUTOEIS-NATIVE-TOP1 | AutoEIS native canonical top-1 | 16.7 % (1/6) |
| R-AUTOEIS-NATIVE-CLASS | AutoEIS native class top-1 | 33.3 % (2/6) |
| R-IMP-RSS-OURS | impedance.py control: workspace median relative RSS | 3.111e-5 |
| R-EQ-SUCCESS | Equation-equivalence successful vectors | 100.0 % (160/160) |
| R-EQ-MAX | Maximum relative complex error against pyimpspec | 1.53e-15 |
| R-PYIMPSPEC-COVERAGE | pyimpspec same-topology coverage | 100.0 % (480/480) |
| R-PYIMPSPEC-RMSE | pyimpspec same-topology median relative RMSE | 5.69e-3 |
| R-PYIMPSPEC-RSS | pyimpspec same-topology median relative RSS | 3.23e-5 |
| R-PYIMPSPEC-PARAM | pyimpspec same-topology median parameter recovery | 5.92e-4 |
| R-HARMONIZED-147-TOP1 | Harmonized 147 top-1 agreement | 42.2 % (62/147); 95 % CI 34.5–50.3 |
| R-HARMONIZED-147-ENGINE | Harmonized 147 workspace truth | 23.1 % (34/147); 95 % CI 17.0–30.6 |
| R-HARMONIZED-147-AUTOEIS | Harmonized 147 AutoEIS truth | 38.1 % (56/147); 95 % CI 30.6–46.2 |
| R-NATIVE-147-ENGINE | Native 147 workspace answered | 100.0 % (147/147); 95 % CI 97.5–100.0 |
| R-NATIVE-147-AUTOEIS | Native 147 AutoEIS answered | 74.1 % (109/147) |
| R-NATIVE-147-ENGINE-TRUTH | Native 147 workspace canonical truth | 85.7 % (126/147); 95 % CI 79.1–90.5 |
| R-NATIVE-147-AUTOEIS-TRUTH | Native 147 AutoEIS canonical truth | 7.5 % (11/147) |
| R-EQUALCPU-14-ENGINE | Equal-CPU 14 workspace answered | 100.0 % (14/14); 95 % CI 78.5–100.0 |
| R-EQUALCPU-14-AUTOEIS | Equal-CPU 14 AutoEIS answered | 0.0 % (0/14); 95 % CI 0.0–21.5 |

## Certification 2 × 2 (answered spectra)

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 282 | 345 | 126 | 178 |
| held-out | 4 | 38 | 8 | 30 |

The development cells sum to 2 931; the held-out cells sum to 80. The
38 development abstentions are `unknown` and are outside the table.

## Audit suites

| suite | result |
| --- | --- |
| `make check` (tokens, tables, references, schemas, checksums) | pass |
| `make smoke` (three-spectrum capsule) | 3/3 pass |
| `cargo test --workspace` | 415 passed, 0 failed |
| `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| `scripts/evaluation/audit.py` (full evaluation layer) | 22/22 in the working archive |
| `scripts/evaluation/audit_consistency.py` (Group 2) | 21/21 in the working archive |


## Prospective test, consensus axis and harmonised ablation

| ID | quantity | value |
| --- | --- | --- |
| R-PROSP-COVERAGE | First prospective sample coverage, earlier build | 70.0 % (70/100); 95 % CI 60.4–78.1 |
| R-PROSP-RMSE | First prospective sample median held-out relative RMSE, earlier build | 9.35e-3 |
| R-PROSP2-COVERAGE | Prospective sealed test coverage | 72.0 % (72/100); 95 % CI 62.5–79.9 |
| R-PROSP2-RMSE | Prospective sealed test median held-out relative RMSE | 6.67e-3 |
| R-PROSP-REPLAY-COVERAGE | First prospective sample, final-engine replay coverage | 69.0 % (69/100); 95 % CI 59.4–77.2 |
| R-PROSP-REPLAY-RMSE | First prospective sample, final-engine replay median held-out relative RMSE | 8.11e-3 |
| R-HARMONIZED-147-AICC | Harmonised set: EIS-Infer truth under the AICc rule | 78.2 % (115/147); 95 % CI 70.9–84.1 |
| R-CONSENSUS-STABLE | Critical 100x20 consensus axis: StableSelection | 42/100 |
| R-CONSENSUS-AMBIGUOUS | Critical 100x20 consensus axis: AmbiguousSelection | 46/100 |
| R-CONSENSUS-NONE | Critical 100x20 consensus axis: NoConsensus | 12/100 |

## Other registry values

Registry values not listed in the sections above, so that every registry row has an index entry.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-EXACT | Development exact label agreement | 53.8 % (705/1 310); 95 % CI 51.1–56.5 |
| R-DEV-CLASS | Development class agreement | 63.7 % (834/1 310); 95 % CI 61.0–66.2 |
| R-DEV-RESPONSE | Development response equivalence | 50.5 % (1 481/2 931); 95 % CI 48.7–52.3 |
| R-DEV-DOMINANCE | Development certified dominance | 34.0 % (996/2 931); 95 % CI 32.3–35.7 |
| R-HELD-RESPONSE | Held-out response equivalence | 30.0 % (24/80); 95 % CI 21.1–40.8 |
| R-HELD-DOMINANCE | Held-out certified dominance | 2.5 % (2/80); 95 % CI 0.7–8.7 |
| R-AUTOEIS-NATIVE-RMSE | AutoEIS native median relative RMSE | 3.46e-2 |
| R-AUTOEIS-NATIVE-SECONDS | AutoEIS native median seconds | 61.7 s |
| R-AUTOEIS-DEFAULT-RMSE | AutoEIS default-hyperparameter check relative RMSE | 5.49e-3 |
| R-AUTOEIS-SAME-PARAM | AutoEIS same-topology median parameter recovery | 3.84e-3 |
| R-FH-RANDOM-RMSE | Frequency holdout random-split RMSE range | 1.16e-3–2.40e-3 |
| R-FROZEN500-CANONICAL | frozen500 canonical label agreement | 86.9 % (445/512); 95 % CI 83.7–89.6 |
| R-CAUSE-STABLE | Seed pairs classified stable (100 x 20) | 76.5 % (14 535/19 000); 95 % CI 75.9–77.1 |
| R-CAUSE-AICC | Seed pairs with an AICc-order change (100 x 20) | 0.4 % (78/19 000); 95 % CI 0.3–0.5 |
| R-CAUSE-CANDIDATE | Seed pairs with a candidate-set change (100 x 20) | 23.0 % (4 368/19 000); 95 % CI 22.4–23.6 |
| R-DRT-TOP5-DEFAULT | DRT ablation: Top-5 truth recall with DRT | 75.0 % (228/304); 95 % CI 69.8–79.5 |
| R-DRT-TOP5-NODRT | DRT ablation: Top-5 truth recall without DRT | 65.8 % (200/304); 95 % CI 60.3–70.9 |
| R-DRT-TOP1-DEFAULT | DRT ablation: Top-1 truth with DRT | 73.0 % (222/304); 95 % CI 67.8–77.7 |
| R-DRT-TOP1-NODRT | DRT ablation: Top-1 truth without DRT | 64.1 % (195/304); 95 % CI 58.6–69.3 |

---

<a id="doc-102"></a>
### 102. `paper/MANUSCRIPT.md`

**Path:** `paper/MANUSCRIPT.md`  
**Size:** 52043 bytes · **Lines:** 329 · **SHA-256:** `40025c146981d110a1498934769c14a9bc29bc372ff17bdabb683b68991aeb45`

# Topological instability, predictive disagreement and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra is usually reported as one fitted circuit. We show that, in one automated engine, this answer often depends on the search, the candidate library and the ranking rule, and we propose an auditable multimodel report instead. For each spectrum the report gives the five best-ranked circuits (Top-5), their stability across random starts (seeds), their disagreement on held-out frequencies and a diagnostic identifiability state for every parameter, with a reason code for every abstention.

Fitting agrees with independent implementations; selection does not stabilise. In 100 battery spectra fitted with 20 seeds, the top-ranked circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra and the five-model set for {{R-STAB-20-RAW-TOP5}}; almost every change came from candidate discovery, so the instability belongs to the search as much as to the data. Stable selections often had non-identifiable parameters. Two re-evaluation sets, used to choose the final configuration, were answered at {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}}. A prospective sealed test of 100 spectra from 19 unpartitioned banks answered {{R-PROSP2-COVERAGE}}, falsifying the transfer of the coverage threshold; most failures were reasoned abstentions, not forced selections. A single circuit and parameter vector is therefore not an auditable inference.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit modelling; model selection; identifiability; reproducibility; multimodel reporting.

---

## 1. Introduction

### 1.1 One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and instrumental artefacts. The usual interpretation fits an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis]. The circuit is not unique [@boukamp1986]. Different circuits can describe the same band within the noise, and a better fit is not, by itself, evidence for a better mechanism.

The useful question is therefore not only "which circuit fits best?" but "what can this measurement support, and what can it not?" A single circuit hides the candidates that were considered, the rule used to rank them, the starting points, and the predictions of the alternatives.

### 1.2 Why a top-1 answer is not enough

Automated analysis must solve a non-convex fitting problem with many local minima. The answer can change with the starting point, with the candidate library (which determines what can be found at all), with the ranking rule, and with the quality-control decision that removes points before fitting. A top-1 output collapses all of these choices into one circuit. It does not tell the reader whether the answer is stable or lucky.

Three questions are routinely mixed up. They are separated here:

- **Topological instability:** whether the selected circuit structure survives a change of starting points or of candidates.
- **Predictive disagreement:** whether the competing circuits predict different responses on frequencies they were not fitted to.
- **Parameter identifiability:** whether the parameters of one circuit can be determined from the data, and whether their interpretation survives a change of circuit.

A report that does not separate them cannot say whether a change of circuit matters.

### 1.3 What existing tools do

Existing tools fit circuits well and, in some cases, generate candidates automatically: `impedance.py` implements the complex nonlinear least-squares (CNLS) fit [@murbach2020], `pyimpspec` provides an independent implementation of the standard elements [@yrjana2022pyimpspec], and AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. Here they serve as controls of the fitting, not as competitors in a ranking.

### 1.4 Thesis and contributions

The thesis of this paper is that automated equivalent-circuit selection should be reported as a multimodel inference conditioned on the library, the optimisation and the measured band, not as the identification of one mechanism. The individual tools are established; the contribution is how they are combined and reported (Table 1), and the evidence that the combination is needed:

1. **Fitting and selection are tested separately.** Independent implementations agree on the fits (Section 3.1); the selection is then shown to depend on the seed, the library and the ranking rule (Sections 3.3 and 3.4).
2. **Instability is classified, not averaged.** Every change of answer between seeds is assigned a cause, so instability is reported as a mechanism (Section 3.3).
3. **Prediction is compared on held-out frequencies.** The Top-5 circuits are compared where they were not fitted; the result is a disagreement, not a calibrated interval (Section 3.5).
4. **Parameters are read inside their circuit.** Within-model identifiability and cross-model interpretation are reported apart (Sections 3.6 and 3.7).
5. **Abstentions carry reasons, and transfer is tested prospectively.** A sealed test on banks outside every partition measures where the coverage claim stops (Section 3.8).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | AICc under a stated error model; the AICc support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a prospective test of coverage |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism. The instability is measured with one engine; whether other automated tools show the same instability across seeds has not been tested.

### 1.5 Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions (Section 2.4); it is an internal check, not a physical validation. The **decision state** is the one-word verdict for a spectrum (Table 3). Figure 1A shows the data scopes of the pipeline and Figure 1B the decision states.

[[FIG01]]

---

## 2. Methods

**Software.** The results come from the final build of the engine, the version released with the paper (repository commit `64f47e0`, binary SHA-256 `24fb7709…`; Data and code availability), with four stated exceptions: Figure 2 and the harmonised ranking track (Section 3.4) come from the stored reports of the preceding build (3 November 2026); the equation-equivalence and same-topology controls with `pyimpspec` and `impedance.py` come from the first release, because they evaluate fixed circuits; the negative decisions (Supporting Information, S19) and the first prospective sample (Section 2.8) were run on earlier builds. The binary hash identifies the build; two evidence files also carry the engine commit of the earlier evaluation harness (`528d583`), which is not the commit of the final build. Later commits only expose settings as command-line options with unchanged defaults.

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Development banks were used to build and check the method. The internal held-out front is a leave-family-out bank that is not fitted during development, but its results were consulted while candidate generation and the decision cascade were developed (Section 2.8), so it is development-exposed. External unlabelled banks have no circuit truth; 32 of their spectra belong to the spectra used to tune the final engine. `frozen500` is synthetic and carries the generating circuit.

Two further banks are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 311 of the 499 answered development spectra and 60 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these banks are results on synthetic data, and on a spectrum without noise the AICc ranking is set by the numerical precision of the fit rather than by its error model (Section 2.5). Table 2 therefore separates measured, synthetic and noise-free spectra.

Four frozen re-evaluation sets were kept apart from method development but opened during it, and a prospective set was drawn from banks that no partition used (Section 2.8). The spectra of the first of them also serve the descriptive identifiability campaign (Section 3.6).

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out front, development-exposed | prediction and reference agreement |
| external unlabelled | 636 measured | no circuit truth; 32 spectra in the tuning set | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| first re-evaluation set | 150 | frozen, opened in development | identifiability campaign; Supporting Information |
| re-evaluation set A | 150 | frozen, opened in development | Supporting Information |
| re-evaluation set B | 150 | frozen, opened in development | coverage and prediction |
| re-evaluation set C | 100 | frozen, opened in development | coverage and prediction |
| prospective sealed test | 100 | 19 banks outside every partition (an earlier sample informed the Lin-KK rule); pushed before the run | prospective coverage and prediction |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes (always including a charge-transfer arc in series with a Warburg or a Gerischer element, `R0-p(R1,CPE1)-W1` and `R0-p(R1,CPE1)-G1`, and the two-arc circuit with a finite-length Warburg tail, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`) and a structural enumeration. When at least two of the lowest-frequency fifth of the points are inductive (above 1 % of the largest capacitive $|Z''|$), two adsorption-loop circuits are added. An optional machine-learning proposal can add candidates but never remove them. The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before the split, so that deliberately held-out frequencies are not mistaken for acquisition gaps (points, span, density, duplicates, acquisition gaps, outliers, noise, continuity, drift, saturation and sign mix) as a descriptive penalty score, not a probability. A spectrum below the usability threshold is `DataInvalid` before any fit. The Lin-KK test [@boukamp1995; @schonleber2014] is also evaluated on the full ingested spectrum, and its failure yields `DataInvalid`. A Wald–Wolfowitz runs test on the signs of the Lin-KK residuals separates structure from noise: when the signs are consistent with random noise ($z > -1.96$), a residual above the pass limit gives a conditional pass instead of a failure, because it reflects the noise level rather than a Kramers–Kronig violation.

Training sufficiency is computed after the deterministic split, on the training indices only. A subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. Fewer than four training points per fitted parameter is only a warning, because parameter reliability is the job of the identifiability layer.

### 2.4 Fitting, certification and ranking

Each candidate is fitted by Levenberg–Marquardt multistart (1,024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is an internal acceptance check against these explicit conditions, not a physical validation; the 0.1 limit is a permissive absolute gate, and the results that depend on it are reported over a range of limits (Supporting Information, S7). A stalled run is uncertified, not failed.

Candidates are ranked by the corrected Akaike information criterion with two real observations per frequency [@akaike1974; @hurvich1989; @burnham2002]:

$$
AIC_c = n \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N .
\tag{2}
$$

The **raw Top-5** is the AICc order after certification and removal of duplicates. The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop: a model with fewer diffusion elements is promoted only when it reproduces the larger model within twice that model's relative RMSE at every frequency. The **production Top-5** applies this window and is reported beside the raw one. The AICc support set (certified candidates within ΔAICc 8 of the best) is descriptive and assigns no probability.

Two steps refine the pool after the library is fitted (Supporting Information, S20). A **neighbourhood search** fits the circuits one edit away from the best models (swapping related elements, removing an element or an arc, or adding a series inductance or a Warburg tail) and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2; neighbours and nesting refits are warm-started, with 256 random starts beside the warm start instead of 1,024. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$: every model is refitted from the embedding of its best submodel, so a violation, which proves a missed optimum, is repaired or reported.

### 2.5 What the ranking assumes

With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model: at each frequency the real and imaginary residuals are independent, zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Profiling out that scale gives the $n \ln(RSS/n)$ term of equation (2), with $n = 2N$ real observations. Three assumptions are therefore built into every ΔAICc: proportional noise, independence between the real and imaginary parts, and independence across frequencies. Measured spectra violate the last one when drift or correlated noise is present, which inflates the effective sample size and makes AICc favour larger circuits. Spectra without noise violate the error model entirely: when the residual approaches the numerical precision of the fit, $\ln(RSS/n)$, and with it every ΔAICc, is set by how far the optimiser converged, not by the data, so rankings on the BatteryDEV banks are not evidence for the error model. The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to the error model is measured directly: changing to unit weighting changes the Top-1 for 17 of 30 spectra (Supporting Information, S10), and ranking the same fits by minimum RMSE instead of AICc changes the truth rate from 34 to 115 of 147 (Section 3.4).

### 2.6 Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1,024 starts and its own random stream, aggregated by canonical topology. The critical 20-seed campaign runs in the engine's quick mode: 1,024 starts per candidate, but a library budget of four base candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. Every change of answer between two seeds is classified as an **AICc-order change** (the same candidates, reordered), a **candidate-set change** or an alias. Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (Supporting Information, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. It is a spread, not a calibrated interval. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$, with $\Delta Z$ the spread of the real and imaginary parts combined, so a small absolute disagreement near a zero crossing of one component is not read as instability.

Parameters are diagnosed on two separate layers. Within one circuit, practical identifiability is screened by the weighted Jacobian rank, the relative covariance, the profile likelihood and the bootstrap [@raue2009; @efron1979], giving `within_model_stable`, `bound_limited` or `not_identifiable`. For the decision, every certified model within ΔAICc 8 of the best (at most five) also receives a profile-likelihood check: each parameter is fixed at half and at twice its value and the others are refitted; the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two. Across circuits, `topology_dependent` flags a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. That is an interpretational flag, not an identifiability state: the positional name is a label, so two such parameters may not describe the same electrochemical process, and the flag is conservative. Both layers are diagnostic screening states; they are not calibrated against a ground truth of identifiability (Supporting Information, S8). Parameters are never averaged across circuits.

### 2.7 External controls

Three controls separate fitting from selection: equation equivalence (the same element equations evaluated by an independent implementation), same-topology fitting (the same circuit and data fitted by each tool) and harmonised ranking (the same candidates and starting point ranked by one rule). A native-workflow comparison and an equal-CPU subset, in which each tool uses its own candidates and budget, test operational compatibility rather than performance and are reported in the Supporting Information (S12). A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

### 2.8 Re-evaluation sets and the prospective test

Four sets were frozen before the final engine existed: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their GO gates are fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design median, $5.93 \times 10^{-3}$), and a reason code on at least 99 % of the answers. All four were opened while the engine was developed, earlier configurations failed the gates on the first set and on set A, and 23 of their spectra (1, 6, 9 and 7 in the first set and in sets A, B and C) belong to the 172 development spectra used to tune the final engine (108 of them synthetic or noise-free). Their exposure goes beyond those spectra. Two rules of the decision cascade were changed after their effect on these sets was seen: the prediction spread was normalised by $|Z|$ after it was found that the per-component ratio, which diverges where the imaginary part crosses zero, produced most of the `PredictionUnstable` states of the re-evaluation runs (137 of 141), and the topology-dependence check was restricted to the AICc support set. The final configuration was then chosen among four variants of the engine by comparing their states, coverage and stability on sets B and C, the internal held-out front, the critical stability sample and the synthetic banks (`paper/evidence/engine_comparison.json`). The chosen variant had the highest coverage on set B (145 of 150, against 141 and 144) and the most stable Top-1 on the critical sample (47 of 100, against 42 and 46), and it raised `Resolved` on the held-out front from 24 to 50 of 80. They are therefore called re-evaluation sets: their values are development estimates of the final engine, not confirmations. They are reported with and without the 23 tuning spectra (Supporting Information, S17), which removes the direct tuning exposure but not the selection of the configuration. Sets B and C are the reported endpoints.

The prospective sealed test is the only prospective evaluation. Its pool is the 23 banks of the public corpus [@gonzalez2026corpus] that no partition of this work used, all described as measurements by their sources (one of them, `cavallaro-pathogens`, turned out to contain model-generated curves; Section 3.8); banks that share a source with a used bank were excluded. A first sample of 100 spectra from this pool was frozen and opened once with an earlier build of the engine, so with the final engine it is a replay, not a prospective result (Supporting Information, S17). The prospective test proper draws 100 further spectra from the same pool without the spectra of the first sample, with a fixed pseudorandom seed (the integer 73421905, not a date), in proportion to the square root of the bank size and with at least two spectra per bank; four banks with fewer than two remaining spectra drop out, leaving 19. The sample, the SHA-256 of every spectrum and of the engine binary, and the gates of the re-evaluation sets were committed and pushed to the public repository on 5 November 2026 at 00:06 UTC (commit `76a954c`; the push is recorded in the repository's activity log), and the set was opened once, at 00:11 UTC, with the configuration of the re-evaluation sets. These banks carry no circuit labels, so only coverage, held-out error and reason codes are evaluated.

The pool is not untouched. After the first sample was opened, its Lin-KK failures were analysed on the full spectra, and the engine's Lin-KK was then changed to judge the full spectrum with a runs test (Section 2.3). That change produces 16 of the 28 abstentions of the prospective test. The second sample shares no spectrum with the first, but it shares its banks, so it tests transfer to spectra the engine has not seen, from banks that informed one of its rules.

### 2.9 Report status and decision states

Every report carries two verdicts. The graduated **status** is operational: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (the fit captures the spectrum but carries explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum is answered unless its status is `Rejected` or its training subset is structurally insufficient, and coverage counts answered spectra.

The **decision state** says why a single circuit can or cannot be trusted, on two independent axes (Figure 1B, Table 3). The validity axis applies to every run: eight checks run in a fixed order, the first that holds sets the state, and a spectrum that passes all eight is `Resolved`. The consensus axis needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. The engine's own aggregate rule also requires every model of the aggregated Top-5 to share one structural class, which no spectrum of the critical sample meets because competing circuits differ in structure by construction; the consensus axis uses the class of the modal circuit instead.

**Table 3. Decision states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | the full spectrum fails quality control or the Lin-KK test |
| validity | 2 | `TrainSubsetInsufficient` | the training part of the split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, or the best fit is above the absolute limit |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the Top-5 spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model is not identifiable |
| validity | 7 | `TopologyDependent` | among the circuits within ΔAICc 8 of the best, some identify their parameters and others do not |
| validity | 8 | `PredictivelyEquivalent` | the Top-5 spans several structural classes (or the modal Top-1 is below 80 %) and its held-out spread is within the limit |
| validity | – | `Resolved` | the spectrum passes all eight checks (the engine reports it under its consensus label) |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

The first seven validity states are reasons not to trust a single circuit. Because competing circuits nearly always differ in structural class, a split run that reaches the eighth check usually stops at `PredictivelyEquivalent`. The engine has no separate `Resolved` label: a run that passes all eight checks is reported with the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which this paper calls `Resolved`. A single-seed run has no consensus state in the sense of the consensus axis.

---

## 3. Results

Table 4 gives the headline outcomes; the subsections follow the argument of the paper, from the fitting to the transfer of the coverage claim.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Seed pairs with a candidate-set change / an AICc-order change | {{R-CAUSE-CANDIDATE}} / {{R-CAUSE-AICC}} |
| Harmonised truth: minimum-RMSE rule / AICc rule, same fits | {{R-HARMONIZED-147-ENGINE}} / {{R-HARMONIZED-147-AICC}} |
| Parameter states (within-model stable / topology-dependent / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Re-evaluation sets B and C, coverage | {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} |
| Prospective sealed test, coverage / median held-out RMSE | {{R-PROSP2-COVERAGE}} / {{R-PROSP2-RMSE}} |

### 3.1 Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$ (Table 5). With the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21. These controls support the fitting implementation; they say nothing about selection.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_1-c045-s019`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (Supporting Information, S14); the report comes from the build that preceded the final one (Section 2). The three best circuits, `L0-R0-p(R1,CPE1)-p(R2,C1)-Wo1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $8.64 \times 10^{-4}$, $8.64 \times 10^{-4}$ and $1.53 \times 10^{-3}$); the first two are the same response, because CPE2 fits with an exponent of 1. Beyond the band, the Warburg variant departs from the finite-diffusion circuits by up to 2.9 % in |Z| at 0.02 Hz, an extrapolation that the in-band data cannot arbitrate. Of the primary model's parameters, five are within-model stable, two (CPE1.Q and R2) take different values in competing circuits, and both finite-Warburg parameters are not identifiable. The report is `Qualified`: the topology is kept and its parameter values are flagged.

[[FIGCASE]]

### 3.3 The selected circuit is not stable across seeds

The critical campaign fits 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) with 20 seeds of 1,024 starts per candidate, in quick mode (Section 2.6); it is a stress test, not a population estimate. The production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the production Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats; Figure 3). On a design sample of 300 spectra from 15 banks with 11 seeds, the canonical Top-1 is stable for {{R-DESIGN-300-CANONICAL}} and the raw Top-5 for {{R-DESIGN-300-TOP5}}; a replication sample of 150 gives {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}. The samples are not pooled.

All 19,000 seed pairs of the critical campaign are classified by cause: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} change their candidate set and only {{R-CAUSE-AICC}} reorder an unchanged set, because nested circuits are fitted consistently (Section 2.4). The instability measured here is therefore mainly an instability of the search: with a fixed set of candidates, the AICc order changes in 0.4 % of the pairs, and almost every change comes from candidates, often neighbours, that one seed finds and another does not. It shows that one run of this engine does not see every competitive circuit, and it cannot by itself separate an intrinsic ambiguity of the data from an incomplete search; the reduced library budget of quick mode may contribute, and the campaign was not repeated in full mode. A smaller budget does not remove it: 512 starts reproduce the 1,024-start Top-1 on 87.7 % of 1,000 spectrum–seed pairs, and no adaptive policy saved cost at the 95 % agreement gate.

[[FIG02]]

### 3.4 The ranking rule changes the answer

On a harmonised set of 147 synthetic spectra and seven shared simple circuits, the selection rule matters more than the tool (Figure 4C, Table 5); these fits come from the build that preceded the final one. Under the registered rule, AutoEIS recovers the generating circuit more often than EIS-Infer. Ranked by minimum relative RMSE, the registered rule of this track, the seven candidates give the generating circuit for {{R-HARMONIZED-147-ENGINE}} spectra (AutoEIS {{R-HARMONIZED-147-AUTOEIS}}): an unpenalised error favours the larger circuit, and the two-arc `R0-p(R1,CPE1)-p(R2,CPE2)` wins on 66 spectra. Ranked by AICc, the same stored fits give {{R-HARMONIZED-147-AICC}}; opening the full candidate pool lowers this to 100 of 147, and the diffusion-protected parsimony window raises it to {{R-NATIVE-147-ENGINE-TRUTH}}. The minimum-RMSE row is the registered endpoint; the AICc rows are a post-hoc ablation on the same fits. Together with the weighting test (Section 2.5), it shows that a reported circuit is conditional on the ranking rule and the error model.

[[FIG06]]

### 3.5 Competing circuits can predict alike or differently

On 1,800 train-only splits of the design sample (300 spectra × 6 schemes, 1,024 starts), 1,779 runs answered and 21 abstained; the Top-5 disagreement on held-out frequencies is defined for 1,763 of the answered runs (97.9 % of the splits). The median held-out relative RMSE is $4.4 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.75 \times 10^{-2}$ and $2.33 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Supporting Information, Table S2). Disagreement is informative but not an error bar (Figure 5): some splits with a small spread have a large held-out error, and some with a large spread predict equally well. When the alternatives disagree, the model set is the honest output.

[[FIG04]]

### 3.6 Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (45 %) are within-model stable, {{R-IDENT-BOUND}} (5 %) are bound-limited and {{R-IDENT-NONID}} (17 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (33 %) carry the cross-model flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 6). These are screening states. On the synthetic spectra of the campaign whose Top-5 contains the generating circuit, 20 of 21 within-model-stable parameters lie within 10 % of their generating values; so do 10 of 12 parameters flagged as topology-dependent, which shows that the flag marks a dependence on the circuit, not an error of the estimate. The check covers only 9 spectra, and an earlier 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (Supporting Information, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.7 How often a spectrum is Resolved

Re-running the validity cascade offline on 7,585 stored single-seed reports reproduces the engine's state in every run (Supporting Information, S17). `Resolved` is reached by 62.5 % of the held-out runs (BatteryDEV spectra without measurement noise, on which the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 24 of 80, so `Resolved` does not mean that the selected circuit is the labelled one), 27.4 % of the external runs, 22.9 % of the development runs, 21.2 % of the design runs and one of 400 runs of re-evaluation sets A–C and none of the prospective test. Most of the other runs stop at `ParametersNotIdentifiable` (1,783 of the 3,300 design runs): a parameter of the primary model is not determined within a factor of two by its profile likelihood. The topology-dependence check compares only the circuits inside the AICc support set (ΔAICc ≤ 8); applied to the whole Top-5 it would lower `Resolved` to 26 % of the held-out and 3.0 % of the design runs, because a weak fifth model would veto a well-supported answer. In the split runs of the re-evaluation sets a spectrum also has to pass the prediction check, and most stop at `ParametersNotIdentifiable`, `TopologyDependent` or `PredictivelyEquivalent`. The state is seed-dependent: 164 of the 300 design spectra receive the same state in all 11 seeds.

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, and 7 spectra pass every check of the validity axis. Seventy-four spectra have a modal Top-1 frequency of at least 0.80, but 32 of them change their structural class or their Top-5 set across seeds. A stable selection is not an identifiable one: 39 stable selections have a primary model with a parameter that the data do not determine, and 2 are topology-dependent. The cascade is conservative by construction, but it was not frozen before the evaluation: two of its rules were changed after their effect on the re-evaluation sets and the held-out front had been seen (Section 2.8). No state has been checked against a known circuit; the synthetic banks would allow that check, and it was not done.

### 3.8 Coverage does not transfer to new measurement domains

Re-evaluation set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}; Top-5 truth {{R-CORR2-TOP5}} on its labelled subset) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}; Top-5 truth {{R-FINAL-TOP5}}). Without the spectra used for tuning, set B answers 136 of 141 (96.5 %) and set C 90 of 93 (96.8 %), so both still pass their gates; every unanswered spectrum of both sets has a structurally insufficient training subset (Supporting Information, S17). Coverage follows the report status, not the decision state: three answered spectra of sets B and C carry `LibraryInsufficient` with a `Qualified` status, whereas the nine `LibraryInsufficient` spectra of the prospective test below are `Rejected`. The medians include spectra without measurement noise, whose held-out error is below $10^{-6}$ (15 BatteryDEV spectra of set B, 10 of set C and three `cavallaro-pathogens` spectra of the prospective test); without them the medians are $5.90 \times 10^{-3}$ for set B, $7.02 \times 10^{-3}$ for set C and $6.88 \times 10^{-3}$ for the prospective test, all still within the gate.

The prospective sealed test answered {{R-PROSP2-COVERAGE}} of its spectra, with a median held-out relative RMSE of {{R-PROSP2-RMSE}} and a reason code on every answer: it passes the error gate and fails the coverage gate. Of the 28 abstentions, 16 are `DataInvalid` (all fail the Lin-KK test on the full spectrum), 9 are `LibraryInsufficient` (including 7 of the 9 NASA battery spectra) and 3 are `TrainSubsetInsufficient` (nine-frequency tissue sweeps, which the sampling rule could have excluded in advance). In every `LibraryInsufficient` spectrum no candidate of the library reaches an acceptable fit, and in 8 of the 9 the candidates are also non-identifiable; the state does not say whether the library or the measurement is at fault. Where it answered, the error was low on neural-electrode, tissue-barrier, coating and aging-battery spectra and high on lithium-ion capacitors, multistage-aging cells and porous microelectrodes (Figure 7). The replay of the first prospective sample with the final engine gives the same picture: {{R-PROSP-REPLAY-COVERAGE}} answered, median held-out relative RMSE {{R-PROSP-REPLAY-RMSE}}.

Three conclusions follow, and they are not equivalent. The test falsifies the transfer of the coverage threshold, set on battery, corrosion and synthetic data, to new measurement domains. The held-out error of the answered spectra stays within its gate, but that gate is an in-band interpolation criterion that a flexible circuit passes easily, so it says little about the selected circuit. Most failures were assigned a diagnostic category instead of a forced selection; whether those categories are correct, and whether they help an analyst, is not validated here.

[[FIG08]]

### 3.9 What was tested and not adopted

Calibrated probabilistic intervals (no level stayed within ±5 points on both split schemes), a universal abstention threshold (cross-bank transfer failed), a calibrated topology probability (expected calibration error 0.055–0.078, above the 0.05 gate), adaptive start budgets, alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not adopted (Supporting Information, S19). DRT itself is kept only as a source of candidates: removing it lowers the Top-1 truth on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2).

**Table 5. External controls.**

| control | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonised ranking (minimum-RMSE rule) | AutoEIS 0.0.44 | 147 | top-1 agreement {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| harmonised ranking (AICc rule, same fits) | EIS-Infer only | 147 | truth {{R-HARMONIZED-147-AICC}} |

---

## 4. Discussion

### 4.1 Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit changes across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free (Section 2.1), so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 39 stable selections have a non-identifiable parameter (Section 3.7). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

### 4.2 What the controls establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The diagnostic states are screens, and the work validates computational inference, not electrochemical mechanism.

### 4.3 Limitations

The framework does not search all possible circuits, and it does not identify a unique physical mechanism. The labelled denominators are small (10 and 6 spectra for the set-B and set-C Top-k endpoints), so Top-1, Top-3 and Top-5 are secondary. No expert panel, dummy-cell study or multi-institutional validation was performed, and no independent third-party reproduction has been done. Calibrated probabilistic intervals, a universal abstention threshold and a calibrated topology probability were not supported. The re-evaluation sets were opened while the engine was developed, and the prospective test on banks outside every partition did not meet its coverage gate (Section 3.8): the coverage of sets B and C does not transfer to new measurement domains. The parameter states are diagnostic screens that are not calibrated against a ground truth of identifiability. The ranking assumes a proportional, independent error model (Section 2.5) that drift and correlated noise violate. The work validates computational inference, not electrochemical mechanism; no dummy cell of known topology was measured. The harmonised ranking rule (minimum RMSE) is a protocol choice that favours larger circuits. Its AICc reanalysis is post hoc and not a registered endpoint.

Five further limits bear on the main claims. The stability results come from one engine, and the critical 20-seed campaign ran in quick mode with a reduced library budget; the instability they show is mainly an instability of the search, and no other engine was run with several seeds. The final configuration was chosen with sets B and C, the held-out front and the critical sample in view, so none of them is an independent estimate. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out front, and the labelled results on them are results on synthetic data. The decision states were never checked against spectra of known circuit, although the synthetic banks would allow it. The banks of the prospective test had informed the Lin-KK rule through an earlier sample.

### 4.4 A practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the Top-5 set; multiseed stability; prediction disagreement on held-out frequencies; a topology-conditioned identifiability state for each parameter; a reason code; and the library and configuration. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

With canonicalisation, AICc ranking, DRT-derived candidates, a neighbourhood search and more than a thousand starts per candidate, the selection of an equivalent circuit by the engine studied here often depends on the search, the library and the ranking rule. The selected circuit is far more reproducible than the five-model set, a stable selection can still have parameters that the data do not determine, and the coverage reached on development-exposed data did not transfer to a prospective test on new measurement domains. A single circuit with a single parameter vector is therefore not an auditable inference.

The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The limits are part of that report. Calibrated intervals, a universal abstention rule and a calibrated topology probability were not supported, and the diagnostic states still need validation, first against the synthetic spectra of known circuit, then against measurements of known mechanism, such as dummy cells, and an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the confirmation sets with and without the tuning spectra, the prospective test, the equations with their code anchors and the negative decisions.

[[REFERENCES]]

---

<a id="doc-103"></a>
### 103. `paper/SUPPLEMENT.md`

**Path:** `paper/SUPPLEMENT.md`  
**Size:** 51189 bytes · **Lines:** 840 · **SHA-256:** `0cb676c0e037586246891bc7ca3b689c1b0b6630e7861dc39c43d191708e5666`

# Supporting Information

**Manuscript:** Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance spectra.

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| Cargo lock | `Cargo.lock` |
| scientific build | `scripts/build-eval.sh` |
| method | `docs/METHOD.md` |
| data | `docs/DATA.md` |
| reproducibility | `docs/REPRODUCIBILITY.md` |

**Table S1. Frozen configuration.**

| item | value |
| --- | --- |
| optimiser | Levenberg–Marquardt multistart |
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
| decision states | 9 validity and 3 consensus states (main text, Table 3) |

The evaluation layer is Python; every refit experiment calls the Rust
binary. The per-spectrum reports are regenerable; the aggregate artefacts
and the tables are tracked.

## S2. Datasets and roles

| bank | split | n | circuit truth | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–2e6 | development-in-library; model-generated, without measurement noise |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–2.6e4 | development-in-library; synthetic, 2 % noise (published) |
| `frozen500` | development | 512 | synthetic truth | 0.01–1e6 | synthetic truth |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–5e3 | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–9.95e3 | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–3.2e4 | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–6.28e6 | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–2e6 | held-out family; model-generated, without measurement noise |
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–2e6 | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–1e4 | 100 × 20 sample |
| `mustafa-lfp` | external unlabeled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | external unlabeled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | external unlabeled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | external unlabeled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | external unlabeled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | external unlabeled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | external unlabeled | 20 | none | 0.001–6e3 | coverage only |

Two development banks are not measurements. The source record of `corrosion-bayesian-sets` describes
spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV banks behave as
model-generated curves without measurement noise: in `paper/evidence/reevaluation/outcomes.csv` the
selected circuit fits 311 of 499 answered `batterydev500` spectra and 60 of 80 `batterydev-all` spectra
with a relative RMSE below $10^{-6}$ (434 and 75 below $10^{-4}$), whereas the lowest median of any
measured bank is $6.8 \times 10^{-4}$ (`galeotti-lipo`). The development partition is therefore
1 653 measured spectra, 812 synthetic spectra with noise and 504 noise-free spectra.

Full datasheets: `datasets/banks/*/manifest.json`. All spectra are archived, normalised and
with their provenance, in the public corpus [@gonzalez2026corpus]. The source dataset records are cited in the main
text and in the reference list: BatteryDEV/AutoECM [@schaeffer2023], corrosion
[@zhang2024corrosion], Galeotti [@galeotti2023], Leonardi [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
[@mustafa2024], Buchicchio [@buchicchio2022], bronze [@bera2026bronze],
RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt
[@yang2026cobalt], Wisconsin/Panasonic [@kollmeyer2018] EIS-GPT
[@eisgpt2026], LG3500 [@kuhn2025lg3500] and Zenodo 21700 [@moertelmaier2025cells21700].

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
| `batterydev500` | 504 | 499 | 278 | 5 | 99.0 % | 55.7 % |
| `corrosion-bayesian-sets` | 300 | 299 | 289 | 1 | 99.7 % | 67.6 % |
| `frozen500` | 512 | 512 | 68 | 0 | 100 % | 7.2 % |
| `galeotti-lipo` | 549 | 549 | 272 | 0 | 100 % | 44.8 % |
| `leonardi-18650q` | 500 | 500 | 166 | 0 | 100 % | 28.8 % |
| `nrel-capacity-eis` | 402 | 398 | 219 | 4 | 99.0 % | 51.0 % |
| `single-dispersion` | 202 | 174 | 98 | 28 | 86.1 % | 56.3 % |
| `batterydev-all` | 80 | 80 | 43 | 0 | 100 % | 53.8 % |
| external (7 banks) | 636 | 626 | 371 | 10 | 98.4 % | 58.1 % |

Fourteen bank spectra whose archived run kept only its report (one `corrosion-bayesian-sets`, six
`single-dispersion` and seven external) are analysed with the settings recorded by every other run of
the same bank and split, so every stored spectrum is in the counts.

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 931 | 53.8 % (705/1 310) | 60.5 % (792/1 310) | 63.7 % (834/1 310) | 50.5 % (1 481/2 931) | 34.0 % (996/2 931) | 417 |
| internal held-out | 80 | 0.0 % (0/80) | 30.0 % (24/80) | 43.8 % (35/80) | 30.0 % (24/80) | 2.5 % (2/80) | 53 |
| external unlabeled | 626 | NA | NA | NA | NA | NA | 0 |

The internal held-out front is BatteryDEV data without measurement noise (S2): the selected
circuit fits 60 of its 80 spectra with a relative RMSE below $10^{-6}$. On such spectra the AICc
differences are set by the convergence of the optimiser, not by an error model. The held-out labels are also partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

## S6. Certified-reference breakdown (BatteryDEV held-out)

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability. On development material the CPR is {{R-DEV-CPR}}; on the held-out front it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified, and the historical rule would report {{R-HELD-HISTORICAL}}. The held-out result therefore says that most reference fits cannot support a dominance claim, not that the framework fails to fit.

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 12 |
| uncertified references | 68 |
| response-equivalent among certified | 5 |
| certified dominance among certified | 2 |
| uncertified selected fit among certified | 4 |
| neither among certified | 1 |
| response-equivalent among uncertified | 19 |
| inconclusive among uncertified | 49 |
| historical rule | 79/80 (98.8 %) |
| certified positive relation | 26/80 (32.5 %) |
| inconclusive comparisons | 53/80 (66.2 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter. It is sensitivity A; the certified rate is a secondary reference
diagnostic under the multimodel scope of this paper. Both are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 282 | 345 | 126 | 178 |
| held-out | 4 | 38 | 8 | 30 |

The development cells sum to 2 931 answered; the held-out cells to 80. The
38 development abstentions are `unknown`, not `failed`, and are outside the
table. The dominant held-out cell is certified selection with an uncertified
reference (38/80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 931 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate with the noise allowance of the
dominance clause set to zero, so its 0.1 row (held-out 79/80, 98.8 %;
development 2 890/2 931, 98.6 %) is a sensitivity value. The main text and S6
report the stored historical clause rate (held-out 79/80, 98.8 %; development
2 905/2 969, 97.8 %, over all reports). The two are different stored quantities
with different denominators, not different data, and neither is the certified
positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 81.5 % | 72.7 % | 98.8 % | 32.5 % |
| 0.01 | 89.2 % | 79.1 % | 98.8 % | 32.5 % |
| 0.02 | 90.6 % | 79.8 % | 98.8 % | 32.5 % |
| 0.03 | 94.3 % | 82.7 % | 98.8 % | 32.5 % |
| 0.05 | 96.6 % | 83.8 % | 98.8 % | 32.5 % |
| 0.075 | 97.5 % | 84.3 % | 98.8 % | 32.5 % |
| 0.1 | 98.6 % | 84.5 % | 98.8 % | 32.5 % |
| 0.15 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |
| 0.2 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |

The window curve re-ranks the stored candidates with the AICc window and the strict rule that never
promotes a candidate with fewer diffusion elements than the AICc leader. Production uses the
reproduction test of Section 2.4 instead, so the window-8 row is not identical to production.

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 79.8 % | 48.3 % | 53.6 % | 92.5 % |
| 2 | 83.5 % | 53.2 % | 57.1 % | 95.0 % |
| 4 | 86.5 % | 56.1 % | 59.7 % | 96.2 % |
| 6 | 88.8 % | 57.4 % | 60.9 % | 97.5 % |
| 8 | 90.8 % | 58.5 % | 61.8 % | 100 % |
| 10 | 89.5 % | 59.5 % | 62.6 % | 100 % |
| 16 | 84.8 % | 60.0 % | 63.0 % | 96.2 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points (`paper/evidence/identifiability_pilot/summary.json`).

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 0 | 1 | 50 | 49 |
| bootstrap instability | 3 | 3 | 47 | 47 |

Profile flatness: sensitivity 0.0 % (0/1), specificity 49.5 % (49/99).
Bootstrap instability: sensitivity 50.0 % (3/6), specificity 50.0 %
(47/94). Few parameters are flagged by either criterion, so the sensitivities rest on
one and six cases. The local warning flags half of the parameters; it is a screen,
not a profile-likelihood test. The diagnostic states of the main text are therefore screening states, not
a classifier calibrated against a ground truth of identifiability.

A check against known parameters: in the identifiability campaign, 9 synthetic
`frozen500` spectra have the generating circuit in their Top-5 with the same spelling. Of
their parameters, 20 of 21 `within_model_stable` parameters lie within 10 % of the generating
value (median relative error 0.19 %), and 10 of 12 `topology_dependent` parameters
(median 0.2 %, 90th percentile 2.9 %); the one non-identifiable parameter in this subset is
53 % off and no bound-limited parameter falls in it (`paper/evidence/identifiability_truth.json`,
`scripts/paper/identifiability_truth.py`). The check is consistent with the screen but too
small to validate it.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (final table 8, `paper/tables/final/table08_identifiability.md`);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 98.7 % | 48.4 % (637/1 316) | - |
| B7 no abstention | development | 100 % | 60.5 % (796/1 316) | 83.8 % |
| B8 production | development | 98.7 % | 60.5 % (792/1 310) | 84.5 % |
| B1 one start/no structural | development screen | 100 % | 45.5 % (5/11) | 70.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 63.6 % (7/11) | 75.0 % |
| B5 full pipeline | development screen | 100 % | 63.6 % (7/11) | 80.0 % |
| B1/B2/B5 | development, 140 spectra | 100/100/100 % | 45.0/48.3/48.3 % | 46.4/82.9/82.9 % |
| B1/B2/B5 | held-out full | 97.5/100/100 % | 6.2/22.5/30.0 % | 6.2/25.0/32.5 % |

B0, B6 and B7 are scored over the 1 316 label-eligible development spectra,
which are the 1 310 answered ones plus 6 labelled spectra on which production
abstains (`paper/evidence/reevaluation/outcomes.csv`); B8 is scored over the
1 310 answered. The development-screen rows use 20 spectra per split; the held-out rows use the
full 80-spectrum front. The exact numerators and denominators are in
`paper/evidence/internal_baselines/refit/summary.json`,
`refit_development_confirmation/summary.json` and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 40, 40, 50, 70, 80, 75, 70 %; same top-1 as 1 024 starts on 13, 13, 13, 13, 13, 18, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on {{R-SEED-TOP1}}; same structural class on {{R-SEED-CLASS}}; seed 42 best on {{R-SEED42-BEST}}; quadrants {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 13/30; CPR 10/20 → 9/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 17 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit {{R-SEED-TOP1}}, canonical topology
{{R-SEED-CANONICAL}} and structural class {{R-SEED-CLASS}} on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 261/304 spectra, on the canonical topology for
277/304 and on the structural class for 290/304. Ten transitions are alias-only and
51 are genuinely topology-unstable. The selected pools contain 18 alias reductions;
the separate candidate-pool audit counts 127 aliases. Seed 42 is the best objective on
{{R-SEED42-BEST}}, with median rank 6 and median relative regret 8.3e-7. Median topology
entropy is 0.474 and median modal margin is 0.636.

Two further samples separate the population estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives {{R-DESIGN-300-CANONICAL}} canonical Top-1
stability, {{R-DESIGN-300-TOP5}} raw Top-5 stability and median Jaccard {{R-DESIGN-300-JACCARD}};
the 150-spectrum replication gives {{R-REPLICATION-150-CANONICAL}}, {{R-REPLICATION-150-TOP5}}
and {{R-REPLICATION-150-JACCARD}}. The 100-spectrum × 20-seed battery campaign gives
{{R-STAB-20-TOP1}} production Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} production Top-5 stability, median raw Jaccard {{R-STAB-20-JACCARD-RAW}}
and median production Jaccard {{R-STAB-20-JACCARD-PROD}}. The three samples are not pooled:
the design sample is the population estimate, the 100 × 20 campaign is a two-source battery
stress test, and the `batterydev500` panel is deliberately enriched in hard cases. The 100 × 20
campaign ran in quick mode (`paper/evidence/stability_100x20_full/README.md`): 1 024 starts per
candidate, a library budget of four base candidates plus the reserved and evidence-gated circuits
(sixteen in full mode, `crates/eis-pipeline/src/config.rs`), no structural enumeration and no
uncertainty analysis. The `batterydev500` panel is noise-free data (S2), so its quadrants describe
the optimiser on exact curves.

The parsimony window is 8. On the development spectra, production differs from an
unprotected window-8 rule in {{R-PARSIMONY-CHANGES}} selections. The strict rule that never
promotes across a diffusion drop would lower agreement: on the 1 310 label-eligible answered
development spectra (canonical and class agreement need a published label), canonical
agreement is {{R-PARSIMONY-CANONICAL-ON}} with the strict rule and {{R-PARSIMONY-CANONICAL-OFF}}
without it, and class agreement {{R-PARSIMONY-CLASS-ON}} and {{R-PARSIMONY-CLASS-OFF}}; on all
2 931 answered spectra the diffusion-containing selection rate is {{R-PARSIMONY-DIFFUSION-ON}}
and {{R-PARSIMONY-DIFFUSION-OFF}}. The window is a declared policy trade, not an optimum.

[[FIG03]]

[[FIG07]]

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | 4.61e-3 |
| block | 79.2 % (19/24) | 1.24e-3 |
| high tail | 100 % (24/24) | 3.44e-2 |
| low tail | 100 % (24/24) | 2.28e-2 |
| random 1–5 | 75.0–95.8 % | 1.16e-3–2.40e-3 |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers 198 of the 216
runs, with median relative RMSE 2.36e-3; the raw AICc winner is evaluated on all 216,
with 3.41e-3. On the 198 runs that production answers, the two select the same circuit,
so the difference comes from the 18 runs on which production abstains. The
comparison is descriptive, not a leaderboard, and does not change the selector.

The 300-spectrum design campaign of the main text (Section 3.4) is a separate, larger
prediction study with six splitting schemes and 1 024 starts:

**Table S2. Held-frequency prediction on the 300-spectrum design sample.**

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.69e-3 | 0.235 | 97.3 % | 7 |
| block | 300 | 4.47e-3 | 0.090 | 97.0 % | 7 |
| high-tail | 300 | 2.33e-2 | 1.397 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.287 | 99.0 % | 0 |
| random-log-frequency | 300 | 4.37e-3 | 0.188 | 96.7 % | 7 |
| leave-one-decade-out | 300 | 6.14e-3 | 0.142 | 99.0 % | 0 |

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis].
The comparison summaries are in `paper/evidence/external_controls/`.
`impedance.py` same-topology audit, 48 synthetic spectra: median relative
RSS 3.111e-5 both sides, median Lin-KK 0.0040 both sides, median parameter
recovery 0.0055. AutoEIS 0.0.44 same-topology audit, 21 synthetic spectra:
median relative RMSE 5.59e-3 (AutoEIS) and 5.45e-3 (EIS-Infer oracle), median
parameter recovery 3.84e-3, 21/21 converged. The harmonized candidate
set (seven shared circuits drawn from seven `frozen500` families) is
reported once, on 147 spectra, further below. AutoEIS native
workflow on 6 spectra, reduced budget: 6/6 produced a candidate, canonical
top-1 1/6, class top-1 2/6, median relative RMSE 3.46e-2, median 61.7 s.
A one-spectrum check at the default per-iteration hyperparameters found the
generating topology with RMSE 5.49e-3 in 56 s (one iteration).
`pyimpspec` 5.2.0 provides the equation-level control: 160/160 vectors
(20 per element, 60 frequencies) agree within 1.53e-15 maximum relative
complex error at a tolerance of 1e-6, and 480/480 same-topology fits succeed
with median relative RMSE 5.69e-3, median relative RSS 3.23e-5 and median
parameter recovery 5.92e-4. The harmonised and native EIS-Infer rows come from the stored reports of the build that preceded the final one (3 November 2026). Under the registered minimum-RMSE rule AutoEIS recovers the generating circuit more often than EIS-Infer. On the 147 harmonized spectra the top-1 agreement is {{R-HARMONIZED-147-TOP1}}, the
generating truth is recovered on {{R-HARMONIZED-147-ENGINE}} (EIS-Infer) vs {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS), and
the median selected relative RMSE is 5.45e-3 vs 5.76e-3. Ranking the same stored EIS-Infer fits by AICc instead of minimum RMSE recovers the truth on {{R-HARMONIZED-147-AICC}} (`paper/evidence/harmonized_150/aicc_rescore.json`); over the full stored pool without the parsimony window it is 100/147, and the production answer is {{R-NATIVE-147-ENGINE-TRUTH}}. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery. The native workflow at 147 supported-family
spectra answered {{R-NATIVE-147-ENGINE}} (EIS-Infer) vs {{R-NATIVE-147-AUTOEIS}} (AutoEIS), with canonical truth
{{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}}; the 14-spectrum equal-CPU subset answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at
60 CPU-s per process. AutoEIS reached the CPU cap on all 14 spectra on the evaluation machine; because the cap is in CPU
seconds, this count depends on the speed of the machine.

**Table S5. Native workflow and equal-CPU subset.** Each tool uses its own candidates, rule and
budget, so these rows test operational compatibility, not performance. AutoEIS cannot express
the W, Wo, Ws and Gerischer families; those families are unsupported by it, not failed. The
equal-CPU count depends on the speed of the machine, because the cap is in CPU seconds, and the
full-sample equal-CPU extension was not run.

| track | tool | sample | result |
| --- | --- | ---: | --- |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |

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

**Where each result comes from.**

| result | script | evidence |
| --- | --- | --- |
| registry values (every number in the text) | `scripts/paper/registry_build.py` | `paper/results_registry.json` |
| tables and figures | `scripts/paper/tables.py`, `scripts/paper/figures.py` | `paper/tables/final/`, `paper/figures/final/` |
| Figure 2, case-study spectrum | `scripts/paper/case_study.py` | `paper/evidence/case_study/` |
| harmonised AICc ablation | `scripts/evaluation/harmonized_aicc.py` | `paper/evidence/harmonized_150/aicc_rescore.json` |
| consensus axis and decision states, 100 × 20 | `scripts/evaluation/aggregate_decisions.py` | `paper/evidence/stability_100x20_full/decision_states.json` |
| re-evaluation sets with and without tuning spectra | `scripts/paper/tuning_overlap.py` | `paper/evidence/tuning_overlap.json` |
| Lin-KK on the full spectra versus the stored states | `scripts/campaigns_v03/linkk_scope.py` | `paper/evidence/linkk_scope.json` |
| prospective sealed test | `scripts/campaigns_v03/prospective_test.py` | `paper/manifests/prospective-test-*.json`, `paper/evidence/prospective-test*/` |
| raw and production Top-5 stability, 100 × 20 | `scripts/reproduce/stability_100x20_summary.py` | `paper/evidence/stability_100x20_full/summary.json` |
| campaign re-runs | `scripts/campaigns_v03/` | `evidence/v0.3/campaigns/` |

The public paper audit is `make check`; the capsule writes the twelve
artefacts for three spectra. The denominator audit is 9/9 in
`paper/audits/DENOMINATORS.md`; the full claim/consistency suites are part of
the evaluation layer.

## S15. Grammar, canonicalisation and aliases

The circuit DSL is a series/parallel expression grammar with `p(a,b)` for a
parallel group and element codes `R`, `C`, `L`, `CPE`, `W`, `Wo`, `Ws`
and `G`. Commutative children are sorted before comparison and numeric
instance labels are dropped. The canonical signature groups equivalent
spellings; it is not a claim of physical equivalence.

The seed campaign shows {{R-SEED-TOP1}} exact stability, {{R-SEED-CANONICAL}} canonical
stability and {{R-SEED-CLASS}} structural-class stability (see S10). Ten transitions
disappear under canonicalisation and 51 remain genuine topology changes. The
candidate-pool audit counts 127 aliases across 100 spectra; the selected pools contain 18.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Re-evaluation sets and the prospective test

The four re-evaluation sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. The opening record of each set pins the SHA-256 of its sealed manifest; for sets A, B and C these are the byte-exact originals in `paper/manifests/sealed-originals/`, whose relabelled copies sample the same spectra (`scripts/paper/seal_check.py`, run by `make check`). They were frozen before the final engine existed, but every one was opened while the
engine was developed, and earlier configurations of the engine did not pass the GO
gates on the first set and on set A. All values below are from the final engine. The GO
gates (`paper/evidence/confirmation-set-b/gates.json`) are coverage of at least 90 %,
a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design
median, $5.93 \times 10^{-3}$) and a reason code on at least 99 % of the answers.

| set | coverage | median held-out relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | GO gates |
| --- | --- | --- | --- | --- | --- |
| First re-evaluation set (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | 4 | pass |
| Set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | pass |
| Set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | pass |
| Set C (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | pass |
| First prospective sample, replay (100) | {{R-PROSP-REPLAY-COVERAGE}} | {{R-PROSP-REPLAY-RMSE}} | no labels | 3 | fail |
| Prospective sealed test (100) | {{R-PROSP2-COVERAGE}} | {{R-PROSP2-RMSE}} | no labels | 3 | fail |

MRR of set B: {{R-CORR2-MRR}}. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

### Spectra used for tuning

The final engine was tuned on 172 development spectra (`evidence/v0.3/real_truth.csv`): 72
noise-free `batterydev500` spectra, 36 synthetic `corrosion-bayesian-sets` spectra, 32 measured
spectra of development banks (eight each of `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`) and 32 measured spectra of external unlabelled banks
(eight each of `mustafa-lfp`, `buchicchio`, `wisconsin-panasonic` and `realhyfc-pem`). Of
these, 23 are members of the re-evaluation sets. The table gives every set with and
without them (`paper/evidence/tuning_overlap.json`, `scripts/paper/tuning_overlap.py`).

| set | tuning spectra | answered | median RMSE | answered without them | median RMSE without them |
| --- | ---: | --- | ---: | --- | ---: |
| First re-evaluation set | 1 | 146/150 (97.3 %) | 4.70e-03 | 145/149 (97.3 %) | 4.70e-03 |
| Set A | 6 | 145/150 (96.7 %) | 4.88e-03 | 139/144 (96.5 %) | 4.35e-03 |
| Set B | 9 | 145/150 (96.7 %) | 5.24e-03 | 136/141 (96.5 %) | 5.38e-03 |
| Set C | 7 | 96/100 (96.0 %) | 6.14e-03 | 90/93 (96.8 %) | 6.05e-03 |

Removing these spectra removes the direct tuning exposure only. The final configuration was
chosen among four engine variants with sets B and C in view (`paper/evidence/engine_comparison.json`):

| variant | set B answered | set C answered | held-out `Resolved` | 100 × 20 Top-1 stable |
| --- | ---: | ---: | ---: | ---: |
| frozen engine before the changes | 144/150 | 96/100 | 24/80 | 46/100 |
| all seven changes | 141/150 | 91/100 | 50/80 | 42/100 |
| chosen (changes 1, 2, 4, 5 and 7) | 145/150 | 96/100 | 50/80 | 47/100 |

Before this comparison, the prediction spread was normalised by $|Z|$ because the per-component
ratio produced most of the `PredictionUnstable` states of the re-evaluation runs, and the
topology-dependence check was restricted to the AICc support set (commit `02ea22a`). Sets B and
C are therefore development estimates of the configuration that was chosen with them.

### Bank composition of sets B and C

| bank | set B | set C |
| --- | ---: | ---: |
| `batterydev500` | 21 | 13 |
| `bronze-conservation` | 3 | 3 |
| `buchicchio` | 5 | 4 |
| `cobalt-corrosion` | 1 | 2 |
| `corrosion-bayesian-sets` | 13 | 9 |
| `frozen500` | 10 | 6 |
| `galeotti-lipo` | 23 | 14 |
| `leonardi-18650q` | 21 | 13 |
| `mustafa-lfp` | 19 | 12 |
| `nrel-capacity-eis` | 17 | 11 |
| `realhyfc-pem` | 3 | 3 |
| `single-dispersion` | 9 | 6 |
| `siox-pdms` | 2 | 2 |
| `wisconsin-panasonic` | 3 | 2 |

### The prospective sealed tests

Both samples come from the 23 measured banks of the corpus that no partition used,
excluding `batterydev-unlabeled` and `buchicchio-allsoc` (same source as used banks), in
proportion to the square root of the bank size with at least two spectra per bank. Each
manifest (`paper/manifests/prospective-test-manifest.json`,
`paper/manifests/prospective-test-2-manifest.json`) records every spectrum with the SHA-256
of its points, the SHA-256 of the engine binary and the gates, and each opening record
(`*-opened.json`) is written once by the run.

The first sample (seed 20261104) was committed and pushed before its run (repository
commit `9d3d952`) and opened once with an earlier build of the engine, which answered
{{R-PROSP-COVERAGE}} (median held-out relative RMSE {{R-PROSP-RMSE}}); its manifest and
opening record are unmodified. Because the final engine was completed after that opening,
the first sample is reported for the final engine only as a replay
(`paper/evidence/prospective-test-replay/`): {{R-PROSP-REPLAY-COVERAGE}} answered, median
{{R-PROSP-REPLAY-RMSE}}. A replay is not prospective.

The prospective test of the final engine (seed 73421905, an arbitrary integer) draws 100
spectra from the same pool without the 100 spectra of the first sample; `kana-aptasensor`,
`oect-il6`, `rgo-egt-immunosensor` and `tullii-p3ht` have fewer than two remaining spectra and
drop out. Its manifest was committed and pushed before the run (repository commit `76a954c`,
pushed at 00:06:38 UTC on 5 November 2026 according to the repository's activity log; the opening
record is stamped 00:11:26 UTC)
and the set was opened once (`paper/evidence/prospective-test-2/`).

| bank | spectra |
| --- | ---: |
| `ammonia-gas-sensor` | 3 |
| `candida-aptasensor` | 7 |
| `cavallaro-pathogens` | 4 |
| `copper-inhibitors` | 2 |
| `flexum-soec` | 4 |
| `gas-evolution-eis` | 2 |
| `graphene-epoxy-corrosion` | 3 |
| `jaric-mmp2` | 3 |
| `liion-100kcycles` | 8 |
| `multistage-aging` | 5 |
| `nasa-pcoe` | 9 |
| `neural-electrode-eis` | 8 |
| `organ-on-chip` | 4 |
| `porous-microelectrode-eis` | 2 |
| `skin-contact-impedance` | 3 |
| `textrode-mxene` | 2 |
| `tissue-bioimpedance` | 3 |
| `zhu-zenodo` | 26 |
| `zr-alloys-14981665` | 2 |

Of the 28 unanswered spectra, 16 are `DataInvalid` (all fail the Lin-KK test on the full
spectrum: eight `zhu-zenodo`, three `ammonia-gas-sensor`, three `skin-contact-impedance` and
two `nasa-pcoe` spectra), 9 are `LibraryInsufficient` (7 of the 9 NASA spectra, one
`cavallaro-pathogens` and one `textrode-mxene` spectrum) and 3 are `TrainSubsetInsufficient`
(the nine-frequency `tissue-bioimpedance` sweeps). In every `LibraryInsufficient` spectrum no
library candidate reaches an acceptable fit (`crates/eis-fit/src/decision/mod.rs`); the stored
reason adds that all candidates are non-identifiable in seven spectra and that the best candidate
is non-identifiable in one, and gives a relative RMSE of 0.125 in the last. The state does not
separate a missing circuit from a measurement the library cannot describe.

The pool had been seen before this sample was drawn. The Lin-KK failures of the first sample were
analysed on the full spectra (`scripts/campaigns_v03/linkk_scope.py`, commit `2423b90`), and the
engine's Lin-KK was then moved to the full spectrum with a runs test (commit `c1ca079`); that rule
produces the 16 `DataInvalid` spectra of this test. The `cavallaro-pathogens` bank, part of the
measured pool, contains model-generated curves: its three answered spectra have held-out errors
near $10^{-10}$. Without them the median held-out relative RMSE is $6.88 \times 10^{-3}$.

### Scope of the Lin-KK test

The engine evaluates quality control and Lin-KK on the full ingested spectrum, also when a
frequency split is used, and a Lin-KK failure yields `DataInvalid`. In the four re-evaluation
sets all 550 spectra pass or pass conditionally. Every `DataInvalid` spectrum of the
prospective test (16) and of the replay of the first sample (18) fails Lin-KK on the full
spectrum, and `eis diagnose` gives the same verdict as the stored state on every spectrum
(`paper/evidence/linkk_scope.json`).

### Validity states in the frozen sets

| state | first re-evaluation set | set A | set B | set C | first prospective sample (replay) | prospective test |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `DataInvalid` | 0 | 0 | 0 | 0 | 18 | 16 |
| `TrainSubsetInsufficient` | 4 | 5 | 5 | 4 | 3 | 3 |
| `LibraryInsufficient` | 0 | 0 | 1 | 2 | 10 | 9 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 | 0 | 0 |
| `PredictionUnstable` | 1 | 1 | 5 | 4 | 5 | 3 |
| `ParametersNotIdentifiable` | 65 | 85 | 79 | 45 | 44 | 40 |
| `TopologyDependent` | 41 | 33 | 35 | 28 | 9 | 14 |
| `PredictivelyEquivalent` | 39 | 25 | 25 | 17 | 11 | 15 |
| `Resolved` | 0 | 1 | 0 | 0 | 0 | 0 |

Each column sums to its sample. All runs use one seed, so they carry no consensus state
and `OptimizationUnresolved` cannot occur; the one `Resolved` spectrum of set A is the
spectrum the engine labels `StableSelection` in a single-seed run. Coverage is an
answered-spectrum count. A spectrum is unanswered when its training subset is
structurally insufficient or its status is `Rejected`: in set B the five unanswered
spectra are the five `TrainSubsetInsufficient`, in set C the four `TrainSubsetInsufficient`.

### How often the validity cascade reaches `Resolved`

`scripts/campaigns_v03/state_analysis.py` re-runs the validity cascade offline on every stored
single-seed report and reproduces the engine's state in 7585 of 7585 runs
(`paper/evidence/state_analysis.json`). The table gives the runs that reach `Resolved` with the
engine's cascade and with three variants: the topology-dependence check extended from the AICc
support set (ΔAICc ≤ 8) to the whole Top-5, that check removed, and both it and the
primary-identifiability check removed. The re-evaluation row covers sets A, B and C, whose runs
use a frequency split. The development row is the sum of the two development groups of
`state_analysis.json`, whose split grouped the measured `single-dispersion` bank (202 runs) with
the synthetic `frozen500`; only the pooled row is reported.

| dataset | runs | engine | whole Top-5 | no topology check | no topology or identifiability check |
| --- | ---: | ---: | ---: | ---: | ---: |
| held-out | 80 | 50 | 21 | 61 | 80 |
| development | 2969 | 680 | 175 | 1576 | 2916 |
| external | 636 | 174 | 9 | 276 | 626 |
| design 300 x 11 | 3300 | 700 | 99 | 1497 | 3280 |
| re-evaluation sets | 400 | 1 | 1 | 1 | 2 |
| first prospective sample (replay) | 100 | 0 | 0 | 1 | 1 |
| prospective test | 100 | 0 | 0 | 0 | 1 |

On the design sample, 164 of 300 spectra receive the same validity state in all
11 seeds.

### Consensus axis on the critical 100 × 20 sample

The 20 seeds of each spectrum are aggregated offline (`eis aggregate-top5`,
`scripts/evaluation/aggregate_decisions.py`;
`paper/evidence/stability_100x20_full/decision_states.json`). `StableSelection`
requires a modal Top-1 frequency of at least 0.80, the same structural class of the
modal circuit in at least 80 % of the seeds and a mean Top-5 Jaccard overlap of at least
0.80; `NoConsensus` a modal Top-1 frequency below 0.50; `AmbiguousSelection` covers the
rest. The engine's own aggregate rule requires instead that every model of the
aggregated Top-5 share one structural class; here the aggregated Top-5 spans 3 to 20
classes per spectrum, so that rule is never met.

| validity state (20 seeds) | `StableSelection` | `AmbiguousSelection` | `NoConsensus` | total |
| --- | ---: | ---: | ---: | ---: |
| `ParametersNotIdentifiable` | 39 | 41 | 8 | 88 |
| `TopologyDependent` | 2 | 2 | 1 | 5 |
| passes every validity check | 1 | 3 | 3 | 7 |
| total | 42 | 46 | 12 | 100 |

Seventy-four spectra have a modal Top-1 frequency of at least 0.80; thirty-two of them do
not keep the structural class of the modal circuit or their Top-5 set (mean Jaccard below 0.80).

## S18. Equations and implementation anchors

Frequencies are in Hz and the angular frequency is $\omega = 2\pi f$; the
capacitive convention is $Z'' < 0$.

| element | impedance |
| --- | --- |
| resistance | $Z_R = R$ |
| capacitance | $Z_C = 1/(j\omega C)$ |
| inductance | $Z_L = j\omega L$ |
| CPE | $Z_{CPE} = 1/(Q(j\omega)^\alpha)$, $0 < \alpha \le 1$ |
| semi-infinite Warburg (W) | $Z_W = (1 - j)\,\sigma/\sqrt{\omega}$ |
| finite Warburg, open (Wo) | $Z_{Wo} = R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| finite Warburg, short (Ws) | $Z_{Ws} = R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| Gerischer (G) | $Z_G = R/\sqrt{1 + j\omega\tau}$ |

The extended distributed elements are opt-in (`extended_diffusion`); with
$x = (j\omega\tau)^{\phi}$:

| element | impedance | special cases |
| --- | --- | --- |
| anomalous finite Warburg, reflective (Wog) | $Z = R\coth(x)/x$ | $\phi = 1/2$ is Wo; the blocking transmission line with a CPE interface of exponent $2\phi$ |
| anomalous finite Warburg, transmissive (Wsg) | $Z = R\tanh(x)/x$ | $\phi = 1/2$ is Ws |
| fractal Gerischer (Gf) | $Z = R/(1 + j\omega\tau)^{\alpha}$, $\alpha \le 0.95$ | $\alpha = 1/2$ is G; $\alpha = 1$ would be a parallel RC |
| finite-length Gerischer (Gs) | $Z = R/\left(s\tanh(\phi s)\right)$, $s = \sqrt{1 + j\omega\tau}$ | $\phi \to \infty$ is G |
| bounded spherical diffusion (Wsph) | $Z = R\tanh(y)/(y - \tanh y)$, $y = \sqrt{j\omega\tau}$ | low frequency: $C = \tau/(3R)$ in series with $R/5$ |

Every distributed element tends to $R/x$ far above its corner (a Warburg for
$\phi = 1/2$, a CPE of exponent $\phi$ otherwise); the transmissive ones tend
to a resistance and the reflective ones to a capacitance below it. The analytic
gradients are checked against central differences
(`crates/eis-core/tests/derivative.rs`) and the identities above are tests
(`crates/eis-core/tests/diffusion.rs`).

Series and parallel composition: $Z_{series} = \sum_i Z_i$ and
$Z_{parallel}^{-1} = \sum_i Z_i^{-1}$.

The fit minimises the weighted complex residual sum of squares. With the
production modulus weighting $w_i = 1/|Z_i^{obs}|$ this is Eq. (1) of the
main text,

$$
\mathrm{RSS} = \sum_{i=1}^{n} w_i^2 \left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2
= \sum_{i=1}^{n} \frac{\left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2}{\left| Z_i^{obs} \right|^2} ,
$$

and the information criteria below use this weighted RSS. Unit weighting
($w_i = 1$) is available in the engine and used only in the weighting
sensitivity analysis (S10).

The relative RMSE reported for the held-out points is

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
and maximum of the real and of the imaginary predictions of the raw AICc Top-5 models; the
relative spread is the modulus of the two ranges, $\sqrt{\Delta Z'^2 + \Delta Z''^2}$, divided by
the modulus of the median prediction at the same frequency.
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

## S19. Negative decisions

Calibrated probabilistic intervals were not adopted, because no level stayed within the ±5-point
band on both split schemes. A universal abstention threshold was not adopted, because cross-bank
transfer failed. A calibrated topology probability was not adopted, because the 192-spectrum audit
gave an expected calibration error of 0.055–0.078, above the 0.05 gate. Adaptive start budgets,
alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not promoted.

These audits were run during development, on earlier builds of the engine, and were not repeated
with the final engine; they record why a design was rejected, not a final-engine estimate. The
adaptive-budget replay in particular uses the earlier seed-budget runs: its fixed 512-start arm
agrees with 1 024 starts on 88.5 % of the trajectories, against 87.7 % for the final engine
(`paper/evidence/seed_budget/summary.json`), and no policy reaches the 95 % gate in either.

The start-generator pilot (50 spectra each) behind the "alternative optimisers" row:

**Table S3. Start generators.**

| strategy | runs | median best AICc | median relative RMSE | median duration (ms) | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| log-uniform | 50 | -1018.68 | 5.98e-3 | 1898.5 | 0 |
| latin-hypercube | 50 | -980.93 | 5.98e-3 | 1736.0 | 0 |
| halton | 50 | -1001.72 | 5.98e-3 | 1803.0 | 0 |
| basin-hopping | 50 | -966.18 | 6.48e-3 | 1777.5 | 0 |
| sobol | 50 | -968.41 | 6.37e-3 | 1687.0 | 0 |
| cma-es | 50 | -996.34 | 5.98e-3 | 1852.5 | 0 |

**Table S4. Negative decisions.**

| proposal | evidence | decision |
| --- | --- | --- |
| calibrated probabilistic intervals | `paper/evidence/negative/calibration/`; ±5-point band | not adopted |
| universal abstention | `paper/evidence/negative/abstention/`; cross-bank transfer | not adopted |
| calibrated topology probability | `paper/evidence/negative/topology_calibration/`; ECE 0.055–0.078 > 0.05 | not adopted |
| adaptive start budget | `paper/evidence/negative/adaptive_budget/`; 93.0 % at 0.98× cost | rejected |
| alternative optimisers | `paper/evidence/optimizer_pilot/`; six-strategy pilot | not promoted |
| alternative DRT solvers | `paper/evidence/negative/drt_*/`; 100-spectrum audit | not promoted |
| predictive tie-break | `paper/evidence/negative/policy/`; policy grid | not promoted |
| universal superiority | external tracks | forbidden claim |

## S20. Neighbourhood search and nesting-consistent fitting

**Neighbourhood search.** After the library is fitted, a neighbourhood search fits the circuits one edit away from the three best distinct models and from the best model carrying a diffusion element. An edit replaces an element by its in-band limit or by a physically related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` to `CPE`), removes an element, a branch or a whole arc, or adds a series inductance or a Warburg tail. Every neighbour is warm-started from its parent's optimum. A reduction is proposed only when, with the replaced element matched to the parent inside the band, it reproduces the parent within twice the parent's relative RMSE at every frequency. A neighbour must beat its parent by Akaike evidence (ΔAICc ≥ 2), and one that adds a diffusion element must beat it by more than the parsimony window. At the end of the search, a neighbour is kept only if it also beats the best library model by ΔAICc ≥ 2. The search therefore changes the answer only when it finds evidence beyond the library, never inside its tie.

**Nesting-consistent fitting.** A circuit B contains a circuit A when one edit (removing an element or a whole arc and merging the series resistances left behind) turns B into A. At the global optimum B then fits at least as well as A, and the weighted RSS of equation (1) of the main text of two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant. A violation proves that the multistart missed B's optimum. After the library pass, every model is refitted one nesting level at a time, starting from the **embedding** of its best submodel (A's optimum on the shared elements, and the removed element at its null) and from three branches of it (the removed element at three magnitudes of its range). The refit uses local refinement only, without random starts. Inverted models are repaired the same way until no fit improves, and a new fit is kept only if its RSS is lower. Because the data-derived parameter ranges depend on the circuit's structure, the embedding widens B's ranges to contain A's optimum and searches the removed element's null beyond its range. The library's own ranges and random starts are unchanged. Two fits equal within $10^{-6}$ relative (plus $10^{-16}$ per point) count as equal, and every surviving inversion is reported as a warning, so the invariant can be audited.

[[REFERENCES]]

---

<a id="doc-104"></a>
### 104. `paper/audits/CLAIM_MATRIX.md`

**Path:** `paper/audits/CLAIM_MATRIX.md`  
**Size:** 4208 bytes · **Lines:** 31 · **SHA-256:** `50a8dd1570e2cb2e033dcca2dd372b1e8e223e7459ff56020c21b002fe7f8baf`

# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological instability, predictive disagreement and parameter identifiability | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| Top-1 selection is not stable across seeds; the raw Top-5 is also unstable and the production Top-5 is not universal | `R-STAB-20-TOP1`, `R-STAB-20-RAW-TOP5`, `R-STAB-20-PROD-TOP5` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| Re-evaluation sets B and C pass coverage and prediction gates (development estimates: the final configuration was chosen with them in view); the prospective sealed test does not | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE`, `R-PROSP2-COVERAGE`, `paper/evidence/engine_comparison.json` | confirmation, final test | supported |
| The seed instability is mainly seed-dependent candidate discovery, measured with one engine; the 100 × 20 campaign ran in quick mode | `R-CAUSE-CANDIDATE`, `R-CAUSE-AICC`, `paper/evidence/stability_100x20_full/README.md` | stability | supported, one engine |
| BatteryDEV (development and held-out) is noise-free and `corrosion-bayesian-sets` is synthetic | `paper/evidence/reevaluation/outcomes.csv`, `datasets/banks/corrosion-bayesian-sets/manifest.json` | data | disclosed |
| The held-out front and the decision cascade are development-exposed | `paper/evidence/engine_comparison.json`, commit `02ea22a` | governance | disclosed |
| The banks of the prospective test informed the Lin-KK rule through the first sample | commits `2423b90`, `c1ca079` | prospective test | disclosed |
| `LibraryInsufficient` means no acceptable fit within the library, not a circuit shown to be missing | `paper/evidence/prospective-test-2/per_spectrum.csv`, `crates/eis-fit/src/decision/mod.rs` | prospective test | supported |
| The decision states are correct against spectra of known circuit | none | synthetic banks | not tested |
| The certified positive relation is a secondary reference diagnostic; most held-out references are inconclusive | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The 300x11 design is the stability population estimate; the 100x20 campaign is a two-source battery stress test | `R-DESIGN-300-CANONICAL`, `R-DESIGN-300-TOP5`, `R-STAB-20-TOP1` | stability | supported |
| Coverage counts answered spectra, not stable selections | `paper/evidence/confirmation-set-b/summary.json`, `paper/SUPPLEMENT.md` S17 | confirmation | supported |
| The frequency-holdout pilot uses exact-spelling fit matching | `paper/evidence/frequency_holdout/summary.json` | prediction | supported |
| The four frozen sets are re-evaluations of opened sets, not prospective tests | `paper/SUPPLEMENT.md` S17, `paper/evidence/confirmation-set-b/gates.json` | governance | supported |
| QC before the split leaves no `data_invalid` spectrum in the frozen sets | `paper/tables/final/table07_confirmations.md` | all frozen sets | supported |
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

<a id="doc-105"></a>
### 105. `paper/audits/DENOMINATORS.md`

**Path:** `paper/audits/DENOMINATORS.md`  
**Size:** 1050 bytes · **Lines:** 21 · **SHA-256:** `48489b86189bb736914434a73f1be7e74408c98b229b59274c73bc51e601be07`

# Denominator audit

Final engine; source `paper/evidence/reevaluation/summary.json`.

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 26 + 53 + 1 | PASS | 26 positive + 53 inconclusive + 1 negative |
| inconclusive causes | PASS | 49 uncertified references + 4 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 931 |
| development certified positive relation | PASS | 2 477/2 931 |
| development inconclusive | PASS | 417/2 931 (311 uncertified references + 106 uncertified selections) |
| development parameter warning | PASS | 1 208/2 931 |
| pooled parameter warning | PASS | 1 615/3 637 |

The parameter-warning counts are the `non_identifiable_answered` field (answered
reports whose selected model carries a non-identifiable parameter; registry
`R-DEV-NONID` and `R-POOLED-NONID`). The threshold recomputation rebuilds a
warning from the stored covariance at a 0.5 relative-error threshold; it is a
different estimand and the two are not interchangeable.

---

<a id="doc-106"></a>
### 106. `paper/audits/EQUATION_AUDIT.md`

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

<a id="doc-107"></a>
### 107. `paper/audits/RELEASE_AUDIT.md`

**Path:** `paper/audits/RELEASE_AUDIT.md`  
**Size:** 2183 bytes · **Lines:** 55 · **SHA-256:** `c009b6977f96ee84e27f4afc08b369186bf625e67c32b55505660fd2486b67be`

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

- [x] the first confirmation set and sets A, B and C are separate
  and pairwise disjoint;
- [x] every frozen set is reported as a re-evaluation with the final engine;
- [x] failures stay in the denominators;
- [x] negative results are included (Supporting Information S19 and Table S4, Table 11 in the
  supplement) and their summaries are in `paper/evidence/negative/`;
- [x] the limitations are complete (`docs/LIMITATIONS.md`);
- [x] no universal-superiority claim;
- [x] no calibrated-interval claim;
- [x] no universal-abstention claim;
- [x] parameters are topology-conditioned;
- [x] raw AICc Top-5 and production parsimony Top-5 are reported separately;
- [x] the 300 × 11 design is the population stability estimate; the 100 × 20
  campaign is a two-source battery stress test;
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

<a id="doc-108"></a>
### 108. `paper/evidence/development_large/README.md`

**Path:** `paper/evidence/development_large/README.md`  
**Size:** 6694 bytes · **Lines:** 137 · **SHA-256:** `bcba5c1b3cc8761e08b960104373c3006d8bcce7336b7de09f3b278206b5a085`

# Large V2 campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no V2 policy is frozen or promoted on this branch.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 46.7 % | 52.7 % | 52.7 % | 23.7 % | 0.667 |
| replication | 150 | 1650 | 42.7 % | 46.7 % | 49.3 % | 19.3 % | 0.667 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 42.8 % | 16.8 % |
| design | conservation | 4 | 0.0 % | 0.0 % |
| design | corrosion | 26 | 80.8 % | 38.5 % |
| design | fuel-cells | 3 | 100.0 % | 33.3 % |
| design | sensors | 3 | 33.3 % | 33.3 % |
| design | synthetic | 56 | 78.6 % | 42.9 % |
| replication | batteries | 105 | 40.0 % | 12.4 % |
| replication | conservation | 2 | 0.0 % | 0.0 % |
| replication | corrosion | 13 | 38.5 % | 30.8 % |
| replication | fuel-cells | 2 | 50.0 % | 50.0 % |
| replication | sensors | 1 | 100.0 % | 0.0 % |
| replication | synthetic | 27 | 77.8 % | 40.7 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 58.0 % | 70.5 % | 82.1 % | 0.663 | 0 |
| replication | 56 | 55.4 % | 67.9 % | 71.4 % | 0.615 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.196e-03 | 3.601e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 2.330e-02 | 3.394e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.3 % | 5.541e-03 | 4.335e-03 | 3.778e-03 |
| design | low_tail | 300 | 99.7 % | 1.746e-02 | 1.877e-02 | 2.944e-03 |
| design | random-1 | 300 | 96.7 % | 4.574e-03 | 5.005e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.190e-03 | 4.595e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.107e-03 | 6.522e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.025e-03 | 2.778e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 3.803e-03 | 4.268e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.144e-03 | 2.315e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 2.567e-02 | 4.066e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.558e-03 | 4.340e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.461e-02 | 1.733e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 3.458e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.274e-03 | 4.032e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 5.044e-03 | 6.470e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 2.913e-03 | 2.349e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.231e-03 | 3.430e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.248e-03 |
| design | conservation | 33 | 3.834e-02 |
| design | corrosion | 217 | 8.993e-02 |
| design | fuel-cells | 26 | 1.298e-02 |
| design | sensors | 27 | 1.097e-02 |
| design | synthetic | 498 | 5.883e-03 |
| replication | batteries | 905 | 3.121e-03 |
| replication | conservation | 18 | 2.032e-02 |
| replication | corrosion | 107 | 6.474e-02 |
| replication | fuel-cells | 18 | 1.369e-02 |
| replication | sensors | 9 | 6.455e-03 |
| replication | synthetic | 241 | 5.793e-03 |

### Selected-model prediction failures

- design: 2700 runs, 103 abstentions (3.8 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.786e-03 | 5.366e-03 | 6.470e-03 | 9.060e-03 | 43.2 % | 57.9 % |
| replication | 1350 | 5.627e-03 | 5.120e-03 | 6.399e-03 | 8.430e-03 | 43.5 % | 56.5 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 16/50 | 0.825 | 0.509 |
| 128 | 50 | 1000 | 16/50 | 0.825 | 0.540 |
| 512 | 50 | 1000 | 25/50 | 0.975 | 0.099 |
| 1024 | 50 | 1000 | 23/50 | 0.950 | 0.199 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 56.9 % | 1000 | 544 |
| 128 | 67.8 % | 1000 | 989 |
| 512 | 87.7 % | 1000 | 1664 |
| 1024 | 100.0 % | 1000 | 2688 |

## Reading

- Stability replicates: canonical stability is 52.7 % on design and 46.7 % on replication, a gap of 6.0 points.
- The Top-5 set does not stabilize: it is identical across seeds on 23.7 % of design spectra and 19.3 % of replication spectra; the median Jaccard is 0.667.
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
replication. No V2 policy is promoted by these campaigns.

---

<a id="doc-109"></a>
### 109. `paper/evidence/external_controls/README.md`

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

<a id="doc-110"></a>
### 110. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`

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

<a id="doc-111"></a>
### 111. `paper/evidence/external_controls/equal_compute_14/README.md`

**Path:** `paper/evidence/external_controls/equal_compute_14/README.md`  
**Size:** 588 bytes · **Lines:** 19 · **SHA-256:** `3a3a9ff8d6e0becf15c6a9577342fe7302317c548a0d9b570e78b86c6a63dd0f`

# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 14/14 | 0/14 |
| canonical truth | 12/14 | 0/14 |
| median CPU seconds | 14.19 | 60.26 |
| CPU timeouts | 0 | 14 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.

---

<a id="doc-112"></a>
### 112. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`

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

<a id="doc-113"></a>
### 113. `paper/evidence/identifiability_pilot/summary.md`

**Path:** `paper/evidence/identifiability_pilot/summary.md`  
**Size:** 1035 bytes · **Lines:** 27 · **SHA-256:** `07c852e92238e9d927e1bad9e72a35c01f80d3c7c04ac980ee0cc3ad90e0b1a8`

# E2 — local warning vs profile likelihood (pilot)

- requested: 100
- successful: 100
- local warns / profile flat: 0
- local silent / profile flat (false negative): 1
- local warns / profile bounded (false positive): 50
- local silent / profile bounded: 49
- sensitivity (profile): 0.0
- specificity (profile): 0.494949494949495

Against the bootstrap criterion (any parameter with relative
bootstrap standard error above 50 %):

- local warns / bootstrap unstable: 3
- local silent / bootstrap unstable: 3
- local warns / bootstrap stable: 47
- local silent / bootstrap stable: 47
- sensitivity (bootstrap): 0.5
- specificity (bootstrap): 0.5

The two criteria disagree: the local warning is a sensitive screen
for bootstrap instability but a poor proxy for profile flatness.
The manuscript therefore calls it a **local covariance-based
warning**, not an identifiability test. The profile criterion is
*no unbounded 95 % profile interval at the stored RSS threshold*.
The pilot is a stratified sample, not the full 2 969 spectra.

---

<a id="doc-114"></a>
### 114. `paper/evidence/identifiability_states/README.md`

**Path:** `paper/evidence/identifiability_states/README.md`  
**Size:** 623 bytes · **Lines:** 20 · **SHA-256:** `d188f65761932f55687448725b04eb6ab086f9e0c0dd292708c6a7f58f678d1e`

# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6214

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2813 |
| `topology_dependent` | 2061 |
| `bound_limited` | 310 |
| `not_identifiable` | 1030 |

Spectra with at least one topology-dependent parameter: **139/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.

---

<a id="doc-115"></a>
### 115. `paper/evidence/internal_baselines/refit/summary.md`

**Path:** `paper/evidence/internal_baselines/refit/summary.md`  
**Size:** 2314 bytes · **Lines:** 24 · **SHA-256:** `5967b4a420d3c1c4ebd6a317d18cb023132952a5749e9a33e811d0544dea90c0`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 70.0 % (14/20) | 540 | 24 | 20.0 % (4/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 189 | 22.5 | 45.0 % (9/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 95.0 % (19/20) | 0.0 % (0/20) | 0.0 % (0/20) | 257.5 | 22.5 | 42.1 % (8/19) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 75.0 % (15/20) | 2458 | 23.5 | 40.0 % (8/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2141 | 22 | 55.0 % (11/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 15.0 % (3/20) | 2348 | 22.5 | 40.0 % (8/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3526 | 27 | 30.0 % (6/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2696 | 30 | 50.0 % (10/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3446 | 27.5 | 55.0 % (11/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3598 | 26 | 35.0 % (7/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2649 | 30 | 50.0 % (10/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 30.0 % (6/20) | 3252 | 27 | 55.0 % (11/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3244 | 27 | 40.0 % (8/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2783 | 30 | 50.0 % (10/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3287 | 27.5 | 55.0 % (11/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-116"></a>
### 116. `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`

**Path:** `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`  
**Size:** 861 bytes · **Lines:** 12 · **SHA-256:** `5fba284c344965a154a84a4a88b84c1ad64dc7cecf2aa6b0400e19f0e76a919e`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 140 | 100.0 % (140/140) | 45.0 % (27/60) | 46.4 % (65/140) | 470 | 24 | 55.7 % (78/140) |
| B2_multistart_no_structural | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 2598 | 25 | 39.3 % (55/140) |
| B5_full_pipeline | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 3178 | 28 | 40.7 % (57/140) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-117"></a>
### 117. `paper/evidence/internal_baselines/refit_holdout/summary.md`

**Path:** `paper/evidence/internal_baselines/refit_holdout/summary.md`  
**Size:** 859 bytes · **Lines:** 12 · **SHA-256:** `7ed9f2fc2111d2a88f0cf40a6b2cef415d677c3a3291a01f69a422e501201c51`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 97.5 % (78/80) | 6.2 % (5/80) | 6.2 % (5/80) | 330.5 | 23 | 43.6 % (34/78) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 22.5 % (18/80) | 25.0 % (20/80) | 2755 | 23 | 40.0 % (32/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 30.0 % (24/80) | 32.5 % (26/80) | 3532 | 27 | 53.8 % (43/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-118"></a>
### 118. `paper/evidence/negative/README.md`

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

<a id="doc-119"></a>
### 119. `paper/evidence/negative/abstention/README.md`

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

<a id="doc-120"></a>
### 120. `paper/evidence/negative/adaptive_budget/README.md`

**Path:** `paper/evidence/negative/adaptive_budget/README.md`  
**Size:** 1494 bytes · **Lines:** 23 · **SHA-256:** `42597adc0d0b127cb19b5881883d5c755bbf0f62314a3c760c620a1c78c2e4d7`

# Adaptive multistart-budget — post-hoc replay

The provisional rule is replayed on the stored 50 × 20 × 4 grid. The
reference is the 1 024-start selection of the same spectrum and seed.
This is a design simulation, not prospective validation.

| policy | agreement | changed Top-1 | mean starts | cost vs 1 024 | chosen budgets |
| --- | ---: | ---: | ---: | ---: | --- |
| always-1024 | 100.0 % | 0.0 % | 1024 | 1.00× | 1024:1000 |
| start-128-margin-6-ident-direct1024 | 93.5 % | 6.5 % | 1028 | 1.00× | 1024:879, 128:121 |
| start-128-margin-4-ident-direct1024 | 93.0 % | 7.0 % | 1002 | 0.98× | 1024:854, 128:146 |
| start-128-margin-6-ident | 92.3 % | 7.7 % | 1436 | 1.40× | 1024:838, 128:121, 512:41 |
| start-128-margin-4-ident | 91.8 % | 8.2 % | 1391 | 1.36× | 1024:806, 128:146, 512:48 |
| start-128-margin-6-direct1024 | 89.5 % | 10.5 % | 939 | 0.92× | 1024:792, 128:208 |
| start-128-margin-4-direct1024 | 88.9 % | 11.1 % | 855 | 0.83× | 1024:710, 128:290 |
| always-512 | 88.5 % | 11.5 % | 512 | 0.50× | 512:1000 |
| start-32-margin-6-ident-direct1024 | 88.2 % | 11.8 % | 879 | 0.86× | 1024:827, 32:173 |
| start-128-margin-6 | 87.9 % | 12.1 % | 1284 | 1.25× | 1024:733, 128:208, 512:59 |
| start-32-margin-4-ident-direct1024 | 87.7 % | 12.3 % | 860 | 0.84× | 1024:809, 32:191 |
| start-128-margin-4 | 87.4 % | 12.6 % | 1155 | 1.13× | 1024:648, 128:290, 512:62 |

The best rows are the candidates for a future prospective validation;
none is promoted by this replay.

---

<a id="doc-121"></a>
### 121. `paper/evidence/negative/calibration/README.md`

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

<a id="doc-122"></a>
### 122. `paper/evidence/negative/drt_alternatives/README.md`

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

<a id="doc-123"></a>
### 123. `paper/evidence/negative/drt_methods/README.md`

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

<a id="doc-124"></a>
### 124. `paper/evidence/negative/drt_selectors/README.md`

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

<a id="doc-125"></a>
### 125. `paper/evidence/negative/integrated/README.md`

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

<a id="doc-126"></a>
### 126. `paper/evidence/negative/risk_coverage/README.md`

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

<a id="doc-127"></a>
### 127. `paper/evidence/negative/topology_bootstrap/README.md`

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

<a id="doc-128"></a>
### 128. `paper/evidence/negative/topology_calibration/README.md`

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

<a id="doc-129"></a>
### 129. `paper/evidence/parsimony/README.md`

**Path:** `paper/evidence/parsimony/README.md`  
**Size:** 1303 bytes · **Lines:** 27 · **SHA-256:** `3a1ffff24d79dd6d1c5bddb0629d1f396c77c8090d7d3233df3c0003cd4092f6`

# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 4 | 60.6 % | 63.8 % | 42.1 % | 61.1 % | 58.8 % |
| aicc-w8-d0-l1 | 33 | 60.0 % | 63.8 % | 42.1 % | 62.1 % | 58.5 % |
| aicc-w8-d1-l0 | 269 | 58.5 % | 61.8 % | 40.2 % | 61.0 % | 55.5 % |
| aicc-w8-d1-l1 | 298 | 57.9 % | 61.8 % | 40.2 % | 62.1 % | 55.2 % |
| bic-w8-d0-l0 | 133 | 62.8 % | 65.7 % | 42.8 % | 60.8 % | 61.3 % |
| bic-w8-d0-l1 | 138 | 62.3 % | 65.6 % | 42.7 % | 61.5 % | 61.0 % |
| bic-w8-d1-l0 | 227 | 62.4 % | 65.4 % | 41.2 % | 60.9 % | 59.3 % |
| bic-w8-d1-l1 | 232 | 61.8 % | 65.3 % | 41.2 % | 61.5 % | 59.0 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.

---

<a id="doc-130"></a>
### 130. `paper/evidence/reevaluation/README.md`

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

<a id="doc-131"></a>
### 131. `paper/evidence/reevaluation/certified_references.md`

**Path:** `paper/evidence/reevaluation/certified_references.md`  
**Size:** 1381 bytes · **Lines:** 19 · **SHA-256:** `ab422b9579e1afae8cdbb8bf78218fecf7da2f3cb4a8be49ec4a409ce1fb3462`

# Certified-reference reanalysis (C2)

| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| `batterydev-all` | 80 | 12 | 26 | 98.8 % (79/80) | 32.5 % (26/80) | 96.3 % (26/27) | 53 |
| `batterydev500` | 499 | 242 | 273 | 96.6 % (487/504) | 54.7 % (273/499) | 95.8 % (273/285) | 214 |
| `corrosion-bayesian-sets` | 299 | 260 | 259 | 96.0 % (288/300) | 86.6 % (259/299) | 95.6 % (259/271) | 28 |
| `frozen500` | 512 | 506 | 507 | 99.0 % (507/512) | 99.0 % (507/512) | 99.0 % (507/512) | 0 |
| `galeotti-lipo` | 549 | 548 | 526 | 99.8 % (548/549) | 95.8 % (526/549) | 99.8 % (526/527) | 22 |
| `leonardi-18650q` | 500 | 449 | 453 | 99.6 % (498/500) | 90.6 % (453/500) | 99.6 % (453/455) | 45 |
| `nrel-capacity-eis` | 398 | 242 | 317 | 98.5 % (396/402) | 79.6 % (317/398) | 98.4 % (317/322) | 76 |
| `single-dispersion` | 174 | 161 | 142 | 89.6 % (181/202) | 81.6 % (142/174) | 100.0 % (142/142) | 32 |

A is the historical rule and reproduces the published per-bank
number. B is the primary analysis: an uncertified reference is not
evidence and counts as a failure. C is conditional on the comparison
being conclusive; it must never be quoted without the inconclusive
count. The certified classes are the exclusive partition inside the
certified subset.

---

<a id="doc-132"></a>
### 132. `paper/evidence/reevaluation/thresholds/README.md`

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

<a id="doc-133"></a>
### 133. `paper/evidence/reevaluation/thresholds/parsimony.md`

**Path:** `paper/evidence/reevaluation/thresholds/parsimony.md`  
**Size:** 2129 bytes · **Lines:** 22 · **SHA-256:** `95e202ac528ff07d426c1a888670b78f96392ac311e2cbf097abff97412a7181`

# D4 — Parsimony-window sensitivity

| window | split | same top-1 | canonical label | class | median parameters | diffusion | identifiable |
| ---: | --- | --- | --- | --- | ---: | --- | --- |
| 0.0 | development | 79.8 % (2339/2931) | 48.3 % (633/1310) | 53.6 % (702/1310) | 9 | 40.2 % (1177/2931) | 49.0 % (1437/2931) |
| 0.0 | internal_held_out | 92.5 % (74/80) | 31.2 % (25/80) | 46.2 % (37/80) | 10.0 | 11.2 % (9/80) | 42.5 % (34/80) |
| 2.0 | development | 83.5 % (2446/2931) | 53.2 % (697/1310) | 57.1 % (748/1310) | 9 | 40.2 % (1177/2931) | 52.0 % (1525/2931) |
| 2.0 | internal_held_out | 95.0 % (76/80) | 31.2 % (25/80) | 45.0 % (36/80) | 10.0 | 11.2 % (9/80) | 43.8 % (35/80) |
| 4.0 | development | 86.5 % (2534/2931) | 56.1 % (735/1310) | 59.7 % (782/1310) | 9 | 40.2 % (1177/2931) | 53.5 % (1567/2931) |
| 4.0 | internal_held_out | 96.2 % (77/80) | 31.2 % (25/80) | 45.0 % (36/80) | 10.0 | 11.2 % (9/80) | 43.8 % (35/80) |
| 6.0 | development | 88.8 % (2603/2931) | 57.4 % (752/1310) | 60.9 % (798/1310) | 9 | 40.2 % (1177/2931) | 54.5 % (1596/2931) |
| 6.0 | internal_held_out | 97.5 % (78/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 45.0 % (36/80) |
| 8.0 | development | 90.8 % (2662/2931) | 58.5 % (767/1310) | 61.8 % (809/1310) | 9 | 40.2 % (1177/2931) | 55.5 % (1627/2931) |
| 8.0 | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 46.2 % (37/80) |
| 10.0 | development | 89.5 % (2622/2931) | 59.5 % (779/1310) | 62.6 % (820/1310) | 9 | 40.2 % (1177/2931) | 56.5 % (1657/2931) |
| 10.0 | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 43.8 % (35/80) | 10.0 | 11.2 % (9/80) | 46.2 % (37/80) |
| 16.0 | development | 84.8 % (2485/2931) | 60.0 % (786/1310) | 63.0 % (825/1310) | 9 | 40.2 % (1177/2931) | 59.0 % (1729/2931) |
| 16.0 | internal_held_out | 96.2 % (77/80) | 30.0 % (24/80) | 42.5 % (34/80) | 10.0 | 11.2 % (9/80) | 48.8 % (39/80) |

The re-rank uses the stored AICc and parameter counts. The diffusion
protection forbids promoting a candidate with fewer diffusion elements
than the AICc leader, following the shipped rule.

---

<a id="doc-134"></a>
### 134. `paper/evidence/reevaluation/thresholds/rmse_floor.md`

**Path:** `paper/evidence/reevaluation/thresholds/rmse_floor.md`  
**Size:** 1473 bytes · **Lines:** 27 · **SHA-256:** `76d530899ca50bb30d053fba9081ffb5fab694e356f1c5facea0c4bec7eb4ff0`

# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 81.5 % (2388/2931) | 72.7 % (2131/2931) |
| 0.005 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.01 | development | 89.2 % (2613/2931) | 79.1 % (2317/2931) |
| 0.01 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.02 | development | 90.6 % (2656/2931) | 79.8 % (2340/2931) |
| 0.02 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.03 | development | 94.3 % (2763/2931) | 82.7 % (2423/2931) |
| 0.03 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.05 | development | 96.6 % (2831/2931) | 83.8 % (2456/2931) |
| 0.05 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.075 | development | 97.5 % (2857/2931) | 84.3 % (2472/2931) |
| 0.075 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.1 | development | 98.6 % (2890/2931) | 84.5 % (2477/2931) |
| 0.1 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.15 | development | 98.7 % (2894/2931) | 84.5 % (2477/2931) |
| 0.15 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.2 | development | 98.7 % (2894/2931) | 84.5 % (2477/2931) |
| 0.2 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.

---

<a id="doc-135"></a>
### 135. `paper/evidence/robustness/candidates/README.md`

**Path:** `paper/evidence/robustness/candidates/README.md`  
**Size:** 672 bytes · **Lines:** 20 · **SHA-256:** `17e8922b5a9a478344447e112446e4bf6a420351224270aed1bc9b01d6a88c57`

# Candidate-set stability and aliases

> Generated by `scripts/evaluation/candidate_audit.py` from the
> 100 × 11 seed campaign. The canonical spelling is the evaluation
> canonicalizer, not a new circuit AST.

**Spectra:** 100  
**Raw canonical aliases:** 127  
**Spectra where canonicalization raises Jaccard:** 33

| metric | median |
| --- | ---: |
| raw candidate union | 30.0 |
| canonical candidate union | 29.0 |
| raw Jaccard | 0.967 |
| canonical Jaccard | 1.000 |

A non-zero alias count is expected: the generator can emit equivalent
series/parallel spellings. It is not a ranking error. The canonical
Jaccard is the fair overlap of the *models* in the pool.

---

<a id="doc-136"></a>
### 136. `paper/evidence/robustness/jacobian/README.md`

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

<a id="doc-137"></a>
### 137. `paper/evidence/robustness/multistart/summary.md`

**Path:** `paper/evidence/robustness/multistart/summary.md`  
**Size:** 813 bytes · **Lines:** 15 · **SHA-256:** `102fef2f775a45c432cd5c5e48c70a0be4c0b54cd643fcf19e6406c425b399c4`

# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 20 | 8/20 | 7.601e-08 | 0.09065 | 13/20 | 392 |
| 32 | 20 | 8/20 | 6.639e-08 | 0.09065 | 13/20 | 323 |
| 64 | 20 | 10/20 | 6.148e-08 | 0.009489 | 13/20 | 429.5 |
| 128 | 20 | 14/20 | 3.083e-08 | 5.856e-08 | 13/20 | 599 |
| 256 | 20 | 16/20 | 3.45e-08 | 0 | 13/20 | 904 |
| 512 | 20 | 15/20 | 5.156e-08 | 1.083e-09 | 18/20 | 1229 |
| 1024 | 20 | 14/20 | 5.156e-08 | 8.221e-09 | 20/20 | 1806 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.

---

<a id="doc-138"></a>
### 138. `paper/evidence/robustness/seeds/README.md`

**Path:** `paper/evidence/robustness/seeds/README.md`  
**Size:** 1262 bytes · **Lines:** 37 · **SHA-256:** `308b58ab8819d2a8f76e47e92bb8ba1fef6dcbac5747bd5eb7e0e48310dd4459`

# Seed stability and diagnostic consensus

> Generated by `scripts/evaluation/stability_analysis.py` from the
> 100-spectrum × 11-seed campaign. The consensus is diagnostic; it does
> not replace the frozen seed-42 decision.

**Spectra:** 100  
**Runs:** 1100

## Transition causes

| cause | spectra |
| --- | ---: |
| candidate_pool_change | 31 |
| same_class_topology_shift | 1 |
| same_topology_parameter_shift | 4 |
| stable | 39 |
| topology_change | 25 |

## Consensus comparison

| selector | exact vs seed 42 | class vs seed 42 | median relative RMSE | median complexity |
| --- | --- | --- | ---: | ---: |
| modal | 75/100 | 77/100 | 3.813e-08 | 6.0 |
| best_objective | 71/100 | 72/100 | 1.043e-08 | 6.0 |
| median_aicc | 69/100 | 71/100 | 1.043e-08 | 6.0 |
| frequency_prediction | 75/100 | 77/100 | 3.813e-08 | 6.0 |

## Reading

`same_class_topology_shift` means the selection changed to another
spelling or member of the same physical class. `same_topology_parameter_shift`
means the topology was stable but the parameter vector was not. The two
are different failures and are never collapsed into one stability score.

The independent confirmation set is not part of this campaign; the
consensus thresholds are diagnostic until that set exists.

---

<a id="doc-139"></a>
### 139. `paper/evidence/robustness/weighting/README.md`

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

<a id="doc-140"></a>
### 140. `paper/evidence/robustness/weighting/summary.md`

**Path:** `paper/evidence/robustness/weighting/summary.md`  
**Size:** 711 bytes · **Lines:** 25 · **SHA-256:** `159fc553cd5de530cd3d65283d2466343821751cfbf636c25e8b3de4aff08923`

# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 13/30
- same class: 15/30
- median relative RMSE shift (unit − modulus): 0.034647520017522374
- median AICc shift: -169.84284004288753
- CPR modulus: 10/20
- CPR unit: 9/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 12 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 4 |
| Valid->Qualified | 3 |
| Valid->Valid | 9 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.

---

<a id="doc-141"></a>
### 141. `paper/evidence/split_envelope_design/README.md`

**Path:** `paper/evidence/split_envelope_design/README.md`  
**Size:** 733 bytes · **Lines:** 14 · **SHA-256:** `4b4951ba7fccf659752eaa2aed2e642dbd18fcc4a6b6a0e6e31d61e9c73e6c7b`

# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.691e-03 | 1.023e-02 | 2.349e-01 | 5 |
| block | 300 | 4.473e-03 | 2.161e-02 | 9.012e-02 | 5 |
| high-tail | 300 | 2.330e-02 | 5.338e-02 | 1.397e+00 | 5 |
| low-tail | 300 | 1.750e-02 | 1.081e-01 | 1.287e+00 | 5 |
| random-log-frequency | 300 | 4.371e-03 | 9.678e-03 | 1.881e-01 | 5 |
| leave-one-decade-out | 300 | 6.141e-03 | 2.603e-02 | 1.424e-01 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.

---

<a id="doc-142"></a>
### 142. `paper/evidence/stability_100x20_full/README.md`

**Path:** `paper/evidence/stability_100x20_full/README.md`  
**Size:** 1445 bytes · **Lines:** 38 · **SHA-256:** `9e206636f6b82dee3b3b6882fe955075d8c6ed6b5f77bba896850382a44441f2`

# Critical stability campaign — 100 spectra × 20 seeds

**Sample:** 100 spectra from `lg3500-cathode-eis` (72) and
`zenodo-21700-eis` (28).  
**Seeds:** 20. **Starts per fit:** 1,024. **Runs:** 2,000 evaluated, 0 rejected.  
**Mode:** quick (1,024 starts), no uncertainty.

## Stability

| metric | value |
| --- | ---: |
| production Top-1 stable in all seeds | 47/100 (47.0 %) |
| raw AICc Top-5 stable in all seeds | 17/100 (17.0 %) |
| production Top-5 stable in all seeds | 17/100 (17.0 %) |
| median modal frequency | 0.950 |
| median entropy (nats) | 0.199 |
| mean raw pairwise Jaccard | 0.755 |
| median raw Jaccard | 0.774 |
| mean production pairwise Jaccard | 0.745 |
| median production Jaccard | 0.761 |

`production Top-1` is the selected circuit. `raw Top-5` is the AICc order after
certification and canonical deduplication, before the parsimony policy.
`production Top-5` applies the frozen window-8 parsimony policy.

## Reading

This is a two-source battery stress test, not a population estimate. The 300-spectrum,
11-seed, 15-bank design is the population estimate (52.7 % canonical Top-1,
23.7 % raw Top-5); the 100-spectrum `batterydev500` panel is a deliberately
hard-case sample (39/100 exact, 49/100 canonical, quadrants
39/0/57/4). The three samples are never pooled.

## Limits

- one battery source (two related datasets);
- quick mode (1,024 starts), no uncertainty;
- rejected spectra stay in the denominator.

---

<a id="doc-143"></a>
### 143. `paper/evidence/stability_design/README.md`

**Path:** `paper/evidence/stability_design/README.md`  
**Size:** 610 bytes · **Lines:** 16 · **SHA-256:** `159419957661301a49e352ee7c980cc2dcf07b7840f94aa366a314cea5ba3c0b`

# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 140/300 (46.7 %) |
| canonical Top-1 stable | 158/300 (52.7 %) |
| class stable | 158/300 (52.7 %) |
| raw Top-5 set stable | 71/300 (23.7 %) |
| median Top-5 Jaccard | 0.667 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.

---

<a id="doc-144"></a>
### 144. `paper/evidence/stability_replication/README.md`

**Path:** `paper/evidence/stability_replication/README.md`  
**Size:** 413 bytes · **Lines:** 12 · **SHA-256:** `88bcc15e45344294415b3034d66a2fa55694f3f01b36e32b8da13895b30bb131`

# Replication stability — 150 spectra × 11 seeds

**Sample:** 150 spectra, fresh draw of the same 15-bank frame. **Seeds:** 11.
**Runs:** 1,650. **Role:** descriptive replication.

| metric | value |
| --- | ---: |
| raw exact stable | 64/150 (42.7 %) |
| canonical Top-1 stable | 70/150 (46.7 %) |
| class stable | 74/150 (49.3 %) |
| raw Top-5 set stable | 29/150 (19.3 %) |
| median Top-5 Jaccard | 0.667 |

---

<a id="doc-145"></a>
### 145. `paper/evidence/top5_uncertainty_150/README.md`

**Path:** `paper/evidence/top5_uncertainty_150/README.md`  
**Size:** 601 bytes · **Lines:** 15 · **SHA-256:** `7fa4a406f28a1899ff4134c39a3b07876e9e92fa233849aa8978c269b42f8946`

# Top-5 per-model profile/bootstrap

**Campaign:** top5-per-model-uncertainty  
**Spectra:** 150; **models:** 750; **bootstrap:** 15000 requested; **profiles:** 6214 points.

| rank | models | with report | bootstrap success | profile finite |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 150 | 79.6 % | 98.3 % |
| 2 | 150 | 150 | 66.3 % | 99.1 % |
| 3 | 150 | 150 | 60.0 % | 97.6 % |
| 4 | 150 | 150 | 61.1 % | 99.5 % |
| 5 | 150 | 150 | 55.4 % | 98.0 % |

The per-model block is available behind `--top5-uncertainty` and is
not enabled by default. The production selector remains the AICc path.

---

<a id="doc-146"></a>
### 146. `paper/figures/final/README.md`

**Path:** `paper/figures/final/README.md`  
**Size:** 1366 bytes · **Lines:** 31 · **SHA-256:** `dd0695984a34eb7823f523cad4f54f4e940956b453d37751dc964855ca6b1bb3`

# Figures

> Generated by `scripts/paper/figures.py` from frozen artefacts.
> SVG and PDF are the vector masters; PNG is at least 3 000 px wide.

| file | sha256 |
| --- | --- |
| `fig01_framework.svg` | `46519423a7a788e4…` |
| `fig01_framework.pdf` | `ff12ef4acbe557d1…` |
| `fig01_framework.png` | `dae98c89374510fc…` |
| `fig02_stability.svg` | `46fc29fb0c9a638e…` |
| `fig02_stability.pdf` | `1f9186b0851dc388…` |
| `fig02_stability.png` | `702dd1529474d9a3…` |
| `fig03_quadrant.svg` | `119a0f517dff4fc3…` |
| `fig03_quadrant.pdf` | `56f621f930a85f2b…` |
| `fig03_quadrant.png` | `7db096b94add57cd…` |
| `fig04_top5.svg` | `0fa4936eda77168a…` |
| `fig04_top5.pdf` | `ed049dd772b46518…` |
| `fig04_top5.png` | `531b08b9275b1f36…` |
| `fig05_identifiability.svg` | `f2f543a05f3096a6…` |
| `fig05_identifiability.pdf` | `07acf1db63a20092…` |
| `fig05_identifiability.png` | `377c0ca575772e20…` |
| `fig06_external.svg` | `aea2a9b7f676cea8…` |
| `fig06_external.pdf` | `6eea87d141afed62…` |
| `fig06_external.png` | `74e1ed3bd44cdf59…` |
| `fig07_drt.svg` | `41bf749d36e2b8bc…` |
| `fig07_drt.pdf` | `8be18c21d6bfaf3e…` |
| `fig07_drt.png` | `504dcc0f22da9880…` |
| `fig08_confirmation.svg` | `b4450bfe3fd722c0…` |
| `fig08_confirmation.pdf` | `a1765a73afd63047…` |
| `fig08_confirmation.png` | `8fafd4414125773e…` |

---

<a id="doc-147"></a>
### 147. `paper/manifests/sealed-originals/README.md`

**Path:** `paper/manifests/sealed-originals/README.md`  
**Size:** 664 bytes · **Lines:** 15 · **SHA-256:** `15d026a5e80ca3011f463431aaf5c6ac0559cd30488a042698bebfbadc13fe4b`

# Sealed originals

Byte-exact copies of the three manifests as they were sealed, before the
copies in `paper/manifests/` were relabelled for the paper. The opening
records pin these bytes:

| opening record | pinned original |
| --- | --- |
| `confirmation-set-a-opened.json` | `confirmation-set-a-manifest.json` |
| `confirmation-set-b-opened.json` | `confirmation-set-b-manifest.json` |
| `sealed-final-test-opened.json` | `sealed-final-test-manifest.json` |

The relabelled copies differ only in the manifest name and in the names of
excluded sets; the sampled spectra are identical. `scripts/paper/seal_check.py`
checks both facts and runs with `make check`.

---

<a id="doc-148"></a>
### 148. `paper/protocols/test-3/DEVELOPMENT.md`

**Path:** `paper/protocols/test-3/DEVELOPMENT.md`  
**Size:** 8458 bytes · **Lines:** 167 · **SHA-256:** `85f7966fe5fb1b6de75ebd741f40a3302fad63a1f6508f6a73852cad03f0b948`

# Engine revision for sealed test 3 — development log

Everything here comes from **development data**, as `PROTOCOL.md` §4
defines it:
* the synthetic validation draw (seed 118294061, and seed 772201944 for a
  second draw);
* the 100 spectra of the critical 100 × 20 sample, split into dev-A and dev-B
  (`development/devA.txt`, `devB.txt`; `devA20.txt` is the first 20 of dev-A);
* already-opened spectra.

No engine has been run on any spectrum of sealed test 3. The numbers are in
`development/results.json`.

The development baseline is a local build of the paper engine (commit
`10bb29f`; same sources as `64f47e0` plus experiment-only CLI flags with
unchanged defaults). Its binary hash differs from the frozen
`24fb7709…`, which exists only on the evaluation machine and is the
baseline of the test itself.

## Results so far

### Synthetic validation draw (seed 118294061)

The endpoint code is the one the test uses (`scripts/test3/endpoints.py`).

| endpoint | baseline | c5 (current HEAD) | gate |
| --- | --- | --- | --- |
| E1 Top-1 truth, in-library KK-consistent (200) | 146 | 161 (+7.5 pp, 95 % CI +3.2 to +11.9) | pass |
| E3 precision of `Resolved` | 0 `Resolved` | 33/34, Wilson lower bound 0.85 | pass |
| E4 out-of-library `Resolved` (78) | 1 | 1 | pass |
| E5 drift → `DataInvalid` (52) | 0 | 0 | **fail** |
| E8 noise-free recognised / false flags | 0 / 0 | 52/52 / 0 of 278 | pass |

How the candidate got there:
* **c3** (noise-free detection and ranking floor): E1 148, E8 passes.
* **c4** (adds the support-set cascade): E3 reaches 35 `Resolved`, but with
  a Wilson lower bound of 0.74, so the gate fails.
* **c5** (adds the classical Randles circuits, the exact-reproduction rule on
  noise-free spectra and the Kramers–Kronig band) passes E3.

The validation draw comes from the same generator as the sealed draw.

### Second synthetic validation draw (seed 772201944)

Run once with c5, unchanged, as a check against rules tuned to one draw. The
first draw, re-run on the evaluation machine, reproduced the numbers above
exactly (the engine is deterministic across machines).

| endpoint | baseline | c5 | gate |
| --- | --- | --- | --- |
| E1 Top-1 truth (200) | 143 | 159 (+8.0 pp, 95 % CI +3.7 to +12.5) | pass |
| E3 precision of `Resolved` | — | 31/33, Wilson lower bound 0.804 | pass |
| E4 out-of-library `Resolved` (78) | — | 2 | pass |
| E5 drift → `DataInvalid` (52) | 0 | 0 | **fail** |
| E8 noise-free recognised / false flags | — | 51/52 / 0 of 278 | pass |

E1, E3, E4 and E8 hold on both draws. E3 has almost no margin. The pooled
precision (64/67) gives about a 20 % chance that a third draw of the same size
fails the Wilson gate. Both wrong `Resolved` runs have a truth ending in `Wo1`
and select the same circuit with a series `C1`, on 29–34 points:

* in `s3-val-0128` (correlated noise) the truth trails by 13.7 AICc;
* in `s3-val-0218` the truth fits at ΔAICc 3.1 but is discarded as not
  converged.

A rule that counts non-converged fits inside the support window as
competitors was evaluated offline and rejected. It blocks 26 of the 33
`Resolved` runs, almost all of them correct: a stalled supermodel at a
boundary, such as `R0-p(R1,C1)` over a true `R0-C1`, is everywhere. In that
band `Wo` is the one-edit supermodel of `C`, and only the generator's prior
separates them. No engine change was made.

### Seed stability (dev-A, 11 seeds, full mode)

On dev-A20, the canonical Top-1 is identical in every seed for:

| variant | stable | McNemar vs baseline | CPU |
| --- | ---: | --- | --- |
| baseline, c5, `--refine-starts 64` | 15/20 | — | 1× |
| `--multistarts 4096` | 16/20 | b = 2, c = 1, p = 0.5 | ~3.7× |
| `--neighbour-rounds 4 --neighbour-starts 1024` | 16/20 | b = 1, c = 0, p = 0.5 | ~1.2× |

On all of dev-A the baseline and c5 are both stable for 33 of 50. On
dev-B, run once at the end, both are stable for the same 25 of 50 spectra
(0 gained, 0 lost). Target 1 (E2) is **not met**: c5 goes to the test with
the baseline's seed stability. Since E5 also fails on both validation draws,
the author decided (2026-11-05) to stop the revision and open the test with
c5. The result will be reported whichever way the gates go.

What the diagnosis shows:
* Most remaining instability is a better circuit two edits away from the modal
  one (14 to 66 AICc units better) that only some seeds discover. These are
  not ties.
* With 4 096 starts, the "neighbour not generated" cause disappears and what
  is left is mostly that discovery.
* Earlier counts of "instability" included aliases (`L0-R0-…` versus
  `R0-L0-…`). The harness now uses `reports.canonical`, the E2 function.

## Decisions taken with the author

* **Protocol:** develop on declared development data and judge on a new sealed
  test. Test 3 was frozen and pushed before the first engine change
  (`10bb29f`, 2026-11-05 15:54:25 UTC).
* **Composition:** synthetic labelled, new measured banks, and unseen spectra
  of used banks. EIS-GPT was dropped because the record has no per-spectrum
  circuit.
* **Gates:** proposed by Claude and accepted.
* **E5 stays as pre-registered** (author's decision, 2026-11-05). It is
  probably unreachable with any Kramers–Kronig test: linear drift of 3–10 %
  is absorbed by Lin-KK and its residual signature matches correlated noise.
  If E5 fails, the candidate is not adopted, and the result is published as a
  negative.

## Hypotheses tested and rejected

* **Admitting neighbour reductions at AICc parity.** dev-A 29/50 against
  32/50 (earlier harness canonical). Reverted.
* **"The screening exhausts the evaluation budget."** False. Production uses
  100 000 evaluations (`candidates.rs::baseline_fit_config`); the maximum
  observed was 68 949. The 256-start multistart blocks belong to neighbour
  fits. The 1 024 library starts are screened in full.
* **More refined starts (`--refine-starts 64`).** No change.
* **Every move around the runners-up (S1, 2026-11-05).**
  * Diagnosis on dev-A, where c5 reproduces 33/50 on the evaluation machine.
    A runner-up of the top 3 explores only its reductions. A diffusion model
    ranked 4th or lower gets every move.
  * Example: in `…0018_SOC45eis`, `struct_3cpeg` ranks 2nd in 10 seeds and
    never tries `+L`. It ranks 6th in one seed and finds `[+L]`, 52 AICc
    better.
  * On dev-A20 (11 seeds) the change gave 13/20 against 15/20 (0 gained,
    2 lost). More moves create more near-tied variants that depend on the
    seed. Reverted.
* **Remaining instability by pattern (dev-A, c5).** 17 unstable spectra:
  * discovery: a much better circuit (ΔAICc 22–311) that one or two seeds
    reach;
  * optimisation: the same circuit at ΔAICc 0 in one seed and 33–70 worse in
    the rest;
  * genuine ties: CPE → C at ΔAICc 2.2–2.5.

  Behind the first two, the parent's library fit varies by up to 60 AICc
  across seeds. That variation decides which models are explored.

## Findings that the paper must reflect

* **The Randles claim.** The baseline library has no classical Randles circuit
  (`R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`); it calls the series forms
  `R0-p(R1,CPE1)-W1/G1` "Randles". Manuscript §2.2 is inaccurate (see
  `DEVIATIONS.md`).
* **`Resolved` was unreachable.** In the baseline, split runs never reach
  `Resolved`, because the old cascade judged competition on the whole Top-5.
* **Lin-KK leniency.** `approximation_limited` downgrades `fail` to
  `conditional_pass` even at a 24 % residual with runs z = −5. Not changed;
  changing it moves `DataInvalid` on measured banks and needs its own
  evaluation.
* **Generator edge case.** `synthetic.py` cannot place three separated arcs in
  a band of about 2 usable decades (seed 772201943). Not fixed, because any
  change of its RNG consumption would break the byte-exact regeneration of the
  sealed draw.

## Engine changes on HEAD (all with unit tests; 488 tests, clippy clean)

| commit | change |
| --- | --- |
| `da99f29` | Lin-KK `noise_free` flag; ranking floor `rss + 2n·(1e-5)²` on noise-free spectra |
| `00159d2` | Support-set cascade (ΔAICc ≤ 8), support envelope, exact-reproduction limit (1e-8) on noise-free spectra |
| `d6e7487` | Kramers–Kronig-consistent band (one edge, ≥ 2/3 of points, ≥ 2 decades, band residual ≤ 0.05); classical Randles W/G in the protected tier; `--max-evaluations` |
| `7db3061` | Development harness, shared endpoint code, synthetic `--seed` |

---

<a id="doc-149"></a>
### 149. `paper/protocols/test-3/DEVIATIONS.md`

**Path:** `paper/protocols/test-3/DEVIATIONS.md`  
**Size:** 3630 bytes · **Lines:** 66 · **SHA-256:** `0d556ac497e347ac25cf0b39d475fc5de0dc860affa9c8766a290ee6482da05c`

# Sealed test 3 — deviations

Departures from `PROTOCOL.md`, recorded as they are found (date, description,
effect on the endpoints).

## 2026-11-05 — truth match: canonical function (clarification, before any run)

`PROTOCOL.md` §6 says the truth match uses "the engine's canonical signature".
The engine's CLI does not expose that signature for an arbitrary expression
such as a truth circuit. Every earlier truth metric of the paper and the
confirmation sets used `scripts/evaluation/reports.canonical`:
`v3_1_confirmation.run_one` calls it on both the selection and the truth.

Test 3 therefore uses the same function, through
`scripts/test3/endpoints.py::truth_match`. It sorts commutative children,
drops instance indices and strips a leading series resistance.

Effect on the endpoints: none intended; this is the convention of every
earlier truth result. Recorded before any engine run on the sealed sample.

## 2026-11-05 — two "in-library" topologies were not in the baseline library (finding, before any run)

`PROTOCOL.md` §3 lists among the 20 in-library topologies "Randles with W"
and "Randles with G", which the sealed draw spells as the classical Randles
circuits `R0-p(CPE1,R1-W1)` and `R0-p(CPE1,R1-G1)` (diffusion in series with
the charge-transfer resistance, inside the double-layer branch). The
baseline engine's library carries only the series forms
`R0-p(R1,CPE1)-W1` and `R0-p(R1,CPE1)-G1`, which it names "Randles". It
reaches the classical form only when the neighbourhood search happens to
construct it. The paper's statement that the library "always includes the
Randles circuit with a Warburg and with a Gerischer element" is therefore
inaccurate for the baseline. It will be corrected in the manuscript.

Found on the validation draw (seed 118294061) while developing the candidate.
The candidate adds both classical forms to the protected diffusion tier.

Effect on the endpoints: none of the populations or gates change. Two of the
20 in-library topologies (24 of the 240 in-library spectra, 20 of the 200 in
the E1/E3 population) are absent from the baseline's own library. That is
part of what the paired comparison measures and is reported with it.

## 2026-11-05 — analysis details fixed in `analyse.py` (clarification, before the opening)

`PROTOCOL.md` §6 lists the endpoints but leaves the following details open.
They are fixed in `scripts/test3/analyse.py`, whose SHA-256 `bind.py` records
before the opening:

* **Engine failures.** A run that exits with an error is kept as an
  unanswered run in the state `engine_error`. Under §6 a new state counts as
  not `Resolved` and, with no status, as not answered. One failing spectrum
  therefore cannot stop the opening, and it counts against the engine.
* **Top-5 used by the secondary endpoints.** Top-5 truth, raw Top-5
  stability and the Jaccard index read the first five non-discarded entries
  of `final_report.json → ranked`. That is the list `endpoints.read_run`
  already stores.
* **Jaccard.** The mean, over the 55 seed pairs of each spectrum, of the
  Jaccard index of the two Top-5 sets, averaged over the subset.
* **Run time.** The wall time of each engine call. It is summed per part and
  engine, with 14 calls in parallel on the evaluation machine.
* **Bank-macro averages.** The mean over banks of each bank's coverage and of
  each bank's median held-out relative RMSE.
* **Baseline values for the candidate-only gates.** E3, E4 and E5, and the
  absolute E6/E7 thresholds, are also computed for the baseline. They are
  reported as secondary values.

Effect on the endpoints: none on the primary gates.

---

<a id="doc-150"></a>
### 150. `paper/protocols/test-3/PROTOCOL.md`

**Path:** `paper/protocols/test-3/PROTOCOL.md`  
**Size:** 10797 bytes · **Lines:** 232 · **SHA-256:** `742f1fd5806727fa9974b903c5d48e43faeadcbd4d426be31302c79d3f1423f5`

# Sealed test 3 — pre-registered protocol

**Status:** frozen before any change of the engine. Its SHA-256 is recorded in
`paper/manifests/test-3-manifest.json`; a change of this file after the freeze
invalidates the test.

## 1. Purpose

The paper's evidence is weak where it matters most (`paper/MANUSCRIPT.md`
§4.3). The re-evaluation sets B and C and the held-out front chose the final
configuration. The prospective test 2 failed its coverage gate on banks whose
earlier sample had informed a rule. The decision states were never checked
against spectra of known circuit. The seed instability is mainly seed-dependent
candidate discovery.

The engine will be revised to address four weaknesses:
1. seed-dependent candidate discovery;
2. ranking on spectra without measurement noise;
3. decision states that were never validated against known circuits;
4. coverage on new measurement domains.

Test 3 is the evidence on which the revised engine (the **candidate**) is
judged against the frozen engine of the paper (the **baseline**). Its sample is
fixed before the revision starts, so no change can have been tuned on it.

## 2. Engines

* **Baseline:** the paper's final engine, binary SHA-256
  `24fb770971ed609d36e606d16afd0b116716766ccbf6ea989383e5cc49d414ec` (repository
  commit `64f47e0`). That binary exists only on the evaluation machine; the test
  must use it and no rebuild.
* **Candidate:** the revised engine. Its binary SHA-256 is bound to the manifest
  by `scripts/test3/bind.py` in a separate commit, pushed before the opening
  (phase 2 of the seal). The analysis script `scripts/test3/analyse.py` is
  committed in the same binding commit.

Both engines run every spectrum of the test with the same configuration (§5).

## 3. Sample

All three parts are frozen by `scripts/test3/freeze.py` (seed 902317455).

### S — labelled synthetic spectra (330)

Generated by `scripts/test3/synthetic.py --draw sealed` with `pyimpspec`, an
implementation independent of the engine. The configuration is in
`paper/protocols/test-3/synthetic.json`.

* **In-library (240):** 20 topologies, 12 spectra each. These are the 16
  `frozen500` topologies plus Randles with W, Randles with G, two arcs with a
  finite-length Warburg tail, and three arcs. The truth is the engine expression.
* **Out-of-library (90):** 6 shapes, 15 spectra each: Havriliak–Negami arc,
  de Levie porous electrode, blocking transmission line with a CPE boundary,
  fractal Gerischer, anomalous finite Warburg and modified inductor. They have
  no exact expression in the production library.
* **Noise strata.** Each topology is split across the same strata:
  * `none`: exact values, no noise;
  * `proportional`: Gaussian, σ = 0.1–1 % of |Z|;
  * `floor`: proportional plus an absolute floor;
  * `correlated`: AR(1), ρ = 0.8, across frequency;
  * `drift`: the resistances drift linearly by 3–10 % during a high-to-low
    sweep, so the spectrum violates Kramers–Kronig.

  In-library topologies get 2/4/2/2/2 spectra per stratum (in the order above);
  out-of-library topologies get 2/7/2/2/2.
* **KK-consistent strata:** `none`, `proportional`, `floor` and `correlated`.

The mapping between `pyimpspec` and the engine was verified on a separate
validation draw (seed 118294061, never part of the test). Every in-library
topology was refitted without noise to a relative RMSE of about 1e-15 with its
truth circuit as the only candidate (§9).

### M — new measured banks (150)

These banks come from groups and instruments that no part of the work has
used. Their adapters were written from the file formats alone; the engine has
not been run on any of their spectra.

* `soec-graz-stack`: Mendeley 10.17632/n78tkm784n, a solid oxide electrolysis
  stack under 100 operating conditions.
* `pouch-wind-64ah`: Zenodo 17746533, a 64 Ah NMC/graphite pouch cell at
  0–45 °C.
* `perovskite-urjc`: Zenodo 17358727, a perovskite solar cell in the dark at
  six biases.
* `metsupercap-edlc`: the MetSuperCap open database from INRIM and WE, EDLC
  supercapacitors.

Allocation is proportional to the square root of the bank size, with at least
two spectra per bank. MetSuperCap spectra are clustered by cell, so results
are reported per bank as well as pooled.

### U — never-opened spectra of used banks (150)

U draws from two groups of banks:
* measured banks used by the paper (`bronze-conservation`, `buchicchio`,
  `single-dispersion`, `wisconsin-panasonic`, `zenodo-21700-eis`);
* the 23-bank pool of the prospective tests.

Every spectrum that any per-spectrum campaign of the work opened is excluded:
* the paper banks;
* every manifest in `paper/manifests/`;
* the design and replication samples;
* the 100 × 20 sample;
* the 172 tuning spectra;
* the expert-panel bank.

U tests generalisation to unseen spectra of exposed banks. It does not test new
domains.

### Stability subset (60)

30 spectra of M and 30 of U, drawn at the freeze.

## 4. Data governance during the revision

Allowed for development:
* every spectrum that the work has already opened;
* the synthetic validation draw;
* `frozen500` and `eisbench-d`;
* new synthetic draws with seeds other than the sealed one;
* unsampled spectra of the U banks.

Forbidden until the opening:
* the sealed S draw;
* **any** spectrum of the four M banks, sampled or not;
* the sampled U spectra.

No engine may be run on them, and their files are not inspected beyond format
checks. A breach is reported as a deviation (§8) and the affected part is
reported as non-prospective.

## 5. Run configuration (both engines)

* **S, M and U:** one run per spectrum.
  * Full mode, 1 024 starts, root seed 42.
  * `random-log-frequency` split, 20 %, split seed 7: the configuration of the
    re-evaluation sets and of the earlier prospective tests.
* **Stability subset:** 11 seeds (42 and 1–10), full mode, no split.
* **No configuration flag** beyond those defaults is set for either engine.

## 6. Endpoints and gates

Definitions:
* **Answered:** status not `Rejected` and training subset not structurally
  insufficient.
* **`Resolved`:** the run passes every check of the validity axis.
* **New states:** any state the candidate adds counts as not `Resolved`, and as
  answered only when its status is not `Rejected`.
* **Truth match:** canonical topology equality (the engine's canonical
  signature).
* **Interval methods:**
  * Wilson 95 % score intervals for single proportions;
  * Newcombe's hybrid score interval (method 10) for paired differences;
  * exact one-sided McNemar for paired superiority.

The candidate is adopted only if **every** primary gate passes. Requiring all
of them (an intersection–union rule) needs no multiplicity correction.

| id | endpoint | population | gate (candidate) |
| --- | --- | --- | --- |
| E1 | Top-1 truth | S in-library, KK-consistent strata (200) | paired difference vs baseline: lower 95 % bound > −0.05 (non-inferiority) |
| E2 | canonical Top-1 identical in all 11 seeds | stability subset (60) | higher than baseline, exact one-sided McNemar p < 0.05 |
| E3 | precision of `Resolved` | S in-library, KK-consistent, candidate-`Resolved` runs | at least 20 such runs, and Wilson lower bound ≥ 0.80 |
| E4 | false certainty | S out-of-library, KK-consistent (78) | `Resolved` share ≤ 0.10 |
| E5 | drift detection | S `drift` stratum (52) / S KK-consistent (278) | `DataInvalid` sensitivity ≥ 0.70 and false `DataInvalid` ≤ 0.05 |
| E6 | coverage and error, new banks | M (150) | answered ≥ 0.90; answered ≥ baseline − 0.03; median held-out relative RMSE ≤ 8.9e-3 |
| E7 | coverage and error, unseen spectra | U (150) | same three gates as E6 |
| E8 | noise-free recognition | S `none` (52) / S noisy strata (278) | the report marks the spectrum as noise-free in ≥ 0.90 of `none` and ≤ 0.05 of noisy runs |

Why these gates:

* **E1** stops a gain in stability or abstention from being bought with
  accuracy. The 5-point margin is the smallest that 200 paired spectra can
  resolve.
* **E2** is the claim the revision exists to make, so it is a superiority test.
* **E3** validates the state the paper uses to say "trust one circuit". A state
  that fires fewer than 20 times cannot be validated, so the gate fails in that
  case.
* **E4** checks that `Resolved` does not certify a circuit the truth does not
  contain.
* **E5** checks that the full-spectrum Lin-KK flags non-stationary data without
  rejecting valid data.
* **E6 and E7** keep the coverage and error gates of the earlier tests, for
  continuity, and add non-inferiority against the baseline.
* **E8** checks the target 2 revision. The baseline has no such flag, so E8 is
  a candidate-only gate.

Secondary endpoints, reported for both engines with no gate:
* Top-5 truth;
* the Top-1 truth of every stratum;
* the `Resolved` rate per class and stratum;
* the state distribution;
* coverage, error and states per bank, including bank-macro averages;
* raw Top-5 stability and Jaccard on the stability subset;
* run time.

## 7. Decision and reporting commitments

* **If every primary gate passes,** the candidate becomes the paper's engine.
  The paper then reports test 3 as its prospective evidence and keeps tests 1
  and 2 as history.
* **If any gate fails,** the baseline stays the paper's engine. The candidate
  and its test-3 results are reported as a negative result.
* **In both cases,** both engines' values for every primary and secondary
  endpoint are published.
* **After the opening,** no endpoint, population, gate or analysis is added,
  removed or redefined.
* **The test is opened once.** Re-running it with another binary is a replay
  and is labelled as such.

## 8. Deviations

Any departure from this protocol is recorded in
`paper/protocols/test-3/DEVIATIONS.md` before the opening, or as soon as it is
found. Each entry gives its date, a description and its effect on the
endpoints.

## 9. Recorded before the freeze

* **Validation of the `pyimpspec`–engine mapping** (validation draw, `none`
  stratum, truth circuit as the only candidate):
  * 33 of 40 spectra reached a relative RMSE below 1e-14 in quick mode;
  * in full mode, 6 of the other 7 did as well.
  * The seventh, a three-arc circuit (`s3-val-0229`), stayed at 7e-4 even with
    1 024 starts. That is a failure of the optimiser on the true circuit, not a
    mapping error, and it is development material for revision target 1.
* **Components considered and dropped:**
  * **EIS-GPT:** its Zenodo record publishes the spectra and the unique
    topologies, but not the circuit of each spectrum, so no truth exists.
  * **LiBforSecUse:** MATLAB opaque objects that cannot be read without MATLAB.
  * **ECSIM PEM:** no frequency column.
  * **Bisquert 2024:** Mathematica notebooks only.

---

<a id="doc-151"></a>
### 151. `paper/protocols/test-4/DEVIATIONS.md`

**Path:** `paper/protocols/test-4/DEVIATIONS.md`  
**Size:** 864 bytes · **Lines:** 19 · **SHA-256:** `9def00a664d69ce7107b1d8d57bb852d5fc1ca1ddf4be8cf3b28220a014a52f3`

# Sealed test 4 — deviations

Departures from `PROTOCOL.md`, recorded as they are found (date, description,
effect on the endpoints).

## 2026-11-05 — sealed synthetic seed (before the freeze)

The generator cannot place three separated arcs in a band of about two
usable decades for some seeds, and then exits with an error (the known edge
case of `scripts/test3/synthetic.py`, `paper/protocols/test-3/DEVELOPMENT.md`).
The generator is not changed, so the test-3 draw stays byte-exact.

The sealed seed was therefore drawn at random (Python `secrets`) until the
generator completed. The first try and two more random seeds failed; the
fourth seed succeeded. The only thing observed was whether the generator
exited without an error. The probe output was deleted unread, and the frozen
draw was generated again by `freeze.py`.

Effect on the endpoints: none.

---

<a id="doc-152"></a>
### 152. `paper/protocols/test-4/PROTOCOL.md`

**Path:** `paper/protocols/test-4/PROTOCOL.md`  
**Size:** 8298 bytes · **Lines:** 182 · **SHA-256:** `357c592555f879f4372c14484440ce7d4b68686be33d890e44dd58ea6e8493f1`

# Sealed test 4 — pre-registered protocol

**Status:** frozen before any change of the engine made after test 3. Its
SHA-256 is recorded in `paper/manifests/test-4-manifest.json`. A change of
this file after the freeze invalidates the test.

## 1. Purpose

Test 3 judged a first revision of the engine and did not adopt it
(`paper/evidence/test-3/summary.json`):
* it passed E1, E4, E6 and E8;
* it failed E2 (seed stability), E3 (precision of `Resolved`), E5 (drift
  detection) and E7 (coverage on unseen spectra of used banks).

Development continues on every opened spectrum, test 3 included. Test 4 judges
the next candidate. It keeps the endpoints, populations and gates of test 3
unchanged, so the two tests are directly comparable. Its sample is fixed
before the new revision starts, so no change can have been tuned on it.

## 2. Engines

* **Baseline:** the paper's final engine, binary SHA-256
  `24fb770971ed609d36e606d16afd0b116716766ccbf6ea989383e5cc49d414ec`. It is
  the same binary as in test 3, run on the evaluation machine with no rebuild.
* **Candidate:** the revised engine. Its binary SHA-256 and the SHA-256 of the
  analysis code are bound to the manifest by `scripts/test3/bind.py` in a
  separate commit, pushed before the opening (phase 2 of the seal). The
  analysis is `scripts/test3/analyse.py`, applied to this manifest.

Both engines run every spectrum of the test with the same configuration (§5).

## 3. Sample

All three parts are frozen by `scripts/test4/freeze.py` (seed 311752086).

### S — labelled synthetic spectra (330)

Generated by `scripts/test3/synthetic.py --draw sealed --config
paper/protocols/test-4/synthetic.json`. The generator and its configuration
are those of test 3; only the sealed seed is new and is never used for
development. The design is the same as test 3:
* 240 in-library spectra (20 topologies × 12);
* 90 out-of-library spectra (6 shapes × 15);
* the same noise strata and allocation;
* KK-consistent strata `none`, `proportional`, `floor` and `correlated`.

### M — never-opened spectra of the new banks of test 3 (150)

The never-opened spectra of `soec-graz-stack` and `metsupercap-edlc`. The
other two new banks of test 3 (`pouch-wind-64ah`, `perovskite-urjc`) have no
spectrum left.

These banks are **no longer new domains**. Test 3 opened 45 and 89 of their
spectra, and the development may use those. M therefore tests unseen spectra
of two banks whose test-3 sample is known.

Allocation is proportional to the square root of the remaining pool, with at
least two spectra per bank.

### U — never-opened spectra of used banks (150)

Drawn from the banks and with the rules of test 3. In addition, every spectrum
that test 3 opened is excluded.

### Stability subset (60)

30 spectra of M and 30 of U, drawn at the freeze.

## 4. Data governance during the revision

Allowed for development:
* every spectrum already opened, including all of test 3 (S, M, U and the
  stability subset);
* the synthetic validation draw and new synthetic draws with seeds other than
  the sealed seeds of tests 3 and 4;
* `frozen500` and `eisbench-d`;
* unsampled spectra of the U banks.

Forbidden until the opening:
* the sealed S draw of test 4;
* **every** never-opened spectrum of `soec-graz-stack` and `metsupercap-edlc`,
  sampled or not;
* the sampled U spectra.

No engine may be run on them, and their files are not inspected beyond format
checks. A breach is reported as a deviation (§8), and the affected part is
reported as non-prospective.

## 5. Run configuration (both engines)

* **S, M and U:** one run per spectrum.
  * Full mode, 1 024 starts, root seed 42.
  * `random-log-frequency` split, 20 %, split seed 7: the configuration of the
    re-evaluation sets and of the earlier prospective tests.
* **Stability subset:** 11 seeds (42 and 1–10), full mode, no split.
* **No configuration flag** beyond those defaults is set for either engine.

## 6. Endpoints and gates

Definitions:
* **Answered:** status not `Rejected` and training subset not structurally
  insufficient.
* **`Resolved`:** the run passes every check of the validity axis.
* **New states:** any state the candidate adds counts as not `Resolved`, and as
  answered only when its status is not `Rejected`.
* **Truth match:** canonical topology equality (the engine's canonical
  signature).
* **Interval methods:**
  * Wilson 95 % score intervals for single proportions;
  * Newcombe's hybrid score interval (method 10) for paired differences;
  * exact one-sided McNemar for paired superiority.

The candidate is adopted only if **every** primary gate passes. Requiring all
of them (an intersection–union rule) needs no multiplicity correction.

| id | endpoint | population | gate (candidate) |
| --- | --- | --- | --- |
| E1 | Top-1 truth | S in-library, KK-consistent strata (200) | paired difference vs baseline: lower 95 % bound > −0.05 (non-inferiority) |
| E2 | canonical Top-1 identical in all 11 seeds | stability subset (60) | higher than baseline, exact one-sided McNemar p < 0.05 |
| E3 | precision of `Resolved` | S in-library, KK-consistent, candidate-`Resolved` runs | at least 20 such runs, and Wilson lower bound ≥ 0.80 |
| E4 | false certainty | S out-of-library, KK-consistent (78) | `Resolved` share ≤ 0.10 |
| E5 | drift detection | S `drift` stratum (52) / S KK-consistent (278) | `DataInvalid` sensitivity ≥ 0.70 and false `DataInvalid` ≤ 0.05 |
| E6 | coverage and error, new banks | M (150) | answered ≥ 0.90; answered ≥ baseline − 0.03; median held-out relative RMSE ≤ 8.9e-3 |
| E7 | coverage and error, unseen spectra | U (150) | same three gates as E6 |
| E8 | noise-free recognition | S `none` (52) / S noisy strata (278) | the report marks the spectrum as noise-free in ≥ 0.90 of `none` and ≤ 0.05 of noisy runs |

Why these gates:

* **E1** stops a gain in stability or abstention from being bought with
  accuracy. The 5-point margin is the smallest that 200 paired spectra can
  resolve.
* **E2** is the claim the revision exists to make, so it is a superiority test.
* **E3** validates the state the paper uses to say "trust one circuit". A state
  that fires fewer than 20 times cannot be validated, so the gate fails in that
  case.
* **E4** checks that `Resolved` does not certify a circuit the truth does not
  contain.
* **E5** checks that the full-spectrum Lin-KK flags non-stationary data without
  rejecting valid data.
* **E6 and E7** keep the coverage and error gates of the earlier tests, for
  continuity, and add non-inferiority against the baseline.
* **E8** checks the target 2 revision. The baseline has no such flag, so E8 is
  a candidate-only gate.

Secondary endpoints, reported for both engines with no gate:
* Top-5 truth;
* the Top-1 truth of every stratum;
* the `Resolved` rate per class and stratum;
* the state distribution;
* coverage, error and states per bank, including bank-macro averages;
* raw Top-5 stability and Jaccard on the stability subset;
* run time.

## 7. Decision and reporting commitments

* **If every primary gate passes,** the candidate becomes the paper's engine.
  The paper then reports test 4 as its prospective evidence and keeps tests
  1, 2 and 3 as history.
* **If any gate fails,** the baseline stays the paper's engine. The candidate
  and its test-4 results are reported as a negative result.
* **In both cases,** both engines' values for every primary and secondary
  endpoint are published.
* **After the opening,** no endpoint, population, gate or analysis is added,
  removed or redefined.
* **The test is opened once.** Re-running it with another binary is a replay
  and is labelled as such.

## 8. Deviations

Any departure from this protocol is recorded in
`paper/protocols/test-4/DEVIATIONS.md` before the opening, or as soon as it is
found. Each entry gives its date, a description and its effect on the
endpoints.

## 9. Relation to test 3

* **Endpoint definitions** are those of test 3 (§6, and the clarifications in
  `paper/protocols/test-3/DEVIATIONS.md`). The truth match uses
  `scripts/evaluation/reports.canonical`. The `analyse.py` details recorded
  there apply unchanged.
* **Test 3 stays a closed result.** Re-running the test-3 sample with a new
  binary is a replay and is labelled as such.

---

<a id="doc-153"></a>
### 153. `paper/submission/author_contributions.md`

**Path:** `paper/submission/author_contributions.md`  
**Size:** 362 bytes · **Lines:** 8 · **SHA-256:** `191ab0588626593394807ad49dfa9503e130aad510a20d24f259fe1863a760bb`

# Author contributions

**José Iván González** — conceptualization, methodology, software, formal
analysis, data curation, writing (original draft), writing (review and
editing), visualization, project administration.

The template follows the CRediT taxonomy. A second author, if added, must have
their contribution stated explicitly; no ghost authorship.

---

<a id="doc-154"></a>
### 154. `paper/submission/checklist.md`

**Path:** `paper/submission/checklist.md`  
**Size:** 2078 bytes · **Lines:** 45 · **SHA-256:** `eae75fff6d28b21957f2c0a6b97f204b33ca984cd01a045a238b9551ed74413c`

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
- [x] Identifiability reported per parameter and per topology; the local covariance warning is a screen, not a structural test.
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

<a id="doc-155"></a>
### 155. `paper/submission/code_availability.md`

**Path:** `paper/submission/code_availability.md`  
**Size:** 654 bytes · **Lines:** 11 · **SHA-256:** `cc80e42c49ec9c8fe720035547ffc0a084f071dab74edc37bdb4125ff6d54108`

# Code availability

The Rust engine, the schemas, the paper scripts and the evaluation layer are in
the public repository `https://github.com/jigonzalez930209/eis-infer`. A Python interface (`python/`, package `eis_infer`, with the native extension
`crates/eis-py`) runs the engine in-process and writes a self-contained HTML
report. The reproduction capsule is
`reproduction/`; the smoke test is `make smoke`.
The exact evaluated inputs, labels and manifests are in `datasets/`. The final
artefacts are `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf`,
`paper/tables/final/` and `paper/figures/final/`. An archival release DOI is
assigned at acceptance.

---

<a id="doc-156"></a>
### 156. `paper/submission/conflict_of_interest.md`

**Path:** `paper/submission/conflict_of_interest.md`  
**Size:** 139 bytes · **Lines:** 4 · **SHA-256:** `45fc9a68c8fd1f40bef2076941ae4a8dd75cd88b0b291a9e4bc495d7a837b469`

# Conflict of interest

The author declares no competing financial interest or personal relationship
that could have influenced this work.

---

<a id="doc-157"></a>
### 157. `paper/submission/cover_letter.md`

**Path:** `paper/submission/cover_letter.md`  
**Size:** 3255 bytes · **Lines:** 58 · **SHA-256:** `b192df57b3827fe45f88e207cea3e63061e12ff36106d91c569f0c07e92cbe0d`

# Cover letter

Dear Editor,

Please consider the enclosed manuscript, **“Topological instability, predictive
disagreement and parameter identifiability in automated equivalent-circuit
analysis of impedance spectra”**, for publication in the *Journal of The
Electrochemical Society*.

Equivalent circuits are how most electrochemists turn an impedance spectrum into
a physical interpretation, and the circuit is usually reported as if it were
unique. This manuscript asks whether that report is justified. Its subject is
electrochemical inference from EIS data, not a software release: the software is
the instrument used to measure how stable, predictive and identifiable a
circuit-based interpretation really is.

The answer is that a single circuit is often not an auditable inference. With
more than a thousand starts per candidate, AICc ranking and DRT-derived and
neighbouring candidates, the top-ranked circuit was the same in every one of 20
seeds for 47 of 100 battery spectra and the five-model set for 17, and stable
selections often had parameters that the data did not determine. Almost every
change between seeds came from candidates that one seed found and another did
not, so the instability belongs to the search of the engine as much as to the
data; we measured it with one engine and say so. The
same stored fits recover the generating circuit of 34, 115 or 126 of 147
synthetic spectra depending only on the ranking rule. We therefore propose that
automated EIS analysis report the competing circuits, their stability across
starts, their disagreement on held-out frequencies and the identifiability of
their parameters, with a reason for every abstention.

We report the limits as results. Two frozen re-evaluation sets were answered at
96.7 % and 96.0 %, but they were opened during development and used to choose
the final configuration, and the manuscript says so. We therefore added a
prospective sealed test, frozen and pushed to the public repository before it
was run: 100 new spectra from 19 measurement banks that no evaluation partition
used, although an earlier sample from the same banks had informed one rule of
the engine. It answered 72 % of them, below the 90 % gate. We present this
as a falsification of the transfer of the coverage threshold to new domains, not
as a success; most failures were abstentions with a stated reason, a Lin-KK
inconsistency or no acceptable fit within the library, rather than forced
selections. The manuscript also states that about two fifths of the development
spectra are synthetic or noise-free, and that the decision states have not yet
been checked against spectra of known circuit. Calibrated
intervals, a universal abstention threshold and a calibrated topology
probability were tested and not adopted.

The code, the exact evaluated spectra, the results registry and the reproduction
capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`,
and every spectrum is archived in a normalised Zenodo corpus
(doi:10.5281/zenodo.23835930).

The manuscript is not under consideration elsewhere.

Yours sincerely,

José Iván González
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina
jigonzalez930209@gmail.com

---

<a id="doc-158"></a>
### 158. `paper/submission/data_availability.md`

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

<a id="doc-159"></a>
### 159. `paper/submission/graphical_abstract.md`

**Path:** `paper/submission/graphical_abstract.md`  
**Size:** 1638 bytes · **Lines:** 30 · **SHA-256:** `e347598aa46b76c683074398e9520aedfb2a07cef93bbf64cf8a6bd920dfe8f7`

# Graphical abstract

A three-panel figure.

**Left — the input.** A measured Nyquist and Bode spectrum on a neutral
background. The caption says: *one spectrum, several circuits that fit it*.

**Centre — three separate axes: topological instability, predictive disagreement, parameter identifiability.** A Top-5 candidate table with the
AICc order, and three labelled strips beneath it:

- *Topological* — seed stability of the selected circuit: Top-1 stable on
  47/100 spectra and raw Top-5 stable on 17/100 over 20 seeds.
- *Predictive* — the raw Top-5 disagreement on held-out frequencies, drawn as a
  band around the measured spectrum (a spread, not a calibrated interval).
- *Parametric* — per-parameter states over the Top-5 (within-model stable 2 813,
  topology-dependent 2 061, bound-limited 310, not identifiable 1 030).

A side branch labelled *reference fitted outside the ranking* points to a
separate comparison box. The caption says: *what the report separates, and why
a single circuit hides it*.

**Right — the decision contract.** The states observed on the frozen sets
(`TopologyDependent`, `PredictionUnstable`, `ParametersNotIdentifiable`,
`LibraryInsufficient`, `TrainSubsetInsufficient`, `PredictivelyEquivalent`) with a
reason code on every answered spectrum, and the two promotion results:
re-evaluation sets B and C 96.7 % (145/150) and 96.0 % (96/100), and the prospective sealed test 72.0 % (72/100). Under it,
the sentence: *reproducible is not unique*.

The visual message is that topology, prediction and parameters are different
questions, not a leaderboard. No other software logo appears.

---

<a id="doc-160"></a>
### 160. `paper/submission/highlights.md`

**Path:** `paper/submission/highlights.md`  
**Size:** 690 bytes · **Lines:** 8 · **SHA-256:** `9aad37b05795fc1dd3e9daaf11061c9c121b91fc06b18f114937db80d8a74da9`

# Highlights

- Reports a Top-5 model set with a reason code instead of a single equivalent circuit.
- The selected Top-1 circuit is stable across 20 seeds on 47/100 spectra; the raw Top-5 on 17/100, mostly through seed-dependent candidate discovery.
- Held-out-frequency disagreement among the Top-5 is reported as a spread, never as a calibrated interval.
- Parameter diagnostics separate within-circuit identifiability from cross-circuit interpretation.
- A prospective sealed test on 19 banks outside every evaluation partition answered 72 %, falsifying the transfer of the coverage threshold.
- Engine, schemas, result registry, tables and reproduction capsule are open and auditable.

---

<a id="doc-161"></a>
### 161. `paper/tables/final/README.md`

**Path:** `paper/tables/final/README.md`  
**Size:** 872 bytes · **Lines:** 19 · **SHA-256:** `0a82d13a7215b8c0edb23e21f00aeffcba75ab964c1190cdae44128f2f6a25dc`

# Tables

> Generated by `scripts/paper/tables.py` from frozen artefacts.
> Do not edit by hand; regenerate and compare hashes.

| table | sha256 | bytes |
| --- | --- | ---: |
| `table01_datasets.md` | `177e1b817f23884f…` | 1325 |
| `table02_configuration.md` | `1971870a416cf976…` | 639 |
| `table03_evaluation_history.md` | `e768c8c9762d2a80…` | 913 |
| `table04_stability.md` | `efdc56d4e2729645…` | 595 |
| `table05_starts.md` | `808d2a56885bd3a4…` | 875 |
| `table06_prediction.md` | `88b521328817e7d2…` | 612 |
| `table07_confirmations.md` | `3b97b52a681a3301…` | 787 |
| `table08_identifiability.md` | `76c7755977b314da…` | 462 |
| `table09_drt.md` | `f871d635bb2a2f4e…` | 454 |
| `table10_external.md` | `193ee557305a6ede…` | 608 |
| `table11_negative.md` | `5843d9026200a64d…` | 782 |
| `table12_claims.md` | `d1edd7fa5e46371a…` | 1504 |

---

<a id="doc-162"></a>
### 162. `paper/tables/final/table01_datasets.md`

**Path:** `paper/tables/final/table01_datasets.md`  
**Size:** 1325 bytes · **Lines:** 35 · **SHA-256:** `177e1b817f23884fa626fdf0364cf9b7188edc1c73c393c302f50b76a19a6f9c`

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

The bank composition of re-evaluation sets B and C;
the development banks are listed in Supporting Information S2.

---

<a id="doc-163"></a>
### 163. `paper/tables/final/table02_configuration.md`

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

<a id="doc-164"></a>
### 164. `paper/tables/final/table03_evaluation_history.md`

**Path:** `paper/tables/final/table03_evaluation_history.md`  
**Size:** 913 bytes · **Lines:** 16 · **SHA-256:** `e768c8c9762d2a8039589672653ba57bc49397c43f553f426cb4d61941b3dc71`

# Table 3 — frozen evaluation sets

| set | spectra | answered | coverage | median RMSE | GO gates |
| --- | ---: | ---: | ---: | ---: | --- |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.70e-3 | pass |
| Re-evaluation set A | 150 | 145 | 96.7 % | 4.88e-3 | pass |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.24e-3 | pass |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.14e-3 | pass |
| First prospective sample, replay | 100 | 69 | 69.0 % | 8.11e-3 | fail |
| Prospective sealed test | 100 | 72 | 72.0 % | 6.67e-3 | fail |

All sets are evaluated with the final engine. The four re-evaluation sets were opened
while the engine was developed, so their values are re-evaluations. The first prospective
sample was opened once with an earlier build; the row is a replay with the final engine
and is not prospective. The prospective sealed test was frozen and committed before it
was run, and opened once.

---

<a id="doc-165"></a>
### 165. `paper/tables/final/table04_stability.md`

**Path:** `paper/tables/final/table04_stability.md`  
**Size:** 595 bytes · **Lines:** 9 · **SHA-256:** `efdc56d4e2729645fe430730d3de6027e1f8a5abcd310f82694029a24b325d34`

# Table 4 — multiseed stability

| campaign | spectra | seeds | starts | Top-1 selected | raw Top-5 | production Top-5 | median Jaccard raw | median Jaccard production | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 × 20 full budget | 100 | 20 | 1024 | 47.0 % (47/100) | 17.0 % (17/100) | 17.0 % (17/100) | 0.774 | 0.761 | 0.199 |

`Top-1 selected` is the production decision; `raw Top-5` is the AICc
order before the parsimony policy; `production Top-5` applies the frozen
window-8 policy. Stability is exact canonical stability in all seeds.

---

<a id="doc-166"></a>
### 166. `paper/tables/final/table05_starts.md`

**Path:** `paper/tables/final/table05_starts.md`  
**Size:** 875 bytes · **Lines:** 24 · **SHA-256:** `808d2a56885bd3a47f0a127cfb0b513af5578c023caeac7b353b97bec62001f3`

# Table 5 — starts and optimizer strategies

## Start budget

| starts | runs | same Top-1 as 1 024 | median entropy |
| ---: | ---: | ---: | ---: |
| 32 | 1000 | 56.9 % | 0.509 |
| 128 | 1000 | 67.8 % | 0.540 |
| 512 | 1000 | 87.7 % | 0.099 |
| 1024 | 1000 | 100.0 % | 0.199 |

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

<a id="doc-167"></a>
### 167. `paper/tables/final/table06_prediction.md`

**Path:** `paper/tables/final/table06_prediction.md`  
**Size:** 612 bytes · **Lines:** 13 · **SHA-256:** `88b521328817e7d25a4e0bac8641c75913c4f3e8a9c103d5e66baf0b71f4bc88`

# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.69e-3 | 0.235 | 97.3 % | 7 |
| block | 300 | 4.47e-3 | 0.090 | 97.0 % | 7 |
| high-tail | 300 | 2.33e-2 | 1.397 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.287 | 99.0 % | 0 |
| random-log-frequency | 300 | 4.37e-3 | 0.188 | 96.7 % | 7 |
| leave-one-decade-out | 300 | 6.14e-3 | 0.142 | 99.0 % | 0 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.

---

<a id="doc-168"></a>
### 168. `paper/tables/final/table07_confirmations.md`

**Path:** `paper/tables/final/table07_confirmations.md`  
**Size:** 787 bytes · **Lines:** 12 · **SHA-256:** `3b97b52a681a330156a7fd7aea0c48cec09e7359448d005ac6e4c43374b9c67b`

# Table 7 — re-evaluation sets and the prospective test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.70e-3 | 100 % | NA | NA | 20 |
| Re-evaluation set A | 150 | 145 | 96.7 % | 4.88e-3 | 100 % | 0 | 5 | 9 |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.24e-3 | 100 % | 0 | 5 | 10 |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.14e-3 | 100 % | 0 | 4 | 6 |
| First prospective sample, replay | 100 | 69 | 69.0 % | 8.11e-3 | 100 % | 18 | 3 | 0 |
| Prospective sealed test | 100 | 72 | 72.0 % | 6.67e-3 | 100 % | 16 | 3 | 0 |

Denominators are the full set; failures are never dropped.

---

<a id="doc-169"></a>
### 169. `paper/tables/final/table08_identifiability.md`

**Path:** `paper/tables/final/table08_identifiability.md`  
**Size:** 462 bytes · **Lines:** 19 · **SHA-256:** `76c7755977b314daaa7238f96a771f2e080c8488aac2ead07ff0f788e334c55d`

# Table 8 — topology-conditioned identifiability

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2813 |
| `topology_dependent` | 2061 |
| `bound_limited` | 310 |
| `not_identifiable` | 1030 |

| quantity | value |
| --- | ---: |
| spectra | 150 |
| models | 750 |
| parameters | 6214 |
| bootstrap samples | 9669/15000 |
| finite profiles | 6121/6214 |

Identifiability is local and conditioned on the model; it is not a
structural guarantee.

---

<a id="doc-170"></a>
### 170. `paper/tables/final/table09_drt.md`

**Path:** `paper/tables/final/table09_drt.md`  
**Size:** 454 bytes · **Lines:** 10 · **SHA-256:** `f871d635bb2a2f4ed820d38e26b96d4cfc443228c6a158a5ac2fc2fb1352daaa`

# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 18 | 222/304 | 228/304 | — | 424 |
| no-drt | 304 | 15 | 195/304 | 200/304 | — | 396 |

Paired AICc: no-DRT better in 6, worse in 36, tie in 262 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.

---

<a id="doc-171"></a>
### 171. `paper/tables/final/table10_external.md`

**Path:** `paper/tables/final/table10_external.md`  
**Size:** 608 bytes · **Lines:** 11 · **SHA-256:** `193ee557305a6edec9a3c2c26d3281c77e529100fd2168c8e569bf04b97c43a8`

# Table 10 — external comparison by track

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | 160/160 | max relative complex error 1.53e-15 |
| same-topology fitting | pyimpspec 5.2.0 | 480/480 | median relative RMSE 5.69e-3; RSS 3.23e-5 |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 agreement 62/147; truth 34 vs 56 |
| native workflow | AutoEIS 0.0.44 | 147 | answered 147 vs 109; canonical truth 126 vs 11 |

The comparison is descriptive: unsupported families, reduced budgets and
equal-CPU subsets are documented in `paper/MANUSCRIPT.md`.

---

<a id="doc-172"></a>
### 172. `paper/tables/final/table11_negative.md`

**Path:** `paper/tables/final/table11_negative.md`  
**Size:** 782 bytes · **Lines:** 12 · **SHA-256:** `5843d9026200a64dd1a48a21058ef01205b64aaeb5772a51e0a55f4241edb0e2`

# Table 11 — negative decisions

| proposal | evidence | result | decision |
| --- | --- | --- | --- |
| Calibrated probabilistic intervals | ±5-point calibration band | missed on at least one scheme | not adopted |
| Universal abstention | cross-bank transfer | fails | not adopted |
| Calibrated topology probability | 192-spectrum audit | ECE 0.055–0.078 > 0.05 | not adopted |
| Adaptive start budget | 50 × 20 × 4 budgets | 93.0 % at 0.98× cost | rejected |
| Alternative optimizers | six-strategy pilot | none dominates | not promoted |
| Alternative DRT solvers | 100-spectrum audit | none promoted | not promoted |
| Predictive tie-break | policy grid | no policy dominates | not promoted |
| Universal superiority | external tracks | not demonstrated | forbidden |

---

<a id="doc-173"></a>
### 173. `paper/tables/final/table12_claims.md`

**Path:** `paper/tables/final/table12_claims.md`  
**Size:** 1504 bytes · **Lines:** 18 · **SHA-256:** `d1edd7fa5e46371aed953d872d8714a714557077dd1c87ca7f84665a047f92e8`

# Table 12 — claims matrix

| claim | evidence ID | value | scope | status |
| --- | --- | --- | --- | --- |
| Re-evaluation set B confirmation coverage | `R-CORR2-COVERAGE` | 96.7 % (145/150) | confirmation-set-b | certified |
| Re-evaluation set B median held-out relative RMSE (train-only fit) | `R-CORR2-RMSE` | 5.24e-3 | confirmation-set-b | certified |
| Re-evaluation set B Top-5 truth | `R-CORR2-TOP5` | 90.0 % (9/10) | confirmation-set-b | certified |
| Re-evaluation set C coverage | `R-FINAL-COVERAGE` | 96.0 % (96/100) | sealed-final-test | certified |
| Re-evaluation set C median held-out relative RMSE (train-only fit) | `R-FINAL-RMSE` | 6.14e-3 | sealed-final-test | certified |
| Re-evaluation set C Top-5 truth | `R-FINAL-TOP5` | 100.0 % (6/6) | sealed-final-test | certified |
| First re-evaluation set coverage | `R-FIRST-COVERAGE` | 97.3 % (146/150) | first-confirmation | certified |
| First re-evaluation set Top-5 truth on the labelled subset | `R-FIRST-TOP5` | 95.0 % (19/20) | first-confirmation | certified |
| Seed-stable canonical topology | `R-SEED-CANONICAL` | 49.0 % (49/100) | seed_stability | certified |
| Seed-stable canonical top-1 | `R-SEED-TOP1` | 39.0 % (39/100) | seed_stability | certified |
| Development certified positive relation | `R-DEV-CPR` | 84.5 % (2 477/2 931) | development | certified |
| Held-out certified positive relation | `R-HELD-CPR` | 32.5 % (26/80) | internal_held_out | certified |

Every value resolves to `paper/results_registry.json`.

---

<a id="doc-174"></a>
### 174. `python/README.md`

**Path:** `python/README.md`  
**Size:** 2188 bytes · **Lines:** 51 · **SHA-256:** `9655a271009a7e9ce920545f2589b883825b290ffc697e38dfb98ca18e018ee6`

# eis-infer (Python)

Python interface to the EIS-Infer engine. The package has no Python
dependencies. It ships a compiled extension (`eis_infer._eis_infer`, crate
`crates/eis-py`, PyO3 with the stable ABI) that runs the same pipeline as
`eis analyze` in-process. From a source checkout without the extension it falls
back to the `eis` binary and returns the same report.

```bash
# native extension (needs a Rust toolchain)
python -m venv .venv && .venv/bin/pip install maturin
cd python && ../.venv/bin/maturin develop --release

# or, from a source checkout, drive the binary
cargo build --release -p eis-pipeline --bin eis        # or set EIS_BIN
```

```python
import eis_infer

# frequencies in Hz, complex impedance in ohms, capacitive arcs with Z'' < 0
result = eis_infer.analyze(frequency_hz, impedance, mode="full")

result.backend                  # "native" or "cli"
result.decision_status          # "valid" | "qualified" | "rejected"
result.model_set_state          # e.g. "topology_dependent", "library_insufficient"
result.reason_codes             # why the engine answered or abstained
[(m.rank, m.circuit, m.delta_aicc) for m in result.top5]
result.write_html("report.html")  # self-contained Nyquist/Bode + Top-5 table
```

`analyze_file(path)` accepts a CSV or instrument export. `mode` is `diagnose`,
`quick` or `full` (1 024 starts); `multistarts` and `seed` override the budget
and the root seed. `backend="auto"` (default) uses the native extension when it
is installed; `"native"` and `"cli"` force one. `output=` and `extra_args=`
(any `eis analyze` flag) need the binary and therefore select the CLI backend.

The native module and the binary give the same Top-5, ΔAICc and decision
state on the three smoke spectra in every mode (`python/tests`). The Top-5 is
a set of competing hypotheses, not a probability of truth; an abstention is a
result, not an error.

## Development

```bash
cd crates/eis-py && cargo fmt -- --check && cargo clippy --all-targets -- -D warnings
python -m unittest discover -s python/tests -q
```

`crates/eis-py` is its own Cargo workspace (it links libpython), so
`cargo test --workspace` at the repository root does not build it.

---

<a id="doc-175"></a>
### 175. `reproduction/EXPECTED_OUTPUTS.md`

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

<a id="doc-176"></a>
### 176. `reproduction/README.md`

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

<a id="doc-177"></a>
### 177. `scripts/campaigns_v03/CAMPAIGN_PLAN.md`

**Path:** `scripts/campaigns_v03/CAMPAIGN_PLAN.md`  
**Size:** 11116 bytes · **Lines:** 165 · **SHA-256:** `680dc428cf1e856b920fc248141abbdab2cddab59b9178f8cd9a20a2c318a3f9`

# v0.3 re-run of the paper campaigns

Mirror root of the v0.2 evaluation harness (`../eis-infer-rs-v0.2`): copied
`scripts/` (only change: `report_v2.json` → `report.json`, the public engine's
name for the same versioned report), the v0.3 eval binary at
`target/{eval,debug,release}/eis`, `benchmarks/` and `data/` as read-only
links to the archive inputs. No output is written in the archive.

| queue | campaign | script | output |
|---|---|---|---|
| 0 | critical stability 100 × 20 | development/stability_100x20_full.py | development/stability_100x20_full |
| 1 | design 300 × 11, replication 150 × 11, prediction design/replication, seed budget | development/run_large_campaigns.sh | development/{representative300,replication150,predictive_*,seed_budget} |
| 2 | first confirmation, corrected A/B, sealed final test (replays) | development/v3_confirmation.py, v3_1_confirmation.py, v3_1_final_test.py | development/v3_*, v3_1_* |
| 2 | DRT ablation (frozen500, 304 × 2 arms, 128 starts) | development/drt_ablation.py | development/drt_ablation_frozen500_300 |
| 2 | Top-5 uncertainty 150 → identifiability states | development/top5_uncertainty_pilot.py, identifiability_states.py | development/top5_uncertainty_150, identifiability_states |
| 2 | prediction envelope (300 × 6 schemes) | development/split_envelope.py | development/split_envelope_design |
| 2 | frequency holdout; hard-case seeds 100 × 11 → quadrants | evaluation/frequency_holdout.py, seeds.py, stability_quadrants.py | robustness/{frequency_holdout,seeds} |
| 3 | bank pipelines (development 2 969; held-out 80; external 636) | rerun_banks.py | benchmarks/*/{pipeline,pipeline-holdout}_v03 |
| 4 | full-corpus quick pass (142 691) | corpus_by_bank.py | corpus_survey_v03 |
| 5 | reevaluation, parsimony, large-campaign report, internal baselines, robustness (candidates, multistart, weighting), stability causal, equal compute | `run_queue5.sh` (evaluation/*, development/*) | refits on the v0.2 samples; stored-report analyses on the `_v03` trees (`EIS_PIPELINE_TREES=v03`) |

Unchanged (engine-independent): the AutoEIS, pyimpspec and impedance.py tool
sides, the equation-equivalence check and the same-topology controls (a fixed
circuit is fitted exactly as in v0.2).

Independence: the confirmation sets and the sealed final test were opened in
v0.2, so every v0.3 run on them is a replay (`--replay`), and 22 of their
spectra (plus their `frozen500` members) were seen while v0.3 was developed;
results are reported on the full sets and without those spectra.

## State (updated 2026-11-02, second session)

Machine A (12 threads, 71 GB free): the archive was found at
`~/Downloads/eis-infer-rs-v0.2` (30 GB, not 120 GB: it holds no `benchmarks/*/results`
trees and no `paper-evaluation/reevaluation/outcomes.csv`; `setup_mirror.py`
now takes that file from `paper/evidence/reevaluation/`). The binary was built
with the `eval` profile and the mirror lives at `~/eis-mirror-v03`
(outside the repository). Throughput measured there: ~75 engine runs/min with
`--workers 4`.

| campaign | state |
|---|---|
| critical stability 100 x 20 | **done** (first session), `evidence/v0.3/campaigns/stability_100x20_full/` |
| replays: `v3_confirmation`, `v3_1_confirmation` (+ r2), `v3_1_final_test` | **quick queue, running** |
| design 300 x 11 (`representative300`) | **quick queue**, ~900 of 3 300 runs done in the mirror, resumes |
| replication 150 x 11 (`replication150`) | **quick queue**, queued |
| hard-case seeds 100 x 11 + quadrants, frequency holdout | **quick queue**, queued |
| DRT ablation (frozen500, 304 x 2 arms, 128 starts) | **pending, big machine** |
| Top-5 uncertainty 150 -> identifiability states | **pending, big machine** |
| prediction envelope (300 x 6 schemes, 1024 starts) | **pending, big machine** |
| predictive_v2 design / replication, seed budget | **pending, big machine** |
| bank pipelines (2 969 development, 80 held-out, 636 external) | **pending, big machine** |
| full-corpus quick pass (142 691 spectra) | **pending, big machine** |
| queue 5: reevaluation, parsimony, large-campaign report, internal baselines, robustness, stability causal, equal compute | **pending**, needs the `_v03` pipeline trees from the bank pipelines |
| paper integration (registry, Section 3.11, S19, checksums) | **done 2026-11-03** |

### Two queues

* `run_queues_quick.sh` — about 2 h on 12 threads: the replays, design 300 x 11,
  replication 150 x 11, hard-case seeds, quadrants, frequency holdout.
* `run_queues.sh` — everything. Run it on the big machine; every step resumes
  and finished outputs are skipped, so it only does what the quick queue left.
  Steps it repeats inside the quick subset resume from stored reports.

### Running under guards (use this on the laptop)

The 2026-11-02 session froze the machine during a queue. Run every queue through
the guard, which keeps the same commands and `--workers` (so the same results)
but lets the queue use 80 % of the RAM and 80 % of the hardware threads, and
stops it if memory runs out or the CPU package reaches 95 °C:

    nohup scripts/campaigns_v03/guarded_queue.sh scripts/campaigns_v03/run_queues_quick.sh ~/eis-mirror-v03 ~/Downloads/eis-infer-rs-v0.2 > /dev/null 2>&1 &

The heartbeat (temperature, memory, pressure, load, once a minute) is in
`~/eis-mirror-v03/logs/guard.log`. Tune with `EIS_GUARD_CPU_PCT` (default 80 % of the threads, 960 on this laptop),
`EIS_GUARD_TEMP_MAX` (95), `EIS_GUARD_FLOOR_MB` (2048); see the header of
`guarded_queue.sh`. A stopped queue exits with code 3 and writes the reason to
`logs/queues.log`; it resumes with the same command.

Do not stop a queue with a broad `pkill -f`: kill by PID or with a bracketed
pattern (`pkill -f "[r]un_queues"`), otherwise the shell running the command
is killed too. Stop the queue, the `mem-guard.sh` wrapper and the `eis`
processes.

### Keeping the results in this repository

The mirror holds thousands of per-run reports and is not versioned. After a
queue, bring the small result files into the repo:

    scripts/campaigns_v03/collect_results.sh ~/eis-mirror-v03

This copies the top-level summaries / tables / jsonl of each campaign folder to
`evidence/v0.3/campaigns/<campaign>/` (the per-run `runs/` trees stay in the
mirror). The mirror itself can be rebuilt from the archive, the binary and
`setup_mirror.py`, so only these summaries need to travel to the other PC (or
the other PC writes its own and collects them the same way).

## State (updated 2026-11-03, big machine)

Machine B (Xeon E5-2680 v4, 28 threads, 14 GB RAM): archive `~/github/eis-infer-rs-v0.2`
(120 GB), mirror `~/github/eis-infer-v03-eval` (the first-session mirror, kept; its binary
gives byte-identical `ranked`/`decision`/`fits` to the HEAD build). The full `run_queues.sh`
ran 2026-11-02 19:37Z → 2026-11-03 01:46Z under `guarded_queue.sh`; the follow-up reruns
finished 02:10Z. Every summary is in `evidence/v0.3/campaigns/`.

**Done:** queues 0–4 (all campaigns in the table at the top, incl. 3 671 bank re-runs into
`pipeline*_v03/` and the 142 691-spectrum corpus pass).
**Done (2026-11-03 09:32–10:06Z):** queue 5, `run_queue5.sh <mirror>` under the guard:

* Refits (multistart, weighting, baselines `refit` / `refit_holdout` /
  `refit_development_confirmation`, equal compute 14) draw their samples from the
  archived v0.2 pipelines, so they use the v0.2 spectra (checked: identical
  (variant, bank, spectrum) sets for the three baseline refits) and are paired.
* Analyses of the stored bank reports (`run.py all`, thresholds,
  indistinguishability, certified references, parsimony grid, stored baselines,
  large-campaign report) read only the `_v03` trees: `setup_mirror.py` patches
  `discover_banks` to take `pipeline*_v03` when `EIS_PIPELINE_TREES=v03` and to skip
  them otherwise. This rewrites the mirror's copy of the v0.2 `reevaluation/`.
* The `_v03` trees hold 3 671 reports, the v0.2 trees 3 685: 14 v0.2 reports (7
  development, 7 external, all *rejected* in v0.2) have no `run_config.yaml` and were
  not re-run. Compare rejections on the common denominator.
* Equal compute: AutoEIS's side depends on the machine (60 s CPU cap); on this
  Xeon AutoEIS timed out on 14/14 (v0.2 machine: 9 timeouts, 2 answered). Report it
  as a same-machine comparison, not against the v0.2 AutoEIS numbers.

**Paper integration (2026-11-03):** `scripts/paper/v03_registry.py --write` adds the
`R-V03-*` entries to `paper/results_registry.json` (read from `evidence/v0.3/campaigns/`
by JSON pointer; `--check` verifies them). The manuscript reports v0.3 in Section 3.11
and the supplement in S19 (Table S19, v0.2 beside v0.3); Sections 3.1-3.10, Tables 1-6
and the figures stay v0.2. The 100 x 20 comparison uses the harness field of both
versions (production Top-5: 22 -> 17; the v0.2 raw/production split of the release
was derived from reports re-built with a later `top5.rs` and is not reproduced here).

Harness fixes found during the run (all in this directory):
* `setup_mirror.py` patches the mirror's `v3_1_final_test.py` so a replay gates on
  `v3_1_confirmation_r2_replay/`, and `reports.discover_banks` so samples ignore the
  `*_v03` trees (otherwise every spectrum enters the pool twice after `rerun_banks.py`).
* `run_queues*.sh`: `seeds.py --per-category 25`, `frequency_holdout.py --per-split 8`
  (the v0.2 scope: 100 and 24 spectra; the script defaults give 40 and 30) and
  `stability_quadrants.py --write`.
* `corpus_by_bank.py` parses `hints` as an integer before `summarise`.
* `collect_results.sh` skips `stability_100x20` (a v0.2 input copied into the mirror) and
  collects `corpus_survey_v03`.
* `guarded_queue.sh` stops on free disk below `EIS_GUARD_DISK_FLOOR_MB` (4096).
* `setup_mirror.py` patches `external_equal_compute.py` to record the commit as
  `unknown` (the mirror is not a git checkout; the v0.3 run stopped there after the
  runs, and its manifest/README were written from the stored summary).
* `collect_results.sh` collects `reevaluation/` (only once it comes from the `_v03`
  trees), `internal_baselines/` and `external_tools/`, and skips the per-spectrum
  `fit_diagnostics/`.

## Resuming on another machine

1. Have the v0.2 archive (`eis-infer-rs-v0.2`; 30 GB as extracted here, ~120 GB with all `benchmarks/`
   and `paper-evaluation/`) and ~15 GB free for the mirror outputs.
2. Build the eval binary of this repository:
   `cargo build --locked --profile eval --no-default-features -p eis-pipeline --bin eis`.
3. `python3 scripts/campaigns_v03/setup_mirror.py --archive <archive> --mirror <mirror> --binary target/eval/eis`.
4. `scripts/campaigns_v03/run_queues.sh <mirror> <archive>` (~15 h on 28
   threads; every step resumes).
5. Copy each summary into `paper/evidence/` (the mapping is in the table at the
   top; the release copies add only a `note` and a campaign label), regenerate
   the registry in the mirror with `scripts/evaluation/results_registry.py`,
   port its values to `paper/results_registry.json`, then `make tables figures
   paper` and `python3 scripts/paper/checksums.py --write`.

---

<a id="doc-178"></a>
### 178. `scripts/corpus/legacy/README.md`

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

<a id="doc-179"></a>
### 179. `scripts/evaluation/README.md`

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
