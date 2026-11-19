# Project index

This page is a navigable map of the repository, with the entry points, the
verification gates, checked on 2026-11-10. The authoritative content lives in the linked files; this index
only points to them and does not restate their numbers.

## 1. Entry points

| need | start here |
| --- | --- |
| what the project is and how to run it | `README.md` |
| continue the unsealed revision (branch `engine-improvements`) | `docs/HANDOFF_UNSEALED_REVISION.md`, `docs/REVISION_PLAN_UNSEALED.md` |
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
| `paper/SUPPLEMENT.md` / `.pdf` | supplementary material |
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
