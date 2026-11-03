# DRT candidate-source ablation

**Sample:** 304 design spectra; **starts:** 128; **successful:** 608/608

| arm | runs | median candidates | median best AICc | median RMSE | median duration | abstentions | labelled | top-5 recall | median test RMSE |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| default | 304 | 17 | -900.23 | 5.513e-03 | 375 ms | 0 | 304 | 229 | — |
| no-drt | 304 | 14 | -899.59 | 5.514e-03 | 348 ms | 0 | 304 | 202 | — |

Selected agreement: 81.9 % (canonical 90.5 %, class 85.2 %).
Paired best AICc (no-DRT vs default): 7 better, 38 worse, 259 tie.
Paired Top-5 recall: default 229/304 vs no-DRT 202/304.
Paired test RMSE: default better 0, no-DRT better 0, ties 0.

The no-DRT arm removes the DRT candidate source and the structural
enumeration; it does not remove DRT from the diagnostic report.
