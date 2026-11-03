# V3 internal confirmation (150 spectra)

**Sample:** 150  
**Answered:** 146 (97.3 %)  
**Labelled synthetic:** 20

| metric | value |
| --- | ---: |
| Top-1 truth | 17/20 |
| Top-3 truth | 19/20 |
| Top-5 truth | 19/20 |
| MRR | 0.900 |
| design Top-5 rate | 87.8 % |
| median test RMSE | 4.695e-03 |
| reason-code completeness | 100.0 % |
| median duration | 2702 ms |

## Gates

- PASS: `coverage`
- PASS: `top5_recall`
- PASS: `prediction`
- PASS: `reason_codes`

Overall: **PASS**

## States

| state | spectra |
| --- | ---: |
| `parameters_not_identifiable` | 25 |
| `prediction_unstable` | 49 |
| `predictively_equivalent` | 10 |
| `topology_dependent` | 62 |
| `train_subset_insufficient` | 4 |

No threshold is selected on this set. Failures stay in the
denominator. The final test is separate and must be opened once.
