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

The rule is **on by default** at an accuracy of 0.003 (0.3 % of |Z|), a
generic figure for measured spectra. `--instrument-accuracy=0.02` declares
another value, and `--instrument-accuracy=0` switches it off, as for
model-generated spectra (`AnalysisConfig::instrument_accuracy`). On the
labelled synthetic draws (σ ≥ 0.1 %, Lin-KK residual ≈ σ) the rule never
applies.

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

## Accuracy in the error model

`--accuracy-floor a` enters the declared accuracy in the ranking itself: every
one of the 2N scalar residuals receives a variance floor a²/2, so the
information criteria rank on `RSS + N·a²`. Structure that changes the
impedance by less than `a` then earns no likelihood. It applies to every
candidate, with no gate (`AnalysisConfig::accuracy_floor`, 0 by default).

## All candidates

`--accuracy-all-candidates`, at a declared accuracy of at least 1 %, applies
the selection to every certified candidate rather than to the submodels of the
AICc winner: among the candidates whose relative RMSE is at most the accuracy,
the one with the fewest parameters, then the fewest non-ideal elements, then
the lowest AICc, and never a purely resistive circuit. Below 1 % the flag has
no effect.

## Declaring the accuracy

Read the value from the measurement before the analysis; do not tune it to the
answer.

| what you have | declared accuracy | flags |
| --- | --- | --- |
| a model-generated spectrum | 0 | `--instrument-accuracy=0` |
| a measured spectrum, nothing else | 0.3 % (default) | none |
| a measured spectrum and its Lin-KK residual ε (`lin_kk.relative_rms` of a default run) | max(1 %, 3 ε) | `--accuracy-floor a --instrument-accuracy=a --accuracy-all-candidates` |
| precision resistors measured on the same chain | the chain floor reported by `eis calibrate-standard` (largest over the standard sweeps) | the same, plus `--calibration fixture.json` |

The Lin-KK ladder reproduces any Kramers–Kronig-consistent response closely,
so its residual is the noise floor of the measurement, random and systematic:
no circuit fits the spectrum better. On calibrated laboratory dummy cells the
built circuit left 1.2–1.9 times that residual, hence the factor of three.

Limits, from the paper's evaluation (exploratory): the rules were tested on
networks of resistors and capacitors; on parallel inductor–capacitor networks
the noise-floor rule committed to wrong circuits. On spectra whose
constant-phase or diffusion structure is real, an accuracy of a few per cent
hides that structure: do not use these rules where such structure is the
object of the analysis.

## Calibration and chain floor

`eis calibrate-standard --standard <csv> --standard-ohm <R> …` fits a series
inductance, a shunt capacitance and a complex gain to precision resistors
measured on the same chain (relative residuals, each standard weighing alike)
and writes `fixture.json`. The file records, per standard, the largest and RMS
relative deviation `|Z_deembedded − R| / R` after de-embedding, and their
maximum as `chain_floor`: what the fixture does not explain. Measure the
standards in the same session as the cells, and repeat them to take the
largest chain floor.
