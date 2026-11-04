# Decision cascade

The decision state summarises the evidence of the whole model set. The rules
are evaluated in a fixed order and the first match wins.

<AnimFrame caption="Three spectra fall through the cascade and stop at different rules.">
  <AnimDecision />
</AnimFrame>

## Order

1. **Validity of the data** — `DataInvalid`, `TrainSubsetInsufficient`.
2. **Adequacy of the library** — `LibraryInsufficient` (no certified model,
   or best relative RMSE above 0.10).
3. **Optimisation** — `OptimizationUnresolved` (more than 5 % of seed
   transitions unresolved).
4. **Prediction** — `PredictionUnstable` (envelope spread > 0.20).
5. **Parameters** — `ParametersNotIdentifiable` (primary model),
   `TopologyDependent` (mixed identifiability within ΔAICc ≤ 8).
6. **Competition** — `PredictivelyEquivalent` (competitors agree).
7. **Consensus** — `NoConsensus` (< 0.50), `AmbiguousSelection` (< 0.80 or
   several structural classes), `StableSelection` (≥ 0.80).

The order is deliberate: invalid data dominate everything; an empty library
dominates the model questions; instability of the optimisation or of the
prediction dominates a nominal selection; parameter warnings dominate a
topology consensus.

## Two axes

The **validity axis** (rules 1–8) can be evaluated on a single run. The
**consensus axis** (rules 9–11) needs the top-1 of several seeds; in a single
run the aggregate has one seed. A spectrum is reported as stable only when
it passes every validity check *and* the seeds agree.

## Not calibrated

Every state carries `calibrated: false`. The thresholds are explicit and
configurable (`DecisionCriteria`); they describe the evidence, they do not
estimate the probability that a circuit is true.

The full table with reason codes and recommended actions is in the guide:
[Decision states](/guide/decision-states).

`eis_pipeline::report::model::analysis::{ModelSetDecision, DecisionCriteria, DecisionState}`
