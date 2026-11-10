# Instrument accuracy

The information criteria judge a model against the **measurement noise**. A
clean measurement can carry noise an order of magnitude below the
instrument's **accuracy**: a potentiostat that repeats to 0.03 % of |Z| is
typically accurate to 0.1–0.3 %. The AICc then attributes every systematic
deviation of the measurement chain (lead inductance, gain and phase error of
the instrument, dielectric loss of a capacitor) to the cell, and a network
built from three discrete parts is reported as a five-element circuit whose
extra elements are not identifiable.

## When the rule applies

All of:

- the spectrum carries measurement noise (Lin-KK `noise_free` is false: a
  model-generated curve is not an instrument measurement);
- Lin-KK does not fail;
- the Lin-KK relative residual is at most ¼ of the accuracy
  (`RESOLUTION_FRACTION`): only then can the data resolve structure the
  instrument cannot vouch for.

The mode is **off by default**: the default engine's reports are unchanged.
`--instrument-accuracy` turns it on with an accuracy of 0.003 (0.3 % of |Z|);
`--instrument-accuracy=0.002` sets another value
(`AnalysisConfig::instrument_accuracy`, 0 = off). On the labelled synthetic
draws (σ ≥ 0.1 %, Lin-KK residual ≈ σ) the rule never applies.

With the mode on, the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)` also keeps
a reserved candidate slot: the DRT does not always resolve two blocks (a GΩ
coating defeats it).

The mode therefore combines two interventions, the accuracy-aware selection
rule and the ideal-network reserve candidate. `--accuracy-parts rule` or
`--accuracy-parts reserve` runs one of them alone (an ablation; the default is
both). The accuracy is a declared generic floor, not the specification of the
instrument that made the measurement.

## What it does

1. **Submodels.** The submodels of the current AICc winner are enumerated:
   every chain of reductions (removing a leaf or a whole arc, merging the
   series resistors it leaves) and CPE-to-capacitor specialisations
   (`candidates::nesting::submodels`). The ones the library did not propose
   are fitted with the production protocol (at most 96, smallest first). A
   submodel must keep the winner's series resistance: without it a
   distributed element degenerates into one (a Gerischer of vanishing time
   constant is a resistor), and the "simpler" model is the same network in
   disguise.
2. **Selection.** Among the converged submodels whose relative RMSE is within
   the accuracy, the one with the fewest parameters leads the ranking (ties:
   fewer non-ideal elements, then lower AICc). The raw AICc order is kept
   unchanged in the report's raw Top-5; the selection is recorded as
   `accuracy_selection` (final report) and `decision.accuracy_primary`
   (result contract), with a warning that names the AICc winner it replaced.
3. **Decision state.** The selected submodel is the primary model of the
   [decision cascade](./decision). Its support set holds the models that fit
   within the accuracy with no more parameters: the AICc winner and the
   other extensions of the primary carry only structure below the accuracy,
   so they are not competing topologies.

## Effect

On measured Randles dummy cells (R0 = 100 Ω, R1 = 1 kΩ, C1 = 1 µF) the
AICc winner is `L0-R0-p(R1,CPE1)-p(R2,CPE2)`: a 0.2–6 µH lead inductance, a
CPE with n ≈ 0.998 and a ~1 Ω arc that absorbs the instrument's phase
error. `R0-p(R1,C1)` fits within 0.2 % of |Z| and is selected, with its three
values within the parts' tolerances.

The rule does not apply when the instrument's own noise reaches the accuracy
(a high current range, a breadboard): the measurement then cannot tell the
built network from its parasitics, and the AICc decides as usual.
