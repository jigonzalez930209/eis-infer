# Adaptive multistart-budget — post-hoc replay

The provisional rule is replayed on the stored 50 × 20 × 4 grid. The
reference is the 1 024-start selection of the same spectrum and seed.
This is a design simulation, not prospective validation.

| policy | agreement | changed Top-1 | mean starts | cost vs 1 024 | chosen budgets |
| --- | ---: | ---: | ---: | ---: | --- |
| always-1024 | 100.0 % | 0.0 % | 1024 | 1.00× | 1024:1000 |
| start-128-margin-6-ident-direct1024 | 88.5 % | 11.5 % | 886 | 0.86× | 1024:740, 128:260 |
| start-128-margin-4-ident-direct1024 | 88.3 % | 11.7 % | 870 | 0.85× | 1024:725, 128:275 |
| start-128-margin-6-ident | 87.4 % | 12.6 % | 1204 | 1.18× | 1024:681, 128:260, 512:59 |
| start-128-margin-4-ident | 87.2 % | 12.8 % | 1180 | 1.15× | 1024:665, 128:275, 512:60 |
| start-128-margin-2-ident-direct1024 | 86.4 % | 13.6 % | 758 | 0.74× | 1024:615, 128:385 |
| always-512 | 86.0 % | 14.0 % | 512 | 0.50× | 512:1000 |
| start-128-margin-2-ident | 85.2 % | 14.8 % | 1004 | 0.98× | 1024:548, 128:385, 512:67 |
| start-32-margin-6-ident-direct1024 | 79.4 % | 20.6 % | 717 | 0.70× | 1024:669, 32:331 |
| start-128-margin-6-direct1024 | 79.3 % | 20.7 % | 722 | 0.70× | 1024:580, 128:420 |
| start-128-margin-4-direct1024 | 78.9 % | 21.1 % | 684 | 0.67× | 1024:543, 128:457 |
| start-32-margin-4-ident-direct1024 | 78.9 % | 21.1 % | 706 | 0.69× | 1024:658, 32:342 |

The best rows are the candidates for a future prospective validation;
none is promoted by this replay.
