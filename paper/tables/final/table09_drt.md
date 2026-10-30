# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 14 | 170/304 | 186/304 | 6.09e-3 | 235 |
| no-drt | 304 | 13 | 128/304 | 134/304 | 6.17e-3 | 222 |

Paired AICc: no-DRT better in 7, worse in 81, tie in 216 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.
