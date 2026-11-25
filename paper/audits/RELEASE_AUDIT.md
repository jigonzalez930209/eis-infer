# Release audit

**Status:** technical gates PASS (2026-11-25, `make check`); submission open
items in `paper/submission/checklist.md`.

## Technical gates

| gate | result |
| --- | --- |
| registry tokens (manuscript and supplement) | PASS (88 entries) |
| registry schema and decision states | PASS |
| reference markers | PASS (59 entries) |
| consistency (numerators, nesting, retyped counts) | PASS |
| sealed chain (test 7 opening record against its manifest) | PASS |
| checksums of `paper/` | PASS |
| engine tests (`cargo test --release --workspace`) | PASS |

## Package

The package holds only what the manuscript and supplement report:

- `paper/evidence/frozen-engine/`: development sets, independent simulator,
  AutoEIS comparison, measured banks, full corpus;
- `paper/evidence/test-7/`, `paper/protocols/test-7/`,
  `paper/manifests/test-7-*.json`: the prospective laboratory run;
- `paper/evidence/reserved-e3/`, `paper/protocols/reserved/`: the reserved
  partition;
- `paper/evidence/calibration/`, `paper/evidence/accuracy-window/`: the
  reference-standard calibration and the declared-accuracy reanalysis;
- `paper/evidence/final-engine-tests/`: identity of the default configuration
  with the frozen build, and the scope controls of the accuracy policy.

Material of earlier evaluations is kept outside the package, in
`evidence/archive/paper-development/`.

## Engine

Source commit `be536a4`, binary SHA-256
`b98b82ce670e30f17e9e0e67ed0d5bcccf9fbe7cf652621666be380bada5f8e3`. The
prospective runs used the frozen build `1dda2ea`; the default configuration of
`be536a4` reproduces its reports on the full corpus
(`paper/evidence/final-engine-tests/corpus-diff.json`).
