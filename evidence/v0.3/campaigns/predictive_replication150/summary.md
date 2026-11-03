# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 150 | 134 | 0.002144 | 0.002003 | 0.002315 | 0.001314 |
| high_tail | 150 | 150 | 0.0258 | 0.01576 | 0.04083 | 0.003601 |
| interleaved | 150 | 150 | 0.005558 | 0.001707 | 0.00434 | 0.003146 |
| low_tail | 150 | 150 | 0.01482 | 0.008767 | 0.01758 | 0.003224 |
| random-1 | 150 | 147 | 0.003923 | 0.001889 | 0.003458 | 0.00326 |
| random-2 | 150 | 143 | 0.005274 | 0.0021 | 0.004032 | 0.003303 |
| random-3 | 150 | 150 | 0.005044 | 0.002658 | 0.00647 | 0.004625 |
| random-4 | 150 | 138 | 0.002913 | 0.001423 | 0.002349 | 0.001424 |
| random-5 | 150 | 136 | 0.003231 | 0.002225 | 0.00343 | 0.002587 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.
