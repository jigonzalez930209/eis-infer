# Table 9 — DRT candidate-source ablation

| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 18 | 215/304 | 216/304 | — | 1952 |
| no-drt | 304 | 16 | 186/304 | 189/304 | — | 1903 |

Paired AICc: no-DRT better in 2, worse in 37, tie in 265 spectra.

DRT is an auxiliary candidate source; the ablation is not a mechanism claim.
