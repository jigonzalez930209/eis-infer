# EIS workspace — complete Markdown documentation

> One Markdown file with every non-artifact Markdown document.
> Each entry starts with its source path and integrity metadata,
> followed by the file content verbatim.

| field | value |
| --- | --- |
| repository | `eis-infer-paper` |
| branch | `main` |
| HEAD | `1e1bc2209bcecd6c43c3047c6523f1b027f2300e` |
| scope | `literal` |
| documents | 195 |
| total bytes | 823961 |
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

- [14. `.github/workflows-disabled/README.md`](#doc-14)
- [15. `CONTRIBUTING.md`](#doc-15)
- [16. `corpus/DATASET-README.md`](#doc-16)
- [17. `corpus/DOI.md`](#doc-17)
- [18. `corpus/FORMAT.md`](#doc-18)
- [19. `corpus/LICENSE-NOTES.md`](#doc-19)
- [20. `corpus/PROVENANCE.md`](#doc-20)
- [21. `corpus/README.md`](#doc-21)
- [22. `corpus/ZENODO.md`](#doc-22)
- [23. `corpus/legacy/COMPONENTS.md`](#doc-23)
- [24. `corpus/legacy/DELETION-REQUEST.md`](#doc-24)
- [25. `corpus/legacy/DOIS-raw.md`](#doc-25)
- [26. `corpus/legacy/LICENSE-NOTES-raw.md`](#doc-26)
- [27. `corpus/legacy/README.md`](#doc-27)
- [28. `corpus/legacy/REASSEMBLE-raw.md`](#doc-28)
- [29. `corpus/legacy/zenodo/complete-readme.md`](#doc-29)
- [30. `crates/eis-core/README.md`](#doc-30)
- [31. `crates/eis-fit/README.md`](#doc-31)
- [32. `crates/eis-ml/README.md`](#doc-32)
- [33. `crates/eis-pipeline/README.md`](#doc-33)
- [34. `crates/eis-wasm/README.md`](#doc-34)
- [35. `datasets/README.md`](#doc-35)
- [36. `docs-site/README.md`](#doc-36)
- [37. `docs-site/algorithms/candidates.md`](#doc-37)
- [38. `docs-site/algorithms/circuit-dsl.md`](#doc-38)
- [39. `docs-site/algorithms/consensus.md`](#doc-39)
- [40. `docs-site/algorithms/decision.md`](#doc-40)
- [41. `docs-site/algorithms/drt.md`](#doc-41)
- [42. `docs-site/algorithms/identifiability.md`](#doc-42)
- [43. `docs-site/algorithms/index.md`](#doc-43)
- [44. `docs-site/algorithms/instrument-accuracy.md`](#doc-44)
- [45. `docs-site/algorithms/levenberg-marquardt.md`](#doc-45)
- [46. `docs-site/algorithms/lin-kk.md`](#doc-46)
- [47. `docs-site/algorithms/multistart.md`](#doc-47)
- [48. `docs-site/algorithms/neighbourhood.md`](#doc-48)
- [49. `docs-site/algorithms/nesting.md`](#doc-49)
- [50. `docs-site/algorithms/prediction.md`](#doc-50)
- [51. `docs-site/algorithms/quality.md`](#doc-51)
- [52. `docs-site/algorithms/ranking.md`](#doc-52)
- [53. `docs-site/api/cli-reference.md`](#doc-53)
- [54. `docs-site/api/cli.md`](#doc-54)
- [55. `docs-site/api/index.md`](#doc-55)
- [56. `docs-site/api/python.md`](#doc-56)
- [57. `docs-site/api/report-schema.md`](#doc-57)
- [58. `docs-site/api/rust/eis-core.md`](#doc-58)
- [59. `docs-site/api/rust/eis-fit.md`](#doc-59)
- [60. `docs-site/api/rust/eis-pipeline.md`](#doc-60)
- [61. `docs-site/api/rust/index.md`](#doc-61)
- [62. `docs-site/api/wasm.md`](#doc-62)
- [63. `docs-site/guide/configuration.md`](#doc-63)
- [64. `docs-site/guide/decision-states.md`](#doc-64)
- [65. `docs-site/guide/index.md`](#doc-65)
- [66. `docs-site/guide/input-formats.md`](#doc-66)
- [67. `docs-site/guide/installation.md`](#doc-67)
- [68. `docs-site/guide/limitations.md`](#doc-68)
- [69. `docs-site/guide/multiseed.md`](#doc-69)
- [70. `docs-site/guide/outputs.md`](#doc-70)
- [71. `docs-site/guide/paper.md`](#doc-71)
- [72. `docs-site/guide/quick-start.md`](#doc-72)
- [73. `docs-site/guide/reproducibility.md`](#doc-73)
- [74. `docs-site/guide/splits.md`](#doc-74)
- [75. `docs-site/guide/troubleshooting.md`](#doc-75)
- [76. `docs-site/index.md`](#doc-76)
- [77. `docs-site/playground/index.md`](#doc-77)
- [78. `evidence/v0.3/README.md`](#doc-78)
- [79. `evidence/v0.3/campaigns/candidates/README.md`](#doc-79)
- [80. `evidence/v0.3/campaigns/drt_ablation_frozen500_300/README.md`](#doc-80)
- [81. `evidence/v0.3/campaigns/equal_compute_14/README.md`](#doc-81)
- [82. `evidence/v0.3/campaigns/frequency_holdout/summary.md`](#doc-82)
- [83. `evidence/v0.3/campaigns/identifiability_states/README.md`](#doc-83)
- [84. `evidence/v0.3/campaigns/internal_baselines/stored_baselines.md`](#doc-84)
- [85. `evidence/v0.3/campaigns/large/README.md`](#doc-85)
- [86. `evidence/v0.3/campaigns/multistart/summary.md`](#doc-86)
- [87. `evidence/v0.3/campaigns/parsimony/README.md`](#doc-87)
- [88. `evidence/v0.3/campaigns/predictive_large_design/summary.md`](#doc-88)
- [89. `evidence/v0.3/campaigns/predictive_replication150/summary.md`](#doc-89)
- [90. `evidence/v0.3/campaigns/reevaluation/certified_references.md`](#doc-90)
- [91. `evidence/v0.3/campaigns/refit/summary.md`](#doc-91)
- [92. `evidence/v0.3/campaigns/refit_development_confirmation/summary.md`](#doc-92)
- [93. `evidence/v0.3/campaigns/refit_holdout/summary.md`](#doc-93)
- [94. `evidence/v0.3/campaigns/seeds/quadrants.md`](#doc-94)
- [95. `evidence/v0.3/campaigns/seeds/summary.md`](#doc-95)
- [96. `evidence/v0.3/campaigns/split_envelope_design/README.md`](#doc-96)
- [97. `evidence/v0.3/campaigns/stability_100x20_full/README.md`](#doc-97)
- [98. `evidence/v0.3/campaigns/stability_100x20_full_causal/README.md`](#doc-98)
- [99. `evidence/v0.3/campaigns/thresholds/indistinguishability.md`](#doc-99)
- [100. `evidence/v0.3/campaigns/thresholds/parsimony.md`](#doc-100)
- [101. `evidence/v0.3/campaigns/thresholds/rmse_floor.md`](#doc-101)
- [102. `evidence/v0.3/campaigns/top5_uncertainty_150/README.md`](#doc-102)
- [103. `evidence/v0.3/campaigns/v3_1_confirmation_r2_replay/README.md`](#doc-103)
- [104. `evidence/v0.3/campaigns/v3_1_confirmation_replay/README.md`](#doc-104)
- [105. `evidence/v0.3/campaigns/v3_1_final_test_replay/README.md`](#doc-105)
- [106. `evidence/v0.3/campaigns/v3_confirmation/README.md`](#doc-106)
- [107. `evidence/v0.3/campaigns/weighting/summary.md`](#doc-107)
- [108. `models/README.md`](#doc-108)
- [109. `paper/FINAL_NUMBERS.md`](#doc-109)
- [110. `paper/MANUSCRIPT.md`](#doc-110)
- [111. `paper/SUPPLEMENT.md`](#doc-111)
- [112. `paper/audits/CLAIM_MATRIX.md`](#doc-112)
- [113. `paper/audits/DENOMINATORS.md`](#doc-113)
- [114. `paper/audits/EQUATION_AUDIT.md`](#doc-114)
- [115. `paper/audits/RELEASE_AUDIT.md`](#doc-115)
- [116. `paper/evidence/development_large/README.md`](#doc-116)
- [117. `paper/evidence/external_controls/README.md`](#doc-117)
- [118. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`](#doc-118)
- [119. `paper/evidence/external_controls/equal_compute_14/README.md`](#doc-119)
- [120. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`](#doc-120)
- [121. `paper/evidence/identifiability_pilot/summary.md`](#doc-121)
- [122. `paper/evidence/identifiability_states/README.md`](#doc-122)
- [123. `paper/evidence/internal_baselines/refit/summary.md`](#doc-123)
- [124. `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`](#doc-124)
- [125. `paper/evidence/internal_baselines/refit_holdout/summary.md`](#doc-125)
- [126. `paper/evidence/negative/README.md`](#doc-126)
- [127. `paper/evidence/negative/abstention/README.md`](#doc-127)
- [128. `paper/evidence/negative/adaptive_budget/README.md`](#doc-128)
- [129. `paper/evidence/negative/calibration/README.md`](#doc-129)
- [130. `paper/evidence/negative/drt_alternatives/README.md`](#doc-130)
- [131. `paper/evidence/negative/drt_methods/README.md`](#doc-131)
- [132. `paper/evidence/negative/drt_selectors/README.md`](#doc-132)
- [133. `paper/evidence/negative/integrated/README.md`](#doc-133)
- [134. `paper/evidence/negative/risk_coverage/README.md`](#doc-134)
- [135. `paper/evidence/negative/topology_bootstrap/README.md`](#doc-135)
- [136. `paper/evidence/negative/topology_calibration/README.md`](#doc-136)
- [137. `paper/evidence/parsimony/README.md`](#doc-137)
- [138. `paper/evidence/reevaluation/README.md`](#doc-138)
- [139. `paper/evidence/reevaluation/certified_references.md`](#doc-139)
- [140. `paper/evidence/reevaluation/thresholds/README.md`](#doc-140)
- [141. `paper/evidence/reevaluation/thresholds/parsimony.md`](#doc-141)
- [142. `paper/evidence/reevaluation/thresholds/rmse_floor.md`](#doc-142)
- [143. `paper/evidence/robustness/candidates/README.md`](#doc-143)
- [144. `paper/evidence/robustness/jacobian/README.md`](#doc-144)
- [145. `paper/evidence/robustness/multistart/summary.md`](#doc-145)
- [146. `paper/evidence/robustness/seeds/README.md`](#doc-146)
- [147. `paper/evidence/robustness/weighting/README.md`](#doc-147)
- [148. `paper/evidence/robustness/weighting/summary.md`](#doc-148)
- [149. `paper/evidence/split_envelope_design/README.md`](#doc-149)
- [150. `paper/evidence/stability_100x20_full/README.md`](#doc-150)
- [151. `paper/evidence/stability_design/README.md`](#doc-151)
- [152. `paper/evidence/stability_replication/README.md`](#doc-152)
- [153. `paper/evidence/top5_uncertainty_150/README.md`](#doc-153)
- [154. `paper/figures/final/README.md`](#doc-154)
- [155. `paper/manifests/COMMIT_MAP.md`](#doc-155)
- [156. `paper/manifests/sealed-originals/README.md`](#doc-156)
- [157. `paper/protocols/test-3/DEVELOPMENT.md`](#doc-157)
- [158. `paper/protocols/test-3/DEVIATIONS.md`](#doc-158)
- [159. `paper/protocols/test-3/PROTOCOL.md`](#doc-159)
- [160. `paper/protocols/test-4/DEVELOPMENT.md`](#doc-160)
- [161. `paper/protocols/test-4/DEVIATIONS.md`](#doc-161)
- [162. `paper/protocols/test-4/PROTOCOL.md`](#doc-162)
- [163. `paper/protocols/test-4/development/ENGINE_STRATEGY.md`](#doc-163)
- [164. `paper/protocols/test-4/development/GUIDELINES_TEST4.md`](#doc-164)
- [165. `paper/protocols/test-4/development/HANDOFF_TEST4.md`](#doc-165)
- [166. `paper/protocols/test-5/DEVIATIONS.md`](#doc-166)
- [167. `paper/protocols/test-5/PROTOCOL.md`](#doc-167)
- [168. `paper/submission/author_contributions.md`](#doc-168)
- [169. `paper/submission/checklist.md`](#doc-169)
- [170. `paper/submission/code_availability.md`](#doc-170)
- [171. `paper/submission/conflict_of_interest.md`](#doc-171)
- [172. `paper/submission/cover_letter.md`](#doc-172)
- [173. `paper/submission/data_availability.md`](#doc-173)
- [174. `paper/submission/graphical_abstract.md`](#doc-174)
- [175. `paper/submission/highlights.md`](#doc-175)
- [176. `paper/tables/final/README.md`](#doc-176)
- [177. `paper/tables/final/table01_datasets.md`](#doc-177)
- [178. `paper/tables/final/table02_configuration.md`](#doc-178)
- [179. `paper/tables/final/table03_evaluation_sets.md`](#doc-179)
- [180. `paper/tables/final/table04_stability.md`](#doc-180)
- [181. `paper/tables/final/table05_starts.md`](#doc-181)
- [182. `paper/tables/final/table06_prediction.md`](#doc-182)
- [183. `paper/tables/final/table07_confirmations.md`](#doc-183)
- [184. `paper/tables/final/table08_identifiability.md`](#doc-184)
- [185. `paper/tables/final/table09_drt.md`](#doc-185)
- [186. `paper/tables/final/table10_external.md`](#doc-186)
- [187. `paper/tables/final/table11_sensitivity.md`](#doc-187)
- [188. `paper/tables/final/table12_claims.md`](#doc-188)
- [189. `python/README.md`](#doc-189)
- [190. `reproduction/EXPECTED_OUTPUTS.md`](#doc-190)
- [191. `reproduction/README.md`](#doc-191)
- [192. `scripts/campaigns_v03/CAMPAIGN_PLAN.md`](#doc-192)
- [193. `scripts/corpus/legacy/README.md`](#doc-193)
- [194. `scripts/evaluation/README.md`](#doc-194)
- [195. `scripts/fastsuite/README.md`](#doc-195)

## Workspace rules and overview

<a id="doc-01"></a>
### 01. `README.md`

**Path:** `README.md`  
**Size:** 7420 bytes · **Lines:** 159 · **SHA-256:** `360385278eaf142ed2a6db2261838d6761ab558c3f6f29d87e8cec5175a855df`

# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the paper release. It contains the Rust engine, the
result and decision schemas, the method and data documentation, the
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

## What the engine does

- **Candidates.** A declared circuit library, DRT-derived candidates and an
  evidence-gated neighbourhood search around the best fitted models. The
  classical distributed elements (`W`, `Wo`, `Ws`, `G`) are on by default; five
  extended ones (`Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`) are opt-in with
  `--extended-diffusion`.
- **Fitting.** Levenberg–Marquardt with 1 024 starts per candidate, and
  nesting-consistent fitting: a circuit never fits worse than a circuit it
  contains, and a surviving inversion is reported.
- **Ranking.** An effective AICc adjusted for serially correlated residuals,
  with the raw Top-5 and the production (parsimony) Top-5 reported side by side.
- **Evidence.** Seed stability, disagreement of the Top-5 on held-out
  frequencies and profile-likelihood identifiability of every parameter.
- **Decision.** Nine validity checks in a fixed order, each with a reason code;
  a run that passes all of them is `Resolved`. Several seeds add a consensus
  state.
- **Instrument-accuracy mode.** `--instrument-accuracy[=a]` is an exploratory,
  opt-in policy that also judges the models against a declared accuracy floor.
  It is off by default and leaves the default reports byte-identical.

The method is described in `docs/METHOD.md` and in the documentation site
(`docs-site/`, built with `make docs`); the candidate sources and the extended
elements are in `docs/DIFFUSION_ENGINE.md`.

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
| `paper/figures/final/` | final figures as SVG, PDF and PNG |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, author statement, highlights, availability and checklist |
| `paper/protocols/`, `paper/manifests/` | protocols, manifests and opening records of the sealed tests |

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
| `crates/eis-wasm` | WebAssembly surface (JSON in, JSON out), used by the documentation playground |
| `crates/eis-py` | PyO3 extension `eis_infer._eis_infer` (own workspace, built by maturin) |
| `python/` | `eis_infer` package: typed Python interface and HTML report |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations and runbook |
| `docs-site/` | documentation site (VitePress): guide, algorithms, API references and a WebAssembly playground |
| `evidence/` | scored benchmark runs kept from development |
| `datasets/` | exact evaluated spectra, labels and source manifests |
| `corpus/` | single normalized Zenodo dataset: manifest, provenance, format, checksums and build scripts |
| `reproduction/` | smoke data, expected outputs and checksums |
| `scripts/` | build, verification, paper regeneration and the development suite (`scripts/fastsuite/`) |

## Verification

```bash
make check        # registry tokens, tables, references, sealed chain, checksums and paper files
make smoke        # the engine on three small spectra, report artefacts verified
scripts/verify.sh # formatting, file size, lints and Rust tests
```

`make tables` and `make figures` regenerate the paper artefacts from
`paper/evidence/`. `make paper` compiles the PDFs with the local LaTeX
toolchain. The committed figures and PDFs are final; regeneration is optional.

## What the framework does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It does not claim to recover the schematic of a physical circuit: the
  physical-circuit test on dummy cells failed its gates.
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
**Size:** 2632 bytes · **Lines:** 44 · **SHA-256:** `1a57afdd12e70c753eb0ce9efdf109bda74ed9b5c19dcfa0914e2df93d0aba90`

# Verification evidence

**Release:** paper release  
**Date:** 2026-11-10

This report records the workspace and paper gates as run on the date above.
The machine-readable number source is `paper/results_registry.json`; the human
index is `paper/FINAL_NUMBERS.md`.

## Workspace gates

| gate | command | result |
| --- | --- | --- |
| paper gate | `make check` | PASS: 130 registry tokens, 12 tables, 45 references (DOIs checked against doi.org, Crossref and DataCite), consistency, schemas, 8 sealed opening records, checksums |
| smoke capsule | `make smoke` | PASS: 3/3 spectra, report artefacts verified |
| Rust tests | `cargo test --workspace --release` | 507 passed, 0 failed, 0 ignored |
| paper-package tests | `python3 -m unittest discover -s scripts/tests -t .` | 11 passed |
| Python package tests | `make python-test` (native extension rebuilt) | PASS, native and CLI backends agree |
| cover letter | `python3 scripts/paper/cover_letter.py` (part of `make paper`) | `paper/submission/cover_letter.pdf`, 2 pages |
| documentation-site tests | `node --test docs-site/tests/lab.test.mjs` | 17 passed |
| documentation-site build | `DOCS_BASE=/eis-infer/ npx vitepress build` | PASS |
| formatting | `cargo fmt --all -- --check` | clean |
| lints | `cargo clippy --workspace --all-targets -- -D warnings`, and the `eis-py` crate | clean |
| file budget | `scripts/check-file-size.sh` | no `.rs` file over 500 lines |
| refactor equivalence | 58 paired runs of the previous and the refactored binary (smoke spectra in three modes, two spectra of every bank in full mode, the instrument-accuracy and extended-diffusion modes, a multiseed run) | 2 374 output files byte-identical apart from `started_at` and `duration_ms` |
| WebAssembly module | `cargo build --target wasm32-unknown-unknown -p eis-wasm` | PASS |

The CI workflows in `.github/workflows-disabled/` compile only; they run no
test suite. The engine-change suite is local (`make fast-suite`, about 80
minutes).

## Paper artefacts

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.pdf` | manuscript, five authors, PDF metadata naming the corresponding author |
| `paper/SUPPLEMENT.pdf` | supporting information |
| `paper/EIS-INFER-complete.pdf` | both in one file (`make complete`) |
| `paper/tables/final/` | 12 tables regenerated from evidence |
| `paper/figures/final/` | 10 figures (9 plus the case study) as SVG, PDF and PNG |
| `paper/CHECKSUMS.json`, `reproduction/CHECKSUMS.txt` | SHA-256 of the paper artefacts, cover letter included |

The abstract has 195 words. The claim boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

---

## Method, contracts and runbooks

<a id="doc-03"></a>
### 03. `docs/RUNBOOK.md`

**Path:** `docs/RUNBOOK.md`  
**Size:** 3354 bytes · **Lines:** 111 · **SHA-256:** `e737e7ce484c270c57b23ed97512b792fc423b9768d1c410771496fd5c293eaf`

# Runbook

**Status:** public release  
**Scope:** the commands a reader needs. The detailed protocol is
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
**Size:** 4912 bytes · **Lines:** 85 · **SHA-256:** `a122064d94818e1cb11ff37471cb9ee5642dc5238d470eb0383e5a19ebec20b2`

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

| campaign | bank(s) | spectra | seeds | starts | purpose |
| --- | --- | ---: | ---: | ---: | --- |
| development | 7 tier-B banks | 2 969 | 1 | 1 024 | fitting, ranking, QC, CPR |
| internal held-out | `batterydev-all` | 80 | 1 | 1 024 | leave-family-out front |
| external unlabeled | 7 unseen sources | 636 | 1 | 1 024 | coverage; 32 spectra in the tuning set |
| synthetic truth | `frozen500` | 512 | 1 | 1 024 | exact generating circuit |
| critical stability | `lg3500-cathode-eis` (72) + `zenodo-21700-eis` (28) | 100 | 20 | 1 024 | two-source battery stress test |
| hard-case stability | `batterydev500` | 100 | 11 | 1 024 | stratified hard cases; quadrants |
| design stability | 15 banks | 300 | 11 | 1 024 | population estimate |
| replication stability | 15 banks | 150 | 11 | 1 024 | fresh replication |
| start budget | 15 banks | 50 | 20 | 32-1 024 | budget policy |
| optimizer pilot | 15 banks | 50 | 1 | 128 | start-generator pilot |
| prediction envelope | 15 banks | 300 | 1 | 1 024 | 6 split schemes, 1 800 runs |
| frequency holdout | 10 banks | 24 | 1 | 1 024 | 9 split schemes, 216 runs |
| identifiability states | first confirmation set | 150 | 1 | 128 | 5 models, 5 956 parameters |
| DRT ablation | `frozen500` | 304 | 1 | 128 | candidate source |
| first re-evaluation set | 14 banks | 150 | 1 | 1 024 | development estimate |
| re-evaluation set A | 14 banks | 150 | 1 | 1 024 | development estimate |
| re-evaluation set B | 14 banks | 150 | 1 | 1 024 | development estimate; reported endpoint |
| re-evaluation set C | 14 banks | 100 | 1 | 1 024 | development estimate; reported endpoint |
| sealed test, part S | sealed generator draw | 330 | 1 | 1 024 | prospective: verdict precision, drift, noise-free flag |
| sealed test, parts M and U | 2 + 19 measured banks | 150 + 150 | 1 | 1 024 | prospective: report coverage and held-out error |
| sealed test, stability subset | M and U | 60 | 11 | 1 024 | prospective: seed stability |
| physical-circuit test | 3 public dummy-cell sources | 12 | 11 | 1 024 | prospective stress test; fails |
| external controls | synthetic + real | 21-480 | 1 | declared | equation and same-topology controls |

`development` includes `frozen500`; the synthetic row is a role, not a
disjoint sample. The four re-evaluation sets are pairwise disjoint. The sealed
test and the physical-circuit test are the only prospective evaluations; their
protocols are in `paper/protocols/test-4/` and `paper/protocols/test-5/`. The
table and figure of each campaign are mapped in the Supporting Information
(S14). The 100 × 20 stress test, the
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
**Size:** 10729 bytes · **Lines:** 189 · **SHA-256:** `c45eb4f0d2589c8f6bf89c8043f5e87d34c66fe9eebb844047edfdba8d307a87`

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

## 5. Re-evaluation sets and sealed tests

Closed evaluation sets are never reused as confirmation. The values are those of
the released engine (`paper/results_registry.json`).

| set | n | opening record | role | report coverage |
| --- | ---: | --- | --- | --- |
| First re-evaluation set | 150 | `first-confirmation-opened.json` | development estimate | 97.3 % (146/150) |
| Re-evaluation set A | 150 | `confirmation-set-a-opened.json` | development estimate | 96.7 % (145/150) |
| Re-evaluation set B | 150 | `confirmation-set-b-opened.json` | development estimate | 96.7 % (145/150) |
| Re-evaluation set C | 100 | `sealed-final-test-opened.json` | development estimate | 96.0 % (96/100) |
| Sealed test, part S | 330 synthetic | `test-4-opened.json` | prospective | verdict precision (Table 5) |
| Sealed test, part M | 150 measured | `test-4-opened.json` | prospective, known banks | 97.3 % (146/150) |
| Sealed test, part U | 150 measured | `test-4-opened.json` | prospective, known banks | 76.0 % (114/150) |
| Physical-circuit test | 12 measured | `test-5-opened.json` | prospective stress test | gates P1 and P2 fail |

The manifests and opening records are in `paper/manifests/`, with the protocols
in `paper/protocols/`. The four re-evaluation sets are pairwise disjoint and
were opened while the engine was developed; 23 of their spectra were used to
tune it, and they are reported with and without them. The sealed test was
committed and pushed before the engine was built and opened once. The records of
the earlier frozen samples (`prospective-test`, `prospective-test-2`, `test-3`)
stay in the same directory. The summaries and per-spectrum tables are in
`paper/evidence/`.

## 6. Leakage rules

- The confirmation set is not used to choose defaults, thresholds, policies or
  hyperparameters.
- The held-out 80 is not used to select candidates or thresholds.
- A calibration map is fitted on the calibration half and evaluated on the
  confirmation half.
- The final test is opened once. A bug creates a new version and a new test;
  the opened set is not re-scored.
- Every licensed bank participated in the corpus-wide descriptive pass at the
  aggregate level. The re-evaluation sets exclude every individually opened spectrum,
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
**Size:** 7749 bytes · **Lines:** 171 · **SHA-256:** `5982b8a2c6b86f66d46ded8f8fbb49fa9299ecc9987344512bb863feed9a8f4b`

# Handoff — engine revision and sealed test 3

> Test 3 is opened. The current work is test 4: see `paper/protocols/test-4/development/HANDOFF_TEST4.md`.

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
**Size:** 6963 bytes · **Lines:** 112 · **SHA-256:** `9b5f1da1cb82d72cac48271e3246763f3ca24520104fd7391acc4d441412f19e`

# Project index

This page is a navigable map of the repository, with the entry points, the
verification gates, checked on 2026-11-10. The authoritative content lives in the linked files; this index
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
| extended diffusion elements, neighbourhood search, nesting-consistent fitting | `docs/DIFFUSION_ENGINE.md` |
| sealed-test protocols, manifests and opening records | `paper/protocols/`, `paper/manifests/` |
| development suite for engine changes | `scripts/fastsuite/` (`make fast-suite`) |
| documentation site | `docs-site/` (`make docs`) |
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

CLI binary: `eis` (crate `eis-pipeline`, `src/main.rs`); subcommands `analyze`,
`multiseed`, `aggregate-top5`, `topology-bootstrap`, `bench`,
`bench-stability`, `diagnose` and `watch` (`docs-site/api/cli-reference.md`). Build: `cargo build --release -p eis-pipeline --bin eis`.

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
| `paper/manifests/` | manifests and opening records of the re-evaluation sets and the sealed tests |
| `paper/protocols/` | protocols, deviations and development records of the sealed tests |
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

| gate | command | state on 2026-11-10 |
| --- | --- | --- |
| paper gate (tokens, tables, references, consistency, schemas, seals, checksums) | `make check` | PASS |
| smoke capsule | `make smoke` | PASS (3/3 spectra) |
| Rust tests | `cargo test --workspace --release` | PASS (507 tests) |
| formatting, lints, file-size budget | `scripts/verify.sh` | see `TEST_REPORT.md` |
| development suite for an engine change | `make fast-suite` | about 80 minutes; not part of the release gate |

## 8. Conventions

- Numbers come from `paper/results_registry.json`; tables and figures are
  regenerated from `paper/evidence/` and never retyped.
- Claims are bounded by `docs/LIMITATIONS.md`; new claims need a matching row
  in `paper/audits/CLAIM_MATRIX.md`.
- Source files stay at or under 500 lines (`scripts/check-file-size.sh`).

---

<a id="doc-09"></a>
### 09. `docs/LIMITATIONS.md`

**Path:** `docs/LIMITATIONS.md`  
**Size:** 9369 bytes · **Lines:** 155 · **SHA-256:** `12c1288f21974902cb8b304a8bcc5cb5015113277202b3aa46f907b90684e1f1`

# Limitations and claims

**Status:** public release  
**Scope:** what the evidence supports and what it does not.

Every value below is from the released engine and resolves to
`paper/results_registry.json` (human index: `paper/FINAL_NUMBERS.md`) or to the
evidence under `paper/evidence/`. The manuscript sections named are those of
`paper/MANUSCRIPT.md`.

## 1. Allowed claims

- The engine reproduces deterministic fits, rankings and reports for the same
  input, seed and configuration.
- The raw Top-5 is the effective-AICc order after certification and canonical
  deduplication; the production Top-5 applies the window-8 parsimony policy.
  Both are fixed, auditable candidate sets and their stability is reported as a
  distribution, not as a probability of truth.
- The selected circuit is more stable than the model set. On the critical
  100 × 20 battery sample the production Top-1 is the same in every seed for
  79/100 spectra and the raw Top-5 for 53/100; on the 300 × 11 design the
  canonical Top-1 is stable for 75.3 % (226/300) and the raw Top-5 for 53.3 %
  (160/300); on the 150 × 11 replication, 72.7 % (109/150) and 55.3 % (83/150).
- Nearly every change between seeds is a candidate that one seed finds and
  another does not; with the same candidate set the ranking almost never changes
  (Section 3.3).
- A stable selection is not an identifiable one: of the 80 `StableSelection`
  spectra of the 20-seed sample, 56 have a primary model with an undetermined
  parameter and 22 are topology-dependent (Section 3.7).
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- DRT is useful for candidate generation: removing it lowers the Top-1
  generating-topology recovery on 304 synthetic spectra from 70.7 % (215/304) to
  61.2 % (186/304).
- The external tools are controls, not a leaderboard. The element equations
  agree with `pyimpspec` on 160/160 vectors (maximum relative error 1.53e-15)
  and the same-topology fits agree with `pyimpspec`, `impedance.py` and AutoEIS.
  The native-workflow row (129/147 against 11/147 canonical) covers a sample in
  which AutoEIS cannot express the W, Wo, Ws and Gerischer families; it is not a
  comparison of accuracy.
- Sealed test (protocol, sample, gates and analysis code committed before the
  engine was built; opened once): on 200 in-library, KK-consistent synthetic
  spectra the Top-1 is the generating circuit for 78.0 % (156/200); `Resolved`
  was issued 65 times and named the generating topology in 59; 2/78
  out-of-library spectra received a `Resolved` verdict; drift is flagged on
  41/52 drifting spectra and 10/278 consistent ones; the noise-free flag marks
  51/52 exact spectra and 0/278 noisy ones.
- On the measured parts of the sealed test a report was issued for 97.3 %
  (146/150) of M and 76.0 % (114/150) of U, with median held-out relative RMSE
  5.66e-3 and 6.11e-3.
- Re-evaluation set B answers 96.7 % (145/150) and set C 96.0 % (96/100). Both
  were opened during development, so they are development estimates.

## 2. Forbidden claims

- "The framework outperforms other selectors" or "is the best EIS selector".
- "The framework identifies the true circuit" or "the Top-1 is the physical
  truth".
- "The engine recovers the schematic of a physical circuit": the
  physical-circuit test failed (section 3).
- "The 95 % predictive interval is calibrated".
- "Universal abstention is calibrated".
- "DRT peaks prove a physical mechanism".
- "AutoEIS fails in general" from the reduced-budget sample.
- "The workspace is universally faster or more accurate" from a single
  toolchain or synthetic sample.
- Any claim that an expert panel, multi-institutional validation or independent
  reproduction was completed.
- "Equivalent-circuit selection is unstable in general": the instability was
  measured with one engine and is mainly seed-dependent candidate discovery.
- "The sealed test passed its original gates": the coverage gate for part U was
  amended before the opening, and under the original 90 % gate it fails.
- "The sealed test covers a new measurement domain": every bank of M and U had
  other spectra available during development.
- "Sets A, B and C confirm the engine": they were opened during development.
- "`Resolved` is correct on measured spectra": its precision is known only on
  synthetic spectra of known circuit.
- "`LibraryInsufficient` shows that the circuit is missing from the library": it
  means no acceptable fit within the library.
- "The instrument-accuracy mode is validated": it was specified with the
  dummy-cell spectra in view and is an exploratory, opt-in policy.
- Any reading of the BatteryDEV or `corrosion-bayesian-sets` results as results
  on measured spectra.

## 3. Negative results preserved

| result | evidence | consequence |
| --- | --- | --- |
| Coverage on unseen measured spectra below target | sealed test, part U: 76.0 % (114/150) against a 90 % gate | reported under both the original and the amended gate (Table 5) |
| Physical-circuit test failed | 11 dummy-cell spectra: schematic topology Top-1 in 0/11 and in the raw Top-5 of 0/11 | reported in Section 3.9; no recovery claim |
| `Resolved` is rare on measured spectra | 0/150 in M, 8/150 in U, none of the 20-seed sample | reported as a finding; the report carries the reason for every abstention |
| The model set is less stable than the winner | 53/100 against 79/100 | the Top-5 is reported with its stability |
| Error weighting changes the answer | unit instead of modulus weighting: same Top-1 in 14 of 30 | declared as an assumption of the ranking |
| Minimum-RMSE ranking recovers fewer generating circuits | harmonised 147: 28/147 against 117/147 under AICc | the AICc reanalysis is post hoc and is reported as such |
| Smaller start budgets change the answer | 512 / 128 / 32 starts: same Top-1 as 1 024 in 93.5 % / 84.0 % / 77.0 % of pairs | the fixed budget of 1 024 starts is kept; no adaptive rule |
| Accuracy-aware policy removes real arcs | 80 clean battery spectra: applied to 25, removed an arc in 11 | the mode is off by default |
| Calibrated intervals, universal abstention threshold, calibrated topology probability | not offered | the report states it (Supporting Information, S19) |

## 4. Evaluation sets

- **Re-evaluation sets.** A first set (150 spectra), set A (150), set B (150) and
  set C (100) are pairwise disjoint and were frozen apart from the development
  banks. They were opened while the engine was developed, and 23 of their
  spectra (1, 6, 9 and 7) were used to tune it. They are reported with and
  without those spectra and never as confirmations.
- **Sealed test.** 330 synthetic spectra (S), 150 measured spectra of two banks
  (M) and 150 of 19 further banks (U); a stability subset of 60 runs with 11
  seeds. One recorded deviation amended the coverage gate for U before the
  opening.
- **Physical-circuit test.** 12 public spectra of dummy cells built from
  resistors, capacitors and a diode, measured by others; 11 seeds, full mode, no
  split. It fails P1 and P2 and passes P3 and P4.
- **Earlier samples.** The manifests and opening records of every set that was
  ever frozen, the earlier prospective samples included, stay in
  `paper/manifests/`; `scripts/paper/seal_check.py` checks each opening record
  against its manifest.

Closed sets are never reused as confirmation.

## 5. Human-only and external limitations

- The physical check is small: 12 spectra of three dummy networks. No dummy cell
  with distributed elements, no mechanism-controlled experiment, no expert panel
  and no multi-institutional validation.
- No independent third-party reproduction.
- A seed panel measures initialisation dependence; it does not find a winning
  seed, and its frequencies are not probabilities.
- The labelled denominators of the measured re-evaluation sets are 10 and 6
  spectra, too small for a ranking claim; Top-1/3/5 are secondary.
- The re-evaluation sets exclude every individually opened spectrum, but every
  licensed bank took part in the aggregate corpus pass; no set is a virgin bank.
- AutoEIS families that are not supported (W, Wo, Ws, Gerischer) remain
  unsupported, not failed.
- The critical 100 × 20 stability campaign ran in quick mode (four base library
  candidates, no structural enumeration); the full-mode samples show the same
  contrast.
- 1 316 of the 2 969 development spectra (44 %) and the whole held-out front are
  synthetic or noise-free.
- The ranking assumes proportional noise, independent real and imaginary errors
  and an AR(1)-like correlation across frequency; the thresholds 2 and 8 are
  declared policy values on the adjusted scale.
- The parameter states are screens, not calibrated against a ground truth of
  identifiability. Every parameter, parasitic inductances included, has the same
  veto.
- The rate of `Resolved` was not measured as a function of the profile factor,
  the ΔAICc window, the spread limit or the order of the checks.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

The campaign trees are regenerable from the committed inputs with the released
engine; the reproduction map is in the Supporting Information (S14).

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
**Size:** 4579 bytes · **Lines:** 46 · **SHA-256:** `613ae2b8683c02aa146f4e8dca199557a8ca045556cba12d670f5f60ff5cff32`

# Pending tasks

Items that the manuscript cannot close with the data available in this
repository. Each one names what blocks it and how it will be checked, so that
a later session can pick it up without re-deriving the context. The manuscript
has no open `xxxx` marker; the submission items are in
`paper/submission/checklist.md`.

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
| R4 | The development archive (9.4 GB: `benchmarks/` 3.2 GB and `data/` 6.2 GB) is not in the repository. The campaign harness (`scripts/campaigns_v03/setup_mirror.py`) reads it. | blocked | the archive is large and mostly regenerable outputs. The inputs that the paper uses are already in `datasets/` (25 MB). The raw data should come from `scripts/fetch_datasets.py` with the checksums in `datasets/CHECKSUMS.txt`. |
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
### 14. `.github/workflows-disabled/README.md`

**Path:** `.github/workflows-disabled/README.md`  
**Size:** 1645 bytes · **Lines:** 29 · **SHA-256:** `41e214efccc3ac41e5f450edf44d14973862e73fe6bcbb99359a850a0d05b251`

# Disabled workflows

GitHub runs only the files in `.github/workflows/`. These workflows are kept
here, outside it, so that nothing runs on GitHub until they are enabled.

| workflow | trigger | what it does |
| --- | --- | --- |
| `build.yml` | push to `main`, pull requests | formatting check and compilation of the workspace, the WebAssembly module and the Python extension; no tests |
| `release.yml` | tag `v*` | `eis` CLI for Linux (x86_64, aarch64), macOS (Apple silicon, Intel) and Windows; `.deb`, `.rpm`, `.AppImage`; Python wheels and sdist; WebAssembly packages (web, bundler, Node); a draft GitHub release with `SHA256SUMS`; then crates.io and PyPI |
| `docs.yml` | push to `main` touching the site or the engine | builds `docs-site/` and deploys it to GitHub Pages |

No workflow runs the test suites; the tests run locally (`make check`,
`make smoke`, `cargo test --workspace`, `make fast-suite`).

## Enabling them

1. Settings → Pages → Source: **GitHub Actions** (for `docs.yml`).
2. Settings → Environments → `release`, with required reviewers: every
   crates.io and PyPI upload then waits for an approval.
3. Secret `CARGO_REGISTRY_TOKEN` (crates.io API token, scope `publish-new`
   and `publish-update`).
4. PyPI: a trusted publisher for project `eis-infer`, workflow `release.yml`,
   environment `release`.
5. Move the files: `git mv .github/workflows-disabled .github/workflows`
   (this README can stay), or move only the workflows you want.

A release is then `git tag v0.2.0 && git push origin v0.2.0`; the tag must
equal the version in `Cargo.toml`, `crates/eis-py/Cargo.toml` and
`python/pyproject.toml`.

---

<a id="doc-15"></a>
### 15. `CONTRIBUTING.md`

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

<a id="doc-16"></a>
### 16. `corpus/DATASET-README.md`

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

<a id="doc-17"></a>
### 17. `corpus/DOI.md`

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

<a id="doc-18"></a>
### 18. `corpus/FORMAT.md`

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

<a id="doc-19"></a>
### 19. `corpus/LICENSE-NOTES.md`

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

<a id="doc-20"></a>
### 20. `corpus/PROVENANCE.md`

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

<a id="doc-21"></a>
### 21. `corpus/README.md`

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

<a id="doc-22"></a>
### 22. `corpus/ZENODO.md`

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

<a id="doc-23"></a>
### 23. `corpus/legacy/COMPONENTS.md`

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

<a id="doc-24"></a>
### 24. `corpus/legacy/DELETION-REQUEST.md`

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

<a id="doc-25"></a>
### 25. `corpus/legacy/DOIS-raw.md`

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

<a id="doc-26"></a>
### 26. `corpus/legacy/LICENSE-NOTES-raw.md`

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

<a id="doc-27"></a>
### 27. `corpus/legacy/README.md`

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

<a id="doc-28"></a>
### 28. `corpus/legacy/REASSEMBLE-raw.md`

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

<a id="doc-29"></a>
### 29. `corpus/legacy/zenodo/complete-readme.md`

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

<a id="doc-30"></a>
### 30. `crates/eis-core/README.md`

**Path:** `crates/eis-core/README.md`  
**Size:** 396 bytes · **Lines:** 9 · **SHA-256:** `7d4fca14d30e2c70b35db5e2ff1e848482b77870afe1b213c9991b893b53bd15`

# eis-core

Impedance spectra, the circuit language and its canonical forms, and element impedances for EIS-Infer.

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

---

<a id="doc-31"></a>
### 31. `crates/eis-fit/README.md`

**Path:** `crates/eis-fit/README.md`  
**Size:** 384 bytes · **Lines:** 9 · **SHA-256:** `cd756640d6e147b63ba017f259012103b235f730f1c27cd0344a65aa287abd7c`

# eis-fit

Quality control, Lin-KK, DRT, multistart CNLS fitting, ranking and decisions for EIS-Infer.

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

---

<a id="doc-32"></a>
### 32. `crates/eis-ml/README.md`

**Path:** `crates/eis-ml/README.md`  
**Size:** 368 bytes · **Lines:** 9 · **SHA-256:** `3673138984eb959667bff853b289c6f65e7f4e41813f7dc7c7a916f48e8ab0cc`

# eis-ml

Synthetic spectra, features and the candidate-proposal network of EIS-Infer.

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

---

<a id="doc-33"></a>
### 33. `crates/eis-pipeline/README.md`

**Path:** `crates/eis-pipeline/README.md`  
**Size:** 640 bytes · **Lines:** 17 · **SHA-256:** `d2b43230fb1c37ebef5ad23b01932ba7a4101fa724caa7730060eec516866801`

# eis-pipeline

Auditable multimodel equivalent-circuit analysis of impedance spectra: the EIS-Infer engine and the `eis` CLI.

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

## Command line

```bash
cargo install eis-pipeline     # installs the `eis` binary
eis analyze --input spectrum.csv --output runs/example --mode full
eis multiseed --input spectrum.csv --output runs/multiseed --panel standard
```

---

<a id="doc-34"></a>
### 34. `crates/eis-wasm/README.md`

**Path:** `crates/eis-wasm/README.md`  
**Size:** 360 bytes · **Lines:** 9 · **SHA-256:** `b73f789ba8c2f9ac24e5ed4ea08cf267d35abf4a24ed6dd7d9ef5c2b2701f773`

# eis-wasm

WebAssembly interface of the EIS-Infer engine (JSON in, JSON out).

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

---

<a id="doc-35"></a>
### 35. `datasets/README.md`

**Path:** `datasets/README.md`  
**Size:** 4726 bytes · **Lines:** 94 · **SHA-256:** `4585787aa9e744d6bd84ce3253f16c153f3708094abe0a8b858e8513721ef09d`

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
synthetic bank of the extended diffusion elements (`docs/DIFFUSION_ENGINE.md`), generated by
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
| first re-evaluation set | `first_confirmation/` | 150 |
| re-evaluation set A | `corrected_confirmation_1/` | 150 |
| re-evaluation set B | `corrected_confirmation_2/` | 150 |
| re-evaluation set C | `sealed_final_test/` | 100 |

The four re-evaluation sets are pairwise disjoint; the directory names are
those under which the sets were frozen. The spectra of the sealed test and of
the physical-circuit test are listed in `paper/manifests/test-4-manifest.json`
and `paper/manifests/test-5-manifest.json`. The 100 × 20, 100 × 11 and 300 × 11 stability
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

<a id="doc-36"></a>
### 36. `docs-site/README.md`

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

<a id="doc-37"></a>
### 37. `docs-site/algorithms/candidates.md`

**Path:** `docs-site/algorithms/candidates.md`  
**Size:** 3084 bytes · **Lines:** 52 · **SHA-256:** `e068d08c4c8b8ce43f8e32cbdc994503053f40f67bb2ef6a61f9af038068da63`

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
| heuristic | the ideal-capacitor two-arc network of dummy cells and coatings (`R0-p(R1,C1)-p(R2,C2)`, response-equivalent to the coating ladder `R0-p(C1,R1-p(R2,C2))`), with a reserved slot | with `--instrument-accuracy` |
| accuracy | the submodels of the AICc winner ([Instrument accuracy](./instrument-accuracy)) | with `--instrument-accuracy`, on measured spectra far cleaner than the instrument accuracy |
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

<a id="doc-38"></a>
### 38. `docs-site/algorithms/circuit-dsl.md`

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

<a id="doc-39"></a>
### 39. `docs-site/algorithms/consensus.md`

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

<a id="doc-40"></a>
### 40. `docs-site/algorithms/decision.md`

**Path:** `docs-site/algorithms/decision.md`  
**Size:** 3057 bytes · **Lines:** 63 · **SHA-256:** `f5dd2d7569600203cdbc67306791716713b769a534eb19ab2770e361c9e73ecf`

# Decision cascade

The decision state summarises the evidence of the whole model set. The rules
are evaluated in a fixed order and the first match wins.

<AnimFrame caption="Three spectra fall through the cascade and stop at different rules.">
  <AnimDecision />
</AnimFrame>

## Order

1. **Validity of the data** — `DataInvalid` (quality control, Lin-KK or drift
   during the sweep), `TrainSubsetInsufficient`.
2. **Adequacy of the library** — `LibraryInsufficient` (no certified model,
   or best relative RMSE above 0.10).
3. **Optimisation** — `OptimizationUnresolved` (more than 5 % of seed
   transitions unresolved).
4. **Prediction** — `PredictionUnstable` (the support set's topologies spread
   by more than 0.20 of |Z| on held-out frequencies).
5. **Parameters** — `ParametersNotIdentifiable` (primary model, by profile
   likelihood), `TopologyDependent` (identifiable and non-identifiable
   topologies in the support set).
6. **Competition** — `PredictivelyEquivalent` (several supported topologies
   that predict alike).
7. **Error model** — `NoiseCorrelated` (serially correlated residuals).
8. **Consensus** — `NoConsensus` (< 0.50), `AmbiguousSelection` (< 0.80 or
   several structural classes), `StableSelection` (≥ 0.80).

The order is deliberate: invalid data dominate everything; an empty library
dominates the model questions; instability of the optimisation or of the
prediction dominates a nominal selection; parameter warnings dominate a
topology consensus; and the ranking that would name a selection is withheld
when its independence assumption fails.

## The support set

The competition checks read the **support set**: the certified models within
ΔAICc 8 of the best, the primary always included. A model that only extends
the primary (a chain of edits, each removing a leaf or an arc or specialising a
CPE to a capacitor, turns it into the primary), fits worse and is never
identifiable is set aside when the primary itself is determined (largest
relative standard error ≤ 0.10): it is the primary plus unsupported
structure, not another explanation. With the instrument-accuracy mode the
support set is the models that fit within the declared accuracy with no more
parameters than the primary ([Instrument accuracy](/algorithms/instrument-accuracy)).

## Two axes

The **validity axis** (rules 1–9) can be evaluated on a single run; a run that
passes it is `Resolved`. The **consensus axis** needs the Top-1 of several
seeds; in a single run the aggregate has one seed. A spectrum is reported as
stable only when it passes every validity check *and* the seeds agree.

## Not calibrated

Every state carries `calibrated: false`. The thresholds are explicit and
configurable (`DecisionCriteria`); they describe the evidence, they do not
estimate the probability that a circuit is true.

The full table with reason codes and recommended actions is in the guide:
[Decision states](/guide/decision-states).

`eis_pipeline::report::model::analysis::{ModelSetDecision, DecisionCriteria, DecisionState}`

---

<a id="doc-41"></a>
### 41. `docs-site/algorithms/drt.md`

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

<a id="doc-42"></a>
### 42. `docs-site/algorithms/identifiability.md`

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

<a id="doc-43"></a>
### 43. `docs-site/algorithms/index.md`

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

<a id="doc-44"></a>
### 44. `docs-site/algorithms/instrument-accuracy.md`

**Path:** `docs-site/algorithms/instrument-accuracy.md`  
**Size:** 3783 bytes · **Lines:** 72 · **SHA-256:** `aa95a56fb08d0a56f77cf1c0588fc34cf569decb542679d880f1bfcfa42da4b1`

# Instrument accuracy

The information criteria judge a model against the **measurement noise**. A
clean measurement can carry noise an order of magnitude below the
instrument's **accuracy**: a potentiostat that repeats to 0.03 % of |Z| is
typically accurate to 0.1–0.3 %. The AICc then attributes every systematic
deviation of the measurement chain (lead inductance, gain and phase error of
the instrument, dielectric loss of a capacitor) to the cell, and a network
built from three discrete parts is reported as a five-element circuit whose
extra elements are not identifiable.

## When the rule applies

All of:

- the spectrum carries measurement noise (Lin-KK `noise_free` is false: a
  model-generated curve is not an instrument measurement);
- Lin-KK does not fail;
- the Lin-KK relative residual is at most ¼ of the accuracy
  (`RESOLUTION_FRACTION`): only then can the data resolve structure the
  instrument cannot vouch for.

The mode is **off by default**: the default engine's reports are unchanged.
`--instrument-accuracy` turns it on with an accuracy of 0.003 (0.3 % of |Z|);
`--instrument-accuracy=0.002` sets another value
(`AnalysisConfig::instrument_accuracy`, 0 = off). On the labelled synthetic
draws (σ ≥ 0.1 %, Lin-KK residual ≈ σ) the rule never applies.

With the mode on, the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)` also keeps
a reserved candidate slot: the DRT does not always resolve two blocks (a GΩ
coating defeats it).

The mode therefore combines two interventions, the accuracy-aware selection
rule and the ideal-network reserve candidate. `--accuracy-parts rule` or
`--accuracy-parts reserve` runs one of them alone (an ablation; the default is
both). The accuracy is a declared generic floor, not the specification of the
instrument that made the measurement.

## What it does

1. **Submodels.** The submodels of the current AICc winner are enumerated:
   every chain of reductions (removing a leaf or a whole arc, merging the
   series resistors it leaves) and CPE-to-capacitor specialisations
   (`candidates::nesting::submodels`). The ones the library did not propose
   are fitted with the production protocol (at most 96, smallest first). A
   submodel must keep the winner's series resistance: without it a
   distributed element degenerates into one (a Gerischer of vanishing time
   constant is a resistor), and the "simpler" model is the same network in
   disguise.
2. **Selection.** Among the converged submodels whose relative RMSE is within
   the accuracy, the one with the fewest parameters leads the ranking (ties:
   fewer non-ideal elements, then lower AICc). The raw AICc order is kept
   unchanged in the report's raw Top-5; the selection is recorded as
   `accuracy_selection` (final report) and `decision.accuracy_primary`
   (result contract), with a warning that names the AICc winner it replaced.
3. **Decision state.** The selected submodel is the primary model of the
   [decision cascade](./decision). Its support set holds the models that fit
   within the accuracy with no more parameters: the AICc winner and the
   other extensions of the primary carry only structure below the accuracy,
   so they are not competing topologies.

## Effect

On measured Randles dummy cells (R0 = 100 Ω, R1 = 1 kΩ, C1 = 1 µF) the
AICc winner is `L0-R0-p(R1,CPE1)-p(R2,CPE2)`: a 0.2–6 µH lead inductance, a
CPE with n ≈ 0.998 and a ~1 Ω arc that absorbs the instrument's phase
error. `R0-p(R1,C1)` fits within 0.2 % of |Z| and is selected, with its three
values within the parts' tolerances.

The rule does not apply when the instrument's own noise reaches the accuracy
(a high current range, a breadboard): the measurement then cannot tell the
built network from its parasitics, and the AICc decides as usual.

---

<a id="doc-45"></a>
### 45. `docs-site/algorithms/levenberg-marquardt.md`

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

<a id="doc-46"></a>
### 46. `docs-site/algorithms/lin-kk.md`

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

<a id="doc-47"></a>
### 47. `docs-site/algorithms/multistart.md`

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

<a id="doc-48"></a>
### 48. `docs-site/algorithms/neighbourhood.md`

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

<a id="doc-49"></a>
### 49. `docs-site/algorithms/nesting.md`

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

<a id="doc-50"></a>
### 50. `docs-site/algorithms/prediction.md`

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

<a id="doc-51"></a>
### 51. `docs-site/algorithms/quality.md`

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

<a id="doc-52"></a>
### 52. `docs-site/algorithms/ranking.md`

**Path:** `docs-site/algorithms/ranking.md`  
**Size:** 4177 bytes · **Lines:** 89 · **SHA-256:** `e7baf06a5a05e84a562b51b69742c7435a2b907515f1591b3915132f49fbb5a7`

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
the modulus-weighted RSS, the ranking uses an **effective AICc**, the
quasi-likelihood (QAICc) form adjusted for serially correlated residuals:

```text
AICc_eff = f · n ln(RSS / n) + 2k + 2k(k + 1) / (n − k − 1)
f        = max((1 − ρ) / (1 + ρ), 0.2)        effective fraction of independent observations
ρ        = cos(π · min(p, 1/2))                lag-one correlation, AR(1) assumption
p        = fraction of sign changes of the Lin-KK residuals
ΔAICcᵢ   = AICc_effᵢ − min AICc_eff
wᵢ       = exp(−ΔAICcᵢ / 2) / Σⱼ exp(−ΔAICcⱼ / 2)      (Akaike weight)
```

- One factor serves every candidate: it is measured on the Lin-KK residuals,
  which do not depend on the candidate. A factor from each candidate's own
  residuals would reward the circuits that fit worst.
- Negative correlation is not credited, and the floor f ≥ 0.2 (ĉ ≤ 5) keeps a
  structural misfit from being read as correlated noise.
- A **noise-free** spectrum keeps f = 1 and its RSS is floored at a relative
  residual of 10⁻⁵ per observation, so near-exact fits tie on likelihood and
  the parameter count decides.
- The thresholds 2 and 8 are declared policy values on this adjusted scale,
  not re-calibrated for the correction. Akaike weights are conditional on the
  candidate set; they are not probabilities of a circuit.

BIC is reported beside them. Fits with too many parameters for AICc
(n − k − 1 ≤ 0), non-finite RSS, or clearly worse non-converged fits are
discarded with a reason.

### What the ranking assumes

Modulus weighting makes the RSS a maximum-likelihood objective for
**proportional** Gaussian noise with independent real and imaginary errors at
each frequency. Correlation across frequency is discounted through one lag
only; when it is significant (runs test z < −1.96 on a noisy spectrum) the
ranking is still reported but no single circuit is named
(`NoiseCorrelated`).

## Orders

| view | rule |
| --- | --- |
| raw Top-5 | certified, canonically unique models by effective AICc |
| production choice | the simplest model with ΔAICc ≤ 8 (`DecisionConfig::parsimony_delta_aicc`) |
| policy Top-5 | the production choice first, then the raw order |
| support set | certified models within ΔAICc 8 of the best, the primary always included; read by the decision cascade |

The parsimony policy never promotes a simpler model across an **evidenced
diffusion drop** (it keeps at least as many diffusion elements, unless the
two fits are indistinguishable): without that guard, no-diffusion models
displaced published two-arc-plus-diffusion truths.

**Adequacy comes before parsimony.** If the preferred candidate fits above
the acceptance limit, the first identifiable candidate that fits is selected
instead, and a warning records it.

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

<a id="doc-53"></a>
### 53. `docs-site/api/cli-reference.md`

**Path:** `docs-site/api/cli-reference.md`  
**Size:** 17265 bytes · **Lines:** 213 · **SHA-256:** `97040caebb03d126be5d4f62190ee87b230270c8d363b3c52765aa1d2215b412`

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
| `--refine-starts <REFINE_STARTS>` | Number of best screened starts refined to convergence per candidate (default: 16). Exposed for the seed-stability experiments; the default keeps the production value |  |
| `--max-evaluations <MAX_EVALUATIONS>` | Function-evaluation budget shared by the screening and refinement phases of one candidate's multistart (default: 50 000). Exposed for the optimiser-budget experiments |  |
| `--neighbour-starts <NEIGHBOUR_STARTS>` | Random multistarts of a warm-started fit, a neighbour or a nesting refit (default: 256). Exposed for the seed-stability experiments |  |
| `--neighbour-rounds <NEIGHBOUR_ROUNDS>` | Rounds of the neighbourhood search (default: 2). Exposed for the seed-stability experiments |  |
| `--consensus-passes <CONSENSUS_PASSES>` | Independent analysis passes; the most frequent selected topology is reported (default: 1) |  |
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
| `--instrument-accuracy` | [=<INSTRUMENT_ACCURACY>] Select at instrument accuracy: on a measured spectrum far cleaner than the instrument's relative accuracy (fraction of \|Z\|), structure that changes the impedance by less is not attributed to the cell. Off by default; the bare flag uses 0.003, a value is given as `--instrument-accuracy=0.002` |  |
| `--accuracy-parts <ACCURACY_PARTS>` | Ablation of the instrument-accuracy mode: run only its selection rule or only its reserved ideal candidate (default: both)<br>`both` — The selection rule and the reserved ideal candidate<br>`rule` — The accuracy-aware selection rule only<br>`reserve` — The reserved ideal two-arc candidate only |  |
| `--effective-sample <EFFECTIVE_SAMPLE>` | When the information criteria count only the effective sample size estimated from the serial correlation of the Lin-KK residuals (default: always)<br>`always` — Whenever Lin-KK estimates a fraction below one<br>`correlated` — Only when the Lin-KK residual signs are serially correlated<br>`off` — Never |  |
| `--effective-fraction-floor <EFFECTIVE_FRACTION_FLOOR>` | Lower bound of the effective sample fraction (default: 0.2) |  |
| `--effective-small-sample` | AICc small-sample correction on the effective sample size instead of the nominal one (default: nominal, the QAICc of Burnham and Anderson). Reproduces the engine before QAICc became the default |  |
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
| `--no-neighbours` | Disable the neighbourhood search (library, data-gated and DRT candidates only) |  |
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

<a id="doc-54"></a>
### 54. `docs-site/api/cli.md`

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

<a id="doc-55"></a>
### 55. `docs-site/api/index.md`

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

<a id="doc-56"></a>
### 56. `docs-site/api/python.md`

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

<a id="doc-57"></a>
### 57. `docs-site/api/report-schema.md`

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

<a id="doc-58"></a>
### 58. `docs-site/api/rust/eis-core.md`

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

<a id="doc-59"></a>
### 59. `docs-site/api/rust/eis-fit.md`

**Path:** `docs-site/api/rust/eis-fit.md`  
**Size:** 44645 bytes · **Lines:** 1058 · **SHA-256:** `7f87fc13c488729e51efe297e5db0b8cdbd35385914e74142440ed682f002cc7`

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

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/mod.rs:58`</small>

### `lin_kk`

Runs the Lin-KK validation on a spectrum.

**Errors**

Returns an error if the thresholds in `config` are inconsistent or if the
linear system cannot be solved.

```rust
pub fn lin_kk(spectrum: &Spectrum, config: &KkConfig) -> anyhow::Result<KkReport>
```

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/mod.rs:169`</small>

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

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:180`</small>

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
| `ranking_floor_relative: f64` | Relative residual below which the information criteria stop telling fits apart: every criterion uses `rss + 2n * floor^2`. Zero, the default, keeps the plain RSS. It is set on a spectrum without measurement noise, where the RSS of an exact fit reflects how far the optimiser converged, not an error model. |
| `effective_fraction: f64` | Share of the scalar residuals the information criteria count as independent observations (`n_eff / n`, in `(0, 1]`). One, the default, is the classical criterion. It is set from the serial correlation of the Lin-KK residuals (`KkReport::effective_sample_fraction`): with correlated errors `n` independent-error observations overstate the evidence, and the criteria reward parameters that fit the noise. |
| `nominal_small_sample: bool` | Small-sample correction of AICc on the nominal `n` instead of `n_eff`: the QAICc of Burnham and Anderson, which scales only the likelihood term by `n_eff / n`. With the correction on `n_eff`, a short spectrum with a low fraction gives an infinite AICc to every model with `k ≥ n_eff − 1`, and the ranking discards them. |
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
| `ranking_floor_relative: f64` | [`FitConfig::ranking_floor_relative`] of the fit. |
| `effective_fraction: f64` |  |
| `nominal_small_sample: bool` | [`FitConfig::nominal_small_sample`] of the fit. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/result.rs:34`</small>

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

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/result.rs:7`</small>

### `ResidualPoint`

Residuals of one measured point.

| field | description |
| --- | --- |
| `frequency_hz: f64` |  |
| `residual_re: f64` |  |
| `residual_im: f64` |  |
| `relative: f64` | `\|Z - Ẑ\| / \|Z\|`. |

<small>`eis_fit::fitting` · `crates/eis-fit/src/fitting/result.rs:24`</small>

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

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/report.rs:7`</small>

### `KkPoint`

Residual and fitted impedance of a single point.

| field | description |
| --- | --- |
| `frequency_hz: f64` |  |
| `relative_residual: f64` |  |
| `z_fit_re: f64` |  |
| `z_fit_im: f64` |  |

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/report.rs:83`</small>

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
| `effective_sample_fraction: Option<f64>` | Share of the observations an information criterion should count as independent, `n_eff / n = (1 - rho) / (1 + rho)` for the lag-1 correlation `rho` of the residuals (AR(1) errors), floored at [`EFFECTIVE_FRACTION_FLOOR`]. `rho` comes from the signs: for Gaussian AR(1) errors consecutive signs differ with probability `arccos(rho) / pi`, so `rho = cos(pi p)` for the observed share `p` of sign changes (the smaller of the real and imaginary series). The estimate needs no error model and ignores outliers. `None` on a noise-free spectrum or below eight points; one when the residuals do not change sign less often than independent noise. |
| `noise_dominated: bool` | The residual is above the conditional threshold but its signs are consistent with random noise: the spectrum is noisy, not Kramers–Kronig inconsistent, and is classified `conditional_pass`. |
| `noise_floor_ohm: Option<f64>` | Additive noise floor (ohm) of the error model `sigma^2 = a^2 \|Z\|^2 + b^2`, estimated from the Lin-KK residuals as `b / a` (`None` when the residuals show no additive component). |
| `noise_free: bool` | The spectrum carries no measurement noise: the Lin-KK residual is at the level of the ladder approximation, not of a noise floor (see [`without_measurement_noise`]). Such a spectrum is model-generated (a simulation or a published fit), and an information criterion that assumes a noise model cannot rank circuits on it. |
| `drift_f_statistic: Option<f64>` | F statistic of the sweep-drift regressor (see [`SWEEP_DRIFT_F`]): how much better a spectrum that changes linearly during the sweep explains the data than the Kramers–Kronig measurement model alone. |
| `drift_fraction: Option<f64>` | Relative change of the impedance over the sweep that the drift test fits (signed; the sign depends on the sweep direction). |
| `sweep_drift: bool` | The measurement changed during the sweep: the drift regressor is significant (`F > SWEEP_DRIFT_F`) and the change is at least [`SWEEP_DRIFT_FRACTION`]. The data are not stationary; the report marks them invalid but still states the best circuit. |
| `full_spectrum_status: Option<String>` | Status of the full spectrum when this report describes its Kramers–Kronig-consistent band (`None`: the report is the full one). |
| `band_cut: Option<BandCut>` | The edge cut that produced the consistent band. |

<small>`eis_fit::kk` · `crates/eis-fit/src/kk/report.rs:92`</small>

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

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:106`</small>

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
| `worst_relative_error: Option<f64>` | Largest relative standard error `se / \|value\|` among the free parameters; `None` without a covariance. |
| `weight: f64` | Akaike weight from the AICc differences, normalized among valid entries. |
| `discarded: Option<String>` | Reason the candidate was excluded from the ranking. |

<small>`eis_fit::stats` · `crates/eis-fit/src/stats.rs:113`</small>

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

<a id="doc-60"></a>
### 60. `docs-site/api/rust/eis-pipeline.md`

**Path:** `docs-site/api/rust/eis-pipeline.md`  
**Size:** 35504 bytes · **Lines:** 896 · **SHA-256:** `b39f2dbaf12e6987ed65c5bee5800a5e5b7ac29f787de997bd42148310f48cb5`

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

<small>`eis_pipeline::artifacts` · `crates/eis-pipeline/src/artifacts.rs:201`</small>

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

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:145`</small>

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

With `AnalysisConfig::consensus_passes` above one, the whole analysis
runs once per pass, each with its own seed (pass 0 keeps the run's seed),
and the report of the **most frequent selected topology** is returned:
ties go to the lowest AICc of the selected model. Which basin a
multistart reaches, and which neighbour the search discovers, depend on
the seed; the mode of a few independent searches depends on it far less
than any one of them.

**Errors**

Fails if a sub-analysis (Lin-KK, DRT, fitting setup) cannot run. Fitting
failures of individual candidates are recorded as warnings, not errors.

```rust
pub fn analyze(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<AnalysisReport>
```

<small>`eis_pipeline::pipeline` · `crates/eis-pipeline/src/pipeline.rs:73`</small>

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

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:73`</small>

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
| `ideal_two_arc: bool` | Reserve a slot for the ideal-capacitor two-arc network `R0-p(R1,C1)-p(R2,C2)` (on with instrument-accuracy selection). |

<small>`eis_pipeline::candidates` · `crates/eis-pipeline/src/candidates.rs:89`</small>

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
| `neighbour_starts: usize` | Random multistarts of a warm-started fit (a neighbour, a nesting refit), beside its warm starts. The warm start carries a good optimum, so the random starts are a guard against a poor conversion; the library pass keeps the production budget. |
| `neighbour_rounds: usize` | Rounds of the neighbourhood search; a round after the first runs only when a neighbour took the lead. |
| `consensus_passes: usize` | Independent analysis passes whose most frequent selected topology is reported (`pipeline::analyze`); 1 runs the analysis once. |
| `nesting_repair: bool` | Refit every library model that fits worse than a model it contains, from the embedding of the submodel's fit (`pipeline::nesting_repair`). |
| `effective_sample: EffectiveSample` | When the information criteria count only the observations the serial correlation of the Lin-KK residuals leaves independent (`LinKkReport::effective_sample_fraction`). |
| `effective_fraction_floor: f64` | Lower bound of the effective fraction the analysis applies (the Lin-KK estimate is already floored at `eis_fit::kk::EFFECTIVE_FRACTION_FLOOR`). |
| `nominal_small_sample: bool` | AICc small-sample correction on the nominal `n` (QAICc) instead of `n_eff` (`eis_fit::FitConfig::nominal_small_sample`). On by default: the correction on `n_eff` gives an infinite AICc to every model with `k >= n_eff - 1` on short spectra and discards them. |
| `profile_primary: bool` | Decide the identifiability of the models within 8 AICc units of the best by the profile likelihood instead of the local standard error (`eis_fit::uncertainty::profile_identifiability`). |
| `instrument_accuracy: f64` | Relative accuracy of the instrument (fraction of \|Z\|). On a measured spectrum whose Lin-KK residual is far below it, structure the data resolve but that changes the impedance by less than this fraction is not attributed to the cell: the simplest submodel of the AICc winner that fits within it is selected (`pipeline::accuracy`), and the ideal two-arc network is always proposed. 0 (the default) disables both and is not serialised, so the default configuration hash is unchanged. |
| `accuracy_parts: AccuracyParts` | Which of the mode's two interventions run, for an ablation: the accuracy-aware selection rule, the reserved ideal two-arc candidate, or both (the default, not serialised). |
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

<small>`eis_pipeline::config` · `crates/eis-pipeline/src/config.rs:362`</small>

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
| `residuals_independent: Option<bool>` | Whether the measurement residuals look serially independent (the error model of the information criterion); `None` in older reports. |
| `effective_max_relative_rmse: Option<f64>` | Effective absolute relative-RMSE limit used by the decision. |
| `accuracy_primary: Option<String>` | The model selected at instrument accuracy (a submodel of the AICc winner that fits within it) and the accuracy applied; `None` when the rule did not apply. |
| `instrument_accuracy: Option<f64>` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:192`</small>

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

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:165`</small>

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

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:314`</small>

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

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:277`</small>

### `StageChange`

A recorded change between two ranking stages.

| field | description |
| --- | --- |
| `stage: String` |  |
| `from: Option<String>` |  |
| `to: Option<String>` |  |
| `reason: String` |  |

<small>`eis_pipeline::report::model` · `crates/eis-pipeline/src/report/model/contract.rs:107`</small>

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
| `accuracy_selection: Option<crate::pipeline::accuracy::AccuracySelection>` | The selection made at instrument accuracy, present only when the rule moved a submodel of the AICc winner to the top (`pipeline::accuracy`). |

<small>`eis_pipeline::report` · `crates/eis-pipeline/src/report.rs:158`</small>

### `ModelPredictionMetrics`

Prediction metrics of one raw Top-K model on the held-out frequencies.

| field | description |
| --- | --- |
| `model: String` | Candidate name, as emitted in `RankedModel::name`. |
| `canonical: Option<String>` | Commutative canonical signature of the model, when the writer knew it. |
| `metrics: PredictionMetrics` |  |

<small>`eis_pipeline::report` · `crates/eis-pipeline/src/report.rs:144`</small>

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
| `support_prediction: Option<Top5PredictionEnvelope>` | Pointwise envelope of the support set only: the raw Top-K models within the support window ([`crate::report::model::analysis::SUPPORT_WINDOW`]) of the best AICc. The decision reads this one; `top5_prediction` stays the descriptive disagreement of the whole Top-K. |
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

<a id="doc-61"></a>
### 61. `docs-site/api/rust/index.md`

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

<a id="doc-62"></a>
### 62. `docs-site/api/wasm.md`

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

<a id="doc-63"></a>
### 63. `docs-site/guide/configuration.md`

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

<a id="doc-64"></a>
### 64. `docs-site/guide/decision-states.md`

**Path:** `docs-site/guide/decision-states.md`  
**Size:** 6838 bytes · **Lines:** 71 · **SHA-256:** `3108fe25c31533e0ae1c717798dce62d2ccbb2371adaf58fbec40ae3f4501b4c`

# Decision states

Every analysis carries two answers. The **validity state** says whether one
circuit of the model set can be trusted; the **consensus state** says whether
several seeds agree. States are descriptive; `calibrated` is always `false`.

<AnimFrame caption="Three spectra fall through the cascade: one stops at the data check, one at the topology check, one passes every check and reaches a stable selection.">
  <AnimDecision />
</AnimFrame>

## Validity axis

Nine checks run in a fixed order and **the first that holds sets the state**.
A run that passes all nine is **`Resolved`**: one topology survives under the
declared library and error model.

|   # | state                       | condition                                                                                          | reason code                                                                       | what to do                                                        |
| --: | --------------------------- | -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
|   1 | `DataInvalid`               | quality control unusable, Lin-KK `fail`, or drift during the sweep                                 | `data_invalid`                                                                    | inspect drift, stationarity and the sweep; re-measure             |
|   2 | `TrainSubsetInsufficient`   | a split left too few points, too narrow a band or overlap                                          | `train_subset_insufficient`                                                       | use a smaller fraction or another scheme                          |
|   3 | `LibraryInsufficient`       | no candidate, none certified, or best relative RMSE > 0.10                                         | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` | the library lacks the shape: supply `--candidates` or a reference |
|   4 | `OptimizationUnresolved`    | seed transitions unresolved in > 5 % (several seeds)                                               | `optimization_unresolved`                                                         | more starts or a multiseed run                                    |
|   5 | `PredictionUnstable`        | the support set holds several topologies whose held-out spread exceeds 0.20 of \|Z\|             | `prediction_spread_above_limit`                                                   | report the model set; do not extrapolate                          |
|   6 | `ParametersNotIdentifiable` | a parameter of the primary model is not determined within a factor of two, or lies at its bound    | `primary_not_identifiable`                                                        | keep the topology, not the values; extend the band                |
|   7 | `TopologyDependent`         | the support set holds several topologies, some identifiable and some not                           | `topology_dependent_identifiability`                                              | read parameters inside each circuit                               |
|   8 | `PredictivelyEquivalent`    | the support set holds several topologies whose held-out spread is within the limit                 | `prediction_spread_within_limit`, `competing_topologies_without_holdout`          | report the set; any member predicts alike                         |
|   9 | `NoiseCorrelated`           | the residuals are serially correlated (runs test z < −1.96 on a noisy spectrum)                    | `correlated_residuals`                                                            | report the set; the ranking's independence assumption fails       |
|   – | `Resolved`                  | all nine checks pass                                                                               | –                                                                                 | the single circuit is supported under the declared assumptions   |

The **support set** is the certified models within ΔAICc 8 of the best, the
primary model always included; checks 5, 7 and 8 apply only when it holds more
than one topology (see [Certification and ranking](/algorithms/ranking)).

State counts are order-dependent: only the first check that holds is
recorded, so a run counted as `ParametersNotIdentifiable` may also meet the
conditions of later checks.

## Consensus axis

Needs several seeds ([`eis multiseed`](./multiseed)) and is evaluated
separately.

| state                | condition                                                                                    | reason code                                       |
| -------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| `StableSelection`    | modal Top-1 in ≥ 80 % of the seeds, its structural class in ≥ 80 %, mean Top-5 Jaccard ≥ 0.80 | `stable_modal_top1`                               |
| `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes                                | `weak_modal_top1`, `multiple_structural_classes`  |
| `NoConsensus`        | modal Top-1 in fewer than half of the seeds                                                   | `no_modal_consensus`                              |

A stable consensus is agreement between seeds, not a validity verdict. For
compatibility with the report schema, a single-seed run that passes all nine
checks keeps the aggregate label (`StableSelection`, `AmbiguousSelection` or
`NoConsensus`), which for one seed is not a consensus; read it as `Resolved`.

## Parameter vectors

No parameter vector is reported for `DataInvalid`, `TrainSubsetInsufficient`
or `LibraryInsufficient`. For `ParametersNotIdentifiable` and
`TopologyDependent` the values are reported with their flags; read them as
conditional on the circuit.

## Why `Resolved` is rare on measured spectra

The checks are conservative by construction. In the paper's sealed test,
`Resolved` named the generating circuit in 59 of 65 synthetic spectra where it
was issued, but it was issued for none of 150 spectra of one measured part and
8 of 150 of the other; most measured spectra stop because a parameter of the
best circuit is not determined within a factor of two. That is not a failure
to answer: every answered spectrum still receives its model set, its support
set and the reason no single circuit is singled out. The factor-of-two
criterion and the ΔAICc 8 window are declared choices; the report names the
check that stopped each spectrum so that a reader can apply another.

---

<a id="doc-65"></a>
### 65. `docs-site/guide/index.md`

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

<a id="doc-66"></a>
### 66. `docs-site/guide/input-formats.md`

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

<a id="doc-67"></a>
### 67. `docs-site/guide/installation.md`

**Path:** `docs-site/guide/installation.md`  
**Size:** 4301 bytes · **Lines:** 125 · **SHA-256:** `41b523f198606d6041490d3b0fa75730ee831134f927ac2fd5308408cc70015c`

# Installation

All interfaces are built from the same Rust workspace and run the same engine
with the same defaults.

## Pre-built packages <Icon name="download" />

Each tagged release publishes:

| interface | channel | install |
| --- | --- | --- |
| command line, any platform | crates.io | `cargo install eis-pipeline` (installs `eis`) |
| command line, Linux | GitHub Releases | `.deb`, `.rpm` and `.AppImage` for x86_64 |
| command line, macOS | GitHub Releases | `.tar.gz` for Apple silicon and Intel |
| command line, Windows | GitHub Releases | `.zip` with `eis.exe` |
| Python ≥ 3.9 | PyPI | `pip install eis-infer` (wheels with the native extension) |
| WebAssembly | GitHub Releases | `eis-wasm-web.tar.gz` (ES module and `.wasm`) |
| Rust library | crates.io | `eis-core`, `eis-fit`, `eis-ml`, `eis-pipeline` |

```bash
sudo apt install ./eis-infer_<version>_amd64.deb      # Debian, Ubuntu
sudo dnf install ./eis-infer-<version>.x86_64.rpm     # Fedora, RHEL
chmod +x eis-infer-<version>-x86_64.AppImage && ./eis-infer-<version>-x86_64.AppImage --help
```

The packages are built from the tagged commit by the workflows in
`.github/`; until the first tagged release, build from source as below.

## From source

```bash
git clone https://github.com/jigonzalez930209/eis-infer.git
cd eis-infer
```

The toolchain is pinned by `rust-toolchain.toml` (stable, with `rustfmt` and
`clippy`). Install Rust with [rustup](https://rustup.rs); the first `cargo`
command downloads the right toolchain.

### Command line <Icon name="terminal" />

```bash
cargo build --release -p eis-pipeline --bin eis
./target/release/eis --help
```

The binary has no runtime dependencies. Copy `target/release/eis` anywhere on
your `PATH`.

::: tip Evaluation profile
The published results were produced with the `eval` profile
(`scripts/build-eval.sh`), which records the engine commit in every report
(`EIS_GIT_COMMIT`). For everyday use `--release` gives the same reports.
:::

### Python <Icon name="python" />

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

### WebAssembly <Icon name="wasm" />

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

<a id="doc-68"></a>
### 68. `docs-site/guide/limitations.md`

**Path:** `docs-site/guide/limitations.md`  
**Size:** 2905 bytes · **Lines:** 55 · **SHA-256:** `a4fe31aecf7f771754fd3c3dfd3c64fb0772e41c58eb0d141afc39a428398459`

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
  domains;
- **recovery of a physical schematic**: on public measurements of dummy cells
  built from discrete parts, the default ranking preferred larger circuits
  that contain the built elements plus small high-frequency structure
  (leads, capacitor loss, instrument response) and certified none of them.

## What the evidence shows

The paper's sealed test, whose protocol, sample, gates and analysis code were
committed before the engine was built, measured:

| question | result |
| --- | --- |
| does `Resolved` name the generating circuit? | 59 of 65 synthetic spectra where it was issued |
| how often is a measured spectrum `Resolved`? | 0 of 150 and 8 of 150 in the two measured parts |
| how often is a report issued for unseen measured spectra? | 97.3 % and 76.0 %, the second below a 90 % target |
| is the selected circuit stable across 11 seeds? | 43 of 60 spectra |

The measured parts come from banks known during development, so the test
measures transfer to unseen spectra of known measurement domains, not to a new
laboratory, instrument or chemistry. The complete claim boundary is
`docs/LIMITATIONS.md` in the repository.

## Error model

The ranking assumes proportional Gaussian noise (modulus weighting),
independent real and imaginary residuals, and an AR(1)-like correlation across
frequency estimated from the Lin-KK residual signs
([Certification and ranking](/algorithms/ranking)). It has no accuracy term:
structure smaller than the instrument's accuracy but larger than its noise is
counted as signal. The opt-in
[instrument-accuracy mode](/algorithms/instrument-accuracy) adds one, at the
cost of small real arcs; it is off by default. Under a different noise structure the ranking can
change. An additive noise floor can be applied explicitly
(`FitConfig::modulus_floor_ohm`); it is not the default because it lowered
the synthetic top-1 truth in validation.

---

<a id="doc-69"></a>
### 69. `docs-site/guide/multiseed.md`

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

<a id="doc-70"></a>
### 70. `docs-site/guide/outputs.md`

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

<a id="doc-71"></a>
### 71. `docs-site/guide/paper.md`

**Path:** `docs-site/guide/paper.md`  
**Size:** 2470 bytes · **Lines:** 50 · **SHA-256:** `b065d92fe9efbaad862335757e58e5fa74cda3ad6543c2981f789308a7aa19d2`

# The paper

**Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance
spectra.** José Iván González Jorge, Romina Carballo, María Celina Bonetto, Santiago
Sobral and Eduardo Mayo Yanes. Manuscript submitted to the *Journal of The
Electrochemical Society*.

The paper uses this engine as an instrument to ask whether reporting one
equivalent circuit is justified. Its five propositions:

1. **The winner is more stable than the competition.** In 100 battery spectra
   and 20 seeds, the selected circuit was the same in every seed for 79 spectra,
   the five-model set only for 53.
2. **Candidate discovery dominates the observed instability.** Nearly every
   change between seeds is a candidate that one seed found and another did not.
3. **A stable topology is not an identifiable one.** Stable selections often
   have parameters that the data do not determine.
4. **Predictive disagreement is not predictive error.** Competing circuits can
   disagree where none is wrong, and agree where all are.
5. **Abstention is part of the inference.** In a sealed test, `Resolved` named
   the generating circuit in 59 of 65 synthetic spectra, but measured spectra
   rarely support one circuit.

The limits are reported as results: report coverage on unseen measured spectra
of known banks was 76 %, below a 90 % target, and on public dummy-cell
measurements the default ranking did not recover the schematic network
([Limitations](./limitations)).

## Where everything is

| item | location in the repository |
| --- | --- |
| manuscript and supporting information | `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf` |
| every published number | `paper/results_registry.json` (index: `paper/FINAL_NUMBERS.md`) |
| tables and figures, regenerated from evidence | `paper/tables/final/`, `paper/figures/final/` |
| sealed-test protocols and opening records | `paper/protocols/`, `paper/manifests/` |
| evaluated spectra, labels and manifests | `datasets/` |
| the complete normalised corpus | [doi:10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930) |
| reproduction | [Reproducibility](./reproducibility), `make check`, `make smoke` |

## How to cite

See `CITATION.cff` in the repository. Cite the corpus as
doi:10.5281/zenodo.23835930.

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de
Investigaciones Científicas y Técnicas (CONICET).

---

<a id="doc-72"></a>
### 72. `docs-site/guide/quick-start.md`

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

<a id="doc-73"></a>
### 73. `docs-site/guide/reproducibility.md`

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

<a id="doc-74"></a>
### 74. `docs-site/guide/splits.md`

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

<a id="doc-75"></a>
### 75. `docs-site/guide/troubleshooting.md`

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

<a id="doc-76"></a>
### 76. `docs-site/index.md`

**Path:** `docs-site/index.md`  
**Size:** 2750 bytes · **Lines:** 71 · **SHA-256:** `5019667acb730c1dafdc3354a2faff7ab2e0b3c770673dbdeb97da68e009bcef`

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
    details: The raw Top-5 by an effective AICc, the production choice, the support set, and nine validity checks with reason codes — every number with its denominator.
  - icon:
      src: /icons/shield.svg
    title: Data checked before it is fitted
    details: Quality control, Lin-KK and a drift test run on the full spectrum; a runs test flags residuals too correlated for the ranking to name one circuit.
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

<a id="doc-77"></a>
### 77. `docs-site/playground/index.md`

**Path:** `docs-site/playground/index.md`  
**Size:** 40 bytes · **Lines:** 5 · **SHA-256:** `5e367e63537a7d76d461781efcd6df59fa172827852c9984a62adb49f807da2c`

---
layout: page
---

<LabPlayground />

---

<a id="doc-78"></a>
### 78. `evidence/v0.3/README.md`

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

<a id="doc-79"></a>
### 79. `evidence/v0.3/campaigns/candidates/README.md`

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

<a id="doc-80"></a>
### 80. `evidence/v0.3/campaigns/drt_ablation_frozen500_300/README.md`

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

<a id="doc-81"></a>
### 81. `evidence/v0.3/campaigns/equal_compute_14/README.md`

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

<a id="doc-82"></a>
### 82. `evidence/v0.3/campaigns/frequency_holdout/summary.md`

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

<a id="doc-83"></a>
### 83. `evidence/v0.3/campaigns/identifiability_states/README.md`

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

<a id="doc-84"></a>
### 84. `evidence/v0.3/campaigns/internal_baselines/stored_baselines.md`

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

<a id="doc-85"></a>
### 85. `evidence/v0.3/campaigns/large/README.md`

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

<a id="doc-86"></a>
### 86. `evidence/v0.3/campaigns/multistart/summary.md`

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

<a id="doc-87"></a>
### 87. `evidence/v0.3/campaigns/parsimony/README.md`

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

<a id="doc-88"></a>
### 88. `evidence/v0.3/campaigns/predictive_large_design/summary.md`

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

<a id="doc-89"></a>
### 89. `evidence/v0.3/campaigns/predictive_replication150/summary.md`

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

<a id="doc-90"></a>
### 90. `evidence/v0.3/campaigns/reevaluation/certified_references.md`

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

<a id="doc-91"></a>
### 91. `evidence/v0.3/campaigns/refit/summary.md`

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

<a id="doc-92"></a>
### 92. `evidence/v0.3/campaigns/refit_development_confirmation/summary.md`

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

<a id="doc-93"></a>
### 93. `evidence/v0.3/campaigns/refit_holdout/summary.md`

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

<a id="doc-94"></a>
### 94. `evidence/v0.3/campaigns/seeds/quadrants.md`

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

<a id="doc-95"></a>
### 95. `evidence/v0.3/campaigns/seeds/summary.md`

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

<a id="doc-96"></a>
### 96. `evidence/v0.3/campaigns/split_envelope_design/README.md`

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

<a id="doc-97"></a>
### 97. `evidence/v0.3/campaigns/stability_100x20_full/README.md`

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

<a id="doc-98"></a>
### 98. `evidence/v0.3/campaigns/stability_100x20_full_causal/README.md`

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

<a id="doc-99"></a>
### 99. `evidence/v0.3/campaigns/thresholds/indistinguishability.md`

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

<a id="doc-100"></a>
### 100. `evidence/v0.3/campaigns/thresholds/parsimony.md`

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

<a id="doc-101"></a>
### 101. `evidence/v0.3/campaigns/thresholds/rmse_floor.md`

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

<a id="doc-102"></a>
### 102. `evidence/v0.3/campaigns/top5_uncertainty_150/README.md`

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

<a id="doc-103"></a>
### 103. `evidence/v0.3/campaigns/v3_1_confirmation_r2_replay/README.md`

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

<a id="doc-104"></a>
### 104. `evidence/v0.3/campaigns/v3_1_confirmation_replay/README.md`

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

<a id="doc-105"></a>
### 105. `evidence/v0.3/campaigns/v3_1_final_test_replay/README.md`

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

<a id="doc-106"></a>
### 106. `evidence/v0.3/campaigns/v3_confirmation/README.md`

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

<a id="doc-107"></a>
### 107. `evidence/v0.3/campaigns/weighting/summary.md`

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

<a id="doc-108"></a>
### 108. `models/README.md`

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

<a id="doc-109"></a>
### 109. `paper/FINAL_NUMBERS.md`

**Path:** `paper/FINAL_NUMBERS.md`  
**Size:** 23358 bytes · **Lines:** 309 · **SHA-256:** `c83abecd4166b2339ed6ee72338309affb1a07aa51346b8e26bb42cfd9e2ce25`

# Final numbers — EIS

> Every numeric row resolves to `paper/results_registry.json` unless marked as
> a suite result. The registry is the canonical source; this sheet is a human
> index.

## Primary endpoints and reference diagnostics

The CPR rows are secondary reference diagnostics under the multimodel scope of
this paper; the stability, prediction, identifiability and sealed-test rows are
the primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-COVERAGE | Development coverage | 99.4 % (2 950/2 969); 95 % CI 99.0–99.6 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 89.4 % (2 655/2 969); 95 % CI 88.3–90.5 |
| R-DEV-CPR | Development certified positive relation | 86.5 % (2 551/2 950); 95 % CI 85.2–87.7 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 3.4 % (101/2 950); 95 % CI 2.8–4.1 |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 66.2 % (53/80); 95 % CI 55.4–75.7 |
| R-HELD-CPR | Held-out certified positive relation | 56.2 % (45/80); 95 % CI 45.3–66.6 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 11.2 % (9/80); 95 % CI 6.0–20.0 |
| R-EXT-COVERAGE | External unlabeled coverage | 99.2 % (631/636); 95 % CI 98.2–99.7 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 33.7 % (995/2 950); 95 % CI 32.0–35.5 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 25.0 % (20/80); 95 % CI 16.8–35.5 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 44.8 % (283/631); 95 % CI 41.0–48.7 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 35.5 % (1 298/3 661); 95 % CI 33.9–37.0 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 70.0 % (70/100); 95 % CI 60.4–78.1 |
| R-SEED-CANONICAL | Seed-stable canonical topology | 75.0 % (75/100); 95 % CI 65.7–82.5 |
| R-SEED-CLASS | Seed-stable class | 78.0 % (78/100); 95 % CI 68.9–85.0 |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 13.0 % (13/100); 95 % CI 7.8–21.0 |
| R-ALIAS-ONLY | Alias-only stability transitions | 5 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 10 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 91 |
| R-QUADRANT-SS | Stable topology and stable parameters | 70 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 0 |
| R-QUADRANT-US | Unstable topology and stable parameters | 30 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 0 |

## Critical 100 × 20 battery stress test

| ID | quantity | value |
| --- | --- | --- |
| R-STAB-20-TOP1 | Critical 100x20 production Top-1 stable | 79/100 |
| R-STAB-20-RAW-TOP5 | Critical 100x20 raw Top-5 stable | 53/100 |
| R-STAB-20-PROD-TOP5 | Critical 100x20 production Top-5 stable | 53/100 |
| R-STAB-20-JACCARD-RAW | Critical 100x20 median raw Top-5 Jaccard | 1.000 |
| R-STAB-20-JACCARD-PROD | Critical 100x20 median production Top-5 Jaccard | 1.000 |
| R-STAB-20-ENTROPY | Critical 100x20 median seed entropy | 0.000 |
| R-STAB-20-MODAL | Critical 100x20 median modal frequency | 1.00 |

## Design and replication stability (11 seeds)

| ID | quantity | value |
| --- | --- | --- |
| R-DESIGN-300-CANONICAL | 300x11 design canonical Top-1 stable | 75.3 % (226/300); 95 % CI 70.2–79.9 |
| R-DESIGN-300-TOP5 | 300x11 design raw Top-5 stable | 53.3 % (160/300); 95 % CI 47.7–58.9 |
| R-DESIGN-300-JACCARD | 300x11 design median Top-5 Jaccard | 1.000 |
| R-REPLICATION-150-CANONICAL | 150x11 replication canonical Top-1 stable | 72.7 % (109/150); 95 % CI 65.0–79.2 |
| R-REPLICATION-150-TOP5 | 150x11 replication raw Top-5 stable | 55.3 % (83/150); 95 % CI 47.3–63.1 |
| R-REPLICATION-150-JACCARD | 150x11 replication median Top-5 Jaccard | 1.000 |

## Full corpus descriptive pass

Descriptive `quick` pass over all 142,691 spectra. Not used by the
re-evaluation sets or the sealed test.

| ID | quantity | value |
| --- | --- | --- |
| R-CORPUS-SPECTRA | Full-corpus descriptive pass: spectra | 142 691 |
| R-CORPUS-ANSWERED | Full-corpus descriptive pass: answered | 137 801 |
| R-CORPUS-ABSTAINED | Full-corpus descriptive pass: abstained | 3.43 % (4 890/142 691); 95 % CI 3.3–3.5 |
| R-CORPUS-VALID | Full-corpus descriptive pass: Valid | 52 155 |
| R-CORPUS-QUALIFIED | Full-corpus descriptive pass: Qualified | 85 646 |
| R-CORPUS-REJECTED | Full-corpus descriptive pass: Rejected | 4 890 |
| R-CORPUS-REAL-ABSTAINED | Full-corpus descriptive pass: real abstained | 8.38 % (4 875/58 179); 95 % CI 8.2–8.6 |
| R-CORPUS-SYNTHETIC-ABSTAINED | Full-corpus descriptive pass: synthetic abstained | 0.02 % (15/84 512); 95 % CI 0.0–0.0 |
| R-CORPUS-KK-FAIL | Full-corpus descriptive pass: Lin-KK failures | 1.89 % (2 702/142 691); 95 % CI 1.8–2.0 |
| R-CORPUS-ERRORS | Full-corpus descriptive pass: errors | 0 |


## Identifiability (raw AICc Top-5)

| ID | quantity | value |
| --- | --- | --- |
| R-IDENT-SPECTRA | Spectra in the per-model campaign | 150 |
| R-IDENT-MODELS | Models in the per-model campaign | 750 |
| R-IDENT-PARAMS | Parameters in the per-model campaign | 6 439 |
| R-IDENT-STABLE | Within-model stable parameters | 3 066 |
| R-IDENT-TOPOLOGY | Topology-dependent parameters | 2 070 |
| R-IDENT-BOUND | Bound-limited parameters | 432 |
| R-IDENT-NONID | Not-identifiable parameters | 871 |
| R-IDENT-BOOTSTRAP | Bootstrap success | 95.0 % (14 253/15 000); 95 % CI 94.7–95.4 |
| R-IDENT-PROFILES | Finite profile likelihoods | 98.7 % (6 356/6 439); 95 % CI 98.4–99.0 |
| R-IDENT-TOPO-SPECTRA | Spectra with at least one topology-dependent parameter | 136/150 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 4.61e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 79.2 % (19/24); 95 % CI 59.5–90.8 |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 8.78e-4 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.34e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 1.39e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 95.8 % (23/24); 95 % CI 79.8–99.3 |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24); 95 % CI 74.2–97.7 |
| R-FH-PROD-EVALUATED | Frequency holdout production evaluated | 198/216 |
| R-FH-AICC-EVALUATED | Frequency holdout AICc-winner evaluated | 216/216 |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 2.63e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 3.72e-3 |

## Re-evaluation sets (development estimates)

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First re-evaluation set coverage | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-FIRST-RMSE | First re-evaluation set median held-out relative RMSE (train-only fit) | 4.79e-3 |
| R-FIRST-TOP5 | First re-evaluation set Top-5 truth on the labelled subset | 95.0 % (19/20); 95 % CI 76.4–99.1 |
| R-CORR1-COVERAGE | Re-evaluation set A coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR1-RMSE | Re-evaluation set A median held-out relative RMSE (train-only fit) | 5.38e-3 |
| R-CORR1-TRAIN | Re-evaluation set A train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-CORR2-COVERAGE | Re-evaluation set B coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR2-RMSE | Re-evaluation set B median held-out relative RMSE (train-only fit) | 5.27e-3 |
| R-CORR2-TOP1 | Re-evaluation set B Top-1 truth | 50.0 % (5/10); 95 % CI 23.7–76.3 |
| R-CORR2-TOP5 | Re-evaluation set B Top-5 truth | 80.0 % (8/10); 95 % CI 49.0–94.3 |
| R-CORR2-MRR | Re-evaluation set B mean reciprocal rank | 0.650 |
| R-CORR2-TRAIN | Re-evaluation set B train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-FINAL-COVERAGE | Re-evaluation set C coverage | 96.0 % (96/100); 95 % CI 90.2–98.4 |
| R-FINAL-RMSE | Re-evaluation set C median held-out relative RMSE (train-only fit) | 6.39e-3 |
| R-FINAL-TOP5 | Re-evaluation set C Top-5 truth | 100.0 % (6/6); 95 % CI 61.0–100.0 |
| R-FINAL-TRAIN | Re-evaluation set C train-subset-insufficient spectra | 4.0 % (4/100); 95 % CI 1.6–9.8 |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 20.0 % (16/80); 95 % CI 12.7–30.0 |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 86.2 % (2 560/2 969); 95 % CI 84.9–87.4 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 0.9 % (27/2 950); 95 % CI 0.6–1.3 |
| R-PARSIMONY-CANONICAL-ON | Development canonical agreement with diffusion protection | 48.4 % (634/1 310); 95 % CI 45.7–51.1 |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 49.9 % (654/1 310); 95 % CI 47.2–52.6 |
| R-PARSIMONY-CLASS-ON | Development class agreement with diffusion protection | 50.3 % (659/1 310); 95 % CI 47.6–53.0 |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 51.8 % (679/1 310); 95 % CI 49.1–54.5 |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 38.3 % (1 129/2 950); 95 % CI 36.5–40.0 |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 41.8 % (1 234/2 950); 95 % CI 40.1–43.6 |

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
| R-HARMONIZED-147-TOP1 | Harmonized 147 top-1 agreement | 35.4 % (52/147); 95 % CI 28.1–43.4 |
| R-HARMONIZED-147-ENGINE | Harmonized 147 workspace truth | 19.0 % (28/147); 95 % CI 13.5–26.2 |
| R-HARMONIZED-147-AUTOEIS | Harmonized 147 AutoEIS truth | 40.1 % (59/147); 95 % CI 32.6–48.2 |
| R-NATIVE-147-ENGINE | Native 147 workspace answered | 100.0 % (147/147); 95 % CI 97.5–100.0 |
| R-NATIVE-147-AUTOEIS | Native 147 AutoEIS answered | 74.1 % (109/147) |
| R-NATIVE-147-ENGINE-TRUTH | Native 147 workspace canonical truth | 87.8 % (129/147); 95 % CI 81.5–92.1 |
| R-NATIVE-147-AUTOEIS-TRUTH | Native 147 AutoEIS canonical truth | 7.5 % (11/147) |
| R-EQUALCPU-14-ENGINE | Equal-CPU 14 workspace answered | 92.9 % (13/14); 95 % CI 68.5–98.7 |
| R-EQUALCPU-14-AUTOEIS | Equal-CPU 14 AutoEIS answered | 0.0 % (0/14); 95 % CI 0.0–21.5 |

## Certification 2 × 2 (answered spectra)

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 764 | 84 | 74 | 28 |
| held-out | 58 | 16 | 5 | 1 |

The development cells sum to 2 950; the held-out cells sum to 80. The
19 development abstentions are `unknown` and are outside the table.

## Audit suites

| suite | result |
| --- | --- |
| `make check` (tokens, tables, references, schemas, checksums) | pass |
| `make smoke` (three-spectrum capsule) | 3/3 pass |
| `cargo test --workspace` | pass |
| `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| `scripts/evaluation/audit.py` (full evaluation layer) | 22/22 in the working archive |
| `scripts/evaluation/audit_consistency.py` (Group 2) | 21/21 in the working archive |


## Sealed test, consensus axis and harmonised ablation

The sealed test was frozen and committed before the engine was built and opened once
(`paper/protocols/test-4/`, `paper/evidence/test-4/`). The comparator is the build named in
its protocol.

| ID | quantity | value |
| --- | --- | --- |
| R-T4-E1-ENGINE | Sealed test, Top-1 truth, in-library KK-consistent synthetic spectra | 78.0 % (156/200); 95 % CI 71.8–83.2 |
| R-T4-E1-COMPARATOR | Sealed test, Top-1 truth of the comparator build | 70.5 % (141/200); 95 % CI 63.8–76.4 |
| R-T4-E2-ENGINE | Sealed test, canonical Top-1 identical in 11 seeds | 43/60 |
| R-T4-E2-COMPARATOR | Sealed test, canonical Top-1 identical in 11 seeds, comparator build | 27/60 |
| R-T4-E2-P | Sealed test, one-sided exact McNemar p of the seed-stability gain | 7.72e-4 |
| R-T4-E3 | Sealed test, precision of Resolved on in-library KK-consistent synthetic spectra | 90.8 % (59/65); 95 % CI 81.3–95.7 |
| R-T4-E4 | Sealed test, Resolved on out-of-library KK-consistent synthetic spectra | 2/78 |
| R-T5-P1 | Physical-circuit test, Top-1 equals the constructed topology (D1 and D2) | 0/11 |
| R-T5-P2 | Physical-circuit test, constructed topology in the raw Top-5 (D1 and D2) | 0/11 |
| R-T5-P3 | Physical-circuit test, Resolved verdicts on a wrong network (D1 and D2) | 0/11 |
| R-T5-D1-ELEMENTS | Physical-circuit test, post hoc: D1 selections containing the three built elements within part tolerance | 6/8 |
| R-T5-D1-KK | Physical-circuit test, post hoc: Lin-KK relative residual of the D1 spectra below 1e-3 | 2.3e-4–9.9e-4 |
| R-T5-D1-BUILT-RMSE | Physical-circuit test, post hoc: relative RMSE of the built network on the same D1 spectra | 1.6e-3–2.1e-3 |
| R-T5-D1-BUILT-OVER-KK | Physical-circuit test, post hoc: built-network relative RMSE over the Lin-KK residual, same D1 spectra | 2.0–7.4 |
| R-T5-D1-RESID-HF | Physical-circuit test, post hoc: built-network relative residual (RMS) above 1 kHz, same D1 spectra | 1.8e-3–3.0e-3 |
| R-T5-D1-RESID-LF | Physical-circuit test, post hoc: built-network relative residual (RMS) below 1 Hz, same D1 spectra | 6.6e-4–8.2e-4 |
| R-ACC-PHYS-RULE | Instrument-accuracy mode, physical circuits: spectra on which the rule applied (D1 and D2) | 6/11 |
| R-ACC-PHYS-CLASS | Instrument-accuracy mode, physical circuits: Top-1 is the built network up to equivalence, lead inductance and capacitor loss (D1 and D2) | 8/11 |
| R-ACC-PHYS-CLASS-DEFAULT | Default engine, physical circuits: Top-1 is the built network up to equivalence, lead inductance and capacitor loss (D1 and D2) | 3/11 |
| R-ACC-PHYS-EQUIV | Instrument-accuracy mode, physical circuits: Top-1 is the built network up to equivalence and lead inductance (D1 and D2) | 8/11 |
| R-ACC-PHYS-TOP1 | Instrument-accuracy mode, physical circuits: Top-1 equals the constructed canonical topology (P1 criterion, D1 and D2) | 6/11 |
| R-ACC-PHYS-TOP5 | Instrument-accuracy mode, physical circuits: constructed topology in the raw Top-5 (P2 criterion, D1 and D2) | 6/11 |
| R-ACC-PHYS-RESOLVED | Instrument-accuracy mode, physical circuits: Resolved runs (D1 and D2) | 4/11 |
| R-ACC-PHYS-FALSE | Instrument-accuracy mode, physical circuits: Resolved runs whose Top-1 is not the built network up to equivalence, leads and capacitor loss | 0/11 |
| R-ACC-PHYS-STABLE | Instrument-accuracy mode, physical circuits: canonical Top-1 stable in 11 seeds (D1 and D2) | 10/11 |
| R-ACC-PS-MODE | Instrument-accuracy mode, synthetic physical bank: Top-1 is the built network up to equivalence, leads and capacitor loss | 39/40 |
| R-ACC-PS-DEFAULT | Default engine, synthetic physical bank: Top-1 is the built network up to equivalence, leads and capacitor loss | 14/40 |
| R-ACC-PS-STRICT-MODE | Instrument-accuracy mode, synthetic physical bank: Top-1 equals the constructed canonical topology | 15/40 |
| R-ACC-PS-FALSE-MODE | Instrument-accuracy mode, synthetic physical bank: Resolved runs whose Top-1 is not the canonical built topology (equivalence and leads accepted) | 13/40 |
| R-ACC-PS-FALSE-DEFAULT | Default engine, synthetic physical bank: Resolved runs whose Top-1 is not the canonical built topology (equivalence and leads accepted) | 7/40 |
| R-ACC-PS-FALSE-CLASS-MODE | Instrument-accuracy mode, synthetic physical bank: Resolved runs whose Top-1 is not the built network up to equivalence, leads and capacitor loss | 1/40 |
| R-ACC-T4-E1 | Instrument-accuracy mode, sealed-test sets replayed: Top-1 recovery on S | 156/200 |
| R-ACC-T4-E2 | Instrument-accuracy mode, sealed-test sets replayed: stable selections in 11 seeds | 45/60 |
| R-ACC-T4-E3 | Instrument-accuracy mode, sealed-test sets replayed: correct Resolved verdicts on S | 59/65 |
| R-ACC-T4-U-RESOLVED | Instrument-accuracy mode, sealed-test sets replayed: Resolved on U | 13/150 |
| R-ACC-BATT-APPLIED | Instrument-accuracy mode, clean battery sample: spectra on which the rule applied | 25/80 |
| R-ACC-BATT-FEWER-ARCS | Instrument-accuracy mode, clean battery sample: applications that removed an arc | 11/25 |
| R-ACC-BATT-RESOLVED-MODE | Instrument-accuracy mode, clean battery sample: Resolved | 23/80 |
| R-ACC-BATT-RESOLVED-DEFAULT | Default engine, clean battery sample: Resolved | 13/80 |
| R-ACC-BATT-RMSE | Instrument-accuracy mode, clean battery sample: median held-out relative RMSE where the rule applied | 2.54e-3 |
| R-ACC-BATT-RMSE-MAX | Instrument-accuracy mode, clean battery sample: largest held-out relative RMSE where the rule applied | 4.49e-3 |
| R-ACC-PHYS-ELEMENT-ERR | Instrument-accuracy mode, physical circuits: largest error of a built element in a matching Top-1 (D1 and D2) | 2.4 % |
| R-ACC-PS-GAINED | Instrument-accuracy mode, synthetic physical bank: spectra gained on the class match against the default engine | 25 |
| R-ACC-PS-LOST | Instrument-accuracy mode, synthetic physical bank: spectra lost on the class match against the default engine | 0 |
| R-ACC-T4-E2-DEFAULT | Default engine, sealed-test sets: stable selections in 11 seeds (paired comparator of the replay) | 43/60 |
| R-ACC-T4-U-RESOLVED-DEFAULT | Default engine, sealed-test sets: Resolved on U (paired comparator of the replay) | 8/150 |
| R-ACC-BATT-LABEL | Instrument-accuracy mode, clean battery sample: Top-1 agrees with the published label | 10/80 |
| R-ACC-BATT-LABEL-DEFAULT | Default engine, clean battery sample: Top-1 agrees with the published label | 10/80 |
| R-ACC-ABL-RULE-CLASS | Accuracy-aware selection rule alone, physical circuits: Top-1 is the nominal network up to equivalence, leads and capacitor loss (D1 and D2) | 9/11 |
| R-ACC-ABL-RESERVE-CLASS | Ideal-network reserve candidate alone, physical circuits: Top-1 is the nominal network up to equivalence, leads and capacitor loss (D1 and D2) | 2/11 |
| R-ACC-PHYS-EQUIV-DEFAULT | Default engine, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 0/11 |
| R-ACC-ABL-RULE-EQUIV | Accuracy-aware selection rule alone, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 6/11 |
| R-ACC-ABL-RESERVE-EQUIV | Ideal-network reserve candidate alone, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 2/11 |
| R-ACC-CAMPAIGN | Stored campaign runs of the default engine that meet the instrument-accuracy precondition | 7 089/28 067 |
| R-T4-E5-DETECTED | Sealed test, drift spectra set DataInvalid | 41/52 |
| R-T4-E5-FALSE | Sealed test, KK-consistent spectra set DataInvalid | 10/278 |
| R-T4-E6-COVERAGE | Sealed test, coverage on unseen spectra of two measured banks (M) | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-T4-E6-RMSE | Sealed test, median held-out relative RMSE on M | 5.66e-3 |
| R-T4-E7-COVERAGE | Sealed test, coverage on unseen spectra of the development banks (U) | 76.0 % (114/150); 95 % CI 68.6–82.1 |
| R-T4-E7-COMPARATOR | Sealed test, coverage on U, comparator build | 69.3 % (104/150); 95 % CI 61.5–76.2 |
| R-T4-E7-P | Sealed test, one-sided exact McNemar p of the coverage gain on U | 9.77e-4 |
| R-T4-E7-RMSE | Sealed test, median held-out relative RMSE on U | 6.11e-3 |
| R-T4-E8-FLAGGED | Sealed test, noise-free synthetic spectra flagged as noise-free | 51/52 |
| R-T4-E8-FALSE | Sealed test, noisy synthetic spectra flagged as noise-free | 0/278 |
| R-HARMONIZED-147-AICC | Harmonised set: EIS-Infer truth under the AICc rule | 79.6 % (117/147); 95 % CI 72.4–85.3 |
| R-CONSENSUS-STABLE | Critical 100x20 consensus axis: StableSelection | 80/100 |
| R-CONSENSUS-AMBIGUOUS | Critical 100x20 consensus axis: AmbiguousSelection | 15/100 |
| R-CONSENSUS-NONE | Critical 100x20 consensus axis: NoConsensus | 5/100 |

## Other registry values

Registry values not listed in the sections above, so that every registry row has an index entry.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-EXACT | Development exact label agreement | 44.4 % (581/1 310); 95 % CI 41.7–47.1 |
| R-DEV-CLASS | Development class agreement | 51.3 % (672/1 310); 95 % CI 48.6–54.0 |
| R-DEV-RESPONSE | Development response equivalence | 52.5 % (1 549/2 950); 95 % CI 50.7–54.3 |
| R-DEV-DOMINANCE | Development certified dominance | 34.0 % (1 002/2 950); 95 % CI 32.3–35.7 |
| R-HELD-RESPONSE | Held-out response equivalence | 32.5 % (26/80); 95 % CI 23.2–43.4 |
| R-HELD-DOMINANCE | Held-out certified dominance | 23.8 % (19/80); 95 % CI 15.8–34.1 |
| R-AUTOEIS-NATIVE-RMSE | AutoEIS native median relative RMSE | 3.46e-2 |
| R-AUTOEIS-NATIVE-SECONDS | AutoEIS native median seconds | 61.7 s |
| R-AUTOEIS-DEFAULT-RMSE | AutoEIS default-hyperparameter check relative RMSE | 5.49e-3 |
| R-AUTOEIS-SAME-PARAM | AutoEIS same-topology median parameter recovery | 3.84e-3 |
| R-FH-RANDOM-RMSE | Frequency holdout random-split RMSE range | 6.70e-4–4.95e-3 |
| R-FROZEN500-CANONICAL | frozen500 canonical label agreement | 85.9 % (440/512); 95 % CI 82.7–88.7 |
| R-CAUSE-STABLE | Seed pairs classified stable (100 x 20) | 91.9 % (17 456/19 000); 95 % CI 91.5–92.3 |
| R-CAUSE-AICC | Seed pairs with an AICc-order change (100 x 20) | 0.1 % (20/19 000); 95 % CI 0.1–0.2 |
| R-CAUSE-CANDIDATE | Seed pairs with a candidate-set change (100 x 20) | 8.0 % (1 524/19 000); 95 % CI 7.6–8.4 |
| R-DRT-TOP5-DEFAULT | DRT ablation: Top-5 truth recall with DRT | 71.1 % (216/304); 95 % CI 65.7–75.9 |
| R-DRT-TOP5-NODRT | DRT ablation: Top-5 truth recall without DRT | 62.2 % (189/304); 95 % CI 56.6–67.4 |
| R-DRT-TOP1-DEFAULT | DRT ablation: Top-1 truth with DRT | 70.7 % (215/304); 95 % CI 65.4–75.6 |
| R-DRT-TOP1-NODRT | DRT ablation: Top-1 truth without DRT | 61.2 % (186/304); 95 % CI 55.6–66.5 |

---

<a id="doc-110"></a>
### 110. `paper/MANUSCRIPT.md`

**Path:** `paper/MANUSCRIPT.md`  
**Size:** 72237 bytes · **Lines:** 374 · **SHA-256:** `2532f9183fa5f9b11c5d65714e3ae3050186b9fd540b9e96bf8d650093ebfaf3`

# Topological instability and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González Jorge^1,2,\*^, Romina Carballo^1,2^, María Celina Bonetto^1,2^, Santiago Sobral^2^, Eduardo Mayo Yanes**

*^1^ Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*^2^ Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina*

*^\*^ Corresponding author: jigonzalez@docente.ffyb.uba.ar*

---

## Abstract

Equivalent-circuit analysis of impedance spectra usually reports one circuit. With one automated engine we show that this answer is conditional and propose an auditable multimodel report: the five best-ranked circuits (Top-5), their seed stability, their disagreement on held-out frequencies, a parameter identifiability state and a reason for every abstention.

Fitting agrees with independent implementations. In 100 battery spectra and 20 seeds, the selected circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra but the five-model set only for {{R-STAB-20-RAW-TOP5}}; almost every change came from seed-specific candidates. Stable selections often had undetermined parameters. In a sealed test, a single computationally supported topology, when issued, matched the generating circuit in {{R-T4-E3}} synthetic spectra but was rarely issued on measured ones, and reports covered {{R-T4-E7-COVERAGE}} of unseen spectra of known banks, below a 90 % target. In a second sealed test, on measured dummy cells, the default ranking preferred larger circuits containing the built elements plus small high-frequency structure; none received a single-circuit verdict. An exploratory accuracy-aware re-evaluation recovered the nominal network on the cleanest measurements but could also remove small arcs from battery spectra. A single circuit without its competitors is therefore not an auditable inference.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit modelling; model selection; identifiability; reproducibility; multimodel reporting.

---

## 1. Introduction

### 1.1 One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and instrumental artefacts. The usual interpretation fits an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique [@boukamp1986]. Different circuits can describe the same band within the noise, and a better fit is not, by itself, evidence for a better mechanism.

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

### 1.4 Thesis and findings

The thesis of this paper is that automated equivalent-circuit selection is a multimodel inference conditioned on the library, the search, the error model and the measured band, and that it should be reported as one, not as the identification of a mechanism. The contribution is methodological, not a better selector. The individual tools are established (Table 1); what is new is the evidence, measured with one engine, for five propositions that a single-circuit report hides:

1. **The winner is more stable than the competition.** Across every sample evaluated here, the selected circuit survives a change of seed far more often than the five-model set does (Section 3.3).
2. **Candidate discovery dominates the observed instability.** When two seeds had the same candidate set, the ranking almost never changed; nearly every change between seeds is a candidate that one seed finds and another does not (Section 3.3).
3. **A stable topology is not an identifiable one.** Stable selections often contain parameters that the data do not determine (Sections 3.6 and 3.7).
4. **Predictive disagreement is not predictive error.** Competing circuits can disagree where none of them is wrong, and agree where all of them are (Section 3.5).
5. **Abstention is part of the inference.** A single computationally supported circuit is precise where it can be checked, but measured spectra rarely support one (Sections 3.7 and 3.8).

Two technical elements make these propositions auditable. Nesting-consistent fitting turns a mathematical property, a circuit never fits worse than a circuit it contains, into a check of the optimiser (Section 2.6). A sealed test, whose protocol, sample, gates and analysis code were committed before the engine was built, measures the verdicts prospectively, and a second sealed test runs the released engine on dummy cells of known construction (Section 2.9). That test fails its gates: on measurements far more precise than they are accurate, the ranking prefers a larger effective representation of the measured assembly to the nominal schematic (Section 3.9).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc, a quasi-likelihood form adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism: its only physical check is a small sealed test on public measurements of dummy cells built from resistors, capacitors and a diode (Section 3.9), and no mechanism-controlled electrochemical measurement was made. The instability is measured with one engine; whether other automated tools show the same instability across seeds has not been tested.

### 1.5 Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions (Section 2.4); it is an internal check, not a physical validation. On synthetic spectra, **generating-topology recovery** (Top-1 or Top-5 recovery) means that the selected circuit, or one of the Top-5, has the canonical topology of the generating circuit, that is, the syntax that produced the data; it is not the identification of a mechanism, and a circuit with the same response but another topology counts as a miss. On measured spectra with a published circuit, the same comparison is called **label agreement**.

A report carries three separate objects, never mixed here (Section 2.10, Table 3, Figure 1B): the **operational status** (`Valid`, `Qualified` or `Rejected`), which decides whether a report is issued; the **validity state**, the first of nine checks that gives a reason not to trust a single circuit, where a run that passes all nine is **`Resolved`**: one topology survives the computational cascade under the declared library and error model, which does not mean that a mechanism has been identified; and the **consensus state** across seeds (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which describes agreement between seeds, not validity.

[[FIG01]]

---

## 2. Methods

**Software.** Every result of the default engine comes from one build, the version released with the paper (repository commit `0393674`, binary SHA-256 `79d228d6…`; Data and code availability). The exploratory accuracy-aware re-evaluation (Section 3.9) uses a later build of the same engine (commit `e7e6566`; its binary hash is recorded with the evidence), whose default reports are byte-identical to the released build on the 202 spectra checked (Supporting Information, S21). The equation-equivalence and `pyimpspec` same-topology controls (Section 3.1) do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test (Section 2.9) also runs a comparator build named in its protocol.

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Every partition except the sealed test was available while the engine was developed, so its results are development estimates: the development banks, the internal held-out front, the additional measured banks (unlabelled), the stability samples and the re-evaluation sets. The internal held-out front, a leave-family-out bank, was not fitted during development but its results were consulted. The sealed test (Section 2.9) is the only prospective evaluation.

Two further banks are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of the 499 answered development spectra and 53 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these banks are results on synthetic data. The engine recognises such spectra and ranks them on a separate basis (Section 2.5). Table 2 therefore separates measured, synthetic and noise-free spectra.

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out front, development-exposed | prediction and reference agreement |
| additional measured banks | 636 measured | unlabelled, development-exposed | report coverage and workflow |
| synthetic, known generator | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds, quick mode; development data | stress test (not a multi-bank estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds, full mode | multi-bank stability estimate |
| re-evaluation sets | 150 + 150 + 150 + 100 | frozen sets, development-exposed | identifiability campaign; coverage and prediction |
| sealed test | 330 synthetic + 150 + 150 measured; 60 for stability | frozen and pushed before it was run, opened once; measured parts from known banks | prospective verdict precision, report coverage, stability |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes and a structural enumeration. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element, both in series and in the classical Randles arrangement, and a two-arc circuit with a finite-length Warburg tail; inductive low-frequency points add two adsorption-loop circuits (Supporting Information, S20). The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms. Several of these sources and the policies of Sections 2.5 and 2.6 are domain rules; how much each contributes is measured for DRT, the parsimony window and the start budget (Supporting Information, Table S4).

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before any split, so that deliberately held-out frequencies are not mistaken for acquisition gaps, as a descriptive penalty score (points, span, density, duplicates, gaps, outliers, noise, continuity, drift, saturation and sign mix), not a probability. The Lin-KK test [@boukamp1995; @schonleber2014] is also evaluated on the full spectrum. It decides consistency: a Wald–Wolfowitz runs test on the signs of its residuals separates structure from noise, and a residual above the pass limit whose signs look random ($z > -1.96$) is a conditional pass. When the violation is confined to one edge, the band that remains consistent (at least two-thirds of the points and two decades) is fitted. One extra regressor, $t_k \hat Z_k$, detects an impedance that changes linearly over the sweep (F > 15 and a change above 2.5 %). A Lin-KK residual below $10^{-5}$, or one that still falls with the ladder size below $6 \times 10^{-4}$, flags a spectrum without measurement noise. The thresholds are in the Supporting Information (S18).

`DataInvalid` therefore records a **measurement-validity concern**: failed quality control, a Kramers–Kronig inconsistency that is not confined to one edge, or drift. It does not prove the measurement wrong, and a drifting spectrum still receives its model set.

Training sufficiency applies only when a held-out split is requested. It is computed on the training indices: a subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. A spectrum analysed without a split is fitted on all its points and cannot receive this state.

### 2.4 Fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart (1,024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is an internal acceptance check, not a physical validation; the results that depend on the 0.1 limit are reported over a range of limits (Supporting Information, S7).

### 2.5 Ranking and its assumptions

**The ranking statistic.** Candidates are ranked by an effective AICc, a quasi-likelihood form of the corrected Akaike information criterion [@akaike1974; @hurvich1989; @burnham2002] adjusted for serially correlated residuals, with two real observations per frequency:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

Equation (2) follows the QAICc form described by Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by a variance-inflation factor $\hat c$, and the small-sample term keeps the nominal $n$. In the classical QAICc, $\hat c$ measures overdispersion with respect to a base likelihood; here it is used as an approximate correction for serial correlation of the errors across frequency, so equation (2) is an adaptation of that form, not the classical criterion. If the residuals follow a stationary Gaussian AR(1) process with lag-one correlation $\rho$, the probability that two consecutive residuals change sign is $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$; the effective fraction of independent observations of such a process is $f = (1-\rho)/(1+\rho)$. The engine measures $p$ on the residuals of the Lin-KK fit, not of each candidate. The Lin-KK model is a flexible Kramers–Kronig-consistent description of the same spectrum and does not depend on the candidate, so one common factor is applied to every candidate, preserving comparability of the adjusted scores [@burnham2002]; a factor estimated from each candidate's own residuals would reward the circuits that fit worst. Negative correlation is not credited ($p$ is capped at 1/2), and $f$ is floored at 0.2, that is $\hat c \le 5$, because a variance-inflation factor much above about 4 points to a structural lack of fit rather than to correlated noise [@burnham2002] (Supporting Information, S17). A spectrum without measurement noise keeps $f = 1$, and a residual floor of $10^{-5}$ per observation is added to its RSS, so fits below that floor tie on likelihood and the parameter count decides. The conventional thresholds 2 and 8 are adopted as declared policy thresholds on this adjusted scale; they are not re-calibrated for the correlation correction. Throughout the paper, AICc and ΔAICc denote the effective values of equation (2). Equation (2) is a declared, approximate correction, not a full error model (Section 4.4).

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model in which the real and imaginary residuals at each frequency are zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Three assumptions follow. Proportional noise is assumed, not measured. The errors of the real and the imaginary part at one frequency are taken as independent, so each frequency contributes two observations; the Kramers–Kronig relations couple the expected values of the two parts, not their measurement errors, and independent errors of equal variance are the usual description of potentiostat noise [@orazem2008]. Errors across frequencies may be correlated, and equation (2) discounts that correlation through one lag of the Lin-KK residual signs only; when the correlation is significant (runs test $z < -1.96$ on a noisy spectrum), the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to these choices is measured directly: changing to unit weighting changes the Top-1 for 16 of 30 spectra (Supporting Information, S10), and ranking the same fits by AICc instead of minimum RMSE changes the generating-topology recovery from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}} (Section 3.4).

The **raw Top-5** is the order of equation (2) after certification and removal of duplicates. The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop. Adequacy comes before parsimony: if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. The **production Top-5** applies this window and is reported beside the raw one.

The **support set** is the certified candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Instrument-accuracy mode.** Equation (2) judges a model against the measurement noise only; it has no term for the accuracy of the measurement. An optional, exploratory mode (`--instrument-accuracy`) adds one; it is off by default, every result outside Section 3.9 and Supporting Information S21 is from the default engine, and the mode's code leaves the default reports byte-identical. It uses a **declared relative accuracy floor** $a$, by default 0.003 of $|Z|$: an assumed generic floor of the order of the tightest contours that instrument makers publish [@biologic2019an54], neither a vendor contour, which varies with frequency, impedance and current range, nor the accuracy of the experiment; a production version would take $a(f, |Z|, \text{range})$. The mode combines two interventions. The **accuracy-aware selection rule** applies to a measured spectrum that passes Lin-KK with a relative residual of at most $a/4$: among the submodels of the AICc winner (the reductions and CPE-to-capacitor specialisations above that keep its series resistance), the one with the fewest parameters whose relative RMSE is at most $a$ becomes the primary model; the raw Top-5 is kept and the replaced winner is named in a warning. The **ideal-network reserve candidate** keeps a slot for the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)`, which the DRT does not always resolve. Structure that changes the impedance by less than $a$ is then not attributed to the cell, whether it comes from the measurement chain or from the cell itself (Supporting Information, S21).

### 2.6 Refining the pool

A neighbourhood search (Supporting Information, S20) fits the circuits one edit away from the best models and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$. A violation proves a missed optimum, so every model is refitted from the embedding of its best submodel, and an inversion that survives is reported. This turns a property of the global optimum into an auditable check of the multistart.

### 2.7 Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1,024 starts and its own random stream, aggregated by canonical topology. The design and replication samples and the sealed stability subset run in full mode. The critical 20-seed campaign runs in the engine's quick mode, with 1,024 starts but a smaller library budget and no structural enumeration (Supporting Information, S18). Every change of answer between two seeds is classified as an **AICc-order change** (the same candidates, reordered), a **candidate-set change** or an alias. Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (Supporting Information, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$, with $\Delta Z$ the spread of the real and imaginary parts combined. The held-out layer has a limited role, stated here once. It does not validate a topology: an in-band held-out point is an interpolation that a flexible circuit passes easily. It does not calibrate uncertainty: the spread is not an interval. It answers one question, whether the competing hypotheses have observable consequences inside the measured band, and so separates an ambiguity that changes predictions from one that does not. The 20 % limit on the spread is a declared value, not one calibrated against error. The split is an evaluation device; a report without a split is fitted on every point.

**Parameters** are diagnosed on two separate layers. For the decision, profile likelihood is the criterion: every certified model within ΔAICc 8 of the best (at most five) receives a check in which each parameter is fixed at half and at twice its value and the others are refitted; the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two. A parameter at its bound, or with a failed refit, counts as not determined (Supporting Information, S18). A model is identifiable only when all its parameters are, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. Parasitic and electrochemical elements thus have the same veto; on the measured spectra of the sealed test, the inductance is never the only undetermined parameter (Section 3.8). For the descriptive identifiability campaign, the weighted Jacobian rank, the relative covariance and the bootstrap [@raue2009; @efron1979] add auxiliary evidence and assign `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, a **cross-topology flag** (`topology_dependent` in the report) marks a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. It is an interpretational flag, not an identifiability state, and it does not enter the validity cascade (the `TopologyDependent` validity state is a different check, Table 3). Both layers are screening states, not calibrated against a ground truth of identifiability (Supporting Information, S8). Parameters are never averaged across circuits.

### 2.8 External controls

The external tools answer three separate questions, and no row is a performance ranking. **Are the equations right?** The element equations are evaluated by an independent implementation (`pyimpspec`). **Is the fit right?** The same circuit and data are fitted by each tool (`pyimpspec`, `impedance.py`, AutoEIS). **Does the rule matter?** The same candidates and starting points are ranked by one rule (harmonised ranking). A native-workflow comparison and an equal-CPU subset test operational compatibility only (Supporting Information, S12). A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

### 2.9 Re-evaluation sets and the sealed tests

Four re-evaluation sets were frozen apart from the development banks: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their gates, fixed in the evaluation code, are coverage of at least 90 %, a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ and a reason code on at least 99 % of the answers (Supporting Information, S17). They were opened while the engine was developed, and 23 of their spectra (1, 6, 9 and 7) belong to the spectra used to tune it, so their values are development estimates, not confirmations. They are reported with and without those spectra (Supporting Information, S17); sets B and C are the reported endpoints.

The **sealed test** is the only prospective evaluation, and it is a within-domain test. Its protocol fixed the sample, the endpoints, the gates and the analysis code before the engine was built, and was committed to the public repository; the engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It has three parts, frozen with a recorded seed: S, 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes, with no noise or with proportional, floor-type, serially correlated or drifting noise); M, 150 never-opened spectra of two measured banks (`soec-graz-stack`, `metsupercap-edlc`); and U, 150 never-opened spectra of 19 further measured banks. Every bank of M and U had other spectra available during development, so the test measures transfer to unseen spectra of known measurement domains, not to a new laboratory, instrument or chemistry. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets. Spectra of S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent).

Each endpoint has a gate fixed in the protocol, and all of them had to pass (Table 5): generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). The comparator is a build named in the protocol, the engine's preceding release, run with the same configuration. **One gate was amended.** The protocol's coverage gate for U was an absolute 90 %; before the opening, and without access to the sealed spectra, it was replaced in a recorded deviation by superiority over the comparator. Both gates are reported, and under the original one E7 fails.

**The physical-circuit test.** A second sealed test, a prospective stress test rather than a performance validation, runs the released engine on public measurements of electrical networks built from discrete components, whose topology is known by construction and whose noise and parasitics are those of a real instrument. Its protocol, analysis code and populations were committed before any run; the source files, the imported spectra and the engine binary were bound in a separate pushed commit; and it was opened once. D1 is a Randles dummy cell, `R0-p(R1,C1)` with nominal 100 Ω, 1 kΩ and 1 µF, measured eight times with a potentiostat from 100 kHz to 0.1 Hz [@miranda2026dummy]. D2 is the Beaunier model of a coating [@beaunier1976], `p(C1,R1-p(R2,C2))` with resistances of gigaohms, measured by a pulse method and by a high-impedance analyser with two- and three-wire probes [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]. D3, a secondary population with no gate, adds a diode to a series RC [@lentka2021diode]. Every spectrum is run with 11 seeds, full mode and no split. The test passes when, on the 11 spectra of D1 and D2, the Top-1 has the constructed canonical topology for at least 75 % (P1), the constructed topology is in the raw Top-5 of every spectrum (P2), no `Resolved` verdict names a wrong network (P3), and no spectrum is flagged as noise-free (P4). Two deviations, on the import of D3 and on the licences, were recorded before the opening (Supporting Information, S21).

### 2.10 Report status and decision states

The operational status is `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A report is issued, and the spectrum counts as answered, unless its status is `Rejected` or its training subset is structurally insufficient. **Coverage** in this paper is report coverage, the share of spectra that receive a model set and a reason code; it is not single-topology coverage, the share that is `Resolved`, which is reported separately (Section 3.7). A spectrum can therefore be answered and still carry a validity state such as `DataInvalid` or `LibraryInsufficient`: the status says whether a model set is returned, the validity state says whether one circuit of it can be trusted.

The **validity state** applies to every run: nine checks run in a fixed order, the first that holds sets the state, and a run that passes all nine is `Resolved` (Figure 1B, Table 3). The competition checks (5, 7 and 8) read the support set (Section 2.5) and apply only when it contains more than one topology. State counts describe the first check that holds and are therefore order-dependent: only that check is recorded as the state, so a run counted as `ParametersNotIdentifiable` may also meet the conditions of later checks. A table of co-occurring conditions was not computed. The **consensus state** needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. A stable consensus is agreement between seeds, not a validity verdict.

**Table 3. Validity states and consensus states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | a measurement-validity concern: quality control, a Kramers–Kronig inconsistency or drift |
| validity | 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, the best fit is above the absolute limit, or no candidate reproduces a noise-free spectrum exactly |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the support set holds several topologies whose spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model, parasitic elements included, is not determined within a factor of two or lies at its bound |
| validity | 7 | `TopologyDependent` | the support set holds several topologies, and some identify their parameters while others do not (spectrum level; distinct from the parameter-level cross-topology flag of Figure 6) |
| validity | 8 | `PredictivelyEquivalent` | the support set holds several topologies whose held-out spread is within the limit |
| validity | 9 | `NoiseCorrelated` | the residuals are serially correlated, so the ranking's independence assumption fails |
| validity | – | `Resolved` | one topology survives all nine checks under the declared library and error model |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

---

## 3. Results

Table 4 gives the headline outcomes. The subsections follow the argument of the paper, from the fitting to the sealed test.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Seed pairs with a candidate-set change / an AICc-order change | {{R-CAUSE-CANDIDATE}} / {{R-CAUSE-AICC}} |
| Harmonised generating-topology recovery: minimum-RMSE rule / AICc rule, same fits | {{R-HARMONIZED-147-ENGINE}} / {{R-HARMONIZED-147-AICC}} |
| Parameter states (within-model stable / cross-topology flag / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Re-evaluation sets B and C, report coverage | {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} |
| Sealed test: synthetic-topology precision of `Resolved` / report coverage on M / on U | {{R-T4-E3}} / {{R-T4-E6-COVERAGE}} / {{R-T4-E7-COVERAGE}} |
| Physical-circuit test: Top-1 is the schematic topology / wrong `Resolved` | {{R-T5-P1}} / {{R-T5-P3}} |
| Dummy cells, nominal network up to equivalence, leads and capacitor loss: default / exploratory accuracy-aware re-evaluation | {{R-ACC-PHYS-CLASS-DEFAULT}} / {{R-ACC-PHYS-CLASS}} |

### 3.1 Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. With the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21 (Figure 4A–B; Supporting Information, S12). These controls support the fitting implementation; they say nothing about selection.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (Supporting Information, S14). The three best circuits, `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$); the first two are the same response, because R2 fits at about forty times the largest measured impedance, so its parallel branch reduces to CPE2. Beyond the band, the three circuits depart from each other by up to 2.4 % in |Z| one decade below the lowest measured frequency, an extrapolation that the in-band data cannot arbitrate. The primary model's parameters fall into all three cases a reader must tell apart: four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable. The report is `Valid`: the selection passes its acceptance checks, while the parameter states tell the reader which of its values to read and which not.

[[FIGCASE]]

### 3.3 The selected circuit is more stable than the model set

The contrast between the winner and the competing set holds in every sample evaluated here (Table 4, Figure 3). In the critical campaign, 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) fitted with 20 seeds in quick mode, the production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the production Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats). In full mode with 11 seeds, the canonical Top-1 and the raw Top-5 are stable for {{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}} of a 300-spectrum design sample from 15 banks, for {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}} of a 150-spectrum replication sample, and for {{R-T4-E2-ENGINE}} and 28/60 of the never-opened stability subset of the sealed test. The samples are not pooled. The critical campaign is a stress test on development data; the design, replication and sealed samples, all in full mode, show that the contrast is not an artefact of the quick mode.

All 19,000 seed pairs of the critical campaign are classified by cause: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} change their candidate set and only {{R-CAUSE-AICC}} reorder an unchanged set. An unchanged candidate set thus made the ranking effectively reproducible. This does not establish convergence to the global optimum, and a smaller start budget changes the Top-1 more often (below), but it shows that candidate discovery dominated the observed seed dependence under the tested budget: the DRT-derived, enumerated and neighbouring candidates that one seed generates and another does not. It would disappear if every seed fitted the union of all candidates, but a single run, which is what a report contains, fits only its own. This is a property of this engine's search; whether other search algorithms show it was not tested, and the measurement cannot by itself separate an intrinsic ambiguity of the data from an incomplete search. The start budget matters less than discovery: 512 starts reproduce the 1,024-start Top-1 on 93.5 % of 1,000 spectrum–seed pairs, and 32 starts on 77.0 % (Supporting Information, Table S4).

[[FIG02]]

### 3.4 The ranking rule changes the answer

The harmonised track asks one question: with the same seven simple candidate circuits, the same 147 synthetic spectra and the same starting points, how much does the rule change the answer? Its registered rule is the minimum relative RMSE, a rule that can be applied identically to the fits of both tools. An unpenalised error favours the larger of nested circuits, and the result shows how strongly: the generating circuit is selected for {{R-HARMONIZED-147-ENGINE}} of the spectra by the engine and {{R-HARMONIZED-147-AUTOEIS}} by AutoEIS (Figure 4C). This difference should not be read as evidence of a better fit: AutoEIS has the higher median selected relative RMSE ($5.73 \times 10^{-3}$ against $5.40 \times 10^{-3}$), and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. Ranked by AICc, the same stored fits of the engine give {{R-HARMONIZED-147-AICC}} (the full candidate pool and the parsimony window are in Supporting Information, S12). The AICc rows are a post-hoc analysis of the same fits. Together with the weighting test (Section 2.5), the track shows that a reported circuit is conditional on the ranking rule and the error model; it is not a comparison of tools.

[[FIG06]]

### 3.5 Competing circuits can predict alike or differently

On 1,800 train-only splits of the design sample (300 spectra × 6 schemes), 1,779 runs answered. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Supporting Information, Table S2). Disagreement tracks error but does not bound it (Figure 5): the Spearman rank correlation between the largest spread and the held-out error is 0.52 over all splits (0.24 for the high-frequency tail to 0.62 for block holds), and some splits with a small spread have a large error while some with a large spread predict equally well. The spread is therefore a divergence between hypotheses, not an error estimate. When the alternatives disagree, the model set is the honest output.

[[FIG04]]

### 3.6 Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-BOUND}} (7 %) are bound-limited and {{R-IDENT-NONID}} (14 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) carry the cross-topology flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 6). Because the flag compares parameters by positional name, part of this 32 % may compare different processes; it is an upper bound on cross-model disagreement, not a count of errors. These are screening states. On the 10 synthetic spectra of the campaign whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters lie within 10 % of their generating values; so do 11 of 13 flagged parameters, which shows that the flag marks a dependence on the circuit, not an error of the estimate, and none of the one non-identifiable parameter. The check is small, and a 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (Supporting Information, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.7 How often a spectrum is Resolved

`Resolved` is reached by 47.9 % of the noisy synthetic development runs and by 7.9 % (measured development runs) to 20.0 % (held-out runs) of the runs of the other partitions (Supporting Information, S17). On the held-out front `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly. Most of the other runs stop at `ParametersNotIdentifiable` (1,329 of the 3,300 design runs: a parameter of the primary model is not determined within a factor of two by its profile likelihood) or at `TopologyDependent` (912). The state is seed-dependent: 231 of the 300 design spectra receive the same state in all 11 seeds.

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, but no spectrum passes every check of the validity axis; three fail only the last, because their residuals are correlated. Agreement between seeds is not validity: 56 stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent. Where the circuit is known, in the sealed test, 59 of the 65 `Resolved` verdicts on in-library KK-consistent synthetic spectra name the generating circuit, and 2 of 78 out-of-library spectra receive one (Section 3.8).

### 3.8 The sealed test

All decision gates of the protocol passed, with one gate amended before the opening; under the original absolute coverage gate for U, E7 fails (Table 5). On the 200 in-library KK-consistent synthetic spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (difference +7.5 points, 95 % CI +1.7 to +13.3). Its single-circuit verdict is rare but precise on these spectra: `Resolved` was issued 65 times and named the generating topology in {{R-T4-E3}} (Wilson lower bound 0.81), and was issued for only {{R-T4-E4}} out-of-library spectra. This is a synthetic-topology precision: it measures recovery of the generating syntax under the declared library, not the identification of a mechanism. The Lin-KK judgements of Section 2.3 work as intended on known data: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} KK-consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The canonical Top-1 is stable in all 11 seeds for {{R-T4-E2-ENGINE}} spectra of the stability subset, against {{R-T4-E2-COMPARATOR}} (one-sided exact McNemar $p$ = {{R-T4-E2-P}}).

On measured spectra the engine issued a report for {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum that the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % report-coverage target is reached on M and not on U. The 36 unanswered spectra of U are `DataInvalid` (23), `TrainSubsetInsufficient` (8 short sweeps that fail only because a fifth of their points is held out) and `LibraryInsufficient` (5); they include all 14 NASA battery spectra, whose Lin-KK residual is at least 2 % across the whole band (Supporting Information, S17). Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`, and most stop at `ParametersNotIdentifiable` (55 and 77) or `TopologyDependent` (26 and 41). In the 132 measured spectra that stop at `ParametersNotIdentifiable`, the undetermined parameters include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103; the parasitic inductance is never the only cause (Supporting Information, S17).

**Table 5. The sealed test. Gates fixed in the protocol before the engine was built; the comparator is the build named there. For E7 both the original and the amended gate are shown. Coverage is report coverage (a model set and a reason code issued), not single-topology coverage.**

| endpoint | population | engine | comparator | gate | result |
| --- | --- | --- | --- | --- | --- |
| E1 Top-1 generating-topology recovery | S in-library, KK-consistent (200) | {{R-T4-E1-ENGINE}} | {{R-T4-E1-COMPARATOR}} | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 canonical Top-1 stable in 11 seeds | stability subset (60) | {{R-T4-E2-ENGINE}} | {{R-T4-E2-COMPARATOR}} | superior, McNemar $p$ < 0.05 | pass ($p$ = {{R-T4-E2-P}}) |
| E3 synthetic-topology precision of `Resolved` | `Resolved` runs of E1's population | {{R-T4-E3}} | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 false certainty | S out-of-library, KK-consistent (78) | {{R-T4-E4}} | 0/78 | ≤ 10 % | pass |
| E5 drift detection | S drift (52) / KK-consistent (278) | {{R-T4-E5-DETECTED}} / {{R-T4-E5-FALSE}} | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 report coverage, error | M (150) | {{R-T4-E6-COVERAGE}}, {{R-T4-E6-RMSE}} | 145/150 | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass |
| E7 report coverage, error, original gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | **fail** (76.0 % < 90 %) |
| E7 report coverage, error, amended gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | superior, McNemar $p$ < 0.05; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass ($p$ = {{R-T4-E7-P}}) |
| E8 noise-free flag | S exact (52) / noisy (278) | {{R-T4-E8-FLAGGED}} / {{R-T4-E8-FALSE}} | no flag | ≥ 90 % / ≤ 5 % | pass |

The re-evaluation sets used in development agree (Figure 7): set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}), with and without the spectra used for tuning (Supporting Information, S17). A single-seed full-mode run took a median of 80 to 130 s per spectrum on one core, about six times the comparator, and a multiseed report multiplies this: the full report is an offline analysis (Supporting Information, S17).

[[FIG08]]

### 3.9 Physical circuits of known topology

Three references are kept apart in this section. The **schematic topology** is the network as drawn and built from nominal components. The **effective electrical network** is the schematic with the measurable parasitic elements of the assembly: lead inductance, the dielectric loss of a capacitor and the response of the instrument. A **response-equivalent representation** is another circuit syntax with the same impedance for every parameter set, such as the Voigt and ladder forms of a two-arc network. The frozen gates compare the Top-1 with the schematic topology under canonical equality, so both count as misses.

The physical-circuit test fails (Supporting Information, S21). On the 11 spectra of D1 and D2 the Top-1 is never the schematic topology ({{R-T5-P1}}), and the schematic topology is in no raw Top-5 ({{R-T5-P2}}). P3 and P4 pass: no run is `Resolved`, so no single-circuit verdict names a wrong network, and no measurement is taken for a model-generated curve.

**Where the analysis departs from the schematic.** A post-hoc reading of each stage of the primary runs (Supporting Information, S21) places the departure on D1 in the ranking. Every D1 spectrum passes quality control and Lin-KK, the DRT places the main relaxation at 159 to 163 Hz, where $1/(2\pi R_1 C_1)$ is 159 Hz, and the built network is fitted in every run. On the seven D1 spectra whose Lin-KK residual is below $10^{-3}$, it fits with a relative RMSE of {{R-T5-D1-BUILT-RMSE}}, {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, and its residual is systematic and largest above 1 kHz ({{R-T5-D1-RESID-HF}}; Figure 8C), where the leads, the dielectric loss of the capacitor and the phase response of the instrument act. The information criterion counts that structure: the selection keeps the built elements within part tolerance in {{R-T5-D1-ELEMENTS}} runs and adds a series inductance and a small arc (Figure 8D), and the built network alone ranks far behind. On the two high-impedance analyser spectra of D2 the departure comes earlier, in candidate generation: the DRT resolves no peak, and the ideal two-arc network enters the pool in neither of its response-equivalent forms, only in CPE versions.

The misfit of the built network, about 0.2 % of |Z|, is below the tightest accuracy contours that instrument makers publish, 0.3 % in magnitude and 0.3° in phase [@biologic2019an54], yet several times the noise, and the default error model has a noise term and no accuracy term. The impedance of the measured assembly includes the nominal cell, leads and instrument response, so the statistically preferred effective circuit need not equal the nominal schematic. The test therefore does not show that the engine recovers schematic topologies, and the validity cascade certified none of these selections.

[[FIG09]]

**Exploratory re-evaluation with an accuracy-aware policy.** The instrument-accuracy mode (Section 2.5) was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. With the protocol's configuration and seeds, its selection rule applies to {{R-ACC-PHYS-RULE}} spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within {{R-ACC-PHYS-ELEMENT-ERR}} of their nominal values (Figure 8). With ideal capacitors, and a response-equivalent form and a lead inductance accepted, the nominal network is the Top-1 for {{R-ACC-PHYS-EQUIV-DEFAULT}} spectra of D1 and D2 by default, {{R-ACC-ABL-RULE-EQUIV}} with the accuracy-aware selection rule alone (the D1 spectra), {{R-ACC-ABL-RESERVE-EQUIV}} with the ideal-network reserve candidate alone (the two analyser spectra) and {{R-ACC-PHYS-EQUIV}} with both. Accepting a capacitor's loss as well, it is the Top-1 for {{R-ACC-PHYS-CLASS}} with both against {{R-ACC-PHYS-CLASS-DEFAULT}} by default, and for {{R-ACC-ABL-RULE-CLASS}} with the rule alone, because the reserve candidate gives the breadboard spectrum an extra ideal arc (Supporting Information, S21). Under the frozen canonical gates, P1 and P2 would still fail ({{R-ACC-PHYS-TOP1}} and {{R-ACC-PHYS-TOP5}}), with {{R-ACC-PHYS-RESOLVED}} `Resolved` runs, {{R-ACC-PHYS-FALSE}} of them on a wrong network. The re-evaluation with an instrument-accuracy-aware policy indicates that the error model is an important contributor to the departure. On the analyser spectra, the reserved ideal two-arc candidate also shows that candidate availability contributes. On a synthetic bank of 40 instrument-like networks, a regime that the paper's synthetic draws never reach, the nominal network is the Top-1 for {{R-ACC-PS-MODE}} with the policy and {{R-ACC-PS-DEFAULT}} without it, and the registered numerical endpoints of the sealed test were not degraded when its sets were replayed with the policy (Supporting Information, S21).

The policy has a cost on clean measurements of real cells, which is why it is off by default. Its precondition holds for {{R-ACC-CAMPAIGN}} stored runs of the paper's campaigns. On 80 clean battery spectra the rule applied to {{R-ACC-BATT-APPLIED}}, removed an arc in {{R-ACC-BATT-FEWER-ARCS}} of these applications, and left a held-out relative RMSE of up to {{R-ACC-BATT-RMSE-MAX}}: a process of the cell whose contribution is smaller than the accuracy floor cannot be told from the instrument's.

### 3.10 What the candidate sources contribute, and what the report does not offer

DRT is kept only as a source of candidates: removing it lowers the Top-1 generating-topology recovery on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2). The start budget, the error weighting, the ranking rule and the parsimony window change the answer by the amounts in Table S4 (Supporting Information, S19). The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology: the prediction output is a disagreement, abstention is reasoned per spectrum, and the support set is descriptive (Supporting Information, S19).

---

## 4. Discussion

### 4.1 Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100; Figure S1), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free (Section 2.1), so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter (Section 3.7). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

### 4.2 Why a single circuit is rarely supported on measured spectra

On measured spectra `Resolved` is rare: none of 150 in part M, 8 of 150 in part U, 7.9 % of the measured development runs and no spectrum of the 20-seed critical sample. This is not a failure to answer. Every one of these spectra that was answered received its model set, its support set and the reason why no single circuit is singled out; most stop because a parameter of the best circuit is not determined within a factor of two, or because the competing circuits of the support set disagree on what they can determine. The stop is not an artefact of parasitic elements (Section 3.8). The checks are strict by design, and the factor-of-two criterion and the ΔAICc 8 window are declared choices: a looser criterion would name more circuits, and the report states which criterion stopped each spectrum so that a reader can apply another. Under the declared, conservative cascade, `Resolved` is rare on measured spectra, which supports the practical value of a multimodel report: with a finite band and real noise, a measurement seldom supports one circuit with every parameter determined. It also limits what the sealed tests show: the precision of `Resolved` is known on synthetic spectra, but the default engine issued no `Resolved` verdict on the dummy cells, so its precision on physical measurements remains unmeasured.

### 4.3 What the controls and the sealed tests establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The sealed test establishes three things on unseen data: the single-circuit verdict recovers the generating topology of synthetic spectra with high precision, the abstention states fire on the defects they name (drift, correlated noise, noise-free curves), and the engine answers more unseen measured spectra than its comparator. It does not establish that the verdict is correct on measured spectra, and it does not test a new measurement domain. The physical-circuit test, a prospective negative stress test, establishes the opposite of a recovery claim: on dummy cells measured with real instruments, the engine did not select the schematic topology, it selected the built elements with additional structure consistent with the leads and the instrument, and it withheld a single-circuit verdict. The exploratory re-evaluation of Section 3.9 points to the error model and, on the analyser spectra, to candidate availability as contributors; it is not a prospective result, and it trades away arcs smaller than the declared accuracy floor. The work validates computational inference, not electrochemical mechanism.

### 4.4 Limitations

**Physical validation.** The physical check is small: 12 public spectra of three dummy networks built from resistors, capacitors and a diode, measured by others, and the engine failed its gates on them. No dummy cell with distributed elements, no mechanism-controlled experiment, no expert panel and no third-party reproduction was performed. The precision of `Resolved` was measured on synthetic spectra generated from the element equations that the engine fits; on measured spectra `Resolved` is rare in the default engine and its correctness is unknown. The exploratory accuracy-aware policy was evaluated on the dummy-cell spectra it was specified with, on one synthetic bank and on clean battery spectra; its accuracy floor is a declared constant, not the specification of each instrument, and it removes real arcs smaller than that constant. Next are a dummy-cell protocol that measures the leads and the instrument separately, and a prospective test of the policy on unseen dummy cells with the accuracy of each instrument as input.

**Statistics of the ranking.** The ranking assumes proportional noise, independent real and imaginary errors, and an AR(1)-like correlation across frequency estimated from one lag of the Lin-KK residual signs (Section 2.5); the thresholds 2 and 8 are applied on the adjusted scale without re-calibration. A comparison of equation (2) with the nominal AICc, BIC or generalised least squares under an explicit covariance was not run on the full partitions. The harmonised ranking rule (minimum RMSE) favours larger circuits by construction, and its AICc reanalysis is post hoc.

**Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known measurement domains only. Coverage on part U did not reach the original 90 % gate. The stability results come from one engine; the critical 20-seed campaign ran in quick mode on development data, although the full-mode samples show the same contrast. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out front. The labelled denominators of the measured re-evaluation sets are small (10 and 6 spectra for the set-B and set-C Top-k endpoints).

**Diagnostics and design.** The parameter states are screens, not calibrated against a ground truth of identifiability, and the cross-topology flag compares parameters by positional name. Every parameter, parasitic inductances and CPE exponents included, has the same veto in the identifiability check; treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The rate of `Resolved` was not measured as a function of the profile factor, the ΔAICc window, the 20 % spread limit or the order of the checks, and the state counts are order-dependent (Section 2.10). The library and several policies are domain rules. A stage-by-stage ablation of the pipeline was not run; the ablations reported cover the factors that bear on the five propositions (candidate source, start budget, weighting, ranking rule, parsimony window).

### 4.5 A practical recommendation for EIS reporting

An automated EIS report can be issued at three levels of cost. A **minimum per-spectrum report**, from one seed, gives the selected circuit, the Top-5 set, the validity state with its reason code, an identifiability state for each parameter read inside its circuit, and the library and configuration. An **audit-grade report** adds multiseed stability and prediction disagreement on held-out frequencies, at several times the cost (Section 3.8). A **campaign-level audit** runs the audit-grade report on a stratified sample of a large campaign, so that the stability of the whole campaign is measured without multiplying the cost of every spectrum. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

Five propositions are supported by the evidence of this engine. The selected circuit is far more stable across seeds than the five-model set, in every sample evaluated here. Candidate discovery dominates the observed instability: when two seeds had the same candidate set, the ranking almost never changed. A stable topology can carry parameters that the data do not determine. Predictive disagreement is a divergence between hypotheses, related to but not a measure of predictive error. And abstention is part of the inference: a single computationally supported circuit is precise on synthetic spectra of known circuit, but measured spectra rarely support one, coverage on unseen measured spectra of known banks stayed below its original target, and on measured dummy cells the default engine selected the built elements inside larger circuits and certified none of them. An exploratory policy that also judges the models against a declared accuracy floor recovers the nominal network on the cleanest dummy-cell spectra, at the cost of arcs smaller than that floor; it remains a hypothesis for a prospective test.

A single circuit reported without its competing models and validity evidence is not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and its verdicts still need validation on measurements of known mechanism, with the measurement chain characterised, and on an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The protocol of the sealed test, its recorded deviation, the binding and opening records, and every protocol of the project are in `paper/protocols/` and `paper/manifests/`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de Investigaciones Científicas y Técnicas (CONICET).

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the re-evaluation sets with and without the tuning spectra, the sealed test per endpoint and per bank, the equations with their code anchors, the scope of the report and the physical-circuit test per spectrum (S21).

[[REFERENCES]]

---

<a id="doc-111"></a>
### 111. `paper/SUPPLEMENT.md`

**Path:** `paper/SUPPLEMENT.md`  
**Size:** 80836 bytes · **Lines:** 1158 · **SHA-256:** `cfa44d24968470db5c95dd5e9a80f1b6a86e851d272857f18023c0dd090bc9a4`

# Supporting Information

**Manuscript:** Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance spectra.

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| commit identifiers | the history was rewritten once on 2026-11-10 to edit commit messages, with every tree unchanged; `paper/manifests/COMMIT_MAP.md` maps the identifiers recorded in the protocols and manifests (released engine `f848220`, now `0393674`) and explains how to rebuild a recorded binary hash |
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
| ranking | AICc with the likelihood term scaled to the effective sample size (Lin-KK residual correlation, floor 0.2); raw Top-5 and production policy reported separately |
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

| bank | split | n | circuit reference | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–2e6 | development-in-library; model-generated, without measurement noise |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–2.6e4 | development-in-library; synthetic, 2 % noise (published) |
| `frozen500` | development | 512 | generating circuit | 0.01–1e6 | generating-topology recovery |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–5e3 | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–9.95e3 | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–3.2e4 | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–6.28e6 | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–2e6 | held-out family; model-generated, without measurement noise |
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–2e6 | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–1e4 | 100 × 20 sample |
| `mustafa-lfp` | additional measured, unlabelled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | additional measured, unlabelled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | additional measured, unlabelled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | additional measured, unlabelled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | additional measured, unlabelled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | additional measured, unlabelled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | additional measured, unlabelled | 20 | none | 0.001–6e3 | coverage only |

Two development banks are not measurements. The source record of `corrosion-bayesian-sets` describes
spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV banks behave as
model-generated curves without measurement noise: in `paper/evidence/reevaluation/outcomes.csv` the
selected circuit fits 307 of 499 answered `batterydev500` spectra and 53 of 80 `batterydev-all` spectra
with a relative RMSE below $10^{-6}$ (458 and 79 below $10^{-4}$), whereas the lowest median of any
measured bank is $6.6 \times 10^{-4}$ (`galeotti-lipo`). The development partition is therefore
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
| `batterydev500` | 504 | 499 | 239 | 5 | 99.0 % | 42.5 % |
| `corrosion-bayesian-sets` | 300 | 299 | 293 | 1 | 99.7 % | 67.2 % |
| `frozen500` | 512 | 512 | 81 | 0 | 100 % | 7.2 % |
| `galeotti-lipo` | 549 | 549 | 234 | 0 | 100 % | 27.7 % |
| `leonardi-18650q` | 500 | 500 | 141 | 0 | 100 % | 17.6 % |
| `nrel-capacity-eis` | 402 | 398 | 206 | 4 | 99.0 % | 45.7 % |
| `single-dispersion` | 202 | 193 | 135 | 9 | 95.5 % | 63.7 % |
| `batterydev-all` | 80 | 80 | 24 | 0 | 100 % | 25.0 % |
| additional measured (7 banks) | 636 | 631 | 334 | 5 | 99.2 % | 44.8 % |

Fourteen bank spectra whose archived run kept only its report (one `corrosion-bayesian-sets`, six
`single-dispersion` and seven of the additional measured banks) are analysed with the settings recorded by every other run of
the same bank and split, so every stored spectrum is in the counts.

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 950 | 44.4 % (581/1 310) | 49.5 % (648/1 310) | 51.3 % (672/1 310) | 52.5 % (1 549/2 950) | 34.0 % (1 002/2 950) | 101 |
| internal held-out | 80 | 0.0 % (0/80) | 20.0 % (16/80) | 23.8 % (19/80) | 32.5 % (26/80) | 23.8 % (19/80) | 9 |
| additional measured, unlabelled | 631 | NA | NA | NA | NA | NA | 0 |

The internal held-out front is BatteryDEV data without measurement noise (S2): the selected
circuit fits 53 of its 80 spectra with a relative RMSE below $10^{-6}$. On such spectra the engine ranks
on a residual floor (main text, Section 2.5), because the AICc differences would otherwise be set by the
convergence of the optimiser, not by an error model. The held-out labels are also partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

## S6. Certified-reference breakdown (BatteryDEV held-out)

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability. On development material the CPR is {{R-DEV-CPR}}; on the held-out front it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified, and the historical rule would report {{R-HELD-HISTORICAL}}. On the held-out front most reference fits are certified (63 of 80), so most comparisons are conclusive; the 35 that are not positive are mostly circuits that neither reproduce nor dominate the reference.

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 63 |
| uncertified references | 17 |
| response-equivalent among certified | 25 |
| certified dominance among certified | 19 |
| neither among certified | 19 |
| response-equivalent among uncertified | 1 |
| inconclusive among uncertified | 9 |
| neither among uncertified | 7 |
| historical rule | 53/80 (66.2 %) |
| certified positive relation | 45/80 (56.2 %) |
| inconclusive comparisons | 9/80 (11.2 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter and is reported only as a sensitivity analysis. The certified rate is a
secondary reference diagnostic under the multimodel scope of this paper. Both
are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 764 | 84 | 74 | 28 |
| held-out | 58 | 16 | 5 | 1 |

The development cells sum to 2 950 answered; the held-out cells to 80. The
19 development abstentions are `unknown`, not `failed`, and are outside the
table. Both fits are certified for most spectra (2 764 of 2 950 and 58 of 80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 950 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate with the noise allowance of the
dominance clause set to zero, so its 0.1 row (held-out 54/80, 67.5 %;
development 2 651/2 950, 89.9 %) is a sensitivity value. S6
reports the stored historical clause rate (held-out 53/80, 66.2 %; development
2 655/2 969, 89.4 %, over all reports). The two are different stored quantities
with different denominators, not different data, and neither is the certified
positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 77.5 % | 74.7 % | 67.5 % | 56.2 % |
| 0.01 | 80.6 % | 77.8 % | 67.5 % | 56.2 % |
| 0.02 | 81.8 % | 79.0 % | 67.5 % | 56.2 % |
| 0.03 | 84.5 % | 81.7 % | 67.5 % | 56.2 % |
| 0.05 | 87.5 % | 84.6 % | 67.5 % | 56.2 % |
| 0.075 | 89.0 % | 85.7 % | 67.5 % | 56.2 % |
| 0.1 | 89.9 % | 86.4 % | 67.5 % | 56.2 % |
| 0.15 | 89.9 % | 86.5 % | 67.5 % | 56.2 % |
| 0.2 | 89.9 % | 86.5 % | 67.5 % | 56.2 % |

The window curve re-ranks the stored candidates with the AICc window and the strict rule that never
promotes a candidate with fewer diffusion elements than the AICc leader. Production uses the
reproduction test of the main text (Section 2.5) instead, so the window-8 row is not identical to production.

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 76.2 % | 39.8 % | 42.8 % | 95.0 % |
| 2 | 80.6 % | 43.1 % | 45.3 % | 96.2 % |
| 4 | 84.3 % | 46.3 % | 48.2 % | 97.5 % |
| 6 | 87.4 % | 47.5 % | 49.3 % | 97.5 % |
| 8 | 90.6 % | 48.4 % | 50.3 % | 98.8 % |
| 10 | 88.7 % | 49.2 % | 51.4 % | 98.8 % |
| 16 | 83.3 % | 49.5 % | 51.9 % | 93.8 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points (`paper/evidence/identifiability_pilot/summary.json`).

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 0 | 0 | 50 | 49 |
| bootstrap instability | 5 | 0 | 45 | 49 |

Profile flatness: no parameter is flat, so the sensitivity is undefined; specificity 49.5 % (49/99).
Bootstrap instability: sensitivity 100 % (5/5), specificity 52.1 %
(49/94). Few parameters are flagged by either criterion, so the sensitivities rest on
zero and five cases. The local warning flags half of the parameters; it is a screen,
not a profile-likelihood test. The diagnostic states of the main text are therefore screening states, not
a classifier calibrated against a ground truth of identifiability.

A check against known parameters: in the identifiability campaign, 10 synthetic
`frozen500` spectra have the generating circuit in their Top-5 with the same spelling. Of
their parameters, 24 of 25 `within_model_stable` parameters lie within 10 % of the generating
value (median relative error 0.16 %), and 11 of 13 `topology_dependent` parameters
(median 0.14 %, 90th percentile 2.9 %); the one non-identifiable parameter in this subset is
53 % off and no bound-limited parameter falls in it (`paper/evidence/identifiability_truth.json`,
`scripts/paper/identifiability_truth.py`). The check is consistent with the screen but too
small to validate it.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (main text, Section 3.6 and Figure 6);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.


The cross-topology flag compares parameters by positional name. Because the name is a label, two such parameters may describe different processes, and the flag can overstate the disagreement; matching parameters by time constant was not attempted.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 99.4 % | 39.8 % (524/1 316) | - |
| B7 no abstention | development | 100 % | 49.5 % (651/1 316) | 86.2 % |
| B8 production | development | 99.4 % | 49.5 % (648/1 310) | 86.5 % |
| B1 one start/no structural | development screen | 100 % | 45.5 % (5/11) | 80.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 45.5 % (5/11) | 90.0 % |
| B5 full pipeline | development screen | 100 % | 36.4 % (4/11) | 85.0 % |
| B1/B2/B5 | development, 140 spectra | 100/100/100 % | 53.3/56.7/45.0 % | 92.9/90.7/87.1 % |
| B1/B2/B5 | held-out full | 100/100/100 % | 17.5/17.5/20.0 % | 52.5/56.2/56.2 % |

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
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 65, 65, 75, 80, 85, 90, 90 %; same top-1 as 1 024 starts on 15, 13, 16, 17, 18, 19, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on {{R-SEED-TOP1}}; same structural class on {{R-SEED-CLASS}}; seed 42 best on {{R-SEED42-BEST}}; quadrants {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 14/30; CPR 16/20 → 14/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 16 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit {{R-SEED-TOP1}}, canonical topology
{{R-SEED-CANONICAL}} and structural class {{R-SEED-CLASS}} on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 251/304 spectra, on the canonical topology for
273/304 and on the structural class for 287/304. Across the seeds, five transitions are alias-only and
25 are genuinely topology-unstable. The selected pools contain 10 alias reductions;
the separate candidate-pool audit counts 91 aliases. Seed 42 is the best objective on
{{R-SEED42-BEST}}, with median rank 6 and median relative regret 2.0e-9. Median topology
entropy is 0 and median modal margin is 1.0.

Two further samples separate the multi-bank estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives {{R-DESIGN-300-CANONICAL}} canonical Top-1
stability, {{R-DESIGN-300-TOP5}} raw Top-5 stability and median Jaccard {{R-DESIGN-300-JACCARD}};
the 150-spectrum replication gives {{R-REPLICATION-150-CANONICAL}}, {{R-REPLICATION-150-TOP5}}
and {{R-REPLICATION-150-JACCARD}}. The 100-spectrum × 20-seed battery campaign gives
{{R-STAB-20-TOP1}} production Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} production Top-5 stability, median raw Jaccard {{R-STAB-20-JACCARD-RAW}}
and median production Jaccard {{R-STAB-20-JACCARD-PROD}}. The three samples are not pooled:
the design sample is the multi-bank estimate, the 100 × 20 campaign is a two-source battery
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
2 950 answered spectra the diffusion-containing selection rate is {{R-PARSIMONY-DIFFUSION-ON}}
and {{R-PARSIMONY-DIFFUSION-OFF}}. The window is a declared policy trade, not an optimum.

[[FIG03]]

[[FIG07]]

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | {{R-FH-INTERLEAVED-COVERAGE}} | {{R-FH-INTERLEAVED-RMSE}} |
| block | {{R-FH-BLOCK-COVERAGE}} | {{R-FH-BLOCK-RMSE}} |
| high tail | {{R-FH-HIGH-TAIL-COVERAGE}} | {{R-FH-HIGH-TAIL-RMSE}} |
| low tail | {{R-FH-LOW-TAIL-COVERAGE}} | {{R-FH-LOW-TAIL-RMSE}} |
| random 1–5 | 75.0–95.8 % | {{R-FH-RANDOM-RMSE}} |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers {{R-FH-PROD-EVALUATED}}
runs, with median relative RMSE {{R-FH-PROD-RMSE}}; the raw AICc winner is evaluated on {{R-FH-AICC-EVALUATED}},
with {{R-FH-AICC-RMSE}}. On the 198 runs that production answers, the two select the same circuit,
so the difference comes from the 18 runs on which production abstains. The
comparison is descriptive, not a leaderboard, and does not change the selector.

The 300-spectrum design campaign of the main text (Section 3.5) is a separate, larger
prediction study with six splitting schemes and 1 024 starts:

**Table S2. Held-frequency prediction on the 300-spectrum design sample.**

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.74e-3 | 0.119 | 97.7 % | 7 |
| block | 300 | 4.68e-3 | 0.040 | 97.7 % | 7 |
| high-tail | 300 | 2.75e-2 | 0.782 | 100.0 % | 0 |
| low-tail | 300 | 1.70e-2 | 0.845 | 100.0 % | 0 |
| random-log-frequency | 300 | 4.60e-3 | 0.103 | 97.7 % | 7 |
| leave-one-decade-out | 300 | 6.23e-3 | 0.078 | 100.0 % | 0 |

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis]. They answer
three questions, and none is a performance ranking: whether the element equations are right
(`pyimpspec`), whether the fit of a given circuit is right (all three tools, same circuit and
data), and how much the ranking rule changes the answer (harmonised track). The native-workflow
and equal-CPU rows test operational compatibility only, because each tool uses its own
library, rule and budget, and AutoEIS cannot express the W, Wo, Ws and Gerischer families.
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
parameter recovery 5.92e-4. The harmonised track starts AutoEIS from the engine's stored fits of the shared circuits. Under the registered minimum-RMSE rule AutoEIS recovers the generating circuit more often than EIS-Infer; this is not evidence of a better fit, because its median selected RMSE is the higher one, and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. On the 147 harmonized spectra the top-1 agreement is {{R-HARMONIZED-147-TOP1}}, the
generating topology is recovered on {{R-HARMONIZED-147-ENGINE}} (EIS-Infer) vs {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS), and
the median selected relative RMSE is 5.40e-3 vs 5.73e-3. Ranking the same stored EIS-Infer fits by AICc instead of minimum RMSE recovers the generating topology on {{R-HARMONIZED-147-AICC}} (`paper/evidence/harmonized_150/aicc_rescore.json`); over the full stored pool without the parsimony window it is 99/147, and the production answer is {{R-NATIVE-147-ENGINE-TRUTH}}. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery. The native workflow at 147 supported-family
spectra answered {{R-NATIVE-147-ENGINE}} (EIS-Infer) vs {{R-NATIVE-147-AUTOEIS}} (AutoEIS), with generating-topology recovery
{{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}}; the 14-spectrum equal-CPU subset answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at
60 CPU-s per process. AutoEIS reached the CPU cap on all 14 spectra on the evaluation machine; because the cap is in CPU
seconds, this count depends on the speed of the machine.

**Table S3. Native workflow and equal-CPU subset.** Each tool uses its own candidates, rule and
budget, so these rows test operational compatibility, not performance. AutoEIS cannot express
the W, Wo, Ws and Gerischer families; those families are unsupported by it, not failed. The
equal-CPU count depends on the speed of the machine, because the cap is in CPU seconds, and the
full-sample equal-CPU extension was not run.

| track | tool | sample | result |
| --- | --- | ---: | --- |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; generating-topology recovery {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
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
| validity states of every stored run | `scripts/campaigns_v03/state_analysis.py` | `paper/evidence/state_analysis.json` |
| sealed test | `scripts/test4/freeze.py`, `scripts/test3/bind.py`, `scripts/test3/analyse.py` | `paper/manifests/test-4-*.json`, `paper/evidence/test-4/` |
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
stability and {{R-SEED-CLASS}} structural-class stability (see S10). Five transitions
disappear under canonicalisation and 25 remain genuine topology changes. The
candidate-pool audit counts {{R-ALIAS-CANDIDATES}} aliases across 100 spectra; the selected pools contain {{R-ALIAS-SELECTED}}.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Re-evaluation sets and the sealed test

The four re-evaluation sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. The opening record of each set pins the SHA-256 of its sealed manifest; for sets A, B and C these are the byte-exact originals in `paper/manifests/sealed-originals/`, whose relabelled copies sample the same spectra (`scripts/paper/seal_check.py`, run by `make check`). Every set was opened while the engine was developed, so its values are development estimates. The gates
(`paper/evidence/confirmation-set-b/gates.json`) are coverage of at least 90 %,
a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design
median, $5.93 \times 10^{-3}$) and a reason code on at least 99 % of the answers.

| set | report coverage | median held-out relative RMSE | Top-1 / Top-5 label agreement | structural insufficiencies | gates |
| --- | --- | --- | --- | --- | --- |
| First re-evaluation set (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | 4 | pass |
| Set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | pass |
| Set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | pass |
| Set C (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | pass |

MRR of set B: {{R-CORR2-MRR}}. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

### Spectra used for tuning

The engine was tuned on 172 development spectra (`evidence/v0.3/real_truth.csv`): 72
noise-free `batterydev500` spectra, 36 synthetic `corrosion-bayesian-sets` spectra, 32 measured
spectra of development banks (eight each of `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`) and 32 measured spectra of the additional unlabelled banks
(eight each of `mustafa-lfp`, `buchicchio`, `wisconsin-panasonic` and `realhyfc-pem`). Of
these, 23 are members of the re-evaluation sets. The table gives every set with and
without them (`paper/evidence/tuning_overlap.json`, `scripts/paper/tuning_overlap.py`).
Removing them removes the direct tuning exposure only, not the exposure of the sets themselves.

| set | tuning spectra | answered | median RMSE | answered without them | median RMSE without them |
| --- | ---: | --- | ---: | --- | ---: |
| First re-evaluation set | 1 | 146/150 (97.3 %) | 4.79e-03 | 145/149 (97.3 %) | 4.89e-03 |
| Set A | 6 | 145/150 (96.7 %) | 5.38e-03 | 139/144 (96.5 %) | 4.88e-03 |
| Set B | 9 | 145/150 (96.7 %) | 5.27e-03 | 136/141 (96.5 %) | 5.40e-03 |
| Set C | 7 | 96/100 (96.0 %) | 6.39e-03 | 90/93 (96.8 %) | 6.14e-03 |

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

### The sealed test

**Protocol and seal.** The protocol (`paper/protocols/test-4/PROTOCOL.md`) fixes the sample,
the endpoints, the gates, the run configuration and the analysis before the engine was built. Its
SHA-256 and the hash of every sealed spectrum are in `paper/manifests/test-4-manifest.json`. The
engine binary (SHA-256 `79d228d6…`), the comparator binary (`24fb7709…`, the engine's preceding
release) and the SHA-256 of the analysis code (`scripts/test3/analyse.py`, `runs.py`,
`endpoints.py` and `scripts/evaluation/reports.py`) were bound to the manifest by
`scripts/test3/bind.py` in a separate commit, pushed before the opening; `analyse.py open` refuses
to run if any of them differs. The test was opened once; the opening record is
`paper/manifests/test-4-opened.json` and the results are in `paper/evidence/test-4/`
(`summary.json`, `per_run.csv`, `stability.csv`).

**Sample.** All parts were frozen by `scripts/test4/freeze.py` (seed 311752086).
S is a sealed draw of the synthetic generator (`scripts/test3/synthetic.py`,
`paper/protocols/test-4/synthetic.json`): 240 spectra of 20 library circuits (12 each) and
90 of six out-of-library shapes (15 each), in five noise strata (none, proportional, floor,
serially correlated, drift). M holds the never-opened spectra of `soec-graz-stack` and
`metsupercap-edlc`, two measured banks of which other spectra were available during
development; U holds 150 never-opened spectra of 19 measured banks whose other spectra were
available during development. Allocation is proportional to the square root of the remaining pool,
with at least two spectra per bank. The stability subset is 30 spectra of M and 30 of U.

**Run configuration.** Both engines run every spectrum with no configuration flag: full mode,
1 024 starts, root seed 42 and the `random-log-frequency` split (20 %, seed 7) for S, M and U;
seeds 42 and 1–10, full mode and no split for the stability subset.

**Deviation.** One deviation was recorded before the opening
(`paper/protocols/test-4/DEVIATIONS.md`): the absolute coverage gate of E7 (answered ≥ 0.90 on
U) was replaced by superiority over the comparator (exact one-sided McNemar, $p < 0.05$); the
other two E7 gates and every other endpoint are unchanged. The analysis reports the original gate as
`gate_as_frozen`. Under it E7 fails (114/150 = 0.76); under the decision gate it passes. A
second deviation, recorded before the freeze, concerns only how the sealed generator seed was drawn.

**Secondary endpoints, both engines.**

| endpoint | engine | comparator |
| --- | ---: | ---: |
| Top-5 generating-topology recovery, S in-library KK-consistent (200) | 184 | 167 |
| Top-5 generating-topology recovery, S in-library (240) | 220 | 192 |
| Top-1 generating-topology recovery by stratum: none / proportional / floor / correlated / drift | 37/40, 58/80, 25/40, 36/40, 26/40 | 32/40, 58/80, 26/40, 25/40, 15/40 |
| `Resolved`, S in-library: none / proportional / floor / correlated / drift | 24/40, 31/80, 9/40, 1/40, 1/40 | 0/40, 0/80, 0/40, 0/40, 1/40 |
| `Resolved`, S out-of-library (90) | 2 | 0 |
| raw Top-5 identical in 11 seeds (60) | 28 | 8 |
| mean pairwise Top-5 Jaccard (60) | 0.890 | 0.708 |
| M bank-macro coverage / median RMSE | 0.968 / 5.52e-3 | 0.963 / 5.41e-3 |
| U bank-macro coverage / median RMSE | 0.732 / 9.07e-3 | 0.690 / 9.60e-3 |
| summed run time, S / M / U / stability (s) | 27 633 / 33 916 / 20 050 / 165 820 | 5 042 / 5 189 / 3 393 / 26 345 |

The engine takes about six times the comparator's wall time, mostly because each damped
Levenberg–Marquardt step is solved in column-scaled coordinates and a failed linear solve counts
as a rejected step, so that a start on a deep circuit is not abandoned after its first iteration.

**Computational cost.** On a 28-thread workstation running 28 spectra in parallel, about one core each, a
single-seed full-mode run took a median of 80 s per spectrum on S, 107 s on U and 130 s on M (90th
percentiles 121, 235 and 485 s), against 15 to 23 s for the comparator; a seed of the stability subset took
251 s on average. A multiseed report multiplies this by the number of seeds, and the profile-likelihood and
bootstrap analyses of the identifiability campaign add to it.

**`Resolved` by partition.** `Resolved` is reached by 47.9 % of the noisy synthetic development runs (245 of 512), 20.0 % of the held-out runs (16 of 80), 15.6 % of the runs on the additional measured banks (99 of 636), 13.2 % of the design runs (437 of 3,300), 10.0 % of the re-evaluation runs (40 of 400) and 7.9 % of the measured development runs (193 of 2,457). On a synthetic development draw, floors of the effective fraction between 0.15 and 0.25 gave the same selections.

**Public corpus.** In a descriptive pass over the 142,691 spectra of the public corpus, 8.38 % of the
measured spectra and 0.02 % of the synthetic ones were not answered.

**States.**

| state | S | M | U | stability runs (660) |
| --- | ---: | ---: | ---: | ---: |
| `DataInvalid` | 51 | 12 | 38 | 132 |
| `TrainSubsetInsufficient` | 0 | 0 | 8 | 0 |
| `LibraryInsufficient` | 11 | 2 | 5 | 11 |
| `PredictionUnstable` | 0 | 0 | 1 | 0 |
| `ParametersNotIdentifiable` | 80 | 77 | 55 | 297 |
| `TopologyDependent` | 89 | 41 | 26 | 142 |
| `PredictivelyEquivalent` | 22 | 4 | 2 | 23 |
| `NoiseCorrelated` | 9 | 14 | 7 | 36 |
| `Resolved` | 68 | 0 | 8 | 19 |

**Measured parts by bank.** Answered counts for the engine and the comparator, the engine's median
held-out relative RMSE and its `Resolved` count.

| part | bank | spectra | answered | answered, comparator | median RMSE | `Resolved` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| M | `metsupercap-edlc` | 105 | 103 | 102 | 6.73e-03 | 0 |
| M | `soec-graz-stack` | 45 | 43 | 43 | 4.31e-03 | 0 |
| U | `ammonia-gas-sensor` | 4 | 2 | 2 | 9.48e-03 | 0 |
| U | `bronze-conservation` | 4 | 4 | 4 | 3.08e-02 | 0 |
| U | `buchicchio` | 5 | 0 | 0 | — | 0 |
| U | `candida-aptasensor` | 10 | 10 | 10 | 5.26e-03 | 0 |
| U | `cavallaro-pathogens` | 4 | 4 | 3 | 2.94e-10 | 0 |
| U | `flexum-soec` | 5 | 5 | 5 | 6.13e-03 | 0 |
| U | `graphene-epoxy-corrosion` | 3 | 2 | 1 | 9.10e-04 | 0 |
| U | `jaric-mmp2` | 4 | 4 | 4 | 5.68e-03 | 0 |
| U | `liion-100kcycles` | 11 | 10 | 10 | 3.04e-02 | 0 |
| U | `multistage-aging` | 7 | 7 | 7 | 1.74e-02 | 0 |
| U | `nasa-pcoe` | 14 | 0 | 0 | — | 0 |
| U | `neural-electrode-eis` | 11 | 11 | 11 | 2.58e-03 | 1 |
| U | `organ-on-chip` | 4 | 4 | 4 | 1.17e-03 | 0 |
| U | `single-dispersion` | 11 | 11 | 11 | 1.79e-03 | 0 |
| U | `skin-contact-impedance` | 3 | 0 | 0 | — | 0 |
| U | `tissue-bioimpedance` | 3 | 0 | 0 | — | 0 |
| U | `wisconsin-panasonic` | 4 | 4 | 4 | 9.61e-03 | 0 |
| U | `zenodo-21700-eis` | 3 | 3 | 3 | 9.03e-03 | 0 |
| U | `zhu-zenodo` | 40 | 33 | 25 | 5.72e-03 | 7 |

Of the 36 unanswered U spectra, 23 are `DataInvalid` (nine `nasa-pcoe`, seven `zhu-zenodo`,
three skin-contact, two `ammonia-gas-sensor`, one coating and one lithium-ion spectrum), 8 are
`TrainSubsetInsufficient` (five `buchicchio` spectra and three tissue sweeps, too short or too
sparse to hold out a test subset) and 5 are `LibraryInsufficient` (the other five `nasa-pcoe`
spectra). The real part of the `nasa-pcoe` spectra rises with frequency while the imaginary part
stays negative. Their Lin-KK residual is at least 2 % in each of the low, middle and high bands
(high band 4.7–25 %, middle 2.3–30 %, low 2.8–62 %), so the inconsistency is not confined to one
edge and the consistent-band trim (main text, Section 2.3) cannot keep two thirds of the points.
Of the nine `DataInvalid` ones, six carry a significant sweep drift (F between 16.8 and 33.2,
drift fraction −26 % to −42 %), two fail Lin-KK outright and one is rejected by quality control;
the five `LibraryInsufficient` ones pass Lin-KK conditionally, but no identifiable library circuit
fits them within the absolute limit (`paper/evidence/test-4/unanswered_causes.json`). A `LibraryInsufficient` spectrum is one for which
no library candidate reaches an acceptable fit (`crates/eis-fit/src/decision/mod.rs`); the state
does not separate a missing circuit from a measurement the library cannot describe.

In the 132 measured spectra (77 of M, 55 of U) that stop at `ParametersNotIdentifiable`, the
undetermined parameters of the primary model include a resistance, a capacitance, a CPE
coefficient or a diffusion parameter in 103 (67 and 36) and are only CPE exponents in 29 (10 and
19). The primary model contains an inductance in 106 of them; the inductance is undetermined in 3
and is never the only undetermined parameter. In 40 of the 132, an undetermined parameter lies at
its bound, and in 20 of these it is a CPE exponent at the edge of its box [0.4, 1]
(`paper/evidence/test-4/unanswered_causes.json`). The profile check evaluates a side that would
leave the box at the box edge, and a parameter at its bound counts as not determined (main text,
Section 2.7).

The
`cavallaro-pathogens` spectra are model-generated curves: their held-out errors are near
$10^{-10}$, and the engine flags three of the four as noise-free.

### Scope of the Lin-KK test

The engine evaluates quality control and Lin-KK on the full ingested spectrum, also when a
frequency split is used. In the four re-evaluation sets every spectrum passes Lin-KK or passes
conditionally; their 15 `DataInvalid` spectra are all flagged by the sweep-drift test, and all
15 are still answered. `eis diagnose` on the full spectra gives the same verdict as the stored state
on every spectrum (`paper/evidence/linkk_scope.json`).

### Validity states in the frozen sets

| state | first re-evaluation set | set A | set B | set C |
| --- | ---: | ---: | ---: | ---: |
| `DataInvalid` | 1 | 3 | 5 | 6 |
| `TrainSubsetInsufficient` | 4 | 5 | 5 | 4 |
| `LibraryInsufficient` | 18 | 14 | 17 | 6 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 |
| `PredictionUnstable` | 0 | 0 | 0 | 0 |
| `ParametersNotIdentifiable` | 57 | 61 | 58 | 40 |
| `TopologyDependent` | 40 | 42 | 47 | 32 |
| `PredictivelyEquivalent` | 6 | 5 | 3 | 4 |
| `NoiseCorrelated` | 1 | 1 | 2 | 0 |
| `Resolved` | 23 | 19 | 13 | 8 |

Each column sums to its sample. All runs use one seed, so they carry no consensus state
and `OptimizationUnresolved` cannot occur; a `Resolved` run is one that the engine labels with a
consensus state in a single-seed run. Coverage is an answered-spectrum count. A spectrum is
unanswered when its training subset is structurally insufficient or its status is `Rejected`: in
set B the five unanswered spectra are the five `TrainSubsetInsufficient`, in set C the four
`TrainSubsetInsufficient`. `LibraryInsufficient` spectra can be answered with a `Qualified` status.

### How often a spectrum is `Resolved`

`scripts/campaigns_v03/state_analysis.py` reads the state the engine assigned to every stored
single-seed report (`paper/evidence/state_analysis.json`). The re-evaluation row covers sets A, B
and C, whose runs use a frequency split.

| dataset | runs | `Resolved` | `ParametersNotIdentifiable` | `TopologyDependent` | `LibraryInsufficient` | other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| measured development | 2 457 | 193 | 945 | 881 | 276 | 162 |
| synthetic development (`frozen500`) | 512 | 245 | 145 | 102 | 0 | 20 |
| held-out | 80 | 16 | 5 | 2 | 41 | 16 |
| additional measured banks | 636 | 99 | 298 | 119 | 51 | 69 |
| design 300 × 11 | 3 300 | 437 | 1 329 | 912 | 344 | 278 |
| re-evaluation sets A–C | 400 | 40 | 159 | 121 | 37 | 43 |

On the design sample, 231 of 300 spectra receive the same validity state in all 11 seeds.

### Consensus axis on the critical 100 × 20 sample

The 20 seeds of each spectrum are aggregated offline (`eis aggregate-top5`,
`scripts/evaluation/aggregate_decisions.py`;
`paper/evidence/stability_100x20_full/decision_states.json`). `StableSelection`
requires a modal Top-1 frequency of at least 0.80, the same structural class of the
modal circuit in at least 80 % of the seeds and a mean Top-5 Jaccard overlap of at least
0.80; `NoConsensus` a modal Top-1 frequency below 0.50; `AmbiguousSelection` covers the
rest. The engine's own aggregate rule requires instead that every model of the
aggregated Top-5 share one structural class; here the aggregated Top-5 spans 2 to 15
classes per spectrum, so that rule is never met.

| validity state (20 seeds) | `StableSelection` | `AmbiguousSelection` | `NoConsensus` | total |
| --- | ---: | ---: | ---: | ---: |
| `ParametersNotIdentifiable` | 56 | 11 | 1 | 68 |
| `TopologyDependent` | 22 | 3 | 4 | 29 |
| `NoiseCorrelated` | 2 | 1 | 0 | 3 |
| passes every validity check | 0 | 0 | 0 | 0 |
| total | 80 | 15 | 5 | 100 |

Eighty-three spectra have a modal Top-1 frequency of at least 0.80; three of them do
not keep the structural class of the modal circuit or their Top-5 set (mean Jaccard below 0.80).

## S18. Equations and implementation anchors

**Quick mode.** The critical 20-seed campaign of the main text runs in the engine's quick mode: 1,024 starts per candidate, but a library budget of four base candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. Of its 100 spectra, 83 have a modal Top-1 frequency of at least 0.80, and three of them change their structural class or their Top-5 set across seeds.

**Profile-likelihood sides at a bound.** A side that would leave the parameter's box is evaluated at the box edge: a CPE exponent, whose box is [0.4, 1], fitted at 0.62 is tested at 0.40 and at 1. A side that the box clamps onto the fitted value, as for a parameter fitted at its bound, and a failed refit count as not determined.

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
(`crates/eis-fit/src/stats.rs`). The ranking uses the effective form
(`statistics_effective`): the likelihood term is scaled by the effective fraction $f$ of the
Lin-KK residuals,

$$
\mathrm{AIC}_c^{\mathrm{eff}} = f\,n \ln(\mathrm{RSS}/n) + 2k + \frac{2k(k+1)}{n-k-1}, \qquad
f = \max\!\left(\frac{1-\rho}{1+\rho},\; 0.2\right), \quad \rho = \cos\!\left(\pi \min(p, 1/2)\right),
$$

where $p$ is the fraction of sign changes of the Lin-KK residuals (`crates/eis-fit/src/kk/mod.rs`,
`EFFECTIVE_FRACTION_FLOOR`); $f = 1$ on a noise-free spectrum, whose RSS is floored at a relative
residual of $10^{-5}$ per observation (`NOISE_FREE_RANKING_FLOOR`). The small-sample correction
keeps the nominal $n$. This follows the QAICc form of Burnham and Anderson with variance-inflation
factor $\hat c = 1/f$, used here as an approximate correction for serial correlation rather than for
classical overdispersion; the thresholds 2 and 8 are declared policy values on this adjusted scale and
are not re-calibrated for the correction. The estimator follows from Sheppard's formula for a bivariate normal
pair [@sheppard1899]: for a stationary Gaussian AR(1) process with lag-one correlation $\rho$,
two consecutive residuals change sign with probability $p = 1/2 - \arcsin(\rho)/\pi$, so
$\rho = \cos(\pi p)$, and $(1-\rho)/(1+\rho)$ is the effective fraction of independent
observations of that process. The Lin-KK residuals are used because they do not depend on the
candidate, so one $\hat c$ serves every candidate. The drift regressor of Lin-KK is $t_k \hat Z_k$, with $t_k$ the sweep
position of point $k$; drift is detected when its F statistic exceeds 15 (`SWEEP_DRIFT_F`) and the
relative change exceeds 2.5 % (`SWEEP_DRIFT_FRACTION`). A spectrum is noise-free when its Lin-KK
residual is below $10^{-5}$, or when it has at least 20 points, a residual below
$6 \times 10^{-4}$ and a residual below 0.4 times that of the half-size ladder. Relative support inside the candidate set is
$\Delta_i = \mathrm{IC}_i - \mathrm{IC}_{min}$ and
$w_i = e^{-\Delta_i/2} / \sum_j e^{-\Delta_j/2}$; the weights are conditional on
the candidate set and are not the probability of a physical circuit.

Top-5 set agreement is the Jaccard index $J(A,B) = |A \cap B| / |A \cup B|$;
the seed-vote entropy is $H = -\sum_m p_m \ln p_m$ with
$H_{norm} = H/\ln M$, and the modal margin is $p_{(1)} - p_{(2)}$. Coverage is
report coverage: the number of spectra that receive a model set and a reason code (status not
`Rejected`, training subset sufficient) over all spectra; it is not single-topology coverage, the
rate of `Resolved`;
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

## S19. Scope of the report

For compatibility with the released report schema, a single-seed run that passes all nine checks keeps the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which for one seed is not a consensus. In this paper, consensus states are assigned only to multiseed analyses, and a run that passes all validity checks is reported as `Resolved`.

The report offers no calibrated probabilistic interval, no universal abstention threshold and
no calibrated probability of a topology. The prediction output is the disagreement of the Top-5
on held-out frequencies (main text, Section 2.7); abstention is decided per spectrum by the
validity cascade and carries a reason; the support set and its Akaike weights are descriptive and
conditional on the candidate set. The sealed test (S17) measures the precision of `Resolved`
only on synthetic spectra of known circuit.

How the answer moves with the engine's own choices is in Table S4: the start budget, the error
weighting, the DRT candidate source, the ranking rule and the parsimony window, all measured with
the released engine. The start budget has no adaptive rule, and the engine keeps the fixed budget
of 1 024 starts.

**Table S4. Sensitivity of the answer to the engine's own choices.** Each row changes one choice
and keeps the others at their released values. The samples differ between rows, so the rows are
not comparable with each other.

| choice | sample | change | effect |
| --- | --- | --- | --- |
| start budget | 50 spectra × 20 seeds | 512 / 128 / 32 starts instead of 1 024 | same Top-1 as with 1 024 starts in 93.5 % / 84.0 % / 77.0 % of 1 000 spectrum–seed pairs |
| error weighting | 30 spectra | unit instead of modulus weighting | same Top-1 in 14 of 30 |
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 equals the generating circuit in {{R-DRT-TOP1-DEFAULT}} → {{R-DRT-TOP1-NODRT}} |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc on shared candidates / AICc on the full pool / production | Top-1 equals the generating circuit in 28 / 117 / 99 / 129 |
| parsimony window | 1 310 labelled development spectra | strict rule off → on | canonical agreement {{R-PARSIMONY-CANONICAL-OFF}} → {{R-PARSIMONY-CANONICAL-ON}} |

Sources: `paper/evidence/seed_budget/summary.json`, `paper/evidence/robustness/weighting/`,
the DRT ablation (Figure S2), `paper/evidence/harmonized_150/aicc_rescore.json` and the
parsimony evidence of S10.

## S20. Candidate sources, neighbourhood search and nesting-consistent fitting

**Candidate sources.** The literature shapes always include a charge-transfer arc with a Warburg
or a Gerischer element, both in series (`R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-G1`) and in the
classical Randles arrangement with the diffusion element in the faradaic branch
(`R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`), and the two-arc circuit with a finite-length Warburg
tail, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`. When at least two of the lowest-frequency fifth of the
points are inductive (above 1 % of the largest capacitive $|Z''|$), two adsorption-loop circuits
are added. An optional machine-learning proposal can add candidates but never remove them.

**Neighbourhood search.** After the library is fitted, a neighbourhood search fits the circuits one edit away from the three best distinct models and from the best model carrying a diffusion element. An edit replaces an element by its in-band limit or by a physically related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` to `CPE`), removes an element, a branch or a whole arc, or adds a series inductance or a Warburg tail. Every neighbour is warm-started from its parent's optimum, with 256 random starts beside the warm start instead of 1 024. A reduction is proposed only when, with the replaced element matched to the parent inside the band, it reproduces the parent within twice the parent's relative RMSE at every frequency. A neighbour must beat its parent by Akaike evidence (ΔAICc ≥ 2), and one that adds a diffusion element must beat it by more than the parsimony window. At the end of the search, a neighbour is kept only if it also beats the best library model by ΔAICc ≥ 2. The search therefore changes the answer only when it finds evidence beyond the library, never inside its tie.

**Nesting-consistent fitting.** A circuit B contains a circuit A when one edit (removing an element or a whole arc and merging the series resistances left behind) turns B into A. At the global optimum B then fits at least as well as A, and the weighted RSS of equation (1) of the main text of two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant. A violation proves that the multistart missed B's optimum. After the library pass, every model is refitted one nesting level at a time, starting from the **embedding** of its best submodel (A's optimum on the shared elements, and the removed element at its null) and from three branches of it (the removed element at three magnitudes of its range). The refit uses local refinement only, without random starts. Inverted models are repaired the same way until no fit improves, and a new fit is kept only if its RSS is lower. Because the data-derived parameter ranges depend on the circuit's structure, the embedding widens B's ranges to contain A's optimum and searches the removed element's null beyond its range. The library's own ranges and random starts are unchanged. Two fits equal within $10^{-6}$ relative (plus $10^{-16}$ per point) count as equal, and every surviving inversion is reported as a warning, so the invariant can be audited.

## S21. Physical circuits of known topology

**Protocol and seal.** The protocol (`paper/protocols/test-5/PROTOCOL.md`) fixed the populations, the
run configuration, the gates P1–P4, the secondary endpoints and the analysis code
(`scripts/test5/physical.py`) before any engine run on these spectra. The source files, the imported
banks (`datasets/banks/dummy-randles-miranda`, `dummy-beaunier-lentka`, `dummy-diode-lentka`), the
importer (`scripts/test5/import_sources.py`) and the engine binary were then bound by their SHA-256 in
a separate pushed commit (`paper/manifests/test-5-manifest.json`), and the test was opened once
(`paper/manifests/test-5-opened.json`). The engine is the released binary; it cannot have been tuned on
these spectra. Before the freeze, the D1 files were opened only for format checks and summary values.

**Populations.** D1: eight potentiostat exports of a Randles dummy cell, `R0-p(R1,C1)`, nominal
R0 = 100 Ω, R1 = 1 kΩ, C1 = 1 µF, 60 points from 100 kHz to 0.1 Hz (Zenodo 10.5281/zenodo.22178264,
CC BY 4.0). D2: the Beaunier coating model `p(C1,R1-p(R2,C2))` (after Beaunier et al. [@beaunier1976]; the name is corrected in brackets in the titles of the analyser datasets), measured by a square-pulse method
(Cc = 314.6 pF, Rp = 9.935 GΩ, Cdl = 2.22 nF, Rct = 4.969 GΩ; 50 points, 1 mHz to 992 Hz; CC BY) and by
a high-impedance analyser with two- and three-wire probes (41 points, 1 mHz to 100 kHz; no component
values published; CC BY-NC). D3: R0 = 1 kΩ in series with C1 = 999.1 nF shunted by a 1N4148 diode at
0 V, measured between the reference terminals; the diode is taken as its dynamic resistance in parallel
with a junction capacitance that merges with C1 (22 points, 10 mHz to 100 kHz; CC BY-NC).

**Deviations** (`paper/protocols/test-5/DEVIATIONS.md`, both recorded before the opening). For D3 the
repeated readings at each frequency are averaged as complex numbers, the two frequencies outside the
documented range are left out, and the impedance is taken from the modulus and phase columns because
the log's real-part column has the opposite sign; D3 enters no gate. The licences of D2 and D3 are
recorded with each bank.

**Gates** (released engine, primary run with seed 42; D1 and D2, 11 spectra):

| gate | criterion | result |
| --- | --- | --- |
| P1 | Top-1 has the constructed canonical topology in ≥ 75 % | {{R-T5-P1}}, fail |
| P2 | constructed topology in the raw Top-5 of every spectrum | {{R-T5-P2}}, fail |
| P3 | no `Resolved` verdict on a wrong network | {{R-T5-P3}}, pass |
| P4 | no noise-free flag on a physical measurement | 0/11, pass |

**Per spectrum.** The fourth column is the rank of the constructed topology in the stored ranking of the
primary run and its ΔAICc behind the selection; for D2 the response-equivalent Voigt form
`R0-p(R1,C1)-p(R2,C2)` is searched instead (canonical form `p(C,R)-p(C,R)`), and it is not ranked for
the two analyser spectra. The fifth column is the post-hoc reading: the element of the selection
closest to each nominal value (a resistance, or a capacitance or CPE with $n \ge 0.98$) and its relative
error. The last column is canonical Top-1 stability across the 11 seeds.

| population | spectrum | Top-1 | validity state | built topology: rank, ΔAICc | built elements in the Top-1 | stable in 11 seeds |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm` | `R0-p(R1,CPE1)-p(R2,C2)` | `parameters_not_identifiable` | 22 / 25, +75.8 | R0 -0.2 %, R1 -1.2 %, C1 -0.6 % | yes |
| D1 | `r-10kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` | 22 / 25, +269.8 | R0 -18.4 %, R1 -1.3 %, C1 -1.0 % | no |
| D1 | `r-1kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 23 / 26, +193.7 | R0 +0.5 %, R1 -1.4 %, C1 -1.0 % | no |
| D1 | `r-1kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 19 / 22, +69.1 | R0 +0.5 %, R1 -2.3 %, C1 -0.9 % | yes |
| D1 | `r-3kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 22 / 25, +175.2 | R0 +0.6 %, R1 -1.3 %, C1 -1.1 % | yes |
| D1 | `r-3kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 23 / 26, +203.0 | R0 +0.6 %, R1 -1.3 %, C1 -1.0 % | no |
| D1 | `r-47kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 21 / 26, +71.0 | R0 -7.6 %, R1 -1.2 %, C1 +0.0 % | no |
| D1 | `sin-protoboard` | `R0-L0-p(R1,CPE1)` | `parameters_not_identifiable` | 26 / 30, +48.5 | R0 +0.7 %, R1 -1.1 %, C1 -0.9 % | yes |
| D2 | `hiadac-2-wire` | `R0-p(R1,CPE1)-p(R2,CPE2)` | `predictively_equivalent` | — | — | yes |
| D2 | `hiadac-3-wire` | `R0-p(R1,CPE1)-p(R2,C2)` | `parameters_not_identifiable` | — | — | yes |
| D2 | `pulse-excitation` | none | `data_invalid` | 3 / 29, +0.8 | — | yes |
| D3 | `diode-0v` | `R0-L0-p(R1,C1)` | `predictively_equivalent` | 9 / 34, +9.7 | R0 +0.3 %, C1 -0.7 % | yes |

**Stage by stage** (`scripts/test5/stages.py`, `paper/evidence/test-5/stages.json`; written after the
opening, read from the stored reports, not an endpoint). For each primary run: whether quality control
keeps the spectrum, the Lin-KK status and relative residual, the DRT peaks, whether the built network
(for D2 also its Voigt and ladder forms with ideal capacitors) was fitted, its rank among the ranked
models, its relative RMSE over the Lin-KK residual, the root-mean-square relative residual of its fit
below 1 Hz and above 1 kHz, and the validity state.

| population | spectrum | QC usable | Lin-KK | DRT peaks (Hz) | built network fitted | built rank | built RMSE / Lin-KK | built residual < 1 Hz / > 1 kHz | validity state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm` | yes | pass, $5.1 \times 10^{-4}$ | 163 | yes | 22 / 25 | 4.1 | $7.6 \times 10^{-4}$ / $3.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-10kohm---c-1microfarad` | yes | pass, $5.3 \times 10^{-4}$ | 163 | yes | 22 / 25 | 4.0 | $7.5 \times 10^{-4}$ / $3.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-1kohm` | yes | pass, $2.6 \times 10^{-4}$ | 1796, 159 | yes | 23 / 26 | 6.9 | $7.9 \times 10^{-4}$ / $2.3 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-1kohm---c-1microfarad` | yes | pass, $2.3 \times 10^{-4}$ | 1799, 159 | yes | 19 / 22 | 7.4 | $6.6 \times 10^{-4}$ / $2.3 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-3kohm` | yes | pass, $3.1 \times 10^{-4}$ | 163 | yes | 22 / 25 | 5.3 | $8.2 \times 10^{-4}$ / $2.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-3kohm---c-1microfarad` | yes | pass, $2.5 \times 10^{-4}$ | 1801, 159 | yes | 23 / 26 | 6.6 | $8.1 \times 10^{-4}$ / $2.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-47kohm` | yes | pass, $2.8 \times 10^{-3}$ | 162 | yes | 21 / 26 | 2.5 | $9.0 \times 10^{-4}$ / $1.2 \times 10^{-2}$ | `parameters_not_identifiable` |
| D1 | `sin-protoboard` | yes | pass, $9.9 \times 10^{-4}$ | 162 | yes | 26 / 30 | 2.0 | $7.1 \times 10^{-4}$ / $1.8 \times 10^{-3}$ | `parameters_not_identifiable` |
| D2 | `hiadac-2-wire` | yes | pass, $5.8 \times 10^{-3}$ | none | no | — | — | — | `predictively_equivalent` |
| D2 | `hiadac-3-wire` | yes | pass, $1.1 \times 10^{-3}$ | none | no | — | — | — | `parameters_not_identifiable` |
| D2 | `pulse-excitation` | no | conditional pass, $1.3 \times 10^{-1}$ | 0.023 | yes | 3 / 29 | 1.5 | — | `data_invalid` |
| D3 | `diode-0v` | yes | pass, $6.6 \times 10^{-3}$ | 0.046 | yes | 9 / 34 | 2.9 | $1.3 \times 10^{-2}$ / $3.0 \times 10^{-2}$ | `predictively_equivalent` |

On D1 every check before the ranking passes and the built network is always fitted; it loses in the
ranking, with a systematic residual that is largest above 1 kHz. On the two analyser spectra the DRT
resolves no peak and the ideal two-arc network is never fitted, in either of its equivalent forms. The
pulse measurement fails quality control. The misfit of the built network on the D1 spectra whose Lin-KK
residual is below $10^{-3}$ (residuals {{R-T5-D1-KK}}; built-network residual {{R-T5-D1-RESID-LF}} below 1 Hz and
{{R-T5-D1-RESID-HF}} above 1 kHz; relative RMSE {{R-T5-D1-BUILT-RMSE}}) is below the tightest impedance-accuracy contour that
instrument makers publish (0.3 % in magnitude, 0.3° in phase [@biologic2019an54]) and {{R-T5-D1-BUILT-OVER-KK}} times the
Lin-KK residual.

**Post-hoc reading** (`scripts/test5/posthoc.py`, `paper/evidence/test-5/posthoc.json`; written after
the opening, not an endpoint). In {{R-T5-D1-ELEMENTS}} D1 runs all three built elements are in the
selection within 5 % (resistors) and 20 % (capacitors); in the other two, the series resistance is 7.6 %
and 18.4 % low, where the selection adds an inductance of 5.5 to 5.6 µH and splits part of the series
resistance into a further arc. The additions are a series inductance of 0.24 to 5.6 µH (7 of 8 runs) and
one or two small arcs of 0.4 to 19 Ω (7 of 8), some with a CPE exponent above 1. The built network alone
fits with a relative RMSE of $1.6 \times 10^{-3}$ to $7.0 \times 10^{-3}$, 1.4 to 5.1 times that of the
selection. On the analyser, the D2 selections are two RC pairs (CPE exponents 0.986 to 1.005) with resistances
3.5–3.7 GΩ and 11.2 GΩ, summing to 14.7–14.9 GΩ, and a series resistance of 340 to 480 Ω; the pulse
measurement passes Lin-KK only conditionally and is `DataInvalid`. The protocol's canonical match counts
both a parasitic element and a response-equivalent form as a miss; the post-hoc reading shows that the
misses are of these two kinds, and it does not change the outcome of the gates.

**Exploratory instrument-accuracy mode** (`scripts/test5/accuracy_mode.py`,
`paper/evidence/accuracy-mode/summary.json`, `precondition.json` and `figure_d1.json`; an optional mode of
the engine, Section 2.5, not part of the protocol and not used anywhere else in the paper). It combines
the accuracy-aware selection rule and the ideal-network reserve candidate. Ties between submodels of equal size go to fewer
non-ideal elements, then to the lower AICc; the validity cascade takes the selected submodel as its
primary model, with the models that fit within $a$ and have no more parameters as its support set. The mode is off in the default engine; the code that implements it
leaves the default reports byte-identical (checked on the 52 spectra of the dummy cells and the synthetic
bank below and on 150 measured spectra). It was specified with the D1 and D2 spectra in view, so the
values below are a re-evaluation that generates a hypothesis, not a prospective test. The same 12 spectra were run with the run configuration of the
protocol, the same 11 seeds and `--instrument-accuracy` (declared relative accuracy floor 0.003, an assumed generic
value, not the accuracy of the instruments that made these measurements; the rule applies when the
Lin-KK residual is at most 0.00075). Columns: whether the rule applied in the primary run, the Top-1
and validity state, whether the Top-1 is the built network up to a response-equivalent form, a series
lead inductance and a CPE read as a capacitor, the error of each built element in that Top-1, canonical
Top-1 stability in 11 seeds, and the default engine's Top-1 (table above).

| population | spectrum | rule applied | Top-1 (mode) | validity state | built network (equivalence, leads, loss) | built elements | stable in 11 seeds | Top-1 (default) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.8 %, R1 -1.3 %, C1 -2.4 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` |
| D1 | `r-10kohm` | yes | `R0-p(R1,C1)` | `noise_correlated` | yes | R0 +0.8 %, R1 -1.3 %, C1 -2.4 % | yes | `R0-p(R1,CPE1)-p(R2,C2)` |
| D1 | `r-1kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `noise_correlated` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-1kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-3kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-3kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-47kohm` | no | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | no | — | no | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `sin-protoboard` | no | `R0-p(R1,C1)-p(R2,C2)` | `parameters_not_identifiable` | no | — | yes | `R0-L0-p(R1,CPE1)` |
| D2 | `pulse-excitation` | no | none | `data_invalid` | no | — | yes | none |
| D2 | `hiadac-2-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | `predictively_equivalent` | yes | — | yes | `R0-p(R1,CPE1)-p(R2,CPE2)` |
| D2 | `hiadac-3-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | `parameters_not_identifiable` | yes | — | yes | `R0-p(R1,CPE1)-p(R2,C2)` |
| D3 | `diode-0v` | no | `R0-L0-p(R1,C1)` | `predictively_equivalent` | yes | — | yes | `R0-L0-p(R1,C1)` |

On D1 and D2, the built network up to these equivalences is the Top-1 of {{R-ACC-PHYS-CLASS}} spectra
with the mode and {{R-ACC-PHYS-CLASS-DEFAULT}} without; the protocol's gates would read P1
{{R-ACC-PHYS-TOP1}}, P2 {{R-ACC-PHYS-TOP5}}, P3 {{R-ACC-PHYS-FALSE}} wrong `Resolved` runs and P4 0/11.
The rule applies to the six D1 spectra whose Lin-KK residual is $2.3 \times 10^{-4}$ to
$5.3 \times 10^{-4}$; at $9.9 \times 10^{-4}$ (breadboard) and $2.8 \times 10^{-3}$ (47 kΩ range) it does not.
The two analyser spectra are selected in the Voigt form because the mode reserves a slot for the ideal
two-arc network, not because of the rule; the breadboard spectrum gains an ideal arc for the same reason.

**Synthetic instrument-like bank** (`scripts/fastsuite/physical_synth.py`, seed 20261109, ten networks of
each of `R0-p(R1,C1)`, `R0-p(R1,C1)-p(R2,C2)`, `R0-p(C1,R1-p(R2,C2))` and `R0-p(R1,C1)-C2`, with element
equations written independently of the engine). Each network is seen through a modelled instrument: a
series lead inductance of 0.05 to 2 µH, a dielectric loss of every capacitor (a CPE with
$0.995 \le n \le 1$ and the same admittance magnitude at the corner frequency), a gain error up to
$10^{-3}$ and a single-pole phase lag at 5 to 50 MHz, and proportional Gaussian noise of $10^{-4}$ to
$5 \times 10^{-4}$ of $|Z|$. One run per spectrum (seed 42, full mode, no split).

| endpoint (40 spectra) | default engine | instrument-accuracy mode |
| --- | --- | --- |
| Top-1 is the built network up to equivalence, leads and loss | {{R-ACC-PS-DEFAULT}} | {{R-ACC-PS-MODE}} |
| Top-1 equals the canonical built topology | 0/40 | {{R-ACC-PS-STRICT-MODE}} |
| `Resolved` with a Top-1 other than the schematic (equivalence and leads accepted) | {{R-ACC-PS-FALSE-DEFAULT}} | {{R-ACC-PS-FALSE-MODE}} |
| the same, a CPE also read as a capacitor | 2/40 | {{R-ACC-PS-FALSE-CLASS-MODE}} |

The class match is gained on {{R-ACC-PS-GAINED}} spectra and lost on {{R-ACC-PS-LOST}} (exact one-sided
McNemar $p = 3 \times 10^{-8}$).

**Fits of Figure 8** (`paper/evidence/accuracy-mode/figure_d1.json`, D1 `r-1kohm`, seed 42; SI units: Ω, F,
H; a CPE is $Z = 1/(Q (j\omega)^n)$). The JSON file also holds the model impedance and the relative
residual at every measured frequency, so the curves of the figure can be redrawn without the engine.

| fit | circuit | parameters | relative RMSE |
| --- | --- | --- | --- |
| default Top-1 | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | L0 = 6.828e-07; R0 = 100.5; R1 = 1.24; CPE1.Q = 0.0005534; CPE1.n = 0.8482; R2 = 986.3; CPE2.Q = 9.897e-07; CPE2.n = 0.9988 | 3.956e-04 |
| built network, default run | `R0-p(R1,C1)` | R0 = 100.7; R1 = 986.9; C1 = 9.767e-07 | 1.763e-03 |
| mode Top-1 | `R0-p(R1,C1)` | R0 = 100.7; R1 = 986.9; C1 = 9.767e-07 | 1.763e-03 |

**The two interventions** (`--accuracy-parts rule` and `--accuracy-parts reserve`, same runs otherwise).
Physical columns: D1 and D2, 11 seeds, primary run; "equivalent" accepts a response-equivalent form and a
series lead inductance with ideal capacitors, "class" also reads a CPE as a capacitor. The synthetic bank
is scored at the class level; the battery columns are the applications of the rule and those that removed
an arc on the clean battery sample below.

| arm | equivalent | class | canonical (P1) | `Resolved` | synthetic bank, class | battery: rule applied | battery: arc removed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| default engine | 0/11 | 3/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| selection rule only | 6/11 | 9/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |
| reserve candidate only | 2/11 | 2/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| both (the mode) | 8/11 | 8/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |

The selection rule accounts for the D1 spectra and for every change on the synthetic bank and the battery
spectra; the reserve candidate accounts for the two analyser spectra at the equivalent level. At the class
level the reserve candidate alone gives {{R-ACC-ABL-RESERVE-CLASS}}, adds nothing to the rule and costs the
breadboard spectrum, to which it adds an ideal arc. With both, the canonical Top-1 is stable in all 11 seeds
for {{R-ACC-PHYS-STABLE}} spectra.

**Declared accuracy floor** (primary runs, seed 42, of the 12 dummy-cell spectra, D3 included, and the 40
spectra of the synthetic bank, the mode at four floors; the fourth column of each set counts `Resolved`
runs whose Top-1 is not the nominal network at the class level).

| floor $a$ | dummy: canonical | dummy: class | dummy: wrong `Resolved` | bank: canonical | bank: class | bank: wrong `Resolved` |
| --- | --- | --- | --- | --- | --- | --- |
| 0.001 | 0/12 | 4/12 | 0 | 4/40 | 28/40 | 2 |
| 0.003 | 6/12 | 9/12 | 0 | 15/40 | 39/40 | 1 |
| 0.005 | 7/12 | 10/12 | 0 | 21/40 | 40/40 | 0 |
| 0.01 | 7/12 | 10/12 | 0 | 27/40 | 39/40 | 1 |

A floor of 0.001 leaves most of the dummy-cell structure to the information criterion; floors of 0.005 and
0.01 recover the nominal network on one more dummy-cell spectrum and on more of the synthetic bank; their
effect on real cells was not measured. The floor was not tuned on these values: 0.003 is the declared generic
value.

**Sealed-test sets with the mode** (`scripts/fastsuite/replay_test4.py` with the 11 seeds of the sealed
test, scored with the sealed test's endpoint code and paired against the stored outputs of the default
engine).

| endpoint | default engine | instrument-accuracy mode |
| --- | --- | --- |
| E1, Top-1 recovery on S | 156/200 | {{R-ACC-T4-E1}} |
| raw Top-5 recovery on S | 184/200 | 184/200 |
| E2, stable selections (11 seeds) | {{R-ACC-T4-E2-DEFAULT}} | {{R-ACC-T4-E2}} (2 gained, 0 lost) |
| E3, correct `Resolved` on S | 59/65 | {{R-ACC-T4-E3}} |
| M, answered / median held-out RMSE | 146/150 / $5.66 \times 10^{-3}$ | 146/150 / $5.66 \times 10^{-3}$ |
| U, answered / median held-out RMSE | 114/150 / $6.11 \times 10^{-3}$ | 114/150 / $6.11 \times 10^{-3}$ |
| U, `Resolved` | {{R-ACC-T4-U-RESOLVED-DEFAULT}} | {{R-ACC-T4-U-RESOLVED}} |

**Clean battery spectra.** The precondition of the rule holds for {{R-ACC-CAMPAIGN}} stored runs of the
default engine in the paper's campaigns (`precondition.json`, per tree). From the stored bank runs whose
Lin-KK residual is at most 0.00075, 80 spectra were drawn (seed 7): 30 `batterydev500`, 15 `mustafa-lfp`,
10 `galeotti-lipo`, 10 `batterydev-all`, 10 `buchicchio` and 5 `single-dispersion`. Each was run once with
the default engine and once with the mode, with the held-out split of the paper's single runs. The rule
applied to {{R-ACC-BATT-APPLIED}} (10 `galeotti-lipo`, 8 `buchicchio`, 4 `single-dispersion`, 3
`mustafa-lfp`). Label agreement was
{{R-ACC-BATT-LABEL-DEFAULT}} and {{R-ACC-BATT-LABEL}}, answered spectra 69 and 69, `Resolved`
{{R-ACC-BATT-RESOLVED-DEFAULT}} and {{R-ACC-BATT-RESOLVED-MODE}}. {{R-ACC-BATT-FEWER-ARCS}} applications
removed an arc (6 `galeotti-lipo`, 3 `single-dispersion`, 2 `mustafa-lfp`); for example, two ZARC arcs of
a lithium-polymer cell become one. Where the rule applied, the held-out relative RMSE had a median of
{{R-ACC-BATT-RMSE}} and a maximum of {{R-ACC-BATT-RMSE-MAX}}, above the accuracy in 3 of 17 spectra with a
held-out subset.


[[REFERENCES]]

---

<a id="doc-112"></a>
### 112. `paper/audits/CLAIM_MATRIX.md`

**Path:** `paper/audits/CLAIM_MATRIX.md`  
**Size:** 4314 bytes · **Lines:** 32 · **SHA-256:** `328bcaddb22ac85606a354df1bdea5ff4b004f6166ec39444476d0535209383e`

# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological instability, predictive disagreement and parameter identifiability | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| The selected circuit is stable across seeds for most spectra, the raw Top-5 much less, and the production Top-5 is not universal | `R-STAB-20-TOP1`, `R-STAB-20-RAW-TOP5`, `R-STAB-20-PROD-TOP5`, `R-T4-E2-ENGINE` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| Re-evaluation sets B and C pass coverage and prediction gates (development estimates) | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE`, `paper/evidence/tuning_overlap.json` | re-evaluation sets | supported |
| The sealed test passes every registered gate; coverage on U stays below the absolute 90 % target | `R-T4-E1-ENGINE` to `R-T4-E8-FALSE`, `paper/evidence/test-4/summary.json`, `paper/protocols/test-4/DEVIATIONS.md` | sealed test | supported |
| The remaining seed instability is mainly seed-dependent candidate discovery, measured with one engine; the 100 × 20 campaign ran in quick mode on development data | `R-CAUSE-CANDIDATE`, `R-CAUSE-AICC`, `paper/evidence/stability_100x20_full/README.md` | stability | supported, one engine |
| BatteryDEV (development and held-out) is noise-free and `corrosion-bayesian-sets` is synthetic | `paper/evidence/reevaluation/outcomes.csv`, `datasets/banks/corrosion-bayesian-sets/manifest.json` | data | disclosed |
| Every partition except the sealed test is development-exposed | `paper/MANUSCRIPT.md` Section 2.1, `paper/protocols/test-4/PROTOCOL.md` §4 | governance | disclosed |
| `LibraryInsufficient` means no acceptable fit within the library, not a circuit shown to be missing | `paper/evidence/test-4/per_run.csv`, `crates/eis-fit/src/decision/mod.rs` | sealed test | supported |
| `Resolved` names the generating circuit on synthetic spectra of known circuit | `R-T4-E3`, `R-T4-E4` | sealed test, synthetic part | supported |
| `Resolved` is correct on measured spectra | none | measured spectra | not tested |
| The certified positive relation is a secondary reference diagnostic | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The 300x11 design is the stability population estimate; the 100x20 campaign is a two-source battery stress test | `R-DESIGN-300-CANONICAL`, `R-DESIGN-300-TOP5`, `R-STAB-20-TOP1` | stability | supported |
| Coverage counts answered spectra, not stable selections | `paper/evidence/confirmation-set-b/summary.json`, `paper/SUPPLEMENT.md` S17 | confirmation | supported |
| The frequency-holdout pilot uses exact-spelling fit matching | `paper/evidence/frequency_holdout/summary.json` | prediction | supported |
| The four re-evaluation sets are development estimates, not prospective tests | `paper/SUPPLEMENT.md` S17, `paper/evidence/confirmation-set-b/gates.json` | governance | supported |
| Every `DataInvalid` spectrum of the re-evaluation sets is flagged by the sweep-drift test and still answered | `paper/evidence/linkk_scope.json`, `paper/tables/final/table07_confirmations.md` | re-evaluation sets | supported |
| DRT is auxiliary candidate generation only | `paper/tables/final/table09_drt.md` | DRT ablation | supported |
| Parameters are topology-conditioned | `paper/tables/final/table08_identifiability.md` | identifiability | supported |
| No universal superiority over external tools | `paper/tables/final/table10_external.md` | external tracks | forbidden claim |
| No calibrated probabilistic intervals | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |
| No universal abstention operating point | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |
| No calibrated topology probability | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |

`secondary` claims use a labelled denominator below 20 and are not pass/fail
gates. `forbidden claim` rows record claims that the evidence does not support
and that the manuscript must not make.

---

<a id="doc-113"></a>
### 113. `paper/audits/DENOMINATORS.md`

**Path:** `paper/audits/DENOMINATORS.md`  
**Size:** 1048 bytes · **Lines:** 21 · **SHA-256:** `ce351ca019c2b128ff8ba6aca5a32a3745a73378bc5f9e0b3b512f2141f4c613`

# Denominator audit

Released engine; source `paper/evidence/reevaluation/summary.json`.

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 45 + 9 + 26 | PASS | 45 positive + 9 inconclusive + 26 negative |
| inconclusive causes | PASS | 9 uncertified references + 0 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 950 |
| development certified positive relation | PASS | 2 551/2 950 |
| development inconclusive | PASS | 101/2 950 (33 uncertified references + 68 uncertified selections) |
| development parameter warning | PASS | 995/2 950 |
| pooled parameter warning | PASS | 1 298/3 661 |

The parameter-warning counts are the `non_identifiable_answered` field (answered
reports whose selected model carries a non-identifiable parameter; registry
`R-DEV-NONID` and `R-POOLED-NONID`). The threshold recomputation rebuilds a
warning from the stored covariance at a 0.5 relative-error threshold; it is a
different estimand and the two are not interchangeable.

---

<a id="doc-114"></a>
### 114. `paper/audits/EQUATION_AUDIT.md`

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

<a id="doc-115"></a>
### 115. `paper/audits/RELEASE_AUDIT.md`

**Path:** `paper/audits/RELEASE_AUDIT.md`  
**Size:** 2661 bytes · **Lines:** 59 · **SHA-256:** `9ae226535f93537cead3bd44691a69489f9603eaaad3858ec1e6aaabf4cb9b8b`

# Release audit

**Status:** technical gates **GO** (2026-11-10); submission open items in `paper/submission/checklist.md`

## Technical gates

| gate | result |
| --- | --- |
| registry tokens | PASS |
| registry schema | PASS |
| reference markers | PASS (45 entries) |
| sealed chain | PASS (8 opening records match their manifests) |
| decision-state schemas | PASS (registry sources resolve) |
| tables current | PASS (12 tables) |
| figures current | PASS (10 figures) |
| checksums | PASS |
| smoke capsule | PASS (3/3 spectra) |
| campaign spot check | PASS (`scripts/reproduce/run_campaign.py`) |
| workspace tests | PASS (507 tests) |
| lints and file budget | PASS (clippy clean; no `.rs` file over 500 lines) |

## Scientific checklist

- [x] the first confirmation set and sets A, B and C are separate
  and pairwise disjoint;
- [x] every re-evaluation set is reported as a development estimate with the released engine;
- [x] the sealed test is reported per endpoint, for both engines, with its recorded deviation;
- [x] failures stay in the denominators;
- [x] negative results of the released engine are included (coverage on U below the 90 % target,
  rare `Resolved` on measured spectra, sensitivity to the engine's own choices in Table S4);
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

- no expert panel or multi-institutional validation; the only physical check is the
  failed sealed test 5 on 12 public dummy-cell spectra (resistors and capacitors only);
- no independent third-party reproduction;
- labelled denominators of 10 and 6 spectra for the confirmation endpoints;
- no untouched bank; the closed sets exclude every individually opened
  spectrum, but the corpus was used in aggregate;
- the full per-spectrum campaign tree is local/regenerable, not committed.

---

<a id="doc-116"></a>
### 116. `paper/evidence/development_large/README.md`

**Path:** `paper/evidence/development_large/README.md`  
**Size:** 6705 bytes · **Lines:** 137 · **SHA-256:** `c3cd0747d6c86d894a6421ce2379688b1276b602a6aaefaec71cd6df6835b969`

# Large V2 campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no V2 policy is frozen or promoted on this branch.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 69.3 % | 75.3 % | 73.0 % | 53.3 % | 1.000 |
| replication | 150 | 1650 | 69.3 % | 72.7 % | 74.0 % | 55.3 % | 1.000 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 71.6 % | 47.6 % |
| design | conservation | 4 | 75.0 % | 75.0 % |
| design | corrosion | 26 | 92.3 % | 76.9 % |
| design | fuel-cells | 3 | 100.0 % | 100.0 % |
| design | sensors | 3 | 66.7 % | 66.7 % |
| design | synthetic | 56 | 80.4 % | 58.9 % |
| replication | batteries | 105 | 73.3 % | 56.2 % |
| replication | conservation | 2 | 50.0 % | 50.0 % |
| replication | corrosion | 13 | 61.5 % | 53.8 % |
| replication | fuel-cells | 2 | 100.0 % | 50.0 % |
| replication | sensors | 1 | 0.0 % | 0.0 % |
| replication | synthetic | 27 | 77.8 % | 55.6 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 44.6 % | 66.1 % | 74.1 % | 0.560 | 0 |
| replication | 56 | 44.6 % | 53.6 % | 62.5 % | 0.507 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.809e-03 | 4.271e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 2.865e-02 | 4.538e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.7 % | 5.690e-03 | 5.113e-03 | 3.909e-03 |
| design | low_tail | 300 | 99.7 % | 1.719e-02 | 1.895e-02 | 2.944e-03 |
| design | random-1 | 300 | 96.7 % | 4.777e-03 | 5.976e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.384e-03 | 5.003e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.289e-03 | 6.815e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.317e-03 | 3.420e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 4.320e-03 | 5.188e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.472e-03 | 2.755e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 3.115e-02 | 4.830e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.628e-03 | 3.523e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.426e-02 | 1.685e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 5.069e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.684e-03 | 4.365e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 4.910e-03 | 5.359e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 3.702e-03 | 2.407e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.531e-03 | 4.412e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.514e-03 |
| design | conservation | 33 | 4.056e-02 |
| design | corrosion | 218 | 9.048e-02 |
| design | fuel-cells | 26 | 1.106e-02 |
| design | sensors | 27 | 1.329e-02 |
| design | synthetic | 498 | 5.890e-03 |
| replication | batteries | 905 | 3.288e-03 |
| replication | conservation | 18 | 1.520e-02 |
| replication | corrosion | 107 | 6.586e-02 |
| replication | fuel-cells | 18 | 1.129e-02 |
| replication | sensors | 9 | 9.696e-03 |
| replication | synthetic | 241 | 5.792e-03 |

### Selected-model prediction failures

- design: 2700 runs, 102 abstentions (3.8 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.898e-03 | 5.437e-03 | 6.432e-03 | 8.462e-03 | 31.8 % | 68.5 % |
| replication | 1350 | 5.714e-03 | 5.138e-03 | 6.408e-03 | 8.258e-03 | 33.5 % | 66.9 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 27/50 | 1.000 | -0.000 |
| 128 | 50 | 1000 | 30/50 | 1.000 | -0.000 |
| 512 | 50 | 1000 | 37/50 | 1.000 | -0.000 |
| 1024 | 50 | 1000 | 38/50 | 1.000 | -0.000 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 77.0 % | 1000 | 2219 |
| 128 | 84.0 % | 1000 | 3554 |
| 512 | 93.5 % | 1000 | 9422 |
| 1024 | 100.0 % | 1000 | 15272 |

## Reading

- Stability replicates: canonical stability is 75.3 % on design and 72.7 % on replication, a gap of 2.7 points.
- The Top-5 set does not stabilize: it is identical across seeds on 53.3 % of design spectra and 55.3 % of replication spectra; the median Jaccard is 1.000.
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

<a id="doc-117"></a>
### 117. `paper/evidence/external_controls/README.md`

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

<a id="doc-118"></a>
### 118. `paper/evidence/external_controls/autoeis_same_topology/comparison.md`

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

<a id="doc-119"></a>
### 119. `paper/evidence/external_controls/equal_compute_14/README.md`

**Path:** `paper/evidence/external_controls/equal_compute_14/README.md`  
**Size:** 588 bytes · **Lines:** 19 · **SHA-256:** `c1bd2d7ffb828ebfd951cb7c338341e7cae6dc328399a3a409c42336d9d04873`

# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 13/14 | 0/14 |
| canonical truth | 11/14 | 0/14 |
| median CPU seconds | 52.58 | 60.25 |
| CPU timeouts | 1 | 14 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.

---

<a id="doc-120"></a>
### 120. `paper/evidence/external_controls/impedancepy_same_topology/comparison.md`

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

<a id="doc-121"></a>
### 121. `paper/evidence/identifiability_pilot/summary.md`

**Path:** `paper/evidence/identifiability_pilot/summary.md`  
**Size:** 1051 bytes · **Lines:** 27 · **SHA-256:** `3cdd0435013408e0aee1a560aebae665737b758fd08611ec118920a4082a234e`

# E2 — local warning vs profile likelihood (pilot)

- requested: 100
- successful: 100
- local warns / profile flat: 0
- local silent / profile flat (false negative): 0
- local warns / profile bounded (false positive): 50
- local silent / profile bounded: 49
- sensitivity (profile): None
- specificity (profile): 0.494949494949495

Against the bootstrap criterion (any parameter with relative
bootstrap standard error above 50 %):

- local warns / bootstrap unstable: 5
- local silent / bootstrap unstable: 0
- local warns / bootstrap stable: 45
- local silent / bootstrap stable: 49
- sensitivity (bootstrap): 1.0
- specificity (bootstrap): 0.5212765957446809

The two criteria disagree: the local warning is a sensitive screen
for bootstrap instability but a poor proxy for profile flatness.
The manuscript therefore calls it a **local covariance-based
warning**, not an identifiability test. The profile criterion is
*no unbounded 95 % profile interval at the stored RSS threshold*.
The pilot is a stratified sample, not the full 2 969 spectra.

---

<a id="doc-122"></a>
### 122. `paper/evidence/identifiability_states/README.md`

**Path:** `paper/evidence/identifiability_states/README.md`  
**Size:** 622 bytes · **Lines:** 20 · **SHA-256:** `21bcf454b08c6adfbcc4c01b672ac4228dcf1d3fa1079dd1d01287bef21bb86b`

# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6439

| state | parameters |
| --- | ---: |
| `within_model_stable` | 3066 |
| `topology_dependent` | 2070 |
| `bound_limited` | 432 |
| `not_identifiable` | 871 |

Spectra with at least one topology-dependent parameter: **136/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.

---

<a id="doc-123"></a>
### 123. `paper/evidence/internal_baselines/refit/summary.md`

**Path:** `paper/evidence/internal_baselines/refit/summary.md`  
**Size:** 2371 bytes · **Lines:** 24 · **SHA-256:** `8957a6cf89a00e23e931147839076efdddf3d4d35f8b0914b9c0eb2fe05a9b19`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 80.0 % (16/20) | 1284 | 26 | 30.0 % (6/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 889 | 25 | 65.0 % (13/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 70.0 % (14/20) | 854.5 | 25 | 45.0 % (9/20) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 90.0 % (18/20) | 1.522e+04 | 25.5 | 30.0 % (6/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 9198 | 25 | 55.0 % (11/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 20.0 % (4/20) | 75.0 % (15/20) | 1.675e+04 | 24.5 | 50.0 % (10/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 85.0 % (17/20) | 1.89e+04 | 29 | 35.0 % (7/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.123e+04 | 33 | 50.0 % (10/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 75.0 % (15/20) | 1.886e+04 | 29.5 | 30.0 % (6/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 80.0 % (16/20) | 1.86e+04 | 28 | 35.0 % (7/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.084e+04 | 33 | 50.0 % (10/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 70.0 % (14/20) | 1.921e+04 | 29 | 35.0 % (7/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 85.0 % (17/20) | 1.932e+04 | 29 | 35.0 % (7/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.082e+04 | 33 | 50.0 % (10/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 75.0 % (15/20) | 1.781e+04 | 29.5 | 30.0 % (6/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-124"></a>
### 124. `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`

**Path:** `paper/evidence/internal_baselines/refit_development_confirmation/summary.md`  
**Size:** 873 bytes · **Lines:** 12 · **SHA-256:** `0a8450006fac29819d47837df91946855712dc5e91f83b2603de7ab990bd5661`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 140 | 100.0 % (140/140) | 53.3 % (32/60) | 92.9 % (130/140) | 1038 | 26 | 36.4 % (51/140) |
| B2_multistart_no_structural | development | 140 | 100.0 % (140/140) | 56.7 % (34/60) | 90.7 % (127/140) | 1.635e+04 | 26 | 45.0 % (63/140) |
| B5_full_pipeline | development | 140 | 100.0 % (140/140) | 45.0 % (27/60) | 87.1 % (122/140) | 1.827e+04 | 30 | 45.0 % (63/140) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-125"></a>
### 125. `paper/evidence/internal_baselines/refit_holdout/summary.md`

**Path:** `paper/evidence/internal_baselines/refit_holdout/summary.md`  
**Size:** 872 bytes · **Lines:** 12 · **SHA-256:** `3215edb4bacb90e912169a20f1391cc1f4d6e8b1e3c1cd467a09dba05c242c59`

# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 17.5 % (14/80) | 52.5 % (42/80) | 851 | 25 | 43.8 % (35/80) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 17.5 % (14/80) | 56.2 % (45/80) | 1.644e+04 | 25 | 36.2 % (29/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 20.0 % (16/80) | 56.2 % (45/80) | 1.911e+04 | 29 | 25.0 % (20/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.

---

<a id="doc-126"></a>
### 126. `paper/evidence/negative/README.md`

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

<a id="doc-127"></a>
### 127. `paper/evidence/negative/abstention/README.md`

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

<a id="doc-128"></a>
### 128. `paper/evidence/negative/adaptive_budget/README.md`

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

<a id="doc-129"></a>
### 129. `paper/evidence/negative/calibration/README.md`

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

<a id="doc-130"></a>
### 130. `paper/evidence/negative/drt_alternatives/README.md`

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

<a id="doc-131"></a>
### 131. `paper/evidence/negative/drt_methods/README.md`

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

<a id="doc-132"></a>
### 132. `paper/evidence/negative/drt_selectors/README.md`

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

<a id="doc-133"></a>
### 133. `paper/evidence/negative/integrated/README.md`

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

<a id="doc-134"></a>
### 134. `paper/evidence/negative/risk_coverage/README.md`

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

<a id="doc-135"></a>
### 135. `paper/evidence/negative/topology_bootstrap/README.md`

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

<a id="doc-136"></a>
### 136. `paper/evidence/negative/topology_calibration/README.md`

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

<a id="doc-137"></a>
### 137. `paper/evidence/parsimony/README.md`

**Path:** `paper/evidence/parsimony/README.md`  
**Size:** 1304 bytes · **Lines:** 27 · **SHA-256:** `7fa7d73c0cb4ebc70ee679be66e7967f758e47d3a36fb03094ad7eab9a52e0bb`

# Parsimony as a policy grid

> Reranking of stored candidates; no refit. The raw ranking is
> preserved in `raw_promoted`; the selected row is the post-policy
> winner. `predictive_tiebreak` is not evaluated in this campaign.

## Development, window 8

| config | changed | canonical | class | diffusion | inductance | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| aicc-w8-d0-l0 | 27 | 49.9 % | 51.8 % | 41.8 % | 61.4 % | 66.7 % |
| aicc-w8-d0-l1 | 72 | 48.9 % | 51.5 % | 41.7 % | 62.5 % | 66.2 % |
| aicc-w8-d1-l0 | 277 | 48.4 % | 50.3 % | 38.3 % | 61.6 % | 62.5 % |
| aicc-w8-d1-l1 | 315 | 47.3 % | 49.8 % | 38.3 % | 62.5 % | 62.0 % |
| bic-w8-d0-l0 | 189 | 52.1 % | 54.4 % | 41.5 % | 60.8 % | 69.7 % |
| bic-w8-d0-l1 | 192 | 51.2 % | 54.0 % | 41.5 % | 61.7 % | 69.1 % |
| bic-w8-d1-l0 | 284 | 52.2 % | 54.4 % | 39.9 % | 60.8 % | 66.5 % |
| bic-w8-d1-l1 | 288 | 51.3 % | 54.0 % | 39.9 % | 61.7 % | 65.9 % |

## Reading

The grid separates the statistical ranking (AICc/BIC) from the
scientific policy (window, diffusion, inductance). No row is an
optimum: the table is a trade-off surface. A window of 8 is the
historical production policy and must be justified as such, not as a
consequence of AICc. Predictive tie-breaking and stability across
seeds require separate campaigns.

---

<a id="doc-138"></a>
### 138. `paper/evidence/reevaluation/README.md`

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

<a id="doc-139"></a>
### 139. `paper/evidence/reevaluation/certified_references.md`

**Path:** `paper/evidence/reevaluation/certified_references.md`  
**Size:** 1375 bytes · **Lines:** 19 · **SHA-256:** `89b8177c448bae33620c16fe2c9ca60450954e71434b83a6cb1a684ff83e220e`

# Certified-reference reanalysis (C2)

| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| `batterydev-all` | 80 | 63 | 45 | 66.2 % (53/80) | 56.2 % (45/80) | 63.4 % (45/71) | 9 |
| `batterydev500` | 499 | 392 | 299 | 67.5 % (340/504) | 59.9 % (299/499) | 66.2 % (299/452) | 47 |
| `corrosion-bayesian-sets` | 299 | 295 | 264 | 94.0 % (282/300) | 88.3 % (264/299) | 93.6 % (264/282) | 17 |
| `frozen500` | 512 | 512 | 505 | 98.8 % (506/512) | 98.6 % (505/512) | 98.8 % (505/511) | 1 |
| `galeotti-lipo` | 549 | 549 | 528 | 96.7 % (531/549) | 96.2 % (528/549) | 96.7 % (528/546) | 3 |
| `leonardi-18650q` | 500 | 500 | 452 | 90.4 % (452/500) | 90.4 % (452/500) | 90.4 % (452/500) | 0 |
| `nrel-capacity-eis` | 398 | 398 | 357 | 89.6 % (360/402) | 89.7 % (357/398) | 89.7 % (357/398) | 0 |
| `single-dispersion` | 193 | 192 | 146 | 91.1 % (184/202) | 75.6 % (146/193) | 91.2 % (146/160) | 33 |

A is the historical rule and reproduces the published per-bank
number. B is the primary analysis: an uncertified reference is not
evidence and counts as a failure. C is conditional on the comparison
being conclusive; it must never be quoted without the inconclusive
count. The certified classes are the exclusive partition inside the
certified subset.

---

<a id="doc-140"></a>
### 140. `paper/evidence/reevaluation/thresholds/README.md`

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

<a id="doc-141"></a>
### 141. `paper/evidence/reevaluation/thresholds/parsimony.md`

**Path:** `paper/evidence/reevaluation/thresholds/parsimony.md`  
**Size:** 2127 bytes · **Lines:** 22 · **SHA-256:** `015b085f032bf9798f76be506754f3023616b3842dd6ff3a30cf144b5543afe6`

# D4 — Parsimony-window sensitivity

| window | split | same top-1 | canonical label | class | median parameters | diffusion | identifiable |
| ---: | --- | --- | --- | --- | ---: | --- | --- |
| 0.0 | development | 76.2 % (2248/2950) | 39.8 % (521/1310) | 42.8 % (561/1310) | 9.0 | 38.3 % (1129/2950) | 55.6 % (1640/2950) |
| 0.0 | internal_held_out | 95.0 % (76/80) | 20.0 % (16/80) | 22.5 % (18/80) | 9.0 | 7.5 % (6/80) | 73.8 % (59/80) |
| 2.0 | development | 80.6 % (2379/2950) | 43.1 % (565/1310) | 45.3 % (594/1310) | 9.0 | 38.3 % (1129/2950) | 58.6 % (1728/2950) |
| 2.0 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) | 23.8 % (19/80) | 9.0 | 7.5 % (6/80) | 73.8 % (59/80) |
| 4.0 | development | 84.3 % (2486/2950) | 46.3 % (607/1310) | 48.2 % (632/1310) | 9.0 | 38.3 % (1129/2950) | 60.5 % (1784/2950) |
| 4.0 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) | 23.8 % (19/80) | 9.0 | 7.5 % (6/80) | 75.0 % (60/80) |
| 6.0 | development | 87.4 % (2577/2950) | 47.5 % (622/1310) | 49.3 % (646/1310) | 9.0 | 38.3 % (1129/2950) | 61.4 % (1810/2950) |
| 6.0 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) | 23.8 % (19/80) | 9.0 | 7.5 % (6/80) | 75.0 % (60/80) |
| 8.0 | development | 90.6 % (2673/2950) | 48.4 % (634/1310) | 50.3 % (659/1310) | 9.0 | 38.3 % (1129/2950) | 62.5 % (1843/2950) |
| 8.0 | internal_held_out | 98.8 % (79/80) | 20.0 % (16/80) | 23.8 % (19/80) | 9.0 | 7.5 % (6/80) | 76.2 % (61/80) |
| 10.0 | development | 88.7 % (2617/2950) | 49.2 % (645/1310) | 51.4 % (673/1310) | 8.0 | 38.3 % (1129/2950) | 63.6 % (1876/2950) |
| 10.0 | internal_held_out | 98.8 % (79/80) | 20.0 % (16/80) | 23.8 % (19/80) | 9.0 | 7.5 % (6/80) | 76.2 % (61/80) |
| 16.0 | development | 83.3 % (2457/2950) | 49.5 % (649/1310) | 51.9 % (680/1310) | 8.0 | 38.3 % (1129/2950) | 63.7 % (1880/2950) |
| 16.0 | internal_held_out | 93.8 % (75/80) | 18.8 % (15/80) | 21.2 % (17/80) | 9.0 | 7.5 % (6/80) | 78.8 % (63/80) |

The re-rank uses the stored AICc and parameter counts. The diffusion
protection forbids promoting a candidate with fewer diffusion elements
than the AICc leader, following the shipped rule.

---

<a id="doc-142"></a>
### 142. `paper/evidence/reevaluation/thresholds/rmse_floor.md`

**Path:** `paper/evidence/reevaluation/thresholds/rmse_floor.md`  
**Size:** 1473 bytes · **Lines:** 27 · **SHA-256:** `2605fff3c9d45b4b440e4eaf293ff40a730f9cb1269233cc05338a9e96439d29`

# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 77.5 % (2287/2950) | 74.7 % (2203/2950) |
| 0.005 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.01 | development | 80.6 % (2378/2950) | 77.8 % (2294/2950) |
| 0.01 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.02 | development | 81.8 % (2414/2950) | 79.0 % (2330/2950) |
| 0.02 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.03 | development | 84.5 % (2494/2950) | 81.7 % (2410/2950) |
| 0.03 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.05 | development | 87.5 % (2582/2950) | 84.6 % (2495/2950) |
| 0.05 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.075 | development | 89.0 % (2626/2950) | 85.7 % (2528/2950) |
| 0.075 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.1 | development | 89.9 % (2651/2950) | 86.4 % (2550/2950) |
| 0.1 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.15 | development | 89.9 % (2652/2950) | 86.5 % (2551/2950) |
| 0.15 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.2 | development | 89.9 % (2652/2950) | 86.5 % (2551/2950) |
| 0.2 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.

---

<a id="doc-143"></a>
### 143. `paper/evidence/robustness/candidates/README.md`

**Path:** `paper/evidence/robustness/candidates/README.md`  
**Size:** 671 bytes · **Lines:** 20 · **SHA-256:** `11e0c08db2c242c6c6e4cb4f0f131f27a281c478a3547f3467b7a27cb4433611`

# Candidate-set stability and aliases

> Generated by `scripts/evaluation/candidate_audit.py` from the
> 100 × 11 seed campaign. The canonical spelling is the evaluation
> canonicalizer, not a new circuit AST.

**Spectra:** 100  
**Raw canonical aliases:** 91  
**Spectra where canonicalization raises Jaccard:** 29

| metric | median |
| --- | ---: |
| raw candidate union | 30.0 |
| canonical candidate union | 30.0 |
| raw Jaccard | 1.000 |
| canonical Jaccard | 1.000 |

A non-zero alias count is expected: the generator can emit equivalent
series/parallel spellings. It is not a ranking error. The canonical
Jaccard is the fair overlap of the *models* in the pool.

---

<a id="doc-144"></a>
### 144. `paper/evidence/robustness/jacobian/README.md`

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

<a id="doc-145"></a>
### 145. `paper/evidence/robustness/multistart/summary.md`

**Path:** `paper/evidence/robustness/multistart/summary.md`  
**Size:** 826 bytes · **Lines:** 15 · **SHA-256:** `722e8b680eb9602ce3c288751826f097a89093fb8bfeefb0868b937b870392f8`

# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 20 | 13/20 | 7.356e-08 | 1.215e-08 | 15/20 | 1455 |
| 32 | 20 | 13/20 | 6.954e-08 | 1.389e-08 | 13/20 | 1488 |
| 64 | 20 | 15/20 | 3.224e-08 | 3.881e-09 | 16/20 | 2060 |
| 128 | 20 | 16/20 | 3.224e-08 | 5.668e-10 | 17/20 | 3206 |
| 256 | 20 | 17/20 | 2.71e-08 | 1.882e-09 | 18/20 | 5041 |
| 512 | 20 | 18/20 | 2.71e-08 | 3.644e-10 | 19/20 | 7126 |
| 1024 | 20 | 18/20 | 2.71e-08 | 0 | 20/20 | 1.176e+04 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.

---

<a id="doc-146"></a>
### 146. `paper/evidence/robustness/seeds/README.md`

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

<a id="doc-147"></a>
### 147. `paper/evidence/robustness/weighting/README.md`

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

<a id="doc-148"></a>
### 148. `paper/evidence/robustness/weighting/summary.md`

**Path:** `paper/evidence/robustness/weighting/summary.md`  
**Size:** 710 bytes · **Lines:** 25 · **SHA-256:** `be729b4e6623f4fad44c81bfdd65d5dcda10ef64194efb8e78ceca85ddfc5796`

# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 14/30
- same class: 17/30
- median relative RMSE shift (unit − modulus): 0.01708882361965331
- median AICc shift: -49.32338046445605
- CPR modulus: 16/20
- CPR unit: 14/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 13 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 1 |
| Valid->Qualified | 6 |
| Valid->Valid | 8 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.

---

<a id="doc-149"></a>
### 149. `paper/evidence/split_envelope_design/README.md`

**Path:** `paper/evidence/split_envelope_design/README.md`  
**Size:** 733 bytes · **Lines:** 14 · **SHA-256:** `477899b2200e4ba52fb44069a568078ba168946ea4382fcafb1aea5061a10c46`

# Native Top-5 envelope — design

**Sample:** 300 spectra; **fraction:** 0.2; **starts:** 1024; **mode:** full; **successful:** 1800/1800

| scheme | runs | median test RMSE | median rel. spread | median max rel. spread | median models |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.737e-03 | 5.480e-03 | 1.192e-01 | 5 |
| block | 300 | 4.682e-03 | 8.103e-03 | 3.972e-02 | 5 |
| high-tail | 300 | 2.749e-02 | 3.196e-02 | 7.816e-01 | 5 |
| low-tail | 300 | 1.704e-02 | 5.691e-02 | 8.452e-01 | 5 |
| random-log-frequency | 300 | 4.603e-03 | 5.282e-03 | 1.031e-01 | 5 |
| leave-one-decade-out | 300 | 6.232e-03 | 1.183e-02 | 7.831e-02 | 5 |

The envelope is a model-disagreement band, not a calibrated interval.

---

<a id="doc-150"></a>
### 150. `paper/evidence/stability_100x20_full/README.md`

**Path:** `paper/evidence/stability_100x20_full/README.md`  
**Size:** 1445 bytes · **Lines:** 38 · **SHA-256:** `e9081ec39f64dff3b0f5d63daef857602c22a90dc913b063da325f24162e3b58`

# Critical stability campaign — 100 spectra × 20 seeds

**Sample:** 100 spectra from `lg3500-cathode-eis` (72) and
`zenodo-21700-eis` (28).  
**Seeds:** 20. **Starts per fit:** 1,024. **Runs:** 2,000 evaluated, 0 rejected.  
**Mode:** quick (1,024 starts), no uncertainty.

## Stability

| metric | value |
| --- | ---: |
| production Top-1 stable in all seeds | 79/100 (79.0 %) |
| raw AICc Top-5 stable in all seeds | 53/100 (53.0 %) |
| production Top-5 stable in all seeds | 53/100 (53.0 %) |
| median modal frequency | 1.000 |
| median entropy (nats) | 0.000 |
| mean raw pairwise Jaccard | 0.903 |
| median raw Jaccard | 1.000 |
| mean production pairwise Jaccard | 0.903 |
| median production Jaccard | 1.000 |

`production Top-1` is the selected circuit. `raw Top-5` is the AICc order after
certification and canonical deduplication, before the parsimony policy.
`production Top-5` applies the frozen window-8 parsimony policy.

## Reading

This is a two-source battery stress test, not a population estimate. The 300-spectrum,
11-seed, 15-bank design is the population estimate (75.3 % canonical Top-1,
53.3 % raw Top-5); the 100-spectrum `batterydev500` panel is a deliberately
hard-case sample (70/100 exact, 75/100 canonical, quadrants
70/0/30/0). The three samples are never pooled.

## Limits

- one battery source (two related datasets);
- quick mode (1,024 starts), no uncertainty;
- rejected spectra stay in the denominator.

---

<a id="doc-151"></a>
### 151. `paper/evidence/stability_design/README.md`

**Path:** `paper/evidence/stability_design/README.md`  
**Size:** 611 bytes · **Lines:** 16 · **SHA-256:** `1c0ef2e4979ba28f911191480d708adeaa35f3373445ac190726b3f3e0692712`

# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 208/300 (69.3 %) |
| canonical Top-1 stable | 226/300 (75.3 %) |
| class stable | 219/300 (73.0 %) |
| raw Top-5 set stable | 160/300 (53.3 %) |
| median Top-5 Jaccard | 1.000 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.

---

<a id="doc-152"></a>
### 152. `paper/evidence/stability_replication/README.md`

**Path:** `paper/evidence/stability_replication/README.md`  
**Size:** 416 bytes · **Lines:** 12 · **SHA-256:** `6811b6ae636d3a0a7fc54fa20b5b7074c6da23a8d86f8d9d6d2277f3f439cd3c`

# Replication stability — 150 spectra × 11 seeds

**Sample:** 150 spectra, fresh draw of the same 15-bank frame. **Seeds:** 11.
**Runs:** 1,650. **Role:** descriptive replication.

| metric | value |
| --- | ---: |
| raw exact stable | 104/150 (69.3 %) |
| canonical Top-1 stable | 109/150 (72.7 %) |
| class stable | 111/150 (74.0 %) |
| raw Top-5 set stable | 83/150 (55.3 %) |
| median Top-5 Jaccard | 1.000 |

---

<a id="doc-153"></a>
### 153. `paper/evidence/top5_uncertainty_150/README.md`

**Path:** `paper/evidence/top5_uncertainty_150/README.md`  
**Size:** 601 bytes · **Lines:** 15 · **SHA-256:** `9ea23a0ebd48a55c4fb020da211bfa524e598d48ef1e287a4d0de90246b04a21`

# Top-5 per-model profile/bootstrap

**Campaign:** top5-per-model-uncertainty  
**Spectra:** 150; **models:** 750; **bootstrap:** 15000 requested; **profiles:** 6439 points.

| rank | models | with report | bootstrap success | profile finite |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 150 | 97.7 % | 99.1 % |
| 2 | 150 | 150 | 95.1 % | 99.1 % |
| 3 | 150 | 150 | 94.9 % | 99.2 % |
| 4 | 150 | 150 | 93.8 % | 99.0 % |
| 5 | 150 | 150 | 93.6 % | 97.2 % |

The per-model block is available behind `--top5-uncertainty` and is
not enabled by default. The production selector remains the AICc path.

---

<a id="doc-154"></a>
### 154. `paper/figures/final/README.md`

**Path:** `paper/figures/final/README.md`  
**Size:** 1513 bytes · **Lines:** 34 · **SHA-256:** `a2a5b2df39c5fdbad065dada0ebbb40d89f66dd6a7e2f66bf94593d7ac7bb5be`

# Figures

> Generated by `scripts/paper/figures.py` from frozen artefacts.
> SVG and PDF are the vector masters; PNG is at least 3 000 px wide.

| file | sha256 |
| --- | --- |
| `fig01_framework.svg` | `358dfe88def42944…` |
| `fig01_framework.pdf` | `1c7e98de88e30d8e…` |
| `fig01_framework.png` | `c36f6eb939927079…` |
| `fig02_stability.svg` | `c3a02b52cde404ba…` |
| `fig02_stability.pdf` | `9cf12474abf62071…` |
| `fig02_stability.png` | `44f9f5d525b782f1…` |
| `fig03_quadrant.svg` | `14a337d7319499f4…` |
| `fig03_quadrant.pdf` | `03df57063ad2229e…` |
| `fig03_quadrant.png` | `4da4a3cdb1be1bf6…` |
| `fig04_top5.svg` | `858d5b2a673e638b…` |
| `fig04_top5.pdf` | `5172c28a48c9fd30…` |
| `fig04_top5.png` | `e3b22dfc0e3f5d21…` |
| `fig05_identifiability.svg` | `7293762282293a68…` |
| `fig05_identifiability.pdf` | `e438d4cdacf360da…` |
| `fig05_identifiability.png` | `94d5097c20583c15…` |
| `fig06_external.svg` | `8554a7cf06b1ed4f…` |
| `fig06_external.pdf` | `2708c436b99226f1…` |
| `fig06_external.png` | `2034b7cd55903342…` |
| `fig07_drt.svg` | `eadc7200bf67576c…` |
| `fig07_drt.pdf` | `d3c566c788ac03ef…` |
| `fig07_drt.png` | `cb1852c0dd2c223e…` |
| `fig08_confirmation.svg` | `85ec8186dfcf04c9…` |
| `fig08_confirmation.pdf` | `0c776e2eb106bba8…` |
| `fig08_confirmation.png` | `828b68d145c0e3ab…` |
| `fig09_physical.svg` | `9d29b8ef6cab9b0c…` |
| `fig09_physical.pdf` | `bf7af65f7782e986…` |
| `fig09_physical.png` | `19c364f37ed7d0fc…` |

---

<a id="doc-155"></a>
### 155. `paper/manifests/COMMIT_MAP.md`

**Path:** `paper/manifests/COMMIT_MAP.md`  
**Size:** 1462 bytes · **Lines:** 27 · **SHA-256:** `94ced419575fcc2c4ba1d17f8ab2083cbae5925d92efa8d05677f46e46355ab4`

# Commit identifiers before 2026-11-10

On 2026-11-10 the history of `main` was rewritten once to edit commit
messages. No file changed: every rewritten commit keeps its tree, its author,
its dates and its subject, so the content that each sealed record points to is
the same. Only the commit identifiers changed.

The protocols, manifests, opening records, evidence summaries and the results
registry keep the identifiers they recorded at the time; they are records and
are not edited. `commit-map.tsv` maps each earlier identifier of the published
history to the current one (old, new, subject), for example:

| recorded | current | role |
| --- | --- | --- |
| `f848220` | `0393674` | the released engine (sealed test and physical-circuit test) |
| `fec2c6f` | `e7e6566` | the later build of the instrument-accuracy re-evaluation |
| `88b1225` | `d727dc9` | binding commit of the sealed test |
| `8a1b7f5` | `526ae56` | binding commit of the physical-circuit test |

To check a record, look up its identifier in `commit-map.tsv` and compare the
tree: `git rev-parse <current>^{tree}` is the tree that the recorded commit had.

**Binary hashes.** The evaluation build (`scripts/build-eval.sh`) embeds the
commit identifier in the binary through `EIS_GIT_COMMIT`. To reproduce a
recorded binary hash, such as `79d228d6…` of the released engine, check out the
current commit and set `EIS_GIT_COMMIT` to the identifier recorded in the
manifest before building.

---

<a id="doc-156"></a>
### 156. `paper/manifests/sealed-originals/README.md`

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

<a id="doc-157"></a>
### 157. `paper/protocols/test-3/DEVELOPMENT.md`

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

<a id="doc-158"></a>
### 158. `paper/protocols/test-3/DEVIATIONS.md`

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

<a id="doc-159"></a>
### 159. `paper/protocols/test-3/PROTOCOL.md`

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

<a id="doc-160"></a>
### 160. `paper/protocols/test-4/DEVELOPMENT.md`

**Path:** `paper/protocols/test-4/DEVELOPMENT.md`  
**Size:** 27633 bytes · **Lines:** 546 · **SHA-256:** `1104f5712c9973ca85fc49dae1c048670f8535ea008fc3ca8f278c3840356905`

# Engine revision for sealed test 4 — development log

## Data

Everything here comes from development data (`PROTOCOL.md` §4):
* the opened test 3, which is S3, M3, U3 and the stability subset ST3;
* the synthetic validation draws V1 (seed 118294061) and V2 (seed 772201944);
* dev-A and dev-B.

No engine has been run on any spectrum that test 4 seals.

The scorecard is `scripts/test4/score.py`. It uses the endpoint code of the
sealed tests and pairs every run with the stored outputs of c5 (the test-3
candidate) and of the baseline.

## Starting point (c5 on test 3)

c5 passed E1, E4, E6 and E8. It failed:
* **E2:** 25 vs 26 of 60;
* **E3:** 27/29, Wilson lower bound 0.78;
* **E5:** 0/52;
* **E7:** coverage 0.787.

## Kept

### c6a — sweep-drift test (E5)

Lin-KK gets one extra regressor, `t_k·Ẑ_k`: a measurement that changes
linearly over the sweep.
* **Method.** It is fitted beside an N/2-term ladder and gives an F statistic
  and the drift fraction β. With one ladder element per point (the main
  Lin-KK fit) the drift is absorbed: c5 passes all 52 drift spectra.
* **Prototype check.** The prototype β tracks the true drift with correlation
  0.96.
* **Rule.** Drift is detected when F > 15 and |β| ≥ 2.5 %. The thresholds were
  chosen on S3, V1 and V2 so that every draw passes on its own.

Decision with the author: detected drift sets the validity state
`DataInvalid`, but the run **still answers**.
* The drift test flags about 20 % of real spectra (zhu-zenodo, liion, SOEC).
* As a rejection, it would have cut E6 coverage from 0.98 to about 0.75.

| draw | drift detected (52) | false `DataInvalid` (278) |
| --- | ---: | ---: |
| S3 | 38 (0.73) | 6 (0.022) |
| V1 | 42 (0.81) | 10 (0.036) |
| V2 | 43 (0.83) | 7 (0.025) |

Selection, coverage and held-out error are unchanged.

### c6b — `NoiseCorrelated` state (E3)

Three of the five wrong `Resolved` runs over S3, V1 and V2 have correlated
(AR(1)) noise. The information criterion assumes independent errors.
* **Rule.** When the Lin-KK residual signs fail the runs test
  (z < −1.96, on a spectrum that carries noise), no selection state is
  granted.
* **Synthetic effect.** Pooled `Resolved` precision goes from 91/96 to 85/88.

| draw | `Resolved` correct / total | Wilson lower bound |
| --- | --- | ---: |
| S3 | 25/25 | 0.867 |
| V1 | 32/33 | 0.847 |
| V2 | 28/30 | 0.787 |

Cost on real data: `Resolved` falls from 37 to 4 (M3) and from 17 to 10 (U3).
The residuals of real instruments are mostly correlated. Not yet discussed
with the author.

### c7 — the Levenberg–Marquardt step in scaled coordinates (E2)

**Root cause of the seed instability.** LM solved the unscaled damped system
`JᵀJ + λ·D` by QR with a 1e-12 relative pivot tolerance.
* For deep circuits the columns of `J` span many decades, so at most random
  starts the solve failed. LM then stopped without a trial step: "stalled"
  after one iteration and about 2k evaluations.
* Which circuits a seed could fit was therefore a matter of luck. One fixed
  circuit's AICc ranged from −257 to −904 across seeds.

**Fix** (`lm.rs::damped_step`).
* Solve in √diag-scaled coordinates. The step is the same in exact
  arithmetic.
* Treat a failed solve as a rejected step: shrink the radius and raise λ.
* All seeds now converge, into at most two basins.
* **Cost:** about 5× the CPU time per run. Tier 1 takes about 50 min on 28
  threads.

**Effect on its own (c7):**
* ST3 is **35/60 against 26 for the baseline** (+14/−5, p = 0.032). E2
  passes on development data for the first time.
* The fix exposes a hidden dependency: the earlier engines' truth accuracy and
  `Resolved` counts relied on deep competitors failing to fit.
  * S3 Top-1 falls to 141 (c5: 153).
  * E3 collapses to 10 `Resolved`.

### c7b — effective sample size in the information criterion (E1)

AICc counts every point as independent. Lin-KK measures how correlated the
residuals are, from the fraction of sign changes `p` of its residuals:
* `ρ = cos(π·min(p, ½))`;
* `n_eff/n = (1−ρ)/(1+ρ)`, the AR(1) effective sample size, floored at
  `EFFECTIVE_FRACTION_FLOOR = 0.2`.

The ranking AICc, BIC and AIC use `n_eff` in the likelihood and penalty terms
(`FitResult::ranking_statistics`, `stats::statistics_effective`). A
noise-free spectrum keeps `n_eff = n`.
* S3 Top-1 **159/200** (baseline 138: +29/−8). ST3 **37/60** (+16/−5,
  p = 0.013).
* **Cost on real data:**
  * U3 coverage 113/150 (c7: 121);
  * U3 median held-out RMSE **9.16e-3, above the 8.9e-3 gate** (c7: 7.21e-3);
  * M3 145/150 at 5.86e-3 (c7: 148, 5.30e-3).
* Status: kept for now. The floor or the scope must be tuned (see Open).

### c7e — nested extensions of a determined primary are not competitors (E3, E4)

With every competitor fitted, the support window now contains trivial
extensions of the primary that the data cannot identify, e.g. `R0-p(R1,C1)`
and `R0-CPE1` at ΔAICc ≈ 2.2 beside the true `R0-C1`. They make the run
`topology_dependent`, which is why E3 fell to 10.

**Rule** (`decision.rs`). A model is set aside from the support set when all
of the following hold:
* it **extends** the primary: a chain of edits, each removing a leaf or an
  arc, or specialising a CPE to a capacitor, turns it into the primary
  (`candidates::nesting::extends`);
* its AICc is worse;
* it is never identifiable;
* **the primary is determined:** across seeds, the median of the largest
  relative standard error of its parameters is ≤ `DETERMINED_RELATIVE_ERROR`
  = 0.10. The value travels as `worst_relative_error` in `RankedCandidate`
  and `RankedModel`, and as `median_worst_relative_error` in
  `AggregatedModel`.

**How it got there:**
* **c7c** set aside every larger, worse, non-identifiable model, nested or
  not. E3 67/75 (Wilson lower bound 0.803), but **E4 17/78 = 0.22**: it also
  removed non-nested competitors, the other explanations that had kept
  out-of-library spectra unresolved.
* **c7d** restricted it to true extensions. E3 55/60 (0.819), but E4 still
  **10/78 = 0.128**.
* **Diagnosis of the 10 cases.** They are out-of-library truths
  (fractal-Gerischer 5, modified-inductor 3, de Levie 1, TLM 1) that a
  library circuit fits to noise level. None of these separate them from
  in-library correct runs:
  * the lack-of-fit ratio against Lin-KK;
  * the residual runs test;
  * the AICc gain per parameter;
  * the decision state (all are `ambiguous_selection`).

  What does separate them is precision. 7 of 9 have a primary parameter with
  relative error above 10 %, against 2 of 46 correct in-library runs. A
  library circuit that imitates a distributed element fits well but loosely.
* **c7e** adds the determined-primary condition.

| S3 | baseline | c5 | c7 | c7b | c7c | c7d | **c7e** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E1 Top-1 (200) | 138 | 153 | 141 | 159 | 159 | 159 | **159** |
| E3 `Resolved` correct/total | — | 27/29 | 10/10 | 10/10 | 67/75 | 55/60 | **54/59** |
| E3 Wilson lower bound | — | 0.78 | 0.72 | 0.72 | 0.803 | 0.819 | **0.816** |
| E4 out-of-library `Resolved` (78) | — | 2 | 1 | 1 | 17 | 10 | **3** |
| E5 drift detected (52) | 0 | 0 | 38 | 38 | 38 | 38 | **38** |
| E8 noise-free (52) | — | 51 | 51 | 51 | 51 | 51 | **51** |

The 0.10 threshold was chosen looking at S3. V1 and V2 (tier 2) are its
independent check.

Real data (tier 1). E6 is M3 and E7 is U3. "Answered" counts runs that return
a model; the RMSE is the median held-out relative RMSE. The E7 gates are
coverage ≥ 0.90 and RMSE ≤ 8.9e-3.

| engine | M3 answered | M3 RMSE | M3 `Resolved` | U3 answered | U3 RMSE | U3 `Resolved` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 146 | 5.23e-3 | — | 107 | 7.21e-3 | — |
| c5 | 147 | 5.23e-3 | 37 | 118 | 8.27e-3 | 17 |
| c7 | 148 | 5.30e-3 | 1 | 121 | 7.21e-3 | 7 |
| c7b, c7c, c7d | 145 | 5.86e-3 | 0 / 3 / 2 | 113 | 9.16e-3 | 9 / 17 / 13 |
| c7e | 145 | 5.86e-3 | 1 | 113 | 9.16e-3 | 11 |

Stability (ST3, canonical Top-1 identical in all 11 seeds, 60 spectra): the
baseline gives 26, c5 25, c7 35 (p = 0.032), c7b 37 (p = 0.013).

The scorecards (`score.py compare` outputs) and the SHA-256 of each binary are
in `development/scorecards/<engine>/`.

## In progress — P1 and P2: tuning `n_eff` (2026-11-06, second machine)

`paper/protocols/test-4/development/GUIDELINES_TEST4.md` P1 and P2. One binary carries every variant, so
they share a SHA-256 and differ only in flags:
* `--effective-sample always|correlated|off` (default `always`, = c7e);
* `--effective-fraction-floor <f>` (default 0.2, = c7e).

The pipeline applies the Lin-KK fraction only in the chosen scope and raises
it to the floor (`pipeline.rs`, `AnalysisConfig::effective_sample`,
`effective_fraction_floor`).

**S3 only.** This machine has no copy of the test-3 inputs or references
(`$EIS_MIRROR`), so M3, U3 and ST3, and the E1 pairing with the baseline,
are still to run. All counts are S3 (E1 population 200, E4 population 78).

| S3 | c7e | **c7e-r** | c7f-r (P1) | c7g (P2.1) | c7h (P2.2) |
| --- | ---: | ---: | ---: | ---: | ---: |
| flags | — | (default) | `--effective-sample off` | `--effective-fraction-floor 0.5` | `--effective-sample correlated` |
| E1 Top-1 (200) | 159 | **159** | 141 | 155 | 152 |
| E1 vs c7e-r, gained/lost | — | — | +2/−20 | +3/−7 | +0/−7 |
| E1 vs c7e-r, 95 % CI of the difference | — | — | [−0.136, −0.045] | [−0.054, 0.013] | [−0.065, −0.007] |
| E3 `Resolved` correct/total | 54/59 | 54/59 | 51/55 | 53/58 | 51/55 |
| E3 Wilson lower bound | 0.816 | 0.816 | 0.827 | 0.814 | 0.827 |
| E4 out-of-library `Resolved` (78) | 3 | 3 | 1 | 3 | 1 |
| E5 detected (52) / false (278) | 38 / 6 | 38 / 6 | 38 / 6 | 38 / 6 | 38 / 6 |
| E8 flagged (52) | 51 | 51 | 51 | 51 | 51 |

* **c7e-r reproduces c7e exactly** with a binary built on another machine,
  so the flags leave the default unchanged and the runs are reproducible
  across machines. c7f-r gives E1 141, the same as c7 (no `n_eff`), as
  expected: the c7e rule changes only the decision.
* **P1 (c7f-r)** passes its own rule on S3 (c7 with the same 141 had a lower
  bound of −0.037 against the baseline; E3 and E4 pass) but gives back
  18 points of E1 against c7e.
* **P2.1 (c7g) and P2.2 (c7h)** both keep E1 ≥ 150, the P2 rule.
* **Lin-KK screen.** On S3, `n_eff < 1` on 279 of 330 spectra, and below
  0.5 (the only ones the floor of 0.5 changes) on 92. 51 are noise-free.
  The screen runs in diagnose mode (`--mode diagnose`, ~7 ms per spectrum)
  and tells, before a full run, which spectra a variant can change.
* **Not decided.** The deciding criterion is the U3 median held-out RMSE
  (≤ 8.9e-3). Next: Lin-KK screen of M3/U3, then c7f-r, c7g and c7h on M3
  and U3, then choose one variant.
* **Expectation, not measured.** Real spectra are mostly correlated, so c7h
  may behave like c7e on U3; c7g is the more likely to lower the RMSE.

**Correction and c7q (QAICc), 2026-11-06.** The P1/P2 premise was wrong
(`paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2):
* the median paired U3 RMSE ratio is 1.000 for c7b vs c5 and for c7e vs the
  baseline; the U3 median moved because c7b answers 8 fewer spectra;
* the AICc small-sample correction used `n_eff`; on S3, c7e-r discards 83
  models in 17 runs as "too many parameters for AICc" (c7f-r, c7g: none);
* on U3, 69 of 148 spectra sit at the floor 0.2 (Lin-KK screen,
  `scripts/test4/screen_neff.py`).

c7q keeps `n_eff` in the likelihood term and uses the nominal n in the
correction (QAICc, `--nominal-small-sample`). S3: E1 158 (+2/−3 vs c7e-r),
E3 52/57 (0.811), E4 3, E5 38/6, E8 51, no discards. U3 to run on the mirror
machine (`run_p2.sh`, tag `c7q2`). U3 inputs can now also be built from the
public corpus (`scripts/test4/local_inputs.py`; all 150 match the frozen
hashes).

**Fixed (mirror machine, 2026-11-06).** The 9-point `tissue-bioimpedance`
spectrum aborted with the engine error "a frequency split needs at least 10
points".
* **Cause.** `FrequencySplitPlan` refused any spectrum with fewer than 10
  points. That duplicated the policy of `assess_train_sufficiency`, which
  already rejects a training subset with fewer than 10 points
  (`train_too_few_points`), with a reason.
* **Fix.** The split now builds a plan for any spectrum that leaves both a
  training and a test set. Plans for 10 or more points are unchanged, and so
  are their hashes.
* **Result.** The run now returns `Rejected` with the reason
  "quality control: spectrum unusable for fitting; train subset insufficient:
  train_too_few_points" (7 training points, 2 test points).
* **Effect on the gates.** E7 coverage does not change: the run was
  unanswered before and still is. Only robustness improves.
* **Not in the P1/P2 binary** (`eis-p2-84b0b65`). It enters the next build.

**Run time.** With `RAYON_NUM_THREADS=1` and `--workers 12` on 12 threads,
S3 (330 runs) took 31–33 min for every variant. Whether this setting is
faster than leaving the internal parallelism on was not measured.

### Tier 1 on the mirror machine (2026-11-06)

`scripts/test4/run_p2.sh` was run with `WORKERS=28`, binary `eis-p2-84b0b65`
(SHA-256 `48f29e85…`, commit `84b0b65`). Every column is paired with the
baseline (`24fb7709…`). Scorecards are in
`development/scorecards/<tag>/`.

| tier 1 | c7e2 | c7f2 (off) | c7g2 (floor 0.5) | c7h2 (correlated) | **c7q2 (QAICc)** |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 Top-1 (200), lower bound | 159, 0.046 | 141, −0.037 | 155, 0.029 | 152, 0.014 | **158, 0.045** |
| E3 correct/total (Wilson lower bound) | 54/59 (0.816) | 51/55 (0.827) | 53/58 (0.814) | 51/55 (0.827) | 52/57 (0.811) |
| E4 (78) | 3 | 1 | 3 | 1 | 3 |
| E5 / E8 | 38/6, 51 | same | same | same | same |
| M3 answered, median RMSE | 145, 5.86e-3 | 148, 5.30e-3 | 148, 5.38e-3 | 145, 5.86e-3 | **148, 5.48e-3** |
| U3 answered, median RMSE | 113, 9.16e-3 | 121, 7.21e-3 | 121, 7.51e-3 | 113, 9.03e-3 | **117, 7.21e-3** |
| U3 answered vs baseline, gained/lost | 11/5 | — | 14/0 (p = 0.0001) | — | 11/1 (p = 0.003) |
| U3 paired RMSE ratio, median | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

**What this establishes.**
* **c7e2 reproduces c7e exactly** (159; M3 145, 5.86e-3; U3 113, 9.16e-3).
  The rebuild and the scripts are faithful.
* **The diagnosis of `paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2 holds.**
  * Removing only the `n_eff` small-sample correction (c7q2) recovers 4 U3
    spectra and brings the U3 RMSE back to 7.21e-3.
  * It keeps 158 of the 159 E1 hits.
  * The paired RMSE ratio is 1.000 everywhere, so the error moved by
    composition only.
* **c7h2 (correlated only) is rejected.** Real spectra are correlated, so it
  behaves like c7e on U3 (9.03e-3, above the gate).
* **c7f2 (off) is rejected.** It loses 18 E1 hits. Its lower bound,
  −0.037, passes the gate but leaves little margin.
* **Two variants pass every tier-1 rule:**
  * c7q2: E1 158, U3 RMSE 7.21e-3, U3 answered 117;
  * c7g2: E1 155, U3 RMSE 7.51e-3, U3 answered 121.

  Either one passes E1, E3, E4, E5, E6 and E8, and the E7 RMSE. **E7 coverage
  (0.78 and 0.81 against 0.90) is the only gate that still fails.**
* **c7q against c7g.**
  * c7q is the textbook QAICc, with no tuned constant, and has the higher E1.
  * c7g answers 4 more U3 spectra, through an empirical floor.
  * The choice is the author's. Tier 2 (V1, V2, ST3) runs on both, on the
    same binary.

### Tier 2 on the mirror machine (2026-11-07)

Same binary (`48f29e85…`), paired with the baseline. Scorecards:
`development/scorecards/{c7q2,c7g2}/compare-{baseline,c5}.json`.

| tier 2 | **c7q2 (QAICc)** | c7g2 (floor 0.5) |
| --- | ---: | ---: |
| V1 E1 Top-1 (200), lower bound | **165 vs 146, 0.041** | 160 vs 146, 0.013 |
| V2 E1 Top-1 (200), lower bound | **159 vs 143, 0.018** | 159 vs 143, 0.018 |
| V1 E3 correct/total (Wilson lower bound) | 67/69 (0.900) | 67/69 (0.900) |
| V2 E3 correct/total (Wilson lower bound) | 56/62 (0.805) | 58/64 (0.810) |
| V1 / V2 E4 (78) | 2 / 7 | 2 / 7 |
| V1 / V2 E5 sensitivity, false `DataInvalid` | 0.81, 0.036 / 0.83, 0.025 | same |
| V1 / V2 E8 sensitivity, false flags | 1.00, 0 / 0.98, 0 | same |
| **ST3 E2 stable (60) vs baseline 26** | **36, p = 0.021 (pass)** | 33, p = 0.072 (**fail**) |

* **c7q2 passes every tier-2 gate.** E2 on ST3 is the strongest so far
  (15 gained, 5 lost). c7g2 fails E2.
* **This confirms the author's choice of c7q (2026-11-06).** c7g is
  dropped.

### c7r — adequacy before parsimony, and the 33 unanswered U3 runs (2026-11-07)

**Diagnosis of the 33 U3 runs that c7q2 leaves unanswered.**

| cause | runs | verdict |
| --- | ---: | --- |
| nasa-pcoe: Re rises with frequency while Im stays negative; Lin-KK reaches only 5 % even with as many terms as points | 13 | honest abstention (data physically inconsistent) |
| Lin-KK fails elsewhere: real drift (ammonia, zhu VIII, F = 524) or high noise (skin) | 6 | honest. pyimpspec Lin-KK also fails on the five checked, with relative RMS 0.47–5.5 (ours 0.34–0.78) |
| Lin-KK itself at 8.6–9.5 % (`approximation_limited`): cavallaro 3, wisconsin 1 | 4 | honest |
| training subset insufficient: buchicchio 14-point spectra at 2.56 points per decade; tissue spectra of 10 and 9 points | 8 | honest; the 9-point spectrum is now a `Rejected` with `train_too_few_points` (`cf5e863`) instead of an engine error |
| non-identifiable: ammonia 150C (listeria rep2 is non-identifiable too, but is counted above under cavallaro) | 1 | honest |
| zhu III-0011: the parsimony-preferred `R0-p(R1,W1)` fits at 0.110, above the 0.100 limit, while `R0-p(R1,CPE1)-W1` fits at 0.095 and is the AICc best | 1 | **engine defect, fixed** |

**The fix (`3cd41bd`, `decision/mod.rs`).** The parsimony tie-break still
orders the identifiable candidates. If the preferred one fits above the
acceptance limit, the first identifiable candidate that fits is selected,
and a warning records it. Before, the run was rejected even though a
fitting identifiable model existed. Unit test
`an_inadequate_preferred_model_yields_to_an_identifiable_one_that_fits`.
End to end, zhu III-0011 is now `Qualified`, `R0-p(R1,CPE1)-W1`, test RMSE
0.036.

**Expected effect.** An offline simulation on the stored c7q2 outputs gives
U3 +1, with M3 and S3 unchanged, so U3 should reach 118/150 = 0.787.
**The honest ceiling of U3 coverage is therefore about 0.79**, just below
the 0.80–0.85 target. Every other unanswered run is a justified abstention.
**Tier 1 of c7r** (c7q + split fix + adequacy rule, `--nominal-small-sample`,
binary `927483b6…` from `3cd41bd`). Scorecards are in
`development/scorecards/c7r/`.

| tier 1 | c7q2 | **c7r** |
| --- | ---: | ---: |
| S3 E1 Top-1 (200), lower bound | 158, 0.045 | 158, 0.045 |
| S3 E3 (Wilson lower bound) / E4 / E5 / E8 | 52/57 (0.811) / 3 / 38/6 / 51 | identical |
| M3 answered, median RMSE | 148, 5.48e-3 | 148, 5.48e-3 |
| U3 answered vs baseline 107 (gained/lost) | 117 (11/1) | **118 (11/0, p = 0.0005)** |
| U3 median test RMSE | 7.21e-3 | 7.83e-3 |
| U3 paired RMSE ratio, median | 1.000 | 1.000 |

* **The fix behaves exactly as simulated.**
  * It gains one U3 run, zhu III-0011, and loses none.
  * S3 and M3 are unchanged, run by run.
* **The RMSE rise is composition only.**
  * The paired ratio is 1.000.
  * The rise comes from adding one spectrum with test RMSE 0.036 to an
    even count, where the median is the mean of the two middle values.
  * 7.83e-3 is still under the 8.9e-3 gate.
* **U3 coverage is 0.787.** This is the honest ceiling.
  * Every one of the remaining 32 unanswered runs is a justified
    abstention (table above).
  * E7 coverage is the only gate that still fails.

**Tier 2 of c7r (2026-11-07).** The result is identical to c7q2, spectrum
by spectrum:
* V1: E1 165 vs 146 (lower bound 0.041); E3 67/69 (0.900); E4 2; E5 42
  detected, 10 false; E8 52, 0 false.
* V2: E1 159 vs 143 (0.018); E3 56/62 (0.805); E4 7; E5 43, 7 false; E8
  51, 0 false.
* ST3: E2 36/60 vs 26, p = 0.021, which passes. There are 0 discordant
  runs against c7q2.

**Every gate except E7 coverage passes on tiers 1 and 2.**

**Tier 3 of c7r (2026-11-07): E2 on dev-A and dev-B, 50 spectra × 11 seeds
each.**

| set | c7r stable | baseline stable | gained/lost | p (one-sided) |
| --- | ---: | ---: | --- | ---: |
| dev-A (`lg3500-cathode-eis`) | **44** | 33 | 12/1 | 0.0017 |
| dev-B (`zenodo-21700-eis`) | **39** | 25 | 15/1 | 0.0003 |

* The baseline reference for dev-A did not exist on this machine. It was run
  here with `dev_stability.py`, using the same rebuilt baseline (`84fa93e4…`)
  as dev-B. Its metadata are in `development/scorecards/baseline-A/`. It gives
  33/50, the same count as c5.
* **A fix in `score.py`.** The first comparison read the missing reference as
  50 failed runs. Since 11 empty selections agree with each other, all 50
  counted as stable, so c7r appeared to "lose 6".
  * `score.py` now refuses to score a run that has neither a report nor an
    `engine_error.txt`.
  * Every stored scorecard was re-scored, and none had a missing run.

**c7r passes every development gate on all three tiers.** Under the E7
amendment (`DEVIATIONS.md`, 2026-11-07), U3 gives 118 against 107: 11 gained,
0 lost, p = 0.0005, RMSE 7.83e-3. The frozen absolute gate (≥ 0.90) still
fails, and is reported as `gate_as_frozen`.

## The bound candidate (2026-11-07)

* **QAICc became the engine default** (`997f430`). The flag
  `--nominal-small-sample` is replaced by the opt-out
  `--effective-small-sample`. The bound binary therefore is c7r with no
  extra option, and both engines run the configuration of `runs.py`
  (§5).
* **Build.** Release build of `f848220` on the evaluation machine. Binary
  SHA-256 `79d228d6…`.
* **Identity check on development data.** The binary was run on S3, M3 and
  U3 with no extra option and compared with c7r run by run: state,
  selection, Top-5, noise flag and test RMSE. There were **0 differences
  in 630 runs**.
* **Format check of the sealed material** (hashes only, no engine run):
  * protocol, baseline binary (`24fb7709…`) and synthetic files match;
  * the points of all 300 measured spectra match;
  * the work directory does not exist yet.
* **Binding.** `scripts/test3/bind.py --test test-4` (generalised in
  `f848220`). E7 uses the amended gate (`DEVIATIONS.md`, 2026-11-07).

## Rejected

* **Non-converged fits inside the support window as competitors.** Offline,
  this blocked 26 of 33 correct `Resolved` runs.
* **S1 (every move around the runners-up).** dev-A20 13/20 vs 15/20.
* **S2 (refit the five leaders with 4 096 starts after the neighbourhood).**
  dev-A20 14/20 vs 15/20, with 1.3× the time.
* **S3 (a runner-up also tries `+L` when the leader carries an inductance).**
  * The motivating case: in `…0018` the DRT reports no inductance (no
    positive Im), yet circuits with L win by 52 AICc, and only one seed finds
    them.
  * Result: dev-A 31/50 vs 33/50 (0 gained, 2 lost).
* **S4 (three independent search passes, pools merged, best fit per
  circuit).**
  * An offline simulation with overlapping seed groups predicted dev-A 41/50.
    It was optimistic.
  * Measured: 34/50 vs 33/50 (+4/−3, p = 0.5), at 2.9× the run time.
* **S5 (three search passes, the most frequent selected topology wins).**
  Kept as the option `--consensus-passes` (default 1).
  * dev-A 39/50 vs 33/50 (+7/−1, p = 0.035), at 2.9× the run time.
  * The full scorecard did not confirm it:
    * ST3 28/60, against 25 for c5 and 26 for the baseline (+5/−3, p = 0.36);
    * S3 Top-1 150 against 153 for c5 (three losses);
    * E3, E4, E5, E8 and M3/U3 coverage unchanged.
* **Lesson.** Every extra exploration tried (S1, S3, earlier C3) adds
  seed-dependent near-ties. Every cut (C1, C4, C5 of the 2026-11-05 lab)
  costs truth.

## Open

* **c7e gate status on development data.**
  * Pass: E1, E2 (from c7b), E3, E4, E5, E6 and E8.
  * **Fail: E7.** Coverage is 113/150 = 0.753 (gate 0.90) and RMSE 9.16e-3
    (gate 8.9e-3).

  The protocol adopts only if every gate passes. The baseline itself has U3
  coverage 0.713, and no engine has reached 0.90.

  Why the 37 U3 runs that c7e does not answer are rejected:

  | cause | runs |
  | --- | ---: |
  | Lin-KK or QC failure | 13 |
  | train subset insufficient, or split | 8 |
  | non-identifiable best candidate, or poor fit | ~15 |
  | engine error ("a frequency split needs at least 10 points") | 1 |

  By bank, nasa-pcoe accounts for 13.

  See `paper/protocols/test-4/development/GUIDELINES_TEST4.md`.
* **c7e tier 2.** Still to run:
  * V1 and V2, to check E1, E3 and E4 and the 0.10 threshold on new draws;
  * ST3, to confirm that E2 holds. The rule changes only the decision, not
    the fits.
* **The real-data cost of `n_eff` (c7b).** U3 RMSE is 9.16e-3 against the
  8.9e-3 gate, and coverage is 113 against 121 without it. P1 (off), the
  floor of 0.5 and the correlated-only scope are measured on S3 (see "In
  progress"); M3 and U3 are still to run. `n_eff` only in the ranking
  penalty is not implemented yet.
* **E3 on real data.** `Resolved` is low (c7d: M3 2, U3 13) because of c6b
  (`NoiseCorrelated`). Not discussed with the author yet.

* **E7 (U3 coverage 118/150).** The unanswered runs come from:
  * nasa-pcoe: mixed-sign spectra, outliers, all candidates non-identifiable;
  * buchicchio: split density;
  * too few points for the split;
  * Lin-KK failures.
* **E2 (seed stability).** Most of the remaining instability is a circuit one
  or two edits away, found by one or two seeds.

## The opening (2026-11-07)

Opened once, from 13:04 to 15:57 UTC, on this machine:
`scripts/test3/analyse.py open --test test-4` with 28 workers.
* Candidate `79d228d6…`, built from `f848220`.
* Baseline `24fb7709…`.
* Before the run, `analyse.py` re-checked every bound hash.
* Evidence is in `paper/evidence/test-4/`, recorded by
  `paper/manifests/test-4-opened.json` (commit `108f8f1`).

**Decision: the candidate is adopted. Every primary gate passes.**

| endpoint | candidate | baseline | gate |
| --- | --- | --- | --- |
| E1, S Top-1 truth (KK-consistent, in library) | 156/200 | 141/200 | diff +0.075, CI [0.017, 0.133] > −0.05: pass |
| E2, ST stable in 11 seeds | 43/60 | 27/60 | discordant 20/4, p = 0.0008: pass |
| E3, precision of `Resolved` | 59/65 | — | Wilson lower bound 0.813 ≥ 0.80: pass |
| E4, out-of-library resolved | 2/78 (0.026) | — | ≤ 0.10: pass |
| E5, drift detected; false `DataInvalid` | 41/52 (0.79); 10/278 (0.036) | — | ≥ 0.70; ≤ 0.05: pass |
| E6, M answered; median held-out RMSE | 146/150 (0.973); 5.66e-3 | 145/150 | pass |
| E7, U answered; median held-out RMSE | 114/150 (0.760); 6.11e-3 | 104/150 (0.693) | discordant 10/0, p = 0.001: pass (amended gate) |
| E8, noise-free flagged; false flags | 51/52; 0/278 | — | pass |

* **E7 under the gate as frozen (answered ≥ 0.90): fail**, 0.760.
  * Recorded as `gate_as_frozen: false` in `summary.json`.
  * The paper must state it with the amendment (`DEVIATIONS.md`,
    2026-11-07).
* Sealed U coverage (0.760) is below the development value on U3 (0.787).
* Candidate U states:
  * not answered: 38 `DataInvalid`, 8 `TrainSubsetInsufficient`;
  * the rest answer under their reason codes (55
    `ParametersNotIdentifiable`, 26 `TopologyDependent`, 8
    `AmbiguousSelection`, …).

**Consequence (§7).** c7r becomes the paper's engine. The paper reports
test 4 as its prospective evidence and keeps tests 1–3 as history. Both
engines' values for every endpoint are in `summary.json`. Nothing about
test 4 may be redefined from here on.

---

<a id="doc-161"></a>
### 161. `paper/protocols/test-4/DEVIATIONS.md`

**Path:** `paper/protocols/test-4/DEVIATIONS.md`  
**Size:** 3606 bytes · **Lines:** 76 · **SHA-256:** `2f0ba979b30a1d73c996ccb1613b40a92dbd53ff36fabaa00d8f0356feeb3a77`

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

## 2026-11-07 — E7 coverage gate (before the opening)

**Change.** The absolute coverage gate of E7 (answered ≥ 0.90 on U) is
replaced by superiority over the baseline: the candidate must answer more
U spectra than the baseline, by an exact one-sided McNemar test, p < 0.05.
The other two E7 gates stay unchanged:
* answered ≥ baseline − 0.03;
* median held-out relative RMSE ≤ 8.9e-3.

E6 (M) keeps all three gates, including answered ≥ 0.90.

**Why.** The 0.90 gate was carried over from the earlier tests "for
continuity" (§6). Those tests drew from other banks, and set B answered
0.96. On the development sample U3 (150 unseen spectra of the used banks,
disjoint from the sealed U), the gate cannot be reached honestly:
* the baseline answers 107/150 (0.713);
* the candidate answers 118/150 (0.787).
* Of the 32 runs the candidate leaves unanswered, every one is a justified
  abstention:
  * 13 are physically inconsistent nasa-pcoe spectra;
  * 6 fail Lin-KK, a failure also found by pyimpspec;
  * in 4, Lin-KK itself stays above 8.6 %;
  * 8 have too few points to hold out a test subset;
  * 1 is non-identifiable.
* The diagnosis is in `DEVELOPMENT.md`, "c7r". Reaching 0.90 would require
  answering spectra the engine should refuse. That is the opposite of what
  the abstention states exist for.

A fixed lower threshold (e.g. 0.80) was considered and not chosen. Any
number would be set after seeing the candidate's development coverage. It
would also be close to that coverage: 0.80 lies above the development value
0.787, and the binomial standard error on 150 spectra is about 0.033. The
superiority test needs no tuned number and states the claim the revision
makes: it answers more, at no cost in error.

**Disclosure.**
* This change was made after development on U3, which is not the sealed U.
  The sealed spectra stay unopened (`paper/manifests/test-4-manifest.json`).
* The analysis also reports the original gate (answered ≥ 0.90) for both
  engines, labelled "E7, gate as frozen".
* The paper reports E7 under both gates, the frozen one and the amended one,
  and names the amended one as the decision gate.

**Effect on the endpoints.** E7's coverage criterion changes as described.
No other endpoint, population or gate changes. `scripts/test3/endpoints.py`
(`coverage_endpoint(..., superiority=True)`) implements the amended gate
and reports the frozen one as `gate_as_frozen`. The test-4 analysis is to use it
for E7 only. The hash of the analysis code that `bind.py` binds therefore
includes the amendment. The test-3 path (the default) is unchanged.

**Decision.** Taken by the author on 2026-11-07, choosing among four
options:
* superiority;
* a fixed 0.80;
* a fixed 0.75;
* no amendment.

---

<a id="doc-162"></a>
### 162. `paper/protocols/test-4/PROTOCOL.md`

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

<a id="doc-163"></a>
### 163. `paper/protocols/test-4/development/ENGINE_STRATEGY.md`

**Path:** `paper/protocols/test-4/development/ENGINE_STRATEGY.md`  
**Size:** 17712 bytes · **Lines:** 317 · **SHA-256:** `97b813e1339fd0524407f1efd1bf199dd6c67f3b353976bda310ffade8da5198`

# Engine strategy: problems, causes and solutions

Written on 2026-11-06, after the S3 runs of P1/P2 and the first U3 runs on
the second machine. It complements, and where they disagree corrects:
* `paper/protocols/test-4/development/GUIDELINES_TEST4.md` (the experiment order of the test-4 revision);
* `paper/protocols/test-4/DEVELOPMENT.md` (every result, kept or rejected).

Labels used below:
* **verified:** shown on development data, with the numbers given;
* **hypothesis:** consistent with the evidence, not tested yet;
* **proposal:** a change to make, with its test.

## 1. The goal, made measurable

"An engine that is good compared with what exists" is too vague to test.
Existing tools do different jobs, so each job needs its own comparison:

| job | typical tools | what "good" means | where we stand |
| --- | --- | --- | --- |
| fit a circuit the user chose | ZView, EC-Lab, Gamry Echem Analyst, RelaxIS, impedance.py, pyimpspec | parameter recovery, residual, uncertainty | parity with pyimpspec and AutoEIS on the same topology: median relative RMSE 5.45e-3 (ours, oracle) vs 5.69e-3 and 5.59e-3; impedance identical to pyimpspec to 1.5e-15 (`paper/FINAL_NUMBERS.md`) |
| check the data | Lin-KK (pyimpspec, impedance.py), Boukamp KK, Z-HIT | false alarms and missed invalid data | Lin-KK with band, drift (E5 0.73) and noise-free (E8 51/52) detection |
| find the circuit automatically | AutoEIS, ML classifiers | correct circuit, and saying when it is unsure | the differentiator: S3 Top-1 159/200; `Resolved` precision 54/59; harmonised set 115/147 under AICc against 56/147 for AutoEIS (post hoc) |
| predict unseen frequencies | any fitted model | held-out error over the spectra answered | median 5.9e-3 (M3), 7.2–9.2e-3 (U3) |

The claim within reach is the third row, with honest abstention. **Automatic
selection that is as accurate as an AutoEIS-class tool, deterministic and
faster, and that says when it does not know.** `docs/LIMITATIONS.md` §2
forbids "the best selector". §5 below is the benchmark that would support the
narrower claim.

**Compare an abstaining engine on a risk–coverage curve, not by coverage
alone.** A tool that always answers and an engine that abstains are only
comparable that way:
* order the spectra by the engine's own confidence;
* plot the held-out error of the answered spectra against the share
  answered.

At equal coverage, the engine with the lower error is better. Selective
prediction uses this standard metric. Our current endpoints (coverage ≥ 0.90
plus a median error) read only two points of that curve.

## 2. Problem 1 — `n_eff` and the E7 error (the current blocker)

### What was believed

The guidelines (P1/P2) assumed that `n_eff` worsens prediction on real data.
U3's median held-out RMSE went from 7.21e-3 (c7) to 9.16e-3 (c7b), above the
8.9e-3 gate.

### What the data show (verified)

1. **The selected models predict just as well.** On the spectra both engines
   answer, the median paired RMSE ratio is 1.000:
   * c7b vs c5, U3: 1.000000;
   * c7e vs baseline, U3: 1.000000.

   (`development/scorecards/c7b/compare-c5.json`, `c7e/compare-baseline.json`.)
   The shift of the median is a **composition** effect: c7b answers 113
   spectra instead of 121. The baseline and c7 both land on exactly 7.21e-3,
   which suggests the median sits on a cluster of one bank's values.
2. **The AICc small-sample correction uses `n_eff`, and that is what
   discards models.** The current code (`stats::statistics_effective`)
   computes `2k(k+1)/(n_eff − k − 1)`.
   * On S3, c7e-r has 17 runs with 83 models discarded as "too many
     parameters for AICc" (infinite AICc). With the floor at 0.5 (c7g) and
     without `n_eff` (c7f-r), there are none.
   * On U3, 69 of 148 spectra sit at the floor of 0.2. For a median spectrum
     (60 points, 48 training, `n_eff` ≈ 19), a model with k = 10 pays
     ≈ 27 AICc units of correction, against 2.6 with the nominal n.
3. **This is not the textbook criterion.** The QAICc of Burnham and Anderson
   (2002, §2.5) divides the log-likelihood by the variance-inflation factor
   ĉ (here `n/n_eff`) and keeps the nominal n in the small-sample
   correction. The likelihood term is already QAIC. Only the correction is
   off.

### Cause, and what follows

The penalty grows far beyond the intended QAIC on short or strongly
correlated spectra. The ranking then picks circuits too simple for the data.
On real spectra, those fit above the 10 % acceptance limit and are rejected,
which lowers coverage and moves the median. (Hypothesis for the U3 part; see
1a for the test.)

**Implication for the guidelines.** Option P2.3, "`n_eff` only in the
penalty", goes the wrong way and has no theoretical basis. Drop it.

### Solutions, in order

* **1a — QAICc (proposal, implemented as `--nominal-small-sample`).** Keep
  `n_eff` in the likelihood term and use the nominal n in the correction.
  * One line of code, backed by the textbook definition.
  * Test: S3 (E1, E3, E4) and U3 (answered, median RMSE), against c7e-r and
    c7f-r. Results in §2.1.
* **1b — estimate ĉ from the global model, not from Lin-KK (proposal).**
  Burnham and Anderson estimate ĉ from the goodness of fit of the most
  general adequate model.
  * The Lin-KK sign runs mix serial noise correlation with Lin-KK's own
    approximation error. On real data, the second dominates, and 69/148 U3
    spectra pinned at the floor show it.
  * A two-pass ranking would take the runs test on the residuals of the
    best-fitting model in the support window. It needs no extra fits.
  * Try it only if 1a leaves E1 or U3 short.
* **1c — gate `n_eff` by adequacy (proposal).** Apply `n_eff` only when the
  best model fits at the Lin-KK level (RSS ratio ≤ 2). When every library
  model shows lack of fit, the library is misspecified. Then the classical
  AIC, the predictive criterion under misspecification, is the right choice.

### 2.1 Results of 1a

S3, 2026-11-06 (c7q = c7e + `--nominal-small-sample`, binary `d0d508e5…`
built from `c3d0290` plus the option):

| S3 | c7e-r | **c7q (QAICc)** | c7f-r (no `n_eff`) |
| --- | ---: | ---: | ---: |
| E1 Top-1 (200) | 159 | **158** (+2/−3 vs c7e-r, 95 % CI [−0.031, 0.021]) | 141 |
| E3 correct/total (Wilson lower bound) | 54/59 (0.816) | 52/57 (0.811) | 51/55 (0.827) |
| E4 (78) | 3 | 3 | 1 |
| E5 detected / false | 38 / 6 | 38 / 6 | 38 / 6 |
| E8 flagged | 51 | 51 | 51 |
| runs with "too many parameters for AICc" | 17 | **0** | 0 |

QAICc keeps the E1 gain of `n_eff` and removes the discards.

**U3 is not measured yet.** The runs were stopped when the session moved to
the mirror machine. `scripts/test4/run_p2.sh` runs c7q there (tag `c7q2`)
with the other variants. The decision rule: keep c7q if U3 answered ≥ 121
(the c7 level) or the median RMSE ≤ 8.9e-3, with E1, E3 and E4 as above.

## 3. Problem 2 — the E6/E7 error gate measures composition

**Verified:**
* the median over answered spectra mixes banks whose noise levels differ by
  an order of magnitude;
* eight spectra moved it from 7.21e-3 to 9.16e-3, while the paired ratio
  stayed at 1.000.

**For test 4.** Nothing can change silently (`PROTOCOL.md` §7–8). The
options are those of `GUIDELINES_TEST4.md` §3.

**For any later protocol (proposal).**
* Judge error by the median paired ratio over spectra both engines answer.
* Report the bank-macro median.
* Judge coverage by non-inferiority, or by the risk–coverage curve of §1.

## 4. Problem 3 — E7 coverage (113/150 against 0.90)

The breakdown of the 37 unanswered c7e runs is in `DEVELOPMENT.md`. For each
cause, what is honest:

| cause (runs) | honest fix | coverage effect | status |
| --- | --- | --- | --- |
| engine error "a frequency split needs at least 10 points" (1) | return a structured `Rejected` with a reason | none; robustness | **done** 2026-11-06: the split no longer refuses short spectra, and `train_too_few_points` rejects them |
| training subset insufficient after the 20 % split (8; U3 has spectra of 9 points) | none within the endpoint: a 9-point spectrum cannot spare 20 % and still validate. As a product feature, answer on the full spectrum in a separate state `AnsweredUnvalidated`, which the endpoint counts as unanswered | none on E7 | proposal (product) |
| Lin-KK / QC failure (13, mostly nasa-pcoe) | first check whether the data are invalid. If they are, abstaining is correct and is the engine's value. The robust IRLS Lin-KK exists (`KkConfig::robust`, off). Test it on these 13 and on the S3 drift stratum: E5 must keep sensitivity ≥ 0.70 and false `DataInvalid` ≤ 0.05 | a few runs, only if the failures come from outliers | proposal, diagnose first |
| best fit above 10 % relative RMSE (~15) | classify each run by Lin-KK RMSE against best-fit RMSE. If Lin-KK fits at noise level but no circuit does, either the library lacks the shape or the optimiser missed it (check with more starts). Then add a missing element family the domain needs, if one is found, and nothing else | some, if a missing family exists | proposal, diagnose first |
| `n_eff` (8 of the 37, the c7 → c7b loss) | 1a / 1b / 1c above | up to 8 | **done**: QAICc (c7q) recovers 4 (U3 117) |
| preferred identifiable model above the acceptance limit while a larger identifiable one fits (1, zhu III-0011) | select the first identifiable candidate that fits | +1 | **done** 2026-11-07 (`3cd41bd`) |

* **Not acceptable for test 4: a descriptive fallback.** This means
  answering with a Voigt chain or DRT model when no circuit fits.
  * By the letter of `PROTOCOL.md` §6, a new state not `Rejected` counts as
    answered. In substance, it redefines "answered" from "a circuit" to "a
    curve".
  * It is a good product feature, if reported apart.
* **Diagnosis done (2026-11-07).** Of the 33 U3 runs c7q leaves
  unanswered, 32 are honest abstentions. The 13 nasa-pcoe runs are
  physically inconsistent data. The 6 other Lin-KK failures are confirmed
  by pyimpspec. The rest are Lin-KK at 8.6–9.5 %, too few training points,
  or non-identifiable. The table is in `DEVELOPMENT.md`, "c7r".
* **Realistic ceiling.** With 1a and the honest fixes, U3 coverage is
  probably 0.80–0.85. **0.90 is not reachable honestly.** The baseline
  itself answers 0.713. The gate came from earlier sets with other banks
  (set B 0.96).

## 5. Problem 4 — seed stability (E2 passes, thinly)

* **Verified:** E2 is 37 vs 26, p = 0.013, on c7b, with the same fits as
  c7e.
* **Cause:** the remaining instability is discovery. A better circuit, 22 to
  311 AICc units better, is found by only one or two seeds. Every extra
  exploration tried (S1–S5) adds seed-dependent near-ties.
* **Proposal:** do not touch the search before test 4. Confirm E2 on the
  chosen variant:
  * ST3: the U half runs here; the M half on the mirror machine;
  * dev-A and dev-B: both banks are in the public corpus, so they run here.
* **After test 4:** make the neighbourhood exploration independent of the
  seed-dependent ranking order. One way is to explore the one-edit
  neighbours of every canonical model inside the support window, with a
  deterministic budget. Measure cost and near-ties on dev-A first.

## 6. Problem 5 — E3 and E5 have thin margins and were tuned on S3

* **Verified:**
  * E3 lower bound 0.816 against the 0.80 gate;
  * E5 0.73 against 0.70;
  * the 0.10 threshold of c7e was chosen on S3.
* **Proposal:** run V1 and V2 on the chosen variant. The draws are now in the
  repository and run here.
  * Pooled over S3, V1 and V2, the precision of `Resolved` is the honest
    estimate.
  * If a draw falls below 0.80, report it before the opening.

## 7. Problem 6 — run time

* **Verified:** after c7 (the LM step in scaled coordinates), a run is about
  5× slower than c5.
* **Measured here** with `RAYON_NUM_THREADS=1` and one process per core:
  * S3: 330 runs in 31–33 min on 12 threads, about 70 s per run;
  * timed alone with internal parallelism on, two S3 spectra took 6–7 s.
* **Proposal (after test 4):**
  * profile one S3 and one U3 spectrum (`perf`, flamegraph);
  * check the iteration count per LM call against c5;
  * reuse the factorisation of the scaled normal equations.

  For a product, analysing a 1 000-spectrum campaign in hours rather than
  days matters more than one more point of E1.

* **Measured on the paper re-run (2026-11-07, 28 threads, 97 % CPU).**
  * The critical-stability campaign, 2 000 quick runs, does about 12 runs
    per minute with the adopted engine.
  * The baseline engine did about 78 per minute on the same campaign.
  * So the adopted engine is about 6.5× slower here.
* **Proposal (after the paper): GPU offload of the multistart.** The machine
  has an RTX 5050 with 8 GB.
  * *What does not pay:* moving single LM solves to the GPU. Each problem
    is small (about 70 frequencies, fewer than 20 parameters), so kernel
    launch and transfer costs dominate.
  * *What might pay:* batching every start of one candidate into one
    kernel. Each candidate has 1 024 random starts, each start is an
    independent LM run, and all of them evaluate the same impedance model.
    The batched kernel would evaluate Z(ω) and the Jacobian for every start
    at once, then do a batched small dense solve. `wgpu` keeps it portable
    (it also runs on WebGPU for the playground); CUDA through `cudarc` is
    faster on NVIDIA.
  * *Constraints:*
    * the GPU path changes floating-point results, so it is a new engine;
    * it must be compared run for run with the CPU path (same selected
      circuit and AICc within a tolerance);
    * it needs a new sealed test before any paper uses it;
    * the CPU path stays the reference and the default.
  * *First step:* a prototype for one fixed circuit
    (R0-p(R1,CPE1)-p(R2,CPE2)-W1, 1 024 starts), timed against the
    current CPU multistart on the same spectrum.

## 8. Problem 7 — how the revision is judged

* **Verified:**
  * Test 4, like test 3, adopts only if all eight gates pass.
  * Several gates have little margin (E3, E5, E2), and one (E7 coverage) has
    never been reached by any engine.
  * Even an engine better on every axis has a small chance of passing all
    eight at once.
* **Proposal for later protocols:**
  * three primary gates: truth non-inferiority, stability superiority, and
    paired coverage and error non-inferiority;
  * the rest as secondary endpoints;
  * before spending a sealed test, a leave-one-bank-out estimate on the
    development corpus: run each change on every opened bank, and report the
    per-bank and bank-macro values. The corpus now covers this on any
    machine (§9).

## 9. Data we have, and where each set runs

| set | source | this machine | mirror machine |
| --- | --- | --- | --- |
| S3 | `paper/manifests/test-3/synthetic` (git) | yes | yes |
| V1, V2 | `paper/protocols/test-4/development/draws` (git) | yes | yes |
| U3 (150) | public corpus, Zenodo 10.5281/zenodo.23835930, via `scripts/test4/local_inputs.py`; every spectrum checked against the frozen hash | **yes (from 2026-11-06)** | yes |
| dev-A, dev-B | the same corpus (`lg3500-cathode-eis`, `zenodo-21700-eis`) | yes | yes |
| ST3 | U half: corpus; M half: not public in the corpus | U half only | yes |
| M3 | `soec-graz-stack`, `metsupercap-edlc`, `pouch-wind-64ah`, `perovskite-urjc`, which are not in the corpus | no | yes |
| c5 / baseline references | test-3 outputs | no: c7e-r is run here as the paired reference | yes |
| market benchmark | the 48 corpus banks; `.venv/autoeis` (AutoEIS); pyimpspec, impedance.py | yes | yes |

Governance is unchanged. The corpus contains the U spectra test 4 seals.
`local_inputs.py` copies whole banks but writes inputs only for test-3 items,
and `score.py` never selects other spectra.

## 10. Benchmark against existing tools (after test 4)

Pre-register it, with an equal CPU budget per spectrum and the tools we can
run here. It has three tracks, one per job of §1:

**A. Fit a given circuit.**
* Tools: pyimpspec, impedance.py, AutoEIS's fitter.
* Data: S3, V1 and V2 truths, and measured spectra with the published
  circuit.
* Metrics: parameter recovery, residual, coverage of the reported
  uncertainty.

**B. Identify the circuit.**
* Tools: AutoEIS, on the subset of circuits it can express (no W, Wo, Ws or
  G) and on everything.
* Data: S3, V1 and V2.
* Metrics: Top-1 truth, `Resolved` precision, out-of-library false
  certainty.

**C. Measured spectra.**
* Data: leave-one-bank-out over the corpus banks, with the held-out split.
* Metrics: the risk–coverage curve of §1 and its area, plus run time.

Report every track, including the ones we lose. The claim boundary of
`docs/LIMITATIONS.md` stays.

## 11. Roadmap

| step | what | where | cost here | decision after it |
| --- | --- | --- | --- | --- |
| 1 | 1a (QAICc) on S3 and U3, against c7e-r and c7f-r | here | ~30 min S3, ~20 min per U3 engine | choose the `n_eff` form (author) |
| 2 | if needed, 1c, then 1b | here | same | — |
| 3 | V1, V2, dev-A, dev-B and the U half of ST3 on the chosen variant | here | ~3–4 h | is E3/E5/E2 robust? |
| 4 | diagnose the U3 Lin-KK failures and the poor fits (§4), fix the engine error | here | minutes | which honest fixes enter |
| 5 | `run_p2.sh`-style full run (M3, ST3, pairing with the frozen baseline) | mirror | ~2–3 h | GUIDELINES §3: open as registered, or amend E7 first |
| 6 | bind and open test 4 | mirror | — | adopted or negative result |
| 7 | after the opening: speed (§7), search determinism (§5), short-spectrum state (§4), benchmark (§10) | here | days | the next protocol |

The decisions in the last column are the author's.

---

<a id="doc-164"></a>
### 164. `paper/protocols/test-4/development/GUIDELINES_TEST4.md`

**Path:** `paper/protocols/test-4/development/GUIDELINES_TEST4.md`  
**Size:** 13597 bytes · **Lines:** 268 · **SHA-256:** `9ebcf4f88ff0dff12d6cb0d788256708c09737f3c397d9f5b35b2e839a4c6936`

# Guidelines for continuing the test-4 engine revision

These were written on 2026-11-06, when the runs were stopped.
* Results and history: `paper/protocols/test-4/DEVELOPMENT.md`.
* Machine setup and data: `paper/protocols/test-4/development/HANDOFF_TEST4.md`.

## 1. Where we are

The current candidate is **c7e** (commit `8ed2b61` plus the logs). These are
its development values against the baseline (`24fb7709…`):

| gate | rule | c7e | status |
| --- | --- | --- | --- |
| E1 Top-1 truth (S3, 200) | lower bound of the difference > −0.05 | 159 vs 138, difference +0.105 [0.046, 0.164] | pass |
| E2 stability (ST3, 60 × 11 seeds) | better than baseline, McNemar p < 0.05 | 37 vs 26, p = 0.013 (c7b, same fits) | pass; confirm on c7e |
| E3 `Resolved` precision | ≥ 20 runs, Wilson lower bound ≥ 0.80 | 54/59, lower bound 0.816 | pass, thin margin |
| E4 out-of-library `Resolved` (78) | ≤ 0.10 | 3/78 = 0.038 | pass |
| E5 drift | sensitivity ≥ 0.70, false ≤ 0.05 | 38/52 = 0.73, 6/278 = 0.022 | pass, thin margin |
| E6 new banks (M3, 150) | answered ≥ 0.90 and ≥ baseline − 0.03; RMSE ≤ 8.9e-3 | 0.967; 5.86e-3 | pass |
| E7 unseen spectra (U3, 150) | same as E6 | **0.753; 9.16e-3** | **fail** |
| E8 noise-free | ≥ 0.90 / ≤ 0.05 | 51/52 | pass |

**What the revision achieved.**
* E2 passes for the first time, through the fix to the LM step.
* E1 gains 10 points.
* E5 goes from 0 to 0.73.
* E3 and E4 pass together.

**What blocks adoption.**
* **E7 coverage.** The 0.90 gate was not reached by any engine: baseline
  0.713, c5 0.787, best 0.807 (c7).
* **E7 RMSE.** It now exceeds the gate. The cause is the `n_eff` correction
  (c7b): without it, c7 gives 7.21e-3.

### Correction 2026-11-06: the premise of P1/P2 was wrong

`paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2 shows from the stored scorecards that `n_eff`
does not worsen prediction: the median paired RMSE ratio on commonly
answered U3 spectra is 1.000 (c7b vs c5, c7e vs baseline). The U3 median
moved because c7b answers 8 fewer spectra. The likely cause is the AICc
small-sample correction computed on `n_eff` instead of the nominal n (not
the QAICc of Burnham and Anderson): on S3 it discards 83 models in 17 runs as
"too many parameters for AICc". The fix under test is `--nominal-small-sample`
(1a in the strategy). **P2.3 ("`n_eff` only in the penalty") is dropped**; it
goes the wrong way. U3 now also runs on any machine from the public corpus
(`scripts/test4/local_inputs.py`).

### Update 2026-11-06 (second machine): P1 and P2 on S3

The flags `--effective-sample always|correlated|off` and
`--effective-fraction-floor` are in the engine (default = c7e). Results on
S3 only, in `paper/protocols/test-4/DEVELOPMENT.md` ("In progress"):

| S3 | c7e-r | c7f-r (off) | c7g (floor 0.5) | c7h (correlated) |
| --- | ---: | ---: | ---: | ---: |
| E1 Top-1 (200) | 159 | 141 | 155 | 152 |
| E3 correct/total (lower bound) | 54/59 (0.816) | 51/55 (0.827) | 53/58 (0.814) | 51/55 (0.827) |
| E4 (78) | 3 | 1 | 3 | 1 |

**Next, in order.** On the machine with the evaluation mirror, steps 1–3 are
one command, `scripts/test4/run_p2.sh` (it builds the binary, imports the
references, screens Lin-KK and runs and scores the four variants; it can be
restarted). The V1/V2 draws are now in the repo
(`paper/protocols/test-4/development/draws/`), so they need no regeneration.
1. Copy the test-3 inputs and the c5/baseline reports from the evaluation
   mirror (`final_report.json`, `report.json`, `*.csv` only), then
   `python3 scripts/test4/score.py import`.
2. Lin-KK screen of M3/U3 in diagnose mode: which spectra each variant can
   change.
3. c7f-r, c7g and c7h on M3 and U3 (same binary, flags in `meta.json`);
   E1 compare against `baseline` for the lower bound.
4. Choose one variant: U3 RMSE ≤ 8.9e-3, E1 lower bound > −0.05, E3 and E4
   pass. If none passes, implement P2.3 (`n_eff` only in the penalty).
5. Then P3 and P4 as below.

### Update 2026-11-06 (mirror machine): tier 1 of P1/P2 done

`run_p2.sh` finished. Full table: `DEVELOPMENT.md`, "Tier 1 on the mirror
machine".

| variant | E1 (lower bound) | U3 answered, RMSE | verdict |
| --- | --- | --- | --- |
| c7e2 | 159 (0.046) | 113, 9.16e-3 | = c7e; fails E7 RMSE |
| c7q2 (QAICc) | 158 (0.045) | 117, 7.21e-3 | **passes tier 1** |
| c7g2 (floor 0.5) | 155 (0.029) | 121, 7.51e-3 | **passes tier 1** |
| c7h2 (correlated) | 152 (0.014) | 113, 9.03e-3 | rejected |
| c7f2 (off) | 141 (−0.037) | 121, 7.21e-3 | rejected (E1 −18) |

**Now.** Tier 2 (V1, V2, ST3) runs on c7q2 and c7g2. E7 coverage stays
below 0.90 for both, so §3 (the author's decision) is still needed.

### Update 2026-11-07: tier 2 done, c7q confirmed, adequacy fix

| variant | V1 / V2 E1 | V1 / V2 E3 lower bound | ST3 E2 | verdict |
| --- | --- | --- | --- | --- |
| c7q2 | 165 / 159 | 0.900 / 0.805 | 36/60 vs 26, p = 0.021 | **passes tier 2** |
| c7g2 | 160 / 159 | 0.900 / 0.810 | 33/60 vs 26, p = 0.072 | fails E2, dropped |

* Of the 33 U3 runs c7q2 leaves unanswered, 32 are honest abstentions
  (`DEVELOPMENT.md`, "c7r"). The remaining one, zhu III-0011, exposed a
  decision defect, fixed in `3cd41bd`: a preferred model above the
  acceptance limit now yields to an identifiable one that fits.
* **The new candidate is c7r** (c7q + split fix + adequacy rule). It is
  expected to answer 118/150 = 0.787 on U3, so the honest ceiling is
  about 0.79.
* **c7r tier 1 is done (2026-11-07).**
  * U3 118/150 = 0.787, with no losses.
  * U3 median RMSE 7.83e-3, a composition effect: the paired ratio is
    1.000.
  * S3 and M3 are identical to c7q2.
* **Next steps.**
  * Tier 2 of c7r: **done**, identical to c7q2. All gates pass, ST3 36/60
    (p = 0.021).
  * Tier 3: **done**. dev-A 44/50 vs 33 (p = 0.0017); dev-B 39/50 vs 25
    (p = 0.0003).
  * E7 amendment: **adopted by the author** (superiority over the baseline,
    `DEVIATIONS.md` 2026-11-07). c7r passes it on U3 (118 vs 107,
    p = 0.0005).
  * **Remaining, each only with the author's yes:**
    * generalise `scripts/test3/{bind,analyse}.py` to `--test test-4`, with
      E7 through `coverage_endpoint(..., superiority=True)`;
    * rebuild c7r on the evaluation machine;
    * bind the binary and analysis hashes, push, and open.

### Result 2026-11-07: test 4 opened, candidate adopted

Opened once (13:04–15:57 UTC). Every primary gate passes, so c7r
(`79d228d6…`, commit `f848220`) becomes the paper's engine (§7).
* E1: 156 vs 141 of 200.
* E2: 43 vs 27 of 60, p = 0.0008.
* E3: 59/65, lower bound 0.813.
* E4: 2/78.
* E5: 41/52 detected, 10/278 false.
* E6: 146/150, RMSE 5.66e-3.
* E7: 114 vs 104 of 150, p = 0.001, RMSE 6.11e-3. It fails the gate as
  frozen (0.76 < 0.90).
* E8: 51/52 flagged, 0/278 false.

The full table is in `paper/protocols/test-4/DEVELOPMENT.md`, "The
opening".

**What remains:**
* re-run the paper's evaluation with the adopted engine. **Running since
  2026-11-07 17:20 UTC.**
  * Mirror `~/github/eis-infer-c7r-eval`, built by `setup_mirror.py` with
    `--binary .../eis-candidate-test4` (`79d228d6…`).
  * Driver: `run_all.sh`, the final-eval driver with the mirror path
    changed: `run_queues.sh`, then `run_queue5.sh`, both under
    `guarded_queue.sh`.
  * Since 17:57 UTC it runs with `EIS_GUARD_CPU_PCT=2800` and
    `RAYON_NUM_THREADS=10`, about 97 % CPU. Results do not depend on the
    thread count: the reports are byte-identical with this binary at 1, 4,
    8 and 14 threads.
  * Logs: `logs/queues.log` and `logs/run_all.log`. `logs/run_all.done`
    marks the end.
  * It is resumable: re-running `run_all.sh` skips finished outputs.
  * The baseline run took about 8 h. The adopted engine is about 5× slower.
  * When it ends, import with `scripts/campaigns_v03/import_evidence.py
    --mirror ~/github/eis-infer-c7r-eval --check`, then `--write`, then
    run the `DERIVED` scripts.
* The manuscript is a snapshot of the adopted engine only. It has no
  development history, and its negative results are the current engine's
  own.
* update the engine hash and every number in the manuscript;
* write tests 3 and 4 into the manuscript (§2.8, §3.8, Limitations), with
  the E7 amendment disclosed;
* regenerate the PDFs and `submission/`.

**Status 2026-11-09.**
* The re-run finished with no failed step. The evidence is imported
  (`4190ace`), and the registry, tables and figures are rebuilt (`b7054a1`).
* The manuscript is rewritten as a snapshot of the adopted engine
  (`46f4111`).
  * Test 4 is "the sealed test". The baseline is "the comparator, the
    engine's preceding release".
  * E7 is reported under both gates, and the deviation is disclosed.
  * Tests 1–3 and the earlier prospective samples are not in the paper.
    They stay in `paper/protocols/`, and the Data availability statement
    points there.
* `state_analysis.py` now reads the engine's stored states, and
  `linkk_scope.py` includes the drift test (`92f0a06`).
* The harmonised AutoEIS track was re-run on the adopted engine's reports
  (`harmonized.py --pipeline pipeline_v03 --per-family 21 --tag
  harmonized_c7r`, 147 spectra). Result: top-1 agreement 52, truth 28
  (engine) against 59 (AutoEIS); the AICc rescore reproduces the engine
  column on 147 of 147. It is now imported like every other source
  (`import_evidence.py` `COPIES`).
* Every PDF is rebuilt. Nothing of the manuscript step is left.

## 2. Experiments, in priority order

Change one thing at a time, and give every build a new tag (`eis-c7f`,
`eis-c7g`, …).

### P1 — c7f: c7e without `n_eff` (expected to fix the E7 RMSE)

Rationale: c7 (no `n_eff`) gave U3 121/150 at 7.21e-3, M3 148 at 5.30e-3,
ST3 35/60 (p = 0.032), and E1 141 vs 138 with lower bound −0.037, which
passes. What is unknown is E3/E4 with the c7e rule on top.
* **Implementation.** Add a switch that keeps `effective_fraction = 1.0` in
  `analyze_pass`. Add it as a config/CLI option (`--no-effective-sample`)
  rather than a code fork, so both engines stay buildable from one commit.
* **Run tier 1**, then ST3.
* **Keep it if** E1 stays above −0.05, E3 ≥ 20 with lower bound ≥ 0.80,
  E4 ≤ 0.10, and ST3 p < 0.05.

### P2 — milder `n_eff`, only if P1 loses E1 or E3

Try them in this order, each against c7e:
1. floor 0.5 instead of 0.2 (`EFFECTIVE_FRACTION_FLOOR`, `crates/eis-fit/src/kk/mod.rs`);
2. `n_eff` only when Lin-KK flags correlation (`residual_runs_z < −1.96`);
3. `n_eff` only in the penalty term, not in the likelihood term.

**Keep a variant if** U3 RMSE ≤ 8.9e-3 and E1 ≥ 150.

### P3 — E7 coverage (U3 answered 113/150)

c7e leaves 37 U3 runs unanswered. Their causes:

| cause | runs | lead |
| --- | ---: | --- |
| Lin-KK / QC failure | 13 | Check whether the failures are real (nasa-pcoe mixed-sign spectra, outliers) or come from the band limits. Accept only fixes that are physically justified. |
| train subset insufficient / split | 8 | For short spectra, fall back to an unsplit analysis instead of rejecting. The engine error "a frequency split needs at least 10 points" (tissue-bioimpedance) is fixed (2026-11-06): the run now ends `Rejected` with `train_too_few_points`. |
| non-identifiable best candidate / poor fit | ~15 | Check whether a simpler identifiable circuit inside the support window could answer. This is a policy question: discuss with the author first. |

By bank: nasa-pcoe 13, buchicchio 5, and 2–3 each in seven other banks.
* Reaching 0.90 needs **at least 22 more answered runs**, without losing
  E6/E7 RMSE or E3/E4. That is unlikely to be honest.
* Measure each fix on U3 *and* M3, and against S3 (E3/E4 must not move).

### P4 — validation of the chosen candidate

* **Tier 2:** V1 and V2 (the 0.10 threshold of c7e was chosen on S3; this is
  its independent check), and ST3.
* **Tier 3:** dev-A and dev-B (E2 on other spectra), if time allows.

## 3. The decision the author must take before the opening

Under the pre-registered rule, every gate must pass. If E7 coverage stays
below 0.90, the options are:
1. **Open test 4 as registered.** The expected result is "not adopted"
   (E7), as in test 3. Report it as a negative result, with the gains on
   E1, E2, E3, E4 and E5.
2. **Amend the E7 gate before the opening.** For example, keep only the two
   non-inferiority conditions. Record it in `paper/protocols/test-4/DEVIATIONS.md`
   with the reason, before anyone runs an engine on the sealed sample. The
   change is visible and weakens the test, because the gate was set before
   these development results were known.
3. **Keep developing** until E7 passes honestly.

Recommendation: do not change any gate silently. If option 2 is chosen, it
must be a deliberate, dated, pushed amendment, made before the binding.

## 4. Working rules (unchanged)

* **Never run an engine on test-4 sealed data:**
  * `paper/manifests/test-4/synthetic/`;
  * unopened spectra of `soec-graz-stack` and `metsupercap-edlc`;
  * the sampled U spectra in `paper/manifests/test-4-manifest.json`.
* **Nested test workflow.** One small change, then tier 1 (S3, M3, U3), then
  tier 2 (V1, V2, ST3), then tier 3 (dev-A, dev-B). Revert on a significant
  regression.
* **Log every experiment** in `DEVELOPMENT.md`, kept or rejected, with its
  numbers. Copy its scorecards into `development/scorecards/<tag>/`.
* **Before long runs**, check `df -h /`; `target/debug` can be deleted.
* **Binding and opening** follow `paper/protocols/test-4/development/HANDOFF_TEST4.md` §2.5. Push only with
  the author's yes.
* **No co-author trailers** or assistant configuration in the repository.

---

<a id="doc-165"></a>
### 165. `paper/protocols/test-4/development/HANDOFF_TEST4.md`

**Path:** `paper/protocols/test-4/development/HANDOFF_TEST4.md`  
**Size:** 7706 bytes · **Lines:** 156 · **SHA-256:** `af055ce34b60e588a583527ab907fb56d9bf4e3b503bdbdd258cf5cbc17fc9b0`

# Handoff — engine revision for sealed test 4

How to continue the test-4 engine revision on another machine.

Read first:
* `paper/protocols/test-4/PROTOCOL.md`: the pre-registered test. It has the
  same gates as test 3.
* `paper/protocols/test-4/DEVELOPMENT.md`: every change tried, with its
  results, and what is kept, rejected and open.
* `docs/HANDOFF_ENGINE_REVISION.md`: setup details from test 3. They still
  apply.

## 1. Where things stand (2026-11-06)

* **Test 3** was opened on 2026-11-05. Candidate c5 was not adopted. The paper
  write-up of test 3 is postponed by the author.
* **Test 4, phase 1** (frozen sample) is done and pushed (`0ec9d06`).
* **Phase 2** (bind the candidate, then open once) is pending.
* **The current candidate is c7e**, the working tree at the commit that adds
  this file. It contains:
  * c6a: sweep-drift flag (E5);
  * c6b: `NoiseCorrelated` state;
  * c7: the LM step in scaled coordinates (E2);
  * c7b: effective sample size `n_eff` in AICc (E1);
  * c7e: nested extensions of a determined primary are not competitors
    (E3, E4);
  * the option `--consensus-passes` (S5), default 1, which is off.

### Development scorecard of c7e against the baseline (`24fb7709…`)

| gate | value | passes |
| --- | --- | --- |
| E1 Top-1 truth, S3 | 159 vs 138 of 200 (+29/−8) | yes |
| E2 seed stability, ST3 | 37 vs 26 of 60, p = 0.013 (measured on c7b, the same fits) | yes; confirm on c7e |
| E3 `Resolved` precision | 54/59, Wilson lower bound 0.816 | yes |
| E4 out-of-library `Resolved` | 3/78 = 0.038 | yes |
| E5 drift detection | 38/52 = 0.73 | yes |
| E6 new banks (M3) | 145/150 = 0.967, RMSE 5.86e-3 | yes |
| E7 unseen spectra (U3) | 113/150 = 0.753, RMSE 9.16e-3 | **no** (coverage and RMSE) |
| E8 noise-free | 51/52 | yes |

**Known weak point: E7 on U3.**
* With `n_eff` (c7b), U3 coverage is 113/150 and the median held-out RMSE is
  9.16e-3, above the 8.9e-3 gate.
* Without it (c7), they are 121/150 and 7.21e-3.
* The coverage gate of 0.90 looks out of reach with honest means: too few
  points, nasa-pcoe QC, split density.

**Update 2026-11-06 (second machine).** P1 and P2.1/P2.2 are implemented as
flags and measured on S3 only (`paper/protocols/test-4/development/GUIDELINES_TEST4.md`, "Update"). The
binary of c7e-r, c7f-r, c7g and c7h has SHA-256 `71e21151…` (built from
`ab409d3`; rebuild from the current commit and use new tags); c7e-r
reproduces c7e exactly. M3, U3 and ST3 wait for the mirror data. On the machine
that holds the mirror, run `scripts/test4/run_p2.sh`. The V1/V2 draws are in
`paper/protocols/test-4/development/draws/` (the script warns if an older
`$EIS_DEV_WORK/s3val*` copy differs from them).

**Update 2026-11-06, end of the second-machine session.** Read
`paper/protocols/test-4/development/ENGINE_STRATEGY.md` first: the `n_eff` diagnosis changed. The leading
variant is c7q (`--nominal-small-sample`, QAICc), which keeps S3 E1 at 158.
Its U3/M3 result decides. On the mirror machine run
`scripts/test4/run_p2.sh` (c7e2 and c7q2 first, then c7f2, c7g2, c7h2).

## 2. Next steps, in order

1. **Follow `paper/protocols/test-4/development/GUIDELINES_TEST4.md`.** It gives the experiment order and
   the keep/reject rules. Tier 1 of c7e finished. All runs were stopped at
   handoff.
2. **Tune `n_eff` for real data.** Make one change at a time and run tier 1
   each time. Try:
   * a floor of 0.5 (`EFFECTIVE_FRACTION_FLOOR` in `crates/eis-fit/src/kk/mod.rs`);
   * `n_eff` only when Lin-KK flags correlation (`residual_runs_z < −1.96`);
   * `n_eff` only in the penalty term.

   Keep a variant only if E1 stays ≥ 150 and U3 RMSE drops below 8.9e-3.
3. **Tier 2 on the chosen candidate.** Run V1, V2 and ST3. V1 and V2 check
   the 0.10 precision threshold of c7e, which was chosen on S3. ST3 checks E2.
4. **Tier 3.** Run dev-A and dev-B, if time allows.
5. **Commit, bind, open.**
   * Generalise `scripts/test3/bind.py` and `analyse.py` with `--test test-4`.
   * Bind the candidate's SHA-256 in its own commit and push it.
   * Then open test 4 once on the evaluation machine.

   The author must say yes before the push and before the opening.

## 3. Rules that must not be broken

* **Never run any engine** on test-4 sealed data:
  * the synthetic draw `paper/manifests/test-4/synthetic/`;
  * any not-yet-opened spectrum of `soec-graz-stack` or `metsupercap-edlc`;
  * the sampled U spectra in `paper/manifests/test-4-manifest.json`.

  Format checks only. `scripts/test3/dev_stability.py` refuses them.
* **Test 3 is opened**, so its data (S3, M3, U3, ST3) is development data.
* **Keep the nested test workflow.** Make one small change, run tier 1, then
  tier 2. Revert on a significant regression. Record every result in
  `DEVELOPMENT.md`, under "Rejected" too.
* **No co-author trailers or assistant configuration in the repository.**

## 4. Set up the new machine

```bash
git clone https://github.com/jigonzalez930209/eis-infer.git eis-infer-paper
cd eis-infer-paper
scripts/setup_envs.sh
cargo build --release -p eis-pipeline --bin eis
cargo test --workspace            # all green at handoff
export EIS_MIRROR=~/github/eis-infer-final-eval
export EIS_DEV_WORK=~/eis-dev-work
mkdir -p $EIS_DEV_WORK && cp target/release/eis $EIS_DEV_WORK/eis-c7e
```

### What the scorecard needs, and how to get it

None of it is in git, because it is large. Copy it from the old machine
(`rsync -a`) or rebuild it.

| path | size | content | rebuild |
| --- | ---: | --- | --- |
| `$EIS_MIRROR/benchmarks/<bank>/` | part of the mirror | measured spectra of M3/U3 | `HANDOFF_ENGINE_REVISION.md` §3 |
| `$EIS_MIRROR/paper-evaluation/test-3/` | 2.1 GB | test-3 outputs of c5 and the baseline: the S3/M3/U3/ST3 references | copy only, since it is the opened evidence |
| `paper/protocols/test-4/development/draws/V1`, `V2` (in git) | 1 MB | V1/V2 draws | `.venv/autoeis/bin/python -I scripts/test3/synthetic.py --draw validation --out $EIS_DEV_WORK/s3val`; V2: the same with `--seed 772201944 --out $EIS_DEV_WORK/s3val2` |
| `$EIS_DEV_WORK/synthetic/seed-*/{c5,baseline}` | 1 GB | V1/V2 reference runs | `scripts/test3/runs.py dev-synthetic …` (see `HANDOFF_ENGINE_REVISION.md` §4) |
| `$EIS_DEV_WORK/{c5,baseline}-{A,B}` | — | dev-A/dev-B reference runs | `scripts/test3/dev_stability.py run …` |
| `$EIS_DEV_WORK/eis-baseline` | 10 MB | paper engine | build `10bb29f` in a worktree (`HANDOFF_ENGINE_REVISION.md` §3); the frozen `24fb7709…` lives on the evaluation machine |

Then link the references once:

```bash
python3 scripts/test4/score.py import
```

To compare candidates without re-running them, the stored scorecards are in
`paper/protocols/test-4/development/scorecards/<engine>/compare-<ref>.json`,
with each binary's SHA-256 in `meta.json`.

### Run times on 28 threads (after c7, about 5× slower than c5)

* Tier 1 (S3 + M3 + U3): about 50 min.
* ST3 (60 × 11 seeds): about 35 min per engine.
* Run two engines in parallel with `--workers 14` each.

## 5. Pitfalls met in this phase

* **The disk filled up during a run** (exit 120, half-written JSON).
  * `target/debug` grows to about 25 GB and is safe to delete.
  * Check `df -h /` before long runs.
  * After a crash, delete the runs whose `final_report.json` or `report.json`
    is not valid JSON, and the empty `meta.json`. Then re-run; finished runs
    are skipped.
* **`score.py run` refuses a name already used with another binary.** Use a
  new tag for every build.
* **Before acting on a hypothesis about the engine, verify it in the data.**
  * The out-of-library `Resolved` runs of c7d looked like a lack-of-fit
    problem. They were not.
  * Only the parameter precision of the primary separates them.

---

<a id="doc-166"></a>
### 166. `paper/protocols/test-5/DEVIATIONS.md`

**Path:** `paper/protocols/test-5/DEVIATIONS.md`  
**Size:** 1523 bytes · **Lines:** 31 · **SHA-256:** `0402a16fe4e2d4cb923de9ee840b632ac7ded43924676b4afc1f4fb79c07fbf0`

# Sealed test 5 — deviations

Departures from `PROTOCOL.md`, recorded before the opening or as soon as they
are found (protocol §9). Each entry gives its date, a description and its
effect on the endpoints.

## 2026-11-09 — import of D3 (before the binding)

The diode log (doi:10.34808/qsv8-v072) holds 346 readings at 26
frequencies, with up to 29 repeated readings per frequency and readings at
5 mHz and 1 MHz, outside the 10 mHz – 100 kHz range that the dataset page
documents. §3 imports spectra "without re-gridding or smoothing". For D3 the
repeated readings at each frequency are averaged as complex numbers, and the
two out-of-range frequencies are left out, giving one spectrum of 22 points.
The impedance is taken from the `|Zx|` and `ph` columns, because the `ReZ`
column of the log has the opposite sign (at 1 kHz, |Zx| = 1 016 Ω at
ph = 350.9° gives 1 003 − j160 Ω, as expected for 1 kΩ in series with 1 µF,
while `ReZ` reads −1 003 Ω).

**Effect:** none on the gates; D3 enters no gate (§3). The D3 endpoints are
read with this transformation.

## 2026-11-09 — licences of D2 and D3 (before the binding)

The two HIADAC datasets of D2 and the D3 dataset are published under CC BY-NC
4.0; the pulse-excitation dataset of D2 under CC BY 4.0. The imported banks
keep the attribution and the licence of every source file in their
`manifest.json`. The HIADAC pages state no component values, so, as §3
provides, those two spectra test the topology only.

**Effect:** none on the endpoints.

---

<a id="doc-167"></a>
### 167. `paper/protocols/test-5/PROTOCOL.md`

**Path:** `paper/protocols/test-5/PROTOCOL.md`  
**Size:** 8398 bytes · **Lines:** 173 · **SHA-256:** `f9fb62df2c1f86659882ac8355646da4afbe80983ab22bf8a7274a5033826fba`

# Sealed test 5 — physical circuits of known topology

**Status:** frozen before any engine run on the spectra below. Its SHA-256 is
recorded in `paper/manifests/test-5-manifest.json`. A change of this file
after the freeze invalidates the test.

## 1. Purpose

Every earlier test measures the engine on synthetic spectra, whose topology is
known because the engine's own element equations generated them, or on
measured spectra, whose label is a published choice. Neither validates the
engine against a physical object. Test 5 runs the released engine on public
measurements of electrical networks built from discrete components, whose
topology is known by construction and whose noise, drift and wiring
parasitics are those of a real instrument.

The test is small and is reported as such. It covers resistor–capacitor
networks only; it does not test distributed elements (CPE, Warburg,
Gerischer), which no public dummy-cell measurement found for this test
contains.

## 2. Engine

The released engine of the paper: repository commit `f848220`, binary
SHA-256 `79d228d68ff0842d0941347587d1e7aafb83fd7e34c84354ad59d53de5b10ec5`.
No other engine is run. The engine cannot have been tuned on these spectra:
its source was fixed, and its binary bound to test 4, before the spectra were
obtained.

## 3. Sample

Each population is one public dataset. The spectra are imported, without
re-gridding or smoothing, into banks in `datasets/banks/` with the format of
the other banks (`frequency_hz,z_re,z_im`, $Z = Z' + jZ''$).

### D1 — Randles dummy cell (8 spectra)

Gonzalez, Toledo and Miranda, *Data and code for: Counter-Electrode
Dependence of the Working-Electrode Capacitance in Three-Electrode TiO2 + rGO
Cells*, Zenodo, doi:10.5281/zenodo.22178264, version 1.0.0, CC BY 4.0. Source
archive SHA-256
`fe1696549bf7a28c8747260afccbb9ace0fda4a880752b90c46e41b707909eb7`.

* **Spectra:** the eight exports of `data/Main_Fig4/` (60 points each,
  100 kHz to 0.1 Hz), the dummy-cell and potentiostat validation set of that
  work. The four `+ dummy on CE` exports of other directories combine a
  dummy with an electrochemical cell and are excluded.
* **Constructed topology:** `R0-p(R1,C1)`, with nominal values R0 = 100 Ω,
  R1 = 1 kΩ and C1 = 1 µF, as stated in the source's documentation.
* **Import:** $z_\mathrm{im} = -(-Z'')$ from the exported columns
  `Frequency (Hz)`, `Z' (Ω)` and `-Z'' (Ω)`.

### D2 — Beaunier coating model (up to 3 spectra)

G. Lentka, Gdańsk University of Technology, Bridge of Knowledge open research
data:
* doi:10.34808/4gns-yv68, *Impedance spectra of RC model as a result of
  testing pulse excitation measurement method*;
* doi:10.34808/zy3k-k339 and doi:10.34808/6vsq-ge59, *Testing HIADAC high
  impedance analyzer in Trento University laboratory on Baunier's RC model
  using 2 / 3 wire probe* (1 mHz to 100 kHz).

* **Constructed topology:** the Beaunier model of a coating,
  `p(C1,R1-p(R2,C2))`: the coating capacitance in parallel with the pore
  resistance in series with the double layer and charge-transfer pair. For
  doi:10.34808/4gns-yv68 the source states Cc = 314.6 pF, Rp = 9.935 GΩ,
  Cdl = 2.22 nF and Rct = 4.969 GΩ. For the two HIADAC datasets the nominal
  values are those stated on the dataset pages, if any; otherwise only the
  topology is tested.
* **Import:** one spectrum per published impedance spectrum. The parser and
  the source files' SHA-256 are bound before the opening (§7). A dataset that
  cannot be obtained, or holds no impedance spectrum, is dropped and recorded
  as a deviation; D2 is then reported with the spectra that remain.

### D3 — RC model with a silicon diode at 0 V (secondary, at most 1 spectrum)

G. Lentka, doi:10.34808/qsv8-v072. A diode is not a linear element, and its
small-signal equivalent at 0 V is itself a circuit. D3 is included only if
the dataset page gives the network unambiguously; its topology is then
transcribed, with the diode as a resistor in parallel with a capacitor, and
bound before the opening. D3 enters no gate.

## 4. Data governance

Before the freeze, the D1 files were opened for format checks and summary
values (row count, frequency range, range of $Z'$, frequency of the largest
$-Z''$); no engine was run on them and no fit was made. The D2 and D3 files
were not obtained before the freeze. Until the opening, no engine is run on
any spectrum of the test.

## 5. Run configuration

* Every spectrum is run with 11 seeds (42 and 1–10), full mode, 1 024 starts,
  report artefacts, **no split**: the configuration of the stability runs of
  test 4 (`scripts/test3/runs.py`, `STABILITY_ARGS`). A physical-validation
  question is about the report a user receives, which fits every point.
* The run with seed 42 is the **primary run** of each spectrum.
* No other flag is set.

## 6. Endpoints and gates

Definitions:
* **Topology match:** canonical equality with the constructed topology
  (`scripts/evaluation/reports.canonical`, which drops a leading series
  resistance, as in every earlier test).
* **`Resolved`, answered, noise-free flag:** as in test 4
  (`scripts/test3/endpoints.py`).
* Counts are reported with Wilson 95 % intervals; the sample is too small for
  any interval to be informative, and none is gated.

Primary endpoints, on D1 and D2 (primary runs):

| id | endpoint | gate |
| --- | --- | --- |
| P1 | Top-1 topology match | at least 75 % of the spectra of D1 and D2 pooled |
| P2 | constructed topology in the raw Top-5 | every spectrum of D1 and D2 |
| P3 | false certainty: a `Resolved` run whose Top-1 does not match | none |
| P4 | noise-free flag on a physical measurement | none |

The test **passes** when P1–P4 all pass.

Why these gates: P1 asks whether the engine names the network that was built;
75 % allows one miss in four on a sample this small. P2 asks whether the
constructed network is at least in the reported model set. P3 checks that the
single-circuit verdict is never issued for a wrong network. P4 checks that a
real measurement is not taken for a model-generated curve.

Secondary endpoints, reported with no gate, per population and pooled:
* the validity state of every primary run;
* for each run whose Top-1 matches, the relative error of every fitted
  parameter against its nominal value, read against the usual tolerance
  classes of discrete parts (resistors ±5 %, capacitors ±20 %); the actual
  tolerances of the parts are not published;
* the identifiability state of every parameter of the Top-1;
* the Lin-KK status and residual, the relative RMSE of the Top-1, and the
  presence of a series inductance or other wiring element in the Top-1;
* the Top-1 topology match after removing top-level series inductances,
  which a real measurement can justify through its leads (P1 itself counts
  such a Top-1 as a miss);
* canonical Top-1 stability across the 11 seeds, and the raw Top-5 Jaccard;
* D3, if included: Top-1 and Top-5 topology match;
* run time.

## 7. Seal

1. **Freeze (this commit):** this protocol, the analysis code
   (`scripts/test5/physical.py` with `scripts/test3/endpoints.py`,
   `scripts/test3/runs.py` and `scripts/evaluation/reports.py`) and the D1
   source hash are recorded in the manifest and pushed.
2. **Bind:** the D2 and D3 sources are obtained, imported by
   `scripts/test5/import_sources.py`, and the SHA-256 of every source file,
   every imported bank file, the importer and the engine binary are written
   into the manifest by `scripts/test5/physical.py bind`, in a separate
   pushed commit. No engine runs before this commit.
3. **Open:** `scripts/test5/physical.py open` refuses to run unless every
   bound hash still matches, runs the engine once, writes
   `paper/evidence/test-5/` and records the opening in
   `paper/manifests/test-5-opened.json`.

## 8. Decision and reporting commitments

* The outcome is reported in the paper whether the test passes or fails, with
  every primary and secondary endpoint.
* The test changes no engine and adopts nothing; it is a validation of the
  released engine.
* After the opening, no endpoint, population, gate or analysis is added,
  removed or redefined. The test is opened once.

## 9. Deviations

Any departure from this protocol is recorded in
`paper/protocols/test-5/DEVIATIONS.md` before the opening, or as soon as it is
found, with its date, a description and its effect on the endpoints.

---

<a id="doc-168"></a>
### 168. `paper/submission/author_contributions.md`

**Path:** `paper/submission/author_contributions.md`  
**Size:** 2022 bytes · **Lines:** 49 · **SHA-256:** `82793cf90bad1d3656dc0b1f098869165c0a8a4124c0e2a6b80afa33b9e6c5eb`

# Author statement

**Manuscript:** Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance spectra.

## Authors and affiliations

| # | author | affiliation | role |
| --- | --- | --- | --- |
| 1 | José Iván González Jorge | 1, 2 | first and corresponding author (jigonzalez@docente.ffyb.uba.ar) |
| 2 | Romina Carballo, PhD | 1, 2 | |
| 3 | María Celina Bonetto | 1, 2 | |
| 4 | Santiago Sobral | 2 | |
| 5 | Eduardo Mayo Yanes | none listed, at the author's request | |

Eduardo Mayo Yanes is listed without an affiliation at his request.

1. Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina.
2. Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina.

## Contributions (CRediT taxonomy)

**José Iván González Jorge** — conceptualization, methodology, software, formal
analysis, data curation, writing (original draft), writing (review and
editing), visualization, project administration.

**Romina Carballo** — *to be stated by the author before submission.*

**María Celina Bonetto** — *to be stated by the author before submission.*

**Santiago Sobral** — *to be stated by the author before submission.*

**Eduardo Mayo Yanes** — *to be stated by the author before submission.*

## Declaration

All authors have read and approved the submitted manuscript, agree with its
submission to the *Journal of The Electrochemical Society* and with the order
of authors above, and accept responsibility for the parts of the work they
contributed to. The manuscript is original, has not been published and is not
under consideration elsewhere. Every person who meets the authorship criteria
is listed; no one who meets them has been left out.

José Iván González Jorge (corresponding author), on behalf of all authors.

## Open before submission

- CRediT roles of the four co-authors, each confirmed by its author.
- ORCID of every author.

---

<a id="doc-169"></a>
### 169. `paper/submission/checklist.md`

**Path:** `paper/submission/checklist.md`  
**Size:** 2404 bytes · **Lines:** 46 · **SHA-256:** `77f7923b0e8d6df9913a4e4671ce67558988fd7427779649dc4aa077f066ffee`

# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/final/` (SVG, PDF, PNG)
- [x] `paper/tables/final/` (12 tables)
- [x] `paper/submission/cover_letter.md` and `cover_letter.pdf` (`make paper`)
- [x] `paper/submission/highlights.md`
- [x] `paper/submission/graphical_abstract.md`
- [x] `paper/submission/author_contributions.md` (author statement: authors, affiliations, CRediT, declaration)
- [x] `paper/submission/code_availability.md`
- [x] `paper/submission/data_availability.md`
- [x] `paper/submission/conflict_of_interest.md`
- [x] Eduardo Mayo Yanes is listed without an affiliation, at his request.
- [ ] **Blocking:** CRediT roles of the four co-authors, confirmed by each author
- [ ] ORCID of every author (none invented)
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required (JES/ECS template)

## Preflight

- [x] Headline tokens and registry entries resolve to `paper/results_registry.json`; tables read the frozen evidence.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 45 positive / 9 inconclusive / 26 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS described as executed, not blocked.
- [x] Identifiability reported per parameter and per topology; the local covariance warning is a screen, not a structural test.
- [x] Five authors, two affiliations, corresponding author and acknowledgments (UBA, CONICET) added; the PDF metadata name the corresponding author.
- [x] Numeric reference system and dataset citations added; [x] DOIs checked against doi.org, Crossref and DataCite on 2026-11-10 (two wrong DOIs corrected, four added).
- [x] Single normalized dataset DOI inserted in the manuscript, data availability, datasets README and CITATION.cff.
- [ ] Optional: ask Zenodo support to remove the seven superseded sector records (`corpus/legacy/DELETION-REQUEST.md`).
- [ ] Figures inspected at final resolution.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- External review and reproduction.
- Expert panel.

---

<a id="doc-170"></a>
### 170. `paper/submission/code_availability.md`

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

<a id="doc-171"></a>
### 171. `paper/submission/conflict_of_interest.md`

**Path:** `paper/submission/conflict_of_interest.md`  
**Size:** 139 bytes · **Lines:** 4 · **SHA-256:** `064006ef0d9efcf760b9e55d9ab7ba0c8e8581f347229a3bbfd564ee15a33daa`

# Conflict of interest

The authors declare no competing financial interest or personal relationship
that could have influenced this work.

---

<a id="doc-172"></a>
### 172. `paper/submission/cover_letter.md`

**Path:** `paper/submission/cover_letter.md`  
**Size:** 4974 bytes · **Lines:** 90 · **SHA-256:** `03261193262a0d9db0c9bdd44cb527f4fd519e758b3de68666bd94079543484d`

# Cover letter

Buenos Aires, 10 November 2026

The Editor\
*Journal of The Electrochemical Society*

Dear Editor,

Please consider the enclosed manuscript, **“Topological instability and
disagreement and parameter identifiability in automated equivalent-circuit
analysis of impedance spectra”**, for publication in the *Journal of The
Electrochemical Society*.

Equivalent circuits are how most electrochemists turn an impedance spectrum into
a physical interpretation, and the circuit is usually reported as if it were
unique. This manuscript asks whether that report is justified. Its subject is
electrochemical inference from EIS data, not a software release: the software is
the instrument used to measure how stable, predictive and identifiable a
circuit-based interpretation really is.

The answer is that a single circuit reported without its competing models and
validity evidence is not an auditable inference. Measured with one engine (more
than a thousand starts per candidate, an effective AICc ranking adjusted for
correlated residuals, DRT-derived and neighbouring candidates), the evidence
supports five propositions:

1. The selected circuit is far more stable than the competing set: it was the same
   in all 20 seeds for 79 of 100 battery spectra, the five-model set only for 53,
   and the contrast holds in every sample evaluated.
2. Candidate discovery dominates the observed instability: almost every change
   between seeds came from candidates that one seed found and another did not.
3. A stable topology is not an identifiable one: stable selections often had
   parameters that the data did not determine.
4. Predictive disagreement between competing circuits is a divergence between
   hypotheses, related to but not a measure of predictive error.
5. Abstention is part of the inference: on labelled synthetic spectra the
   single-circuit verdict recovered the generating topology in 59 of the 65 cases
   where it was issued, but measured spectra rarely support one circuit.

We therefore propose that automated EIS analysis report the competing circuits,
their stability across starts, their disagreement on held-out frequencies and the
identifiability of their parameters, with a reason for every abstention.

We report the limits as results. The engine was judged in a sealed test whose
protocol, sample, gates and analysis code were committed to the public repository
before the engine was built, and which was opened once. Its measured parts come
from banks already known in development, so it is a within-domain test. All decision
gates passed, with one gate amended before the opening; under the original absolute
coverage gate the test fails, and we say so: a model-set report was issued for
76 % of the unseen spectra of the banks used in development, below a 90 % target,
and most of the rest were abstentions with a stated reason. A second sealed test,
a prospective negative stress test rather than a performance validation, ran the
released engine on 12 public measurements of dummy cells built from discrete parts,
and it failed: the engine preferred larger circuits that contain the built elements
plus small high-frequency structure, consistent with the leads and the instrument,
and certified none of them. An exploratory re-evaluation, reported as a hypothesis
for a future prospective test, indicates that the error model and, on two spectra,
candidate availability contribute to that departure. The manuscript also states that
about two fifths of the development spectra are synthetic or noise-free, that every
partition other than the sealed test was available during development, and that the
report offers no calibrated interval, universal abstention threshold or calibrated
topology probability.

The code, the exact evaluated spectra, the results registry and the reproduction
capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`,
and every spectrum is archived in a normalised Zenodo corpus
(doi:10.5281/zenodo.23835930).

In submitting this manuscript we confirm that:

- it is original, has not been published and is not under consideration
  elsewhere;
- all five authors have read and approved it and agree with its submission
  and with the order of authors;
- the authors declare no competing financial interest or personal
  relationship that could have influenced the work;
- the data, the code and the protocols needed to check every reported number
  are openly available, as stated in the manuscript.

Thank you for considering our work.

Yours sincerely,

José Iván González Jorge\
Corresponding author, on behalf of José Iván González Jorge, Romina Carballo,
María Celina Bonetto, Santiago Sobral and Eduardo Mayo Yanes\
Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina\
Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina\
jigonzalez@docente.ffyb.uba.ar

---

<a id="doc-173"></a>
### 173. `paper/submission/data_availability.md`

**Path:** `paper/submission/data_availability.md`  
**Size:** 1432 bytes · **Lines:** 26 · **SHA-256:** `07d1b0a34dda60dbc24182d900128497f846f98cd9fb8786ec9f9561d6bedcec`

# Data availability

The evaluation uses public EIS banks; the original instrument archives remain
under their source licences. The exact normalized spectra, labels and source
manifests used by the engine are in `datasets/`; the source identifiers and
licence notes are in `datasets/README.md` and `docs/DATA.md`. The frozen dataset
manifests, the sealed-test protocol, binding and opening records, the campaign
summaries and the final tables are in `paper/protocols/`, `paper/manifests/`,
`paper/evidence/` and `paper/tables/final/`. The canonical numeric record is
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

<a id="doc-174"></a>
### 174. `paper/submission/graphical_abstract.md`

**Path:** `paper/submission/graphical_abstract.md`  
**Size:** 1697 bytes · **Lines:** 31 · **SHA-256:** `35efdd97f72278476cdaabb00b2f6f124ba68bc6cf607a2b0b9793068c210275`

# Graphical abstract

A three-panel figure.

**Left — the input.** A measured Nyquist and Bode spectrum on a neutral
background. The caption says: *one spectrum, several circuits that fit it*.

**Centre — three separate axes: topological instability, predictive disagreement, parameter identifiability.** A Top-5 candidate table with the
AICc order, and three labelled strips beneath it:

- *Topological* — seed stability of the selected circuit: Top-1 stable on
  79/100 spectra and raw Top-5 stable on 53/100 over 20 seeds.
- *Predictive* — the raw Top-5 disagreement on held-out frequencies, drawn as a
  band around the measured spectrum (a spread, not a calibrated interval).
- *Parametric* — per-parameter states over the Top-5 (within-model stable 3 066,
  topology-dependent 2 070, bound-limited 432, not identifiable 871).

A side branch labelled *reference fitted outside the ranking* points to a
separate comparison box. The caption says: *what the report separates, and why
a single circuit hides it*.

**Right — the decision contract.** The validity states (`DataInvalid`,
`TrainSubsetInsufficient`, `LibraryInsufficient`, `ParametersNotIdentifiable`,
`TopologyDependent`, `PredictivelyEquivalent`, `NoiseCorrelated`, `Resolved`) with a
reason code on every issued report, and the sealed-test results: `Resolved`
matching the generating topology in 59/65 synthetic spectra, and a model-set report issued for
97.3 % (146/150) and 76.0 % (114/150) of the unseen measured spectra. Under it,
the sentence: *reproducible is not unique*.

The visual message is that topology, prediction and parameters are different
questions, not a leaderboard. No other software logo appears.

---

<a id="doc-175"></a>
### 175. `paper/submission/highlights.md`

**Path:** `paper/submission/highlights.md`  
**Size:** 927 bytes · **Lines:** 9 · **SHA-256:** `50d2ccdd13d01aa449713de0428a29b6cb6ed3468193eaed03c70815a1090b71`

# Highlights

- Reports a Top-5 model set with a reason code instead of a single equivalent circuit.
- The selected circuit is stable across 20 seeds on 79/100 battery spectra; the raw Top-5 only on 53/100, mostly through seed-dependent candidate discovery.
- Held-out-frequency disagreement among the Top-5 is reported as a spread, never as a calibrated interval.
- Parameter diagnostics separate within-circuit identifiability from cross-circuit interpretation.
- In a sealed test, the single-circuit verdict matched the generating topology in 59/65 synthetic spectra; a model-set report was issued for 76 % of unseen measured spectra, below a 90 % target.
- On measured dummy cells the default ranking preferred larger circuits than the built network, consistent with lead and instrument structure, and certified no single circuit.
- Engine, schemas, result registry, tables and reproduction capsule are open and auditable.

---

<a id="doc-176"></a>
### 176. `paper/tables/final/README.md`

**Path:** `paper/tables/final/README.md`  
**Size:** 872 bytes · **Lines:** 19 · **SHA-256:** `2c2938873035d70c72b5c63b7998d4d74585e2b1cea8fef196b7a4a33c671846`

# Tables

> Generated by `scripts/paper/tables.py` from frozen artefacts.
> Do not edit by hand; regenerate and compare hashes.

| table | sha256 | bytes |
| --- | --- | ---: |
| `table01_datasets.md` | `177e1b817f23884f…` | 1325 |
| `table02_configuration.md` | `c43803fa150fa590…` | 769 |
| `table03_evaluation_sets.md` | `8ba089ef0f342ccb…` | 910 |
| `table04_stability.md` | `0bfbcbfb504b23bf…` | 596 |
| `table05_starts.md` | `403d5c307fe3b8ee…` | 376 |
| `table06_prediction.md` | `b7959259235afb8d…` | 615 |
| `table07_confirmations.md` | `a6a56b701147d582…` | 920 |
| `table08_identifiability.md` | `6aaf2425fbad35cd…` | 462 |
| `table09_drt.md` | `0e544d6ddb28d44f…` | 456 |
| `table10_external.md` | `ca088fd0e4568b79…` | 608 |
| `table11_sensitivity.md` | `bf29985f8cae200b…` | 894 |
| `table12_claims.md` | `4c074d5cc9907342…` | 2272 |

---

<a id="doc-177"></a>
### 177. `paper/tables/final/table01_datasets.md`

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

<a id="doc-178"></a>
### 178. `paper/tables/final/table02_configuration.md`

**Path:** `paper/tables/final/table02_configuration.md`  
**Size:** 769 bytes · **Lines:** 19 · **SHA-256:** `c43803fa150fa5908816759d9ed2e2f92f0d694dd851fff79881ee19b4350960`

# Table 2 — frozen configuration

| item | value |
| --- | --- |
| QC scope | full measurement |
| train sufficiency | structural; ratio warning only |
| optimizer | LM multistart, log-uniform |
| starts | 1 024 |
| root seed | 42 |
| split | random-log-frequency, 20 %, seed 7 |
| ranking | AICc, likelihood term scaled to the effective sample size (Lin-KK residual correlation, floor 0.2) |
| Top-5 | canonical unique certified models |
| prediction output | disagreement envelope only |
| probabilistic intervals | disabled |
| confidence set | descriptive, calibrated = false |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 12 (9 validity checks, 3 consensus states) |

---

<a id="doc-179"></a>
### 179. `paper/tables/final/table03_evaluation_sets.md`

**Path:** `paper/tables/final/table03_evaluation_sets.md`  
**Size:** 910 bytes · **Lines:** 16 · **SHA-256:** `8ba089ef0f342ccb6758c9a659c65219ca975c47df99dbac30e5b62fe5d7869d`

# Table 3 — frozen evaluation sets

| set | spectra | answered | coverage | median RMSE | GO gates |
| --- | ---: | ---: | ---: | ---: | --- |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.79e-3 | pass |
| Re-evaluation set A | 150 | 145 | 96.7 % | 5.38e-3 | pass |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.27e-3 | pass |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.39e-3 | pass |
| Sealed test, part M | 150 | 146 | 97.3 % | 5.66e-3 | pass |
| Sealed test, part U | 150 | 114 | 76.0 % | 6.11e-3 | pass |

All sets are evaluated with the released engine. The four re-evaluation sets were opened
while the engine was developed, so their values are development estimates. The sealed test
was frozen and committed before the engine was built, and opened once; its gates for M and U
are those of the protocol (U: superiority over the comparator build; the absolute 90 %
coverage target is not met).

---

<a id="doc-180"></a>
### 180. `paper/tables/final/table04_stability.md`

**Path:** `paper/tables/final/table04_stability.md`  
**Size:** 596 bytes · **Lines:** 9 · **SHA-256:** `0bfbcbfb504b23bf461e6fdceee21cb4207a9c27ff3ba2ed6a2b724d409f6aa5`

# Table 4 — multiseed stability

| campaign | spectra | seeds | starts | Top-1 selected | raw Top-5 | production Top-5 | median Jaccard raw | median Jaccard production | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 × 20 full budget | 100 | 20 | 1024 | 79.0 % (79/100) | 53.0 % (53/100) | 53.0 % (53/100) | 1.000 | 1.000 | -0.000 |

`Top-1 selected` is the production decision; `raw Top-5` is the AICc
order before the parsimony policy; `production Top-5` applies the frozen
window-8 policy. Stability is exact canonical stability in all seeds.

---

<a id="doc-181"></a>
### 181. `paper/tables/final/table05_starts.md`

**Path:** `paper/tables/final/table05_starts.md`  
**Size:** 376 bytes · **Lines:** 13 · **SHA-256:** `403d5c307fe3b8ee738d2ddc185d5db91843fd04abdc6e8f02a193a32e5f1588`

# Table 5 — start budget

## Start budget

| starts | runs | same Top-1 as 1 024 | median entropy |
| ---: | ---: | ---: | ---: |
| 32 | 1000 | 77.0 % | 0.000 |
| 128 | 1000 | 84.0 % | 0.000 |
| 512 | 1000 | 93.5 % | 0.000 |
| 1024 | 1000 | 100.0 % | 0.000 |

The last column is the median entropy of the seed vote; the budget
decision is reported in `paper/MANUSCRIPT.md`.

---

<a id="doc-182"></a>
### 182. `paper/tables/final/table06_prediction.md`

**Path:** `paper/tables/final/table06_prediction.md`  
**Size:** 615 bytes · **Lines:** 13 · **SHA-256:** `b7959259235afb8d77a6ac7746c1b5606d223bc3415558ffdae11c9544152d4c`

# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.74e-3 | 0.119 | 97.7 % | 7 |
| block | 300 | 4.68e-3 | 0.040 | 97.7 % | 7 |
| high-tail | 300 | 2.75e-2 | 0.782 | 100.0 % | 0 |
| low-tail | 300 | 1.70e-2 | 0.845 | 100.0 % | 0 |
| random-log-frequency | 300 | 4.60e-3 | 0.103 | 97.7 % | 7 |
| leave-one-decade-out | 300 | 6.23e-3 | 0.078 | 100.0 % | 0 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.

---

<a id="doc-183"></a>
### 183. `paper/tables/final/table07_confirmations.md`

**Path:** `paper/tables/final/table07_confirmations.md`  
**Size:** 920 bytes · **Lines:** 14 · **SHA-256:** `a6a56b701147d58246dfe8d26f1528620976dfeefbdf73a5bdd51b0ef3f06530`

# Table 7 — re-evaluation sets and the sealed test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.79e-3 | 100 % | NA | NA | 20 |
| Re-evaluation set A | 150 | 145 | 96.7 % | 5.38e-3 | 100 % | 3 | 5 | 9 |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.27e-3 | 100 % | 5 | 5 | 10 |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.39e-3 | 100 % | 6 | 4 | 6 |
| Sealed test, part M | 150 | 146 | 97.3 % | 5.66e-3 | — | 12 | 0 | — |
| Sealed test, part U | 150 | 114 | 76.0 % | 6.11e-3 | — | 38 | 8 | — |

Denominators are the full set; failures are never dropped. For the sealed test the
`data_invalid` column counts every run in that state, answered or not (a drifting
spectrum is `DataInvalid` and still answered).

---

<a id="doc-184"></a>
### 184. `paper/tables/final/table08_identifiability.md`

**Path:** `paper/tables/final/table08_identifiability.md`  
**Size:** 462 bytes · **Lines:** 19 · **SHA-256:** `6aaf2425fbad35cd1db76528cf5c6cb4f972b2c42437485687415e83e9a55c79`

# Table 8 — topology-conditioned identifiability

| state | parameters |
| --- | ---: |
| `within_model_stable` | 3066 |
| `topology_dependent` | 2070 |
| `bound_limited` | 432 |
| `not_identifiable` | 871 |

| quantity | value |
| --- | ---: |
| spectra | 150 |
| models | 750 |
| parameters | 6439 |
| bootstrap samples | 14253/15000 |
| finite profiles | 6356/6439 |

Identifiability is local and conditioned on the model; it is not a
structural guarantee.

---

<a id="doc-185"></a>
### 185. `paper/tables/final/table09_drt.md`

**Path:** `paper/tables/final/table09_drt.md`  
**Size:** 456 bytes · **Lines:** 10 · **SHA-256:** `0e544d6ddb28d44f26d175a535aebe93a6b2215f68905767f9ecda82d8d80d1b`

# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 18 | 215/304 | 216/304 | — | 1952 |
| no-drt | 304 | 16 | 186/304 | 189/304 | — | 1903 |

Paired AICc: no-DRT better in 2, worse in 37, tie in 265 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.

---

<a id="doc-186"></a>
### 186. `paper/tables/final/table10_external.md`

**Path:** `paper/tables/final/table10_external.md`  
**Size:** 608 bytes · **Lines:** 11 · **SHA-256:** `ca088fd0e4568b793163be8fedf8a7c42e83548ab3349a0043f50f2f5dae8b85`

# Table 10 — external comparison by track

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | 160/160 | max relative complex error 1.53e-15 |
| same-topology fitting | pyimpspec 5.2.0 | 480/480 | median relative RMSE 5.69e-3; RSS 3.23e-5 |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 agreement 52/147; truth 28 vs 59 |
| native workflow | AutoEIS 0.0.44 | 147 | answered 147 vs 109; canonical truth 129 vs 11 |

The comparison is descriptive: unsupported families, reduced budgets and
equal-CPU subsets are documented in `paper/MANUSCRIPT.md`.

---

<a id="doc-187"></a>
### 187. `paper/tables/final/table11_sensitivity.md`

**Path:** `paper/tables/final/table11_sensitivity.md`  
**Size:** 894 bytes · **Lines:** 12 · **SHA-256:** `bf29985f8cae200b6253d7b06612889ecf5043daa62beefcb8fe2e0cd2dd2b02`

# Table 11 — sensitivity of the answer to the engine's choices

| choice | sample | change | effect |
| --- | --- | --- | --- |
| start budget | 50 spectra x 20 seeds | 512 / 128 / 32 starts against 1 024 | same Top-1 in 93.5 % / 84.0 % / 77.0 % of 1 000 pairs |
| error weighting | 30 spectra | unit instead of modulus weighting | same Top-1 in 14/30 |
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 truth 215 -> 186 |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc (shared candidates) / AICc (full pool) / production | truth 28 / 117 / 99 / 129 |
| parsimony window | labelled development spectra | window off -> on | canonical truth 49.9 % (654/1 310) -> 48.4 % (634/1 310) |

Every row comes from the released engine. The report offers no calibrated interval,
no universal abstention threshold and no calibrated topology probability.

---

<a id="doc-188"></a>
### 188. `paper/tables/final/table12_claims.md`

**Path:** `paper/tables/final/table12_claims.md`  
**Size:** 2272 bytes · **Lines:** 24 · **SHA-256:** `4c074d5cc990734218a67233cc697f1d26f74ae05894ff34d75d34108e3f42f4`

# Table 12 — claims matrix

| claim | evidence ID | value | scope | status |
| --- | --- | --- | --- | --- |
| Re-evaluation set B coverage | `R-CORR2-COVERAGE` | 96.7 % (145/150) | confirmation-set-b | certified |
| Re-evaluation set B median held-out relative RMSE (train-only fit) | `R-CORR2-RMSE` | 5.27e-3 | confirmation-set-b | certified |
| Re-evaluation set B Top-5 truth | `R-CORR2-TOP5` | 80.0 % (8/10) | confirmation-set-b | certified |
| Re-evaluation set C coverage | `R-FINAL-COVERAGE` | 96.0 % (96/100) | sealed-final-test | certified |
| Re-evaluation set C median held-out relative RMSE (train-only fit) | `R-FINAL-RMSE` | 6.39e-3 | sealed-final-test | certified |
| Re-evaluation set C Top-5 truth | `R-FINAL-TOP5` | 100.0 % (6/6) | sealed-final-test | certified |
| First re-evaluation set coverage | `R-FIRST-COVERAGE` | 97.3 % (146/150) | first-confirmation | certified |
| First re-evaluation set Top-5 truth on the labelled subset | `R-FIRST-TOP5` | 95.0 % (19/20) | first-confirmation | certified |
| Seed-stable canonical topology | `R-SEED-CANONICAL` | 75.0 % (75/100) | seed_stability | certified |
| Seed-stable canonical top-1 | `R-SEED-TOP1` | 70.0 % (70/100) | seed_stability | certified |
| Development certified positive relation | `R-DEV-CPR` | 86.5 % (2 551/2 950) | development | certified |
| Held-out certified positive relation | `R-HELD-CPR` | 56.2 % (45/80) | internal_held_out | certified |
| Sealed test, Top-1 truth, in-library KK-consistent synthetic spectra | `R-T4-E1-ENGINE` | 78.0 % (156/200) | sealed-test | certified |
| Sealed test, canonical Top-1 identical in 11 seeds | `R-T4-E2-ENGINE` | 43/60 | sealed-test | certified |
| Sealed test, precision of Resolved on in-library KK-consistent synthetic spectra | `R-T4-E3` | 90.8 % (59/65) | sealed-test | certified |
| Sealed test, Resolved on out-of-library KK-consistent synthetic spectra | `R-T4-E4` | 2/78 | sealed-test | certified |
| Sealed test, coverage on unseen spectra of two measured banks (M) | `R-T4-E6-COVERAGE` | 97.3 % (146/150) | sealed-test | certified |
| Sealed test, coverage on unseen spectra of the development banks (U) | `R-T4-E7-COVERAGE` | 76.0 % (114/150) | sealed-test | certified |

Every value resolves to `paper/results_registry.json`.

---

<a id="doc-189"></a>
### 189. `python/README.md`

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

<a id="doc-190"></a>
### 190. `reproduction/EXPECTED_OUTPUTS.md`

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

<a id="doc-191"></a>
### 191. `reproduction/README.md`

**Path:** `reproduction/README.md`  
**Size:** 1742 bytes · **Lines:** 53 · **SHA-256:** `ce21dd3a6162827008fd17285b2e44d792f719e485ab4c802bb76e08cba9e567`

# Reproduction capsule

The capsule lets a reader check that the engine builds and produces the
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

<a id="doc-192"></a>
### 192. `scripts/campaigns_v03/CAMPAIGN_PLAN.md`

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

<a id="doc-193"></a>
### 193. `scripts/corpus/legacy/README.md`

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

<a id="doc-194"></a>
### 194. `scripts/evaluation/README.md`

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

<a id="doc-195"></a>
### 195. `scripts/fastsuite/README.md`

**Path:** `scripts/fastsuite/README.md`  
**Size:** 3454 bytes · **Lines:** 68 · **SHA-256:** `7691455a2ce59b3e753af89ffa33f5e64ad900c69ffa87dfabbc96c548e74d99`

# Fast suite

One command decides whether an engine change is kept: every endpoint of the
sealed tests plus the physical-circuit sets, for one build, paired against a
stored reference run, in under two hours on 28 threads.

```bash
cargo build --release -p eis-pipeline
make fast-suite BIN=target/release/eis NAME=<tag> REF=<reference tag>
# or: python3 scripts/fastsuite/suite.py run --binary <eis> --name <tag> --ref <ref> --workers 14 [-- <flags>]
```

The reference is the run of the current engine with the same command (a tag
under `~/eis-dev-work/score`); it is never re-run. Outputs:
`~/eis-dev-work/score/<tag>/suite-<ref>.json` and `~/eis-dev-work/phys/<tag>`.

## Steps

| step | set | runs | endpoints | time |
| --- | --- | --- | --- | --- |
| PH | measured dummy cells (12, `datasets/banks/dummy-*`) + synthetic physical bank PS (40, `physical_synth.py`, seed 20261109) | 52 | Top-1 (strict / equivalent / class), Top-5, false certainty, noise-free flag | 4.5 min |
| S3 | labelled synthetic draw of test 3 (330) | 330 | E1, Top-5, E3, E4, E5, E8 | 12.6 min |
| M3, U3 | measured spectra of test 3 (150 + 150) | 300 | E6, E7, held-out RMSE, Resolved | 15.3 + 10.3 min |
| ST3 | stability subset of test 3 (60 × 6 seeds) | 360 | E2 | 37.6 min |

Measured with the released build on an otherwise idle 28-thread machine
(14 workers × 2 threads): **80 minutes** in all. A machine shared with
another campaign takes two to three times longer.

The stability step uses the first six of the sealed tests' eleven seeds. On
the stored ST3 runs of three engines, 569 of 600 random six-seed subsets gave
the eleven-seed verdict; the other 31 lost significance on a real
improvement, and none produced a spurious loss.

A step that is significantly worse than the reference stops the suite and
the change is reverted (`--keep-going` runs every step anyway):

* a paired one-sided exact McNemar p < 0.05 against the candidate on E1, on
  answered spectra, on seed stability or on the physical Top-1 (class);
* a failed absolute gate (E3, E4, E5, E8);
* a raw Top-5 truth count 6 or more below the reference;
* a median paired held-out RMSE ratio above 1.05;
* more false certainty (class) or noise-free flags on the physical sets.

## Why these sets are enough

They are the sets of the sealed tests' design: the same sizes, the same
endpoint code (`scripts/test3/endpoints.py`) and the same paired tests, so a
decision has the statistical power of a sealed-test opening. The larger
development tiers (V1, V2, dev-A, dev-B; about three more hours) add nothing
the suite misses: `python3 scripts/fastsuite/suite.py concordance` reads the
23 stored scorecards and finds no comparison in which those tiers found a
significant loss that S3, M3, U3 and ST3 did not.

The physical step covers what no other set does: a measurement whose noise is
an order of magnitude below the instrument's accuracy.

## Physical scoring

`physical_set.py` scores a run against the constructed network:

* `top1`: canonical equality (the sealed test 5 rule);
* `top1_equiv`: also a response-equivalent form (`EQUIVALENT_CLASSES`: the
  Foster and Cauer realisations of one RC network, equal to 1e-15 for every
  parameter set) and a top-level series inductance (leads);
* `top1_class`: `top1_equiv` with every CPE read as a capacitor (a capacitor
  with dielectric loss is a CPE with n close to 1);
* `false_certainty[_class]`: a `Resolved` run whose Top-1 does not match.

---
