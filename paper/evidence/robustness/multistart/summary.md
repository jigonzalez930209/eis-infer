# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 19 | 5/19 | 8.425e-06 | 1.786 | 6/19 | 90 |
| 32 | 19 | 7/19 | 5.809e-06 | 0.514 | 8/19 | 143 |
| 64 | 19 | 7/19 | 5.329e-06 | 0.2818 | 10/19 | 213 |
| 128 | 20 | 10/20 | 2.475e-06 | 0.08785 | 14/20 | 339 |
| 256 | 20 | 12/20 | 1.828e-06 | 8.711e-05 | 15/20 | 521 |
| 512 | 20 | 16/20 | 1.536e-06 | 5.103e-10 | 18/20 | 910 |
| 1024 | 20 | 20/20 | 8.452e-07 | 0 | 20/20 | 1602 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.
