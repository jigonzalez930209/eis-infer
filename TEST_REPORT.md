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
| `paper/SUPPLEMENT.pdf` | supplementary material |
| `paper/EIS-INFER-complete.pdf` | both in one file (`make complete`) |
| `paper/tables/final/` | 12 tables regenerated from evidence |
| `paper/figures/final/` | 10 figures (9 plus the case study) as SVG, PDF and PNG |
| `paper/CHECKSUMS.json`, `reproduction/CHECKSUMS.txt` | SHA-256 of the paper artefacts, cover letter included |

The abstract has 195 words. The claim boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.
