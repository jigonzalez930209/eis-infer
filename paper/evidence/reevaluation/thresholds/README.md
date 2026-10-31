# D2–D4 — threshold and rule sensitivity

All three analyses read the stored per-spectrum reports. The RMSE floor and
the AICc window are re-evaluated from stored relative RMSE, ΔAICc and
parameter counts. The AICc-window analysis re-ranks stored candidates
(`rerank: true`); nothing is refitted.

## D2 — indistinguishability

The historical rule is `max |Z1 - Z2| <= selected_RMSE`. It compares a
maximum with a root-mean-square and has no noise model. Against the **next
distinct topology** in the same report it declares equivalence on:

| split | historical max <= selected RMS | RMS relative <= 1 % | <= 2 % | <= 5 % |
| --- | --- | --- | --- | --- |
| development | 53.1 % (1 556/2 928) | 87.0 % (2 547/2 928) | 92.2 % (2 701/2 928) | 97.0 % (2 839/2 928) |
| internal held-out | 1.2 % (1/80) | 85.0 % (68/80) | 88.8 % (71/80) | 95.0 % (76/80) |
| external unlabeled | 77.3 % (484/626) | 90.7 % (568/626) | 95.2 % (596/626) | 98.9 % (619/626) |

The spread between the historical rule and a homogeneous RMS rule is the
point: the historical rule is not an equivalence test, it is a very strict
maximum rule whose verdict depends on the selected fit's own residual. A
5 % RMS tolerance is too loose to be a scientific equivalence claim; 1 % is
plausible but was not pre-specified. The manuscript therefore keeps the
historical rule as **sensitivity C** and does not use it as the primary
response-equivalence metric. The predictive alternative is measured in the
frequency-holdout experiment (Group I); a tau is selected only from the
training/development side, never from the held-out result.

The noise-normalized alternative (`max relative difference <= c * noise`)
is in `indistinguishability.json`; it depends on the QC noise estimate,
which is available for most spectra but is itself an estimate.

## D3 — RMSE floor

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc, with the noise allowance set to zero. The identity and equivalence
clauses do not depend on the floor.

| floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 80.2 % | 67.3 % | 96.2 % | 20.0 % |
| 0.01 | 88.4 % | 73.0 % | 96.2 % | 20.0 % |
| 0.02 | 89.8 % | 73.6 % | 96.2 % | 20.0 % |
| 0.03 | 93.3 % | 76.1 % | 97.5 % | 20.0 % |
| 0.05 | 95.7 % | 76.9 % | 97.5 % | 20.0 % |
| 0.075 | 96.3 % | 77.2 % | 97.5 % | 20.0 % |
| **0.1** | **97.2 %** | **77.3 %** | **97.5 %** | **20.0 %** |
| 0.15 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |
| 0.2 | 97.3 % | 77.3 % | 97.5 % | 20.0 % |

The shipped 0.1 floor is at the start of a plateau, not a cliff. It is an
operational threshold, not a calibrated noise level. The held-out collapse
is not caused by the floor: the certified rate is flat at 20.0 % across the
whole range.

## D4 — parsimony window

Re-ranking the stored candidates with the engine's cascade, including the
diffusion protection:

| window | development same top-1 | canonical label | class | held-out same top-1 | canonical label |
| ---: | --- | --- | --- | --- | --- |
| 0 | 87.8 % | 49.3 % | 52.8 % | 97.5 % | 16.2 % |
| 2 | 91.8 % | 54.4 % | 57.0 % | 97.5 % | 16.2 % |
| 4 | 94.7 % | 56.3 % | 58.7 % | 98.8 % | 16.2 % |
| 6 | 97.4 % | 57.3 % | 59.4 % | 98.8 % | 16.2 % |
| **8** | **100.0 %** | **58.4 %** | **60.5 %** | **100.0 %** | **16.2 %** |
| 10 | 98.1 % | 58.9 % | 60.7 % | 100.0 % | 16.2 % |
| 16 | 91.4 % | 59.0 % | 60.8 % | 100.0 % | 16.2 % |

The window-8 row reproduces the stored selection exactly (100 % same
top-1); that is a consistency check, not evidence that 8 is optimal. Above
8 the canonical label rate rises by less than one percentage point while
the selection changes more; below 8 the label rate falls and the complexity
is unchanged. The 8 is a development policy choice and is reported as such.
The diffusion-protected window is the only variant in which the held-out
top-1 never falls.

## What the paper reports

- D2: historical rule only as a sensitivity; RMS curve shown; no tau
  selected from the held-out set.
- D3: 0.1 floor with the full curve; the certified result is flat.
- D4: window 8 with the full curve; no claim of optimality.
