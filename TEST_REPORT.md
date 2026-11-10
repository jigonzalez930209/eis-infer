# Verification evidence

**Release:** paper release  
**Date:** 2026-11-10

This report records the workspace and paper gates as run on the date above.
The machine-readable number source is `paper/results_registry.json`; the human
index is `paper/FINAL_NUMBERS.md`.

## Workspace gates

| gate | command | result |
| --- | --- | --- |
| paper gate | `make check` | PASS: 130 registry tokens, 12 tables, 45 references, consistency, schemas, 8 sealed opening records, checksums |
| smoke capsule | `make smoke` | PASS: 3/3 spectra, report artefacts verified |
| Rust tests | `cargo test --workspace --release` | 507 passed, 0 failed, 0 ignored |
| paper-package tests | `python3 -m unittest discover -s scripts/tests -t .` | 11 passed |
| Python package tests | `make python-test` (native extension rebuilt) | PASS, native and CLI backends agree |
| documentation-site tests | `node --test docs-site/tests/lab.test.mjs` | 17 passed |
| documentation-site build | `DOCS_BASE=/eis-infer/ npx vitepress build` | PASS |
| formatting | `cargo fmt --all -- --check` | clean |
| lints | `cargo clippy --workspace --all-targets -- -D warnings` | **2 findings** (`assign_op_pattern` in `crates/eis-core/src/derivative.rs`), left as they are: the engine source of the paper is not changed |
| file budget | `scripts/check-file-size.sh` | **8 source files over 500 lines** (`eis-fit` fitting, LM and Lin-KK modules, `eis-pipeline` candidates, CLI, main and pipeline); not split for the same reason |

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
| `paper/CHECKSUMS.json`, `reproduction/CHECKSUMS.txt` | SHA-256 of the paper artefacts |

The abstract has 195 words. The claim boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.
