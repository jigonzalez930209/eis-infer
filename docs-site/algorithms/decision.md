# Decision cascade

The decision state summarises the evidence of the whole model set. The rules
are evaluated in a fixed order and the first match wins.

<AnimFrame caption="Three spectra fall through the cascade and stop at different rules.">
  <AnimDecision />
</AnimFrame>

## Order

1. **Validity of the data** — `DataInvalid` (quality control, Lin-KK or drift
   during the sweep), `TrainSubsetInsufficient`.
2. **Adequacy of the library** — `LibraryInsufficient` (no certified model,
   or best relative RMSE above 0.10).
3. **Optimisation** — `OptimizationUnresolved` (more than 5 % of seed
   transitions unresolved).
4. **Prediction** — `PredictionUnstable` (the support set's topologies spread
   by more than 0.20 of |Z| on held-out frequencies).
5. **Parameters** — `ParametersNotIdentifiable` (primary model, by profile
   likelihood), `TopologyDependent` (identifiable and non-identifiable
   topologies in the support set).
6. **Competition** — `PredictivelyEquivalent` (several supported topologies
   that predict alike).
7. **Error model** — `NoiseCorrelated` (serially correlated residuals).
8. **Consensus** — `NoConsensus` (< 0.50), `AmbiguousSelection` (< 0.80 or
   several structural classes), `StableSelection` (≥ 0.80).

The order is deliberate: invalid data dominate everything; an empty library
dominates the model questions; instability of the optimisation or of the
prediction dominates a nominal selection; parameter warnings dominate a
topology consensus; and the ranking that would name a selection is withheld
when its independence assumption fails.

## The support set

The competition checks read the **support set**: the certified models within
ΔAICc 8 of the best, the primary always included. A model that only extends
the primary (a chain of edits, each removing a leaf or an arc or specialising a
CPE to a capacitor, turns it into the primary), fits worse and is never
identifiable is set aside when the primary itself is determined (largest
relative standard error ≤ 0.10): it is the primary plus unsupported
structure, not another explanation. With the instrument-accuracy mode the
support set is the models that fit within the declared accuracy with no more
parameters than the primary ([Instrument accuracy](/algorithms/instrument-accuracy)).

## Two axes

The **validity axis** (rules 1–9) can be evaluated on a single run; a run that
passes it is `Resolved`. The **consensus axis** needs the Top-1 of several
seeds; in a single run the aggregate has one seed. A spectrum is reported as
stable only when it passes every validity check *and* the seeds agree.

## Not calibrated

Every state carries `calibrated: false`. The thresholds are explicit and
configurable (`DecisionCriteria`); they describe the evidence, they do not
estimate the probability that a circuit is true.

The full table with reason codes and recommended actions is in the guide:
[Decision states](/guide/decision-states).

`eis_pipeline::report::model::analysis::{ModelSetDecision, DecisionCriteria, DecisionState}`
