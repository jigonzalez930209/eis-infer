# Table 5 — starts and optimizer strategies

## Start budget

| starts | runs | same Top-1 as 1 024 | median entropy |
| ---: | ---: | ---: | ---: |
| 32 | 1000 | 41.3 % | 1.013 |
| 128 | 1000 | 61.4 % | 0.630 |
| 512 | 1000 | 86.0 % | 0.360 |
| 1024 | 1000 | 100.0 % | 0.262 |

The last column is the median entropy of the seed vote; the budget
decision is reported in `paper/MANUSCRIPT.md`.

## Start generators

| strategy | runs | median best AICc | median relative RMSE | median duration (ms) | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| log-uniform | 50 | -1018.68 | 5.98e-3 | 1898.5 | 0 |
| latin-hypercube | 50 | -980.93 | 5.98e-3 | 1736.0 | 0 |
| halton | 50 | -1001.72 | 5.98e-3 | 1803.0 | 0 |
| basin-hopping | 50 | -966.18 | 6.48e-3 | 1777.5 | 0 |
| sobol | 50 | -968.41 | 6.37e-3 | 1687.0 | 0 |
| cma-es | 50 | -996.34 | 5.98e-3 | 1852.5 | 0 |
