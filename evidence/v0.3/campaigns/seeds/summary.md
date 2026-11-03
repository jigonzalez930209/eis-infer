# H1 — seed stability

Seeds: [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]. Sample: stratified by stored category.

| category | spectra | same top-1 | same class | median top-3 Jaccard | median objective spread | median parameter CV | seed 42 best | median seed-42 rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| bound | 25 | 8 | 8 | 0.822 | 1.74 | 0.00413 | 3 | 7 |
| degenerate | 25 | 12 | 12 | 0.836 | 5.28e-08 | 3.67e-14 | 4 | 4 |
| identifiable | 25 | 12 | 12 | 0.782 | 0.468 | 1.21e-11 | 3 | 6 |
| non_identifiable | 25 | 7 | 8 | 0.573 | 1 | 2.16e-08 | 3 | 6 |

A same top-1 count is over the spectra that converged under at least
two seeds. The small sample is a screen, not the 100-spectrum design;
the latter is the confirmation run if the screen shows instability.
