# Design and replication campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no production policy is frozen or promoted.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 48.0 % | 53.0 % | 52.0 % | 13.3 % | 0.667 |
| replication | 150 | 1650 | 50.0 % | 54.0 % | 53.3 % | 16.7 % | 0.667 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 45.2 % | 9.1 % |
| design | conservation | 4 | 0.0 % | 0.0 % |
| design | corrosion | 26 | 80.8 % | 30.8 % |
| design | fuel-cells | 3 | 0.0 % | 0.0 % |
| design | sensors | 3 | 66.7 % | 0.0 % |
| design | synthetic | 56 | 75.0 % | 23.2 % |
| replication | batteries | 105 | 46.7 % | 10.5 % |
| replication | conservation | 2 | 0.0 % | 0.0 % |
| replication | corrosion | 13 | 92.3 % | 76.9 % |
| replication | fuel-cells | 2 | 0.0 % | 0.0 % |
| replication | sensors | 1 | 0.0 % | 0.0 % |
| replication | synthetic | 27 | 74.1 % | 14.8 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 53.6 % | 65.2 % | 78.6 % | 0.618 | 0 |
| replication | 56 | 50.0 % | 57.1 % | 60.7 % | 0.542 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.386e-03 | 3.780e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 3.174e-02 | 5.054e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.3 % | 5.614e-03 | 5.060e-03 | 3.778e-03 |
| design | low_tail | 300 | 99.3 % | 1.750e-02 | 2.226e-02 | 2.898e-03 |
| design | random-1 | 300 | 96.7 % | 4.664e-03 | 5.935e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.227e-03 | 5.065e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.957e-03 | 7.720e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.860e-03 | 3.409e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 3.968e-03 | 4.900e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.223e-03 | 2.730e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 3.370e-02 | 4.837e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.734e-03 | 4.431e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.817e-02 | 2.508e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 3.458e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.201e-03 | 4.182e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 5.703e-03 | 7.809e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 3.769e-03 | 2.514e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.256e-03 | 3.329e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.864e-03 |
| design | conservation | 33 | 4.170e-02 |
| design | corrosion | 216 | 8.874e-02 |
| design | fuel-cells | 26 | 1.463e-02 |
| design | sensors | 27 | 1.067e-02 |
| design | synthetic | 498 | 5.878e-03 |
| replication | batteries | 905 | 3.802e-03 |
| replication | conservation | 18 | 2.032e-02 |
| replication | corrosion | 107 | 6.568e-02 |
| replication | fuel-cells | 18 | 1.581e-02 |
| replication | sensors | 9 | 6.620e-03 |
| replication | synthetic | 241 | 5.818e-03 |

### Selected-model prediction failures

- design: 2700 runs, 104 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.928e-03 | 5.534e-03 | 7.315e-03 | 1.158e-02 | 53.2 % | 47.0 % |
| replication | 1350 | 5.784e-03 | 5.350e-03 | 6.879e-03 | 1.097e-02 | 53.7 % | 45.8 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 9/50 | 0.625 | 1.013 |
| 128 | 50 | 1000 | 12/50 | 0.700 | 0.630 |
| 512 | 50 | 1000 | 19/50 | 0.900 | 0.360 |
| 1024 | 50 | 1000 | 21/50 | 0.925 | 0.262 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 41.3 % | 1000 | 257 |
| 128 | 61.4 % | 1000 | 339 |
| 512 | 86.0 % | 1000 | 1028 |
| 1024 | 100.0 % | 1000 | 1954 |

## Reading

- Stability replicates: canonical stability is 53.0 % on design and 54.0 % on replication, a gap of 1.0 points.
- The Top-5 set does not stabilize: it is identical across seeds on 13.3 % of design spectra and 16.7 % of replication spectra; the median Jaccard is 0.667.
- Prediction is split-dominated: the high and low frequency tails are
  several times worse than block and random holds; the selected model
  abstains or fails on a small but non-zero share of train-only runs,
  while the five stored fits remain evaluable.
- The envelope is an oracle, not a policy. It beats the returned model
  on roughly half the runs, but its paired median ratio is 1.0.
- More starts help: 1 024 starts more than double the stable fraction of
  32 starts and agree with the 1 024 reference far more often. The
  gain from 512 to 1 024 is small relative to its cost.

The design sample is the population estimate; the replication sample is
a fresh draw of the same frame. Agreement between them is descriptive
replication. No production policy is promoted by these campaigns.
