# Table 3 — frozen evaluation sets

| set | spectra | answered | coverage | median RMSE | GO gates |
| --- | ---: | ---: | ---: | ---: | --- |
| First re-evaluation set | 150 | 146 | 97.3 % | 4.79e-3 | pass |
| Re-evaluation set A | 150 | 145 | 96.7 % | 5.38e-3 | pass |
| Re-evaluation set B | 150 | 145 | 96.7 % | 5.27e-3 | pass |
| Re-evaluation set C | 100 | 96 | 96.0 % | 6.39e-3 | pass |
| Sealed test, part M | 150 | 146 | 97.3 % | 5.66e-3 | pass |
| Sealed test, part U | 150 | 114 | 76.0 % | 6.11e-3 | pass |

All sets are evaluated with the released engine. The four re-evaluation sets were opened
while the engine was developed, so their values are development estimates. The sealed test
was frozen and committed before the engine was built, and opened once; its gates for M and U
are those of the protocol (U: superiority over the comparator build; the absolute 90 %
coverage target is not met).
