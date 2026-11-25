# Adaptive multistart-budget — post-hoc replay

The provisional rule is replayed on the stored 50 × 20 × 4 grid. The
reference is the 1 024-start selection of the same spectrum and seed.
This is a design simulation, not prospective validation.

| policy | agreement | changed Top-1 | mean starts | cost vs 1 024 | chosen budgets |
| --- | ---: | ---: | ---: | ---: | --- |
| always-1024 | 100.0 % | 0.0 % | 1024 | 1.00× | 1024:1000 |
| start-128-margin-6-ident-direct1024 | 93.5 % | 6.5 % | 1028 | 1.00× | 1024:879, 128:121 |
| start-128-margin-4-ident-direct1024 | 93.0 % | 7.0 % | 1002 | 0.98× | 1024:854, 128:146 |
| start-128-margin-6-ident | 92.3 % | 7.7 % | 1436 | 1.40× | 1024:838, 128:121, 512:41 |
| start-128-margin-4-ident | 91.8 % | 8.2 % | 1391 | 1.36× | 1024:806, 128:146, 512:48 |
| start-128-margin-6-direct1024 | 89.5 % | 10.5 % | 939 | 0.92× | 1024:792, 128:208 |
| start-128-margin-4-direct1024 | 88.9 % | 11.1 % | 855 | 0.83× | 1024:710, 128:290 |
| always-512 | 88.5 % | 11.5 % | 512 | 0.50× | 512:1000 |
| start-32-margin-6-ident-direct1024 | 88.2 % | 11.8 % | 879 | 0.86× | 1024:827, 32:173 |
| start-128-margin-6 | 87.9 % | 12.1 % | 1284 | 1.25× | 1024:733, 128:208, 512:59 |
| start-32-margin-4-ident-direct1024 | 87.7 % | 12.3 % | 860 | 0.84× | 1024:809, 32:191 |
| start-128-margin-4 | 87.4 % | 12.6 % | 1155 | 1.13× | 1024:648, 128:290, 512:62 |

The best rows are the candidates for a future prospective validation;
none is promoted by this replay.
