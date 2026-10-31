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
