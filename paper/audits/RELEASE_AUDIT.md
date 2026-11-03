# Release audit

**Status:** **GO**

## Technical gates

| gate | result |
| --- | --- |
| registry tokens | PASS |
| registry schema | PASS |
| reference markers | PASS (35 entries) |
| decision-state schemas | PASS (11 states; registry sources resolve) |
| tables current | PASS (12 tables) |
| figures current | PASS (8 figures) |
| checksums | PASS |
| smoke capsule | PASS (3/3 spectra) |
| campaign spot check | PASS (`scripts/reproduce/run_campaign.py`) |
| workspace tests | PASS |

## Scientific checklist

- [x] the first confirmation set, set A, set B and the final test are separate
  and pairwise disjoint;
- [x] every frozen set is reported as a re-evaluation with the final engine;
- [x] failures stay in the denominators;
- [x] negative results are included (Supporting Information S19 and Table S2, Table 11 in the
  supplement) and their summaries are in `paper/evidence/negative/`;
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

- no expert panel, dummy cells or multi-institutional validation;
- no independent third-party reproduction;
- labelled denominators of 10 and 6 spectra for the confirmation endpoints;
- no untouched bank; the closed sets exclude every individually opened
  spectrum, but the corpus was used in aggregate;
- the full per-spectrum campaign tree is local/regenerable, not committed.
