# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 17 | 223/304 | 229/304 | — | 375 |
| no-drt | 304 | 14 | 197/304 | 202/304 | — | 348 |

Paired AICc: no-DRT better in 7, worse in 38, tie in 259 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.
