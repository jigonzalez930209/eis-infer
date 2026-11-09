# Table 3 — frozen evaluation sets

| set | spectra | answered | coverage | median RMSE | GO gates |
| --- | ---: | ---: | ---: | ---: | --- |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.79e-3 | pass |
| Re-evaluation set A | 150 | 145 | 96.7 % | 5.38e-3 | pass |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.27e-3 | pass |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.39e-3 | pass |
| First prospective sample, replay | 100 | 69 | 69.0 % | 8.11e-3 | fail |
| Prospective sealed test | 100 | 72 | 72.0 % | 6.67e-3 | fail |

All sets are evaluated with the final engine. The four re-evaluation sets were opened
while the engine was developed, so their values are re-evaluations. The first prospective
sample was opened once with an earlier build; the row is a replay with the final engine
and is not prospective. The prospective sealed test was frozen and committed before it
was run, and opened once.
