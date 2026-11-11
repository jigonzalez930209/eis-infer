# Table 4 — multiseed stability

| campaign | spectra | seeds | starts | raw Top-1 | raw Top-5 | production Top-5 | median Jaccard raw | median Jaccard production | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100 × 20 full budget | 100 | 20 | 1024 | 79.0 % (79/100) | 53.0 % (53/100) | 53.0 % (53/100) | 1.000 | 1.000 | -0.000 |

`raw Top-1` is the first model in the AICc order; `raw Top-5` is the AICc
order before the parsimony policy; `production Top-5` applies the frozen
window-8 policy. Stability is exact canonical stability in all seeds.
