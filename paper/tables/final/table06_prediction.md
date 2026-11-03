# Table 6 — held-frequency prediction (300-spectrum design)

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.61e-3 | 0.242 | 97.0 % | 8 |
| block | 300 | 4.45e-3 | 0.090 | 96.3 % | 9 |
| high-tail | 300 | 2.33e-2 | 1.583 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.317 | 98.7 % | 1 |
| random-log-frequency | 300 | 4.31e-3 | 0.189 | 96.7 % | 7 |
| leave-one-decade-out | 300 | 6.14e-3 | 0.143 | 99.0 % | 0 |

Coverage is the fraction of runs with an envelope; no probabilistic
coverage is claimed.
