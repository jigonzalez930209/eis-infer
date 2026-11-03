# E3 — topology vs parameter stability

100 spectra × 11 seeds. Topology stable = same selected circuit on
all runs. Parameters stable = median coefficient of variation within
the majority circuit ≤ 0.5.

| quadrant | spectra |
| --- | ---: |
| stable/stable | 39 |
| stable/unstable | 0 |
| unstable/stable | 57 |
| unstable/unstable | 4 |

| category | stable/stable | stable/unstable | unstable/stable | unstable/unstable |
| --- | ---: | ---: | ---: | ---: |
| bound | 8 | 0 | 17 | 0 |
| degenerate | 12 | 0 | 12 | 1 |
| identifiable | 12 | 0 | 12 | 1 |
| non_identifiable | 7 | 0 | 16 | 2 |

A stable/unstable answer is a valid topology with an uninformative
parameter vector. An unstable/stable answer is a warning about the
selection, not about the fit. The two axes are never collapsed into
one stability score.
