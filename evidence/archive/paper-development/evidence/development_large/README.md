# Large V2 campaigns

> The engine is frozen at `jes-eval-freeze-2026-10-26`. No refit in this
> report: every number is reconstructed from stored runs. The
> 150-spectrum sample is a descriptive replication, not a policy
> confirmation: no V2 policy is frozen or promoted on this branch.

## Stability (11 seeds)

| sample | spectra | runs | raw stable | canonical stable | class stable | Top-5 set stable | median Jaccard |
| --- | ---: | ---: | --- | --- | --- | --- | ---: |
| design | 300 | 3300 | 69.3 % | 75.3 % | 73.0 % | 53.3 % | 1.000 |
| replication | 150 | 1650 | 69.3 % | 72.7 % | 74.0 % | 55.3 % | 1.000 |

### By domain (canonical stable)

| sample | domain | spectra | canonical stable | Top-5 set stable |
| --- | --- | ---: | --- | --- |
| design | batteries | 208 | 71.6 % | 47.6 % |
| design | conservation | 4 | 75.0 % | 75.0 % |
| design | corrosion | 26 | 92.3 % | 76.9 % |
| design | fuel-cells | 3 | 100.0 % | 100.0 % |
| design | sensors | 3 | 66.7 % | 66.7 % |
| design | synthetic | 56 | 80.4 % | 58.9 % |
| replication | batteries | 105 | 73.3 % | 56.2 % |
| replication | conservation | 2 | 50.0 % | 50.0 % |
| replication | corrosion | 13 | 61.5 % | 53.8 % |
| replication | fuel-cells | 2 | 100.0 % | 50.0 % |
| replication | sensors | 1 | 0.0 % | 0.0 % |
| replication | synthetic | 27 | 77.8 % | 55.6 % |

### Denominators and failures

| sample | expected runs | observed | ok | abstained | truncated Top-5 | seeds |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| design | 3300 | 3300 | 3300 | 0.0 % | 0 | 11 |
| replication | 1650 | 1650 | 1650 | 0.0 % | 0 | 11 |

## Top-5 recall (label-eligible, answered)

| sample | spectra | canonical top-1 | top-3 | top-5 | MRR | truncated |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 112 | 44.6 % | 66.1 % | 74.1 % | 0.560 | 0 |
| replication | 56 | 44.6 % | 53.6 % | 62.5 % | 0.507 | 0 |

## Prediction (nine frequency splits, strict train-only)

| sample | scheme | runs | coverage | median relative RMSE | median p90 | leakage diagnostic |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| design | block | 300 | 91.3 % | 3.809e-03 | 4.271e-03 | 1.641e-03 |
| design | high_tail | 300 | 100.0 % | 2.865e-02 | 4.538e-02 | 4.600e-03 |
| design | interleaved | 300 | 99.7 % | 5.690e-03 | 5.113e-03 | 3.909e-03 |
| design | low_tail | 300 | 99.7 % | 1.719e-02 | 1.895e-02 | 2.944e-03 |
| design | random-1 | 300 | 96.7 % | 4.777e-03 | 5.976e-03 | 3.775e-03 |
| design | random-2 | 300 | 98.0 % | 5.384e-03 | 5.003e-03 | 3.363e-03 |
| design | random-3 | 300 | 99.7 % | 5.289e-03 | 6.815e-03 | 4.639e-03 |
| design | random-4 | 300 | 89.3 % | 3.317e-03 | 3.420e-03 | 2.200e-03 |
| design | random-5 | 300 | 91.7 % | 4.320e-03 | 5.188e-03 | 3.119e-03 |
| replication | block | 150 | 89.3 % | 2.472e-03 | 2.755e-03 | 1.314e-03 |
| replication | high_tail | 150 | 100.0 % | 3.115e-02 | 4.830e-02 | 3.601e-03 |
| replication | interleaved | 150 | 100.0 % | 5.628e-03 | 3.523e-03 | 3.146e-03 |
| replication | low_tail | 150 | 100.0 % | 1.426e-02 | 1.685e-02 | 3.224e-03 |
| replication | random-1 | 150 | 98.0 % | 3.923e-03 | 5.069e-03 | 3.260e-03 |
| replication | random-2 | 150 | 95.3 % | 5.684e-03 | 4.365e-03 | 3.303e-03 |
| replication | random-3 | 150 | 100.0 % | 4.910e-03 | 5.359e-03 | 4.625e-03 |
| replication | random-4 | 150 | 92.0 % | 3.702e-03 | 2.407e-03 | 1.424e-03 |
| replication | random-5 | 150 | 90.7 % | 3.531e-03 | 4.412e-03 | 2.587e-03 |

### Prediction by domain (median relative RMSE)

| sample | domain | runs | median |
| --- | --- | ---: | ---: |
| design | batteries | 1796 | 3.514e-03 |
| design | conservation | 33 | 4.056e-02 |
| design | corrosion | 218 | 9.048e-02 |
| design | fuel-cells | 26 | 1.106e-02 |
| design | sensors | 27 | 1.329e-02 |
| design | synthetic | 498 | 5.890e-03 |
| replication | batteries | 905 | 3.288e-03 |
| replication | conservation | 18 | 1.520e-02 |
| replication | corrosion | 107 | 6.586e-02 |
| replication | fuel-cells | 18 | 1.129e-02 |
| replication | sensors | 9 | 9.696e-03 |
| replication | synthetic | 241 | 5.792e-03 |

### Selected-model prediction failures

- design: 2700 runs, 102 abstentions (3.8 %) and 0 numeric failures (0.0 %); errors: none.
- replication: 1350 runs, 52 abstentions (3.9 %) and 0 numeric failures (0.0 %); errors: none.

## Predictive envelope of the five models

| sample | runs | median selected | median best (oracle) | median median | median worst | top-1 is best | selected = best |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| design | 2700 | 5.898e-03 | 5.437e-03 | 6.432e-03 | 8.462e-03 | 31.8 % | 68.5 % |
| replication | 1350 | 5.714e-03 | 5.138e-03 | 6.408e-03 | 8.258e-03 | 33.5 % | 66.9 % |

The *median best* is chosen with the holdout, so it is an oracle bound,
not a deployable prediction. The selected model is already the best of
the five in about half the runs; the envelope's advantage is
concentrated in the runs where the decision did not return the AICc
top-1. Its paired median ratio is 1.0, so the envelope does not
improve the typical answer.

## Seed and budget convergence

| budget | spectra | runs | canonical stable | median modal frequency | median entropy |
| --- | ---: | ---: | ---: | ---: | ---: |
| 32 | 50 | 1000 | 27/50 | 1.000 | -0.000 |
| 128 | 50 | 1000 | 30/50 | 1.000 | -0.000 |
| 512 | 50 | 1000 | 37/50 | 1.000 | -0.000 |
| 1024 | 50 | 1000 | 38/50 | 1.000 | -0.000 |

| budget | same top-1 as 1024 | pairs | median ms |
| --- | ---: | ---: | ---: |
| 32 | 77.0 % | 1000 | 2219 |
| 128 | 84.0 % | 1000 | 3554 |
| 512 | 93.5 % | 1000 | 9422 |
| 1024 | 100.0 % | 1000 | 15272 |

## Reading

- Stability replicates: canonical stability is 75.3 % on design and 72.7 % on replication, a gap of 2.7 points.
- The Top-5 set does not stabilize: it is identical across seeds on 53.3 % of design spectra and 55.3 % of replication spectra; the median Jaccard is 1.000.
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
