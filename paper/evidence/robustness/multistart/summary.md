# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 20 | 13/20 | 7.356e-08 | 1.215e-08 | 15/20 | 1455 |
| 32 | 20 | 13/20 | 6.954e-08 | 1.389e-08 | 13/20 | 1488 |
| 64 | 20 | 15/20 | 3.224e-08 | 3.881e-09 | 16/20 | 2060 |
| 128 | 20 | 16/20 | 3.224e-08 | 5.668e-10 | 17/20 | 3206 |
| 256 | 20 | 17/20 | 2.71e-08 | 1.882e-09 | 18/20 | 5041 |
| 512 | 20 | 18/20 | 2.71e-08 | 3.644e-10 | 19/20 | 7126 |
| 1024 | 20 | 18/20 | 2.71e-08 | 0 | 20/20 | 1.176e+04 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.
