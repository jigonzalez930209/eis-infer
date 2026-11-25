# E3 on the reserved partition — evaluation plan (written before any run)

Written 2026-11-22, after the engine freeze (source `1dda2ea`, binary SHA-256
`d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba`) and
before any engine has run on a reserved spectrum. Committed before the run.

## Runs

1. **Reserved:** every spectrum of `RESERVED.csv` (798), with
   `scripts/benchmark/corpus_run.py --reserved-only`, the frozen binary, quick
   mode, `--no-uncertainty` (the flags of the full-corpus pass); the
   model-generated BatteryDEV banks run with `--instrument-accuracy=0` as in
   that pass.
2. **Development control:** the same banks, the first 40 non-reserved
   spectra of each in file order (`--limit 40`), same binary and flags.

## Endpoints (descriptive, no gate)

The spectra are measured and unlabelled, so no correctness endpoint is
defined. Per run, per sector and per bank, and for measured vs
model-generated banks:

- R1 coverage: share of spectra with a selected circuit (not rejected);
- R2 selection states: share in `stable_selection`, `ambiguous_selection`
  or `no_consensus`;
- R3 data validity: share with Lin-KK `fail` and share `DataInvalid`;
- R4 median run time.

**Shift (the prospective check):** reserved minus development control for
R1–R3 on the banks present in both, with Newcombe 95 % intervals. A drop of
more than 10 percentage points in R1 or R2 is reported as a sign that the
development tuned the engine to the seen spectra.
