# H2 — multistart budget

| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |
| ---: | ---: | --- | ---: | ---: | --- | ---: |
| 16 | 20 | 8/20 | 7.601e-08 | 0.09065 | 13/20 | 372.5 |
| 32 | 20 | 8/20 | 6.639e-08 | 0.09065 | 13/20 | 294 |
| 64 | 20 | 10/20 | 6.148e-08 | 0.009489 | 13/20 | 363.5 |
| 128 | 20 | 14/20 | 3.083e-08 | 5.856e-08 | 13/20 | 564.5 |
| 256 | 20 | 16/20 | 3.45e-08 | 0 | 13/20 | 765 |
| 512 | 20 | 15/20 | 5.156e-08 | 1.083e-09 | 18/20 | 1168 |
| 1024 | 20 | 14/20 | 5.156e-08 | 8.221e-09 | 20/20 | 1780 |

The best basin is the best objective observed across the seven budgets
for that spectrum. The curve is a screen: a production budget is kept
if a lower budget loses top-1 or objective, not merely if it is faster.
