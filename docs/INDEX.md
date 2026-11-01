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
