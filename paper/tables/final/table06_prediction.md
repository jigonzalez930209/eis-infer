# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.61e-3 | 0.182 | 99.3 % | 2 |
| block | 300 | 3.39e-3 | 0.078 | 91.3 % | 26 |
| high-tail | 300 | 3.22e-2 | 0.759 | 100.0 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.250 | 99.3 % | 2 |
| random-log-frequency | 300 | 4.15e-3 | 0.164 | 94.3 % | 17 |
| leave-one-decade-out | 300 | 5.30e-3 | 0.116 | 91.3 % | 26 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.
