# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.69e-3 | 0.235 | 97.3 % | 7 |
| block | 300 | 4.47e-3 | 0.090 | 97.0 % | 7 |
| high-tail | 300 | 2.33e-2 | 1.397 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.287 | 99.0 % | 0 |
| random-log-frequency | 300 | 4.37e-3 | 0.188 | 96.7 % | 7 |
| leave-one-decade-out | 300 | 6.14e-3 | 0.142 | 99.0 % | 0 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.
