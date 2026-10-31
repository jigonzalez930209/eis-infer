# Table 7 — confirmations and final test

| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| First confirmation | 150 | 130 | 86.7 % | 2.49e-3 | 100 % | NA | NA | 20 |
| Diagnostic replay | 150 | 150 | 100.0 % | 4.31e-3 | 100 % | NA | NA | 20 |
| Corrected set A | 150 | 82 | 54.7 % | 7.52e-3 | 100 % | 0 | 68 | 9 |
| Corrected set B | 150 | 144 | 96.0 % | 5.29e-3 | 100 % | 0 | 5 | 10 |
| Sealed final test | 100 | 96 | 96.0 % | 6.14e-3 | 100 % | 0 | 4 | 6 |

The diagnostic replay is not promotional. Denominators are the
full set; failures are never dropped.
