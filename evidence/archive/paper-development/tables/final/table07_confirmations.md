# Table 7 — re-evaluation sets and the sealed test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.79e-3 | 100 % | NA | NA | 20 |
| Re-evaluation set A | 150 | 145 | 96.7 % | 5.38e-3 | 100 % | 3 | 5 | 9 |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.27e-3 | 100 % | 5 | 5 | 10 |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.39e-3 | 100 % | 6 | 4 | 6 |
| Sealed test, part M | 150 | 146 | 97.3 % | 5.66e-3 | — | 12 | 0 | — |
| Sealed test, part U | 150 | 114 | 76.0 % | 6.11e-3 | — | 38 | 8 | — |

Denominators are the full set; failures are never dropped. For the sealed test the
`data_invalid` column counts every run in that state, answered or not (a drifting
spectrum is `DataInvalid` and still answered).
