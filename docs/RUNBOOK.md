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
