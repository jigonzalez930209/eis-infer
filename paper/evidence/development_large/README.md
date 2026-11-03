# Large V2 campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no V2 policy is frozen or promoted on this branch.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 47.0 % | 53.0 % | 53.0 % | 24.7 % | 0.667 |
| replication | 150 | 1650 | 44.0 % | 48.0 % | 50.7 % | 20.0 % | 0.667 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 42.8 % | 17.3 % |
| design | conservation | 4 | 0.0 % | 0.0 % |
| design | corrosion | 26 | 84.6 % | 42.3 % |
| design | fuel-cells | 3 | 100.0 % | 33.3 % |
| design | sensors | 3 | 33.3 % | 33.3 % |
| design | synthetic | 56 | 78.6 % | 44.6 % |
| replication | batteries | 105 | 40.0 % | 13.3 % |
| replication | conservation | 2 | 0.0 % | 0.0 % |
| replication | corrosion | 13 | 53.8 % | 46.2 % |
| replication | fuel-cells | 2 | 50.0 % | 50.0 % |
| replication | sensors | 1 | 100.0 % | 0.0 % |
| replication | synthetic | 27 | 77.8 % | 33.3 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 58.9 % | 70.5 % | 82.1 % | 0.668 | 0 |
| replication | 56 | 55.4 % | 67.9 % | 71.4 % | 0.615 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.196e-03 | 3.601e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 2.330e-02 | 3.394e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.3 % | 5.541e-03 | 4.335e-03 | 3.778e-03 |
| design | low_tail | 300 | 99.3 % | 1.671e-02 | 1.884e-02 | 2.898e-03 |
| design | random-1 | 300 | 96.7 % | 4.574e-03 | 5.005e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.190e-03 | 4.595e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.107e-03 | 6.522e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.025e-03 | 2.778e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 3.803e-03 | 4.268e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.144e-03 | 2.315e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 2.580e-02 | 4.083e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.558e-03 | 4.340e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.482e-02 | 1.758e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 3.458e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.274e-03 | 4.032e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 5.044e-03 | 6.470e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 2.913e-03 | 2.349e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.231e-03 | 3.430e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.262e-03 |
| design | conservation | 33 | 3.834e-02 |
| design | corrosion | 216 | 9.024e-02 |
| design | fuel-cells | 26 | 1.298e-02 |
| design | sensors | 27 | 1.097e-02 |
| design | synthetic | 498 | 5.883e-03 |
| replication | batteries | 905 | 3.121e-03 |
| replication | conservation | 18 | 2.032e-02 |
| replication | corrosion | 107 | 6.568e-02 |
| replication | fuel-cells | 18 | 1.369e-02 |
| replication | sensors | 9 | 6.455e-03 |
| replication | synthetic | 241 | 5.793e-03 |

### Selected-model prediction failures

- design: 2700 runs, 104 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.782e-03 | 5.362e-03 | 6.573e-03 | 9.124e-03 | 43.4 % | 57.6 % |
| replication | 1350 | 5.625e-03 | 5.120e-03 | 6.408e-03 | 8.386e-03 | 43.8 % | 56.2 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 17/50 | 0.825 | 0.509 |
| 128 | 50 | 1000 | 17/50 | 0.875 | 0.447 |
| 512 | 50 | 1000 | 26/50 | 1.000 | -0.000 |
| 1024 | 50 | 1000 | 25/50 | 0.975 | 0.099 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 57.4 % | 1000 | 479 |
| 128 | 69.0 % | 1000 | 826 |
| 512 | 88.5 % | 1000 | 1541 |
| 1024 | 100.0 % | 1000 | 2551 |

## Reading

- Stability replicates: canonical stability is 53.0 % on design and 48.0 % on replication, a gap of 5.0 points.
- The Top-5 set does not stabilize: it is identical across seeds on 24.7 % of design spectra and 20.0 % of replication spectra; the median Jaccard is 0.667.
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
replication. No V2 policy is promoted by these campaigns.
