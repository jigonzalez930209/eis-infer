# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 18 | 222/304 | 228/304 | — | 424 |
| no-drt | 304 | 15 | 195/304 | 200/304 | — | 396 |

Paired AICc: no-DRT better in 6, worse in 36, tie in 262 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.
