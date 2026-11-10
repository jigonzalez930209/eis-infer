# Decision states

Every analysis carries two answers. The **validity state** says whether one
circuit of the model set can be trusted; the **consensus state** says whether
several seeds agree. States are descriptive; `calibrated` is always `false`.

<AnimFrame caption="Three spectra fall through the cascade: one stops at the data check, one at the topology check, one passes every check and reaches a stable selection.">
  <AnimDecision />
</AnimFrame>

## Validity axis

Nine checks run in a fixed order and **the first that holds sets the state**.
A run that passes all nine is **`Resolved`**: one topology survives under the
declared library and error model.

|   # | state                       | condition                                                                                          | reason code                                                                       | what to do                                                        |
| --: | --------------------------- | -------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
|   1 | `DataInvalid`               | quality control unusable, Lin-KK `fail`, or drift during the sweep                                 | `data_invalid`                                                                    | inspect drift, stationarity and the sweep; re-measure             |
|   2 | `TrainSubsetInsufficient`   | a split left too few points, too narrow a band or overlap                                          | `train_subset_insufficient`                                                       | use a smaller fraction or another scheme                          |
|   3 | `LibraryInsufficient`       | no candidate, none certified, or best relative RMSE > 0.10                                         | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` | the library lacks the shape: supply `--candidates` or a reference |
|   4 | `OptimizationUnresolved`    | seed transitions unresolved in > 5 % (several seeds)                                               | `optimization_unresolved`                                                         | more starts or a multiseed run                                    |
|   5 | `PredictionUnstable`        | the support set holds several topologies whose held-out spread exceeds 0.20 of \|Z\|             | `prediction_spread_above_limit`                                                   | report the model set; do not extrapolate                          |
|   6 | `ParametersNotIdentifiable` | a parameter of the primary model is not determined within a factor of two, or lies at its bound    | `primary_not_identifiable`                                                        | keep the topology, not the values; extend the band                |
|   7 | `TopologyDependent`         | the support set holds several topologies, some identifiable and some not                           | `topology_dependent_identifiability`                                              | read parameters inside each circuit                               |
|   8 | `PredictivelyEquivalent`    | the support set holds several topologies whose held-out spread is within the limit                 | `prediction_spread_within_limit`, `competing_topologies_without_holdout`          | report the set; any member predicts alike                         |
|   9 | `NoiseCorrelated`           | the residuals are serially correlated (runs test z < −1.96 on a noisy spectrum)                    | `correlated_residuals`                                                            | report the set; the ranking's independence assumption fails       |
|   – | `Resolved`                  | all nine checks pass                                                                               | –                                                                                 | the single circuit is supported under the declared assumptions   |

The **support set** is the certified models within ΔAICc 8 of the best, the
primary model always included; checks 5, 7 and 8 apply only when it holds more
than one topology (see [Certification and ranking](/algorithms/ranking)).

State counts are order-dependent: only the first check that holds is
recorded, so a run counted as `ParametersNotIdentifiable` may also meet the
conditions of later checks.

## Consensus axis

Needs several seeds ([`eis multiseed`](./multiseed)) and is evaluated
separately.

| state                | condition                                                                                    | reason code                                       |
| -------------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| `StableSelection`    | modal Top-1 in ≥ 80 % of the seeds, its structural class in ≥ 80 %, mean Top-5 Jaccard ≥ 0.80 | `stable_modal_top1`                               |
| `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes                                | `weak_modal_top1`, `multiple_structural_classes`  |
| `NoConsensus`        | modal Top-1 in fewer than half of the seeds                                                   | `no_modal_consensus`                              |

A stable consensus is agreement between seeds, not a validity verdict. For
compatibility with the report schema, a single-seed run that passes all nine
checks keeps the aggregate label (`StableSelection`, `AmbiguousSelection` or
`NoConsensus`), which for one seed is not a consensus; read it as `Resolved`.

## Parameter vectors

No parameter vector is reported for `DataInvalid`, `TrainSubsetInsufficient`
or `LibraryInsufficient`. For `ParametersNotIdentifiable` and
`TopologyDependent` the values are reported with their flags; read them as
conditional on the circuit.

## Why `Resolved` is rare on measured spectra

The checks are conservative by construction. In the paper's sealed test,
`Resolved` named the generating circuit in 59 of 65 synthetic spectra where it
was issued, but it was issued for none of 150 spectra of one measured part and
8 of 150 of the other; most measured spectra stop because a parameter of the
best circuit is not determined within a factor of two. That is not a failure
to answer: every answered spectrum still receives its model set, its support
set and the reason no single circuit is singled out. The factor-of-two
criterion and the ΔAICc 8 window are declared choices; the report names the
check that stopped each spectrum so that a reader can apply another.
