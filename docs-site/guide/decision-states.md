# Decision states

Every analysis ends in one state. The rules are tried in order and **the first
that matches wins**. States are descriptive; `calibrated` is always `false`.

<AnimFrame caption="Three spectra fall through the cascade: one stops at the data check, one at the topology check, one reaches a stable selection.">
  <AnimDecision />
</AnimFrame>

|   # | state                       | condition                                                      | reason code                                                                       | what to do                                                        |
| --: | --------------------------- | -------------------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
|   1 | `DataInvalid`               | quality unusable or Lin-KK `fail`                              | `data_invalid`                                                                    | inspect drift, stationarity and the sweep; re-measure             |
|   2 | `TrainSubsetInsufficient`   | a split left too few points, too narrow a band or overlap      | `train_subset_insufficient`                                                       | use a smaller fraction or another scheme                          |
|   3 | `LibraryInsufficient`       | no candidate, none certified, or best relative RMSE > 0.10     | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` | the library lacks the shape: supply `--candidates` or a reference |
|   4 | `OptimizationUnresolved`    | seed transitions unresolved in > 5 %                           | `optimization_unresolved`                                                         | more starts or a multiseed run                                    |
|   5 | `PredictionUnstable`        | Top-5 spread on held-out points > 0.20 of \|Z\|                | `prediction_spread_above_limit`                                                   | report the model set; do not extrapolate                          |
|   6 | `ParametersNotIdentifiable` | the primary model fails the profile check                      | `primary_not_identifiable`                                                        | keep the topology, not the values; extend the band                |
|   7 | `TopologyDependent`         | inside ΔAICc ≤ 8, identifiable and non-identifiable models mix | `topology_dependent_identifiability`                                              | read parameters inside each circuit                               |
|   8 | `PredictivelyEquivalent`    | competitors agree within the spread limit                      | `prediction_spread_within_limit`                                                  | report the set; any member predicts alike                         |
|   9 | `NoConsensus`               | modal top-1 frequency < 0.50                                   | `no_modal_consensus`                                                              | the seeds disagree: report the set                                |
|  10 | `AmbiguousSelection`        | modal top-1 frequency < 0.80, or several structural classes    | `weak_modal_top1`, `multiple_structural_classes`                                  | report the modal model with its frequency                         |
|  11 | `StableSelection`           | modal top-1 frequency ≥ 0.80                                   | `stable_modal_top1`                                                               | the selection is reproducible                                     |

States 9–11 are the _consensus axis_: they need several seeds
([`eis multiseed`](./multiseed)). A single run that passes every check reports
the consensus state of its one-seed aggregate.

## Parameter vectors

No parameter vector is reported for `DataInvalid`,
`TrainSubsetInsufficient` or `LibraryInsufficient`. For
`ParametersNotIdentifiable` and `TopologyDependent` the values are reported
with their flags; read them as conditional on the circuit.

## Why `Resolved` (states 9–11) is rare

The checks are conservative by construction. A spectrum reaches the consensus
axis only when the data are valid, a certified model fits, the competitors do
not disagree, and every supported model's parameters are determined. On real
data the parameter checks stop most spectra. Two rules of the cascade (the
normalisation of the prediction spread and the scope of the topology check) were
changed after their effect on the re-evaluation sets was seen; the paper reports
this (Section 2.8).
