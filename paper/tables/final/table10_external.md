# Table 10 — external comparison by track

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | 160/160 | max relative complex error 1.53e-15 |
| same-topology fitting | pyimpspec 5.2.0 | 480/480 | median relative RMSE 5.69e-3; RSS 3.23e-5 |
| harmonized ranking | AutoEIS 0.0.44 | 147 | top-1 agreement 69/147; truth 49 vs 58 |
| native workflow | AutoEIS 0.0.44 | 147 | answered 147 vs 109; canonical truth 121 vs 11 |

The comparison is descriptive: unsupported families, reduced budgets and
equal-CPU subsets are documented in `paper/MANUSCRIPT.md`.
