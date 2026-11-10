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
