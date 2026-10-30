# Release audit

**Status:** **GO**

## Technical gates

| gate | result |
| --- | --- |
| registry tokens | PASS |
| tables current | PASS |
| figures current | PASS |
| checksums | PASS |
| smoke capsule | PASS |
| multiseed consensus | PASS |

## Scientific checklist

- [x] the first confirmation, the diagnostic replay, the corrected runs and the
  final test are separate;
- [x] the final test was opened once, after the second corrected confirmation;
- [x] failures stay in the denominators;
- [x] negative results are included (Table 5 in the main text, Table 11 in the supplement);
- [x] the limitations are complete (`docs/LIMITATIONS.md`);
- [x] no universal-superiority claim;
- [x] no calibrated-interval claim;
- [x] no universal-abstention claim;
- [x] parameters are topology-conditioned.

## Numeric consistency

- [x] manuscript tokens resolve;
- [x] no unregistered result token;
- [x] `paper/FINAL_NUMBERS.md` renders from the registry;
- [x] tables and figures regenerate with identical hashes.

## Open, declared limitations

- no expert panel, dummy cells or multi-institutional validation;
- no independent third-party reproduction;
- labelled denominators of 10 and 6 spectra for the confirmation endpoints;
- no untouched bank; the closed sets exclude every individually opened
  spectrum, but the corpus was used in aggregate.
