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
