# Table 3 — frozen evaluation sets

| set | spectra | answered | coverage | median RMSE | GO gates |
| --- | ---: | ---: | ---: | ---: | --- |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.70e-3 | pass |
| Re-evaluation set A | 150 | 145 | 96.7 % | 4.88e-3 | pass |
| Re-evaluation set B | 150 | 144 | 96.0 % | 5.10e-3 | pass |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.14e-3 | pass |
| Prospective sealed test | 100 | 70 | 70.0 % | 9.35e-3 | fail |

All sets are evaluated with the final engine. The four re-evaluation sets were opened
while the engine was developed, so their values are re-evaluations; the prospective
sealed test was frozen and committed before it was run, and opened once.
