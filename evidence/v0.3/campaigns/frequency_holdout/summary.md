# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 24 | 19 | 0.001245 | 0.001161 | 0.001463 | 0.0008316 |
| high_tail | 24 | 24 | 0.03445 | 0.01933 | 0.05146 | 0.0007223 |
| interleaved | 24 | 24 | 0.004607 | 0.0008371 | 0.00125 | 0.002018 |
| low_tail | 24 | 24 | 0.02284 | 0.01169 | 0.0213 | 0.002828 |
| random-1 | 24 | 23 | 0.00152 | 0.001198 | 0.001902 | 0.00124 |
| random-2 | 24 | 21 | 0.002402 | 0.00124 | 0.001924 | 0.00227 |
| random-3 | 24 | 23 | 0.00143 | 0.001082 | 0.001655 | 0.00133 |
| random-4 | 24 | 18 | 0.001158 | 0.0007174 | 0.00157 | 0.0008359 |
| random-5 | 24 | 22 | 0.00191 | 0.001079 | 0.001942 | 0.002355 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.
