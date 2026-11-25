# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.74e-3 | 0.119 | 97.7 % | 7 |
| block | 300 | 4.68e-3 | 0.040 | 97.7 % | 7 |
| high-tail | 300 | 2.75e-2 | 0.782 | 100.0 % | 0 |
| low-tail | 300 | 1.70e-2 | 0.845 | 100.0 % | 0 |
| random-log-frequency | 300 | 4.60e-3 | 0.103 | 97.7 % | 7 |
| leave-one-decade-out | 300 | 6.23e-3 | 0.078 | 100.0 % | 0 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.
