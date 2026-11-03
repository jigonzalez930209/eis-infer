# I — held-frequency prediction

| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| block | 300 | 274 | 0.003196 | 0.002927 | 0.003601 | 0.001641 |
| high_tail | 300 | 300 | 0.0233 | 0.01424 | 0.03394 | 0.0046 |
| interleaved | 300 | 298 | 0.005541 | 0.002203 | 0.004335 | 0.003778 |
| low_tail | 300 | 298 | 0.01671 | 0.01047 | 0.01884 | 0.002898 |
| random-1 | 300 | 290 | 0.004574 | 0.00227 | 0.005005 | 0.003775 |
| random-2 | 300 | 294 | 0.00519 | 0.002336 | 0.004595 | 0.003363 |
| random-3 | 300 | 299 | 0.005107 | 0.002589 | 0.006522 | 0.004639 |
| random-4 | 300 | 268 | 0.003025 | 0.001933 | 0.002778 | 0.0022 |
| random-5 | 300 | 275 | 0.003803 | 0.00305 | 0.004268 | 0.003119 |

The leakage column is the full-data model evaluated on the same
held-out frequencies; it is a lower bound and a diagnostic only. The
predictive result is the train-only run. `interleaved` and `block`
test interpolation; `high_tail` and `low_tail` test extrapolation;
`random-*` are five repeated missing-at-random splits.
