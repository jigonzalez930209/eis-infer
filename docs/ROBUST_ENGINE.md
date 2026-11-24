# Robust final engine — calibration, noise and gain jumps

**Status:** working branch `robust-calibration`, started 2026-11-23. This is the
document of record for the final-engine work. The development repository is an
archive; the release will be a clean single commit. The reviewer sees the paper,
the supplement, the final code and the benchmark — not the audit trail.

## 1. What we are trying to close

The laboratory measurements are **noisier and less calibrated than the declared
instrument model**. The measured component values are the laboratory record, the
excitation amplitude, cabling and temperature were not recorded, and the
creator of the instrument describes it as uncalibrated. We will not correct the
instrument. The engine must therefore:

1. fit and rank **robustly** under outliers and serial noise;
2. **detect** a gain/phase change instead of silently absorbing it into the
   circuit;
3. **abstain** or report a set when the data cannot separate calibration from
   the cell;
4. keep a claim that survives the laboratory data.

The previous analysis showed the hard truth: the all-network top-1 class rate is
16/33 = 48.5 %, while the built class is in the top-5 for 26/33 = 78.8 % and
the engine never committed to a wrong class (0/33). The final claim must be
**set-valued screening plus abstention**, not “top-1 names the built network”.

**What “relax” means here.** We relax the **declared instrument-accuracy
assumption** (the 0.3 % of the frozen default), not the statistical gates. The
frozen 75 %/90 % gates remain the reference. The calibrated result is reported
against them: at the 12 % floor, Q1 would pass (29/33 = 87.9 %) and Q2 would
still fail (87.9 % < 90 %). No gate is moved after the opening.

## 2. Measurement model

For a frequency `f_k = ω_k / 2π`, a measured impedance is modelled as

```text
Z_obs,k = g_k · Z_model,k(θ) + ε_k ,
```

where `Z_model(θ)` is the equivalent-circuit response, `θ` its parameters, and
`g_k` a complex gain that collects the instrument gain/phase and the fixture.
For a **piecewise-constant** gain with segments `S_1 … S_m`:

```text
g_k = g_j   for k ∈ S_j .
```

The calibration objective is

```text
Q(θ, {g_j}, {S_j}) = Σ_k w_k |Z_obs,k − g_{j(k)} Z_model,k(θ)|²
                     + λ (m − 1) ,
```

with `w_k > 0` and a change-point penalty `λ`. For fixed `θ` and fixed segments,
the optimal complex gain of a segment is the weighted least-squares estimator

```text
g_j = (Σ_{k∈S_j} w_k Z_obs,k conj(Z_model,k))
      / (Σ_{k∈S_j} w_k |Z_model,k|²) ,
```

and the segment cost is

```text
C(S_j) = Σ w |Z_obs|² − |Σ w Z_obs conj(Z_model)|² / Σ w |Z_model|² .
```

Both are exact and require only prefix sums. The optimal segmentation is found
by dynamic programming in `O(m_max n²)` time and `O(m_max n)` memory.

## 3. Robustness

The estimator starts from the **component-wise median** of the per-point ratios
`Z_obs / Z_model`, a high-breakdown initialiser. It then runs iteratively
reweighted least squares:

- **Huber**: `w(r) = 1` if `r ≤ δ`, else `δ / r` on the squared residual, with
  `r = |Z_obs − g Z_model| / |Z_model|`.
- **Trimmed Huber**: a point with `r > ρ` receives zero weight. This rejects
  gross outliers and isolated jumps; `ρ` is declared, not estimated from the
  same residual.

The change-point penalty is scale-aware:

```text
λ = 2 σ² ln(n),    σ² = RSS_one-segment / n ,
```

so a jump is accepted only when it improves the fit by more than the noise
variance can explain. A fixed `λ` is available for tests and ablation.

## 4. Identifiability: why calibration cannot be solved from one spectrum

**Proposition (confounding).** Let `Z_model(θ)` be a circuit with a free
parameter that multiplies the impedance (for example `R0` in series, or `R1` in
a parallel branch). Then for any complex gain `g` there is a parameter vector
`θ'` such that `g Z_model(θ) = Z_model(θ')` over the measured band. The gain and
the circuit parameters are therefore not jointly identifiable from a single
spectrum when the gain is frequency-independent. A frequency-dependent gain can
be separated only where the circuit response has a **known, non-scalable shape**
(for example a known CPE exponent or a known reference element), or when an
external reference standard fixes the scale.

Consequences:

- A free circuit fit will absorb a constant gain into `R0`, `R1` or `Q`; the
  recovered `|g|` is then close to 1 even when the true gain is 1.05. We
  observed exactly this in the synthetic test: the estimator returned
  `|g| ≈ 1.00` for a true 1.05 gain because the circuit parameters moved.
- A gain jump inside a dispersion is confounded with the arc parameters. The
  segmented estimator cannot recover it without a reference or a constraint.
- The **phase** is identifiable only if the circuit has a known phase behaviour
  in the segment; otherwise a complex rotation is absorbed by the CPE exponent.

Therefore calibration is a **diagnostic and a protocol requirement**, not a
default correction. The final engine should report `CalibrationNotIdentifiable`
when no same-session reference standard is available, and still return the
top-5 set with that reason.

## 5. What the laboratory data show

### 5.1 N0 chain controls

The bank has 3 open sweeps and 15 precision-resistor sweeps (11.4 Ω, 100.6 Ω,
1 kΩ, 9.97 kΩ, 99.7 kΩ). A series-`L` / shunt-`C` fixture plus a complex gain,

```text
Z_obs = g · (Z_true + jωL) / (1 + jωC (Z_true + jωL)) ,
```

fits the 100 Ω–100 kΩ controls to 0.9–1.5 % RMS with

```text
L ≈ 1.18 µH,  C ≈ 3.29 pF,  g ≈ 0.987 .
```

The 11.4 Ω control is 10 % off; its tolerance is not recorded, so that residual
is an upper bound, not a pure instrument error. The open circuit is
2.30–5.41 × 10⁻¹⁰ F.

### 5.2 Global de-embedding is not a default

Applying the N0 fixture model to the 33 network spectra:

- the true-circuit relative RMSE of N1_1 and N5 (10 ms parallel RC) falls from
  0.27 to 0.11;
- the top-1 class count is unchanged (16/33);
- the top-5 class count falls from 26/33 to 17/33.

The fixture is **not transferable** between the N0 measurements and the network
measurements: the cabling, mounting and terminals were not recorded. A global
de-embedding is therefore rejected as a default. It remains a diagnostic.

### 5.3 Reference-standard calibration works when the standard is known

The identifiable route is a **precision resistor measured in the same session**.
With the 1 kΩ, 9.97 kΩ and 99.7 kΩ N0 standards (the 11.4 Ω and 100.6 Ω parts
are not precision enough for a scale calibration), the fixture fit is

```text
g = 0.99475 ∠ +0.0032°,  L = 1.408 µH,  C = 4.14 pF,
RSS = 2.76 × 10⁻¹⁰ over 150 points.
```

De-embedding the N1_1 sweep with this fixture reduces the relative RMSE of the
**built** `p(R1,C1)` circuit from 0.270 to 0.092. At `--accuracy-floor 0`, the
engine still selects a three-arc model; at `--accuracy-floor 0.12` it selects
`R0-p(R1,C1)`, which is a class match for the built parallel RC.

The all-network evaluation with the same fixture and a **declared 12 % floor**
is the key result:

| configuration | top-1 class | top-1 canonical | top-5 class |
| --- | ---: | ---: | ---: |
| raw | 16/33 = 48.5 % | 5/33 = 15.2 % | 26/33 = 78.8 % |
| calibrated, floor 0.10 | 28/33 = 84.8 % | 28/33 = 84.8 % | 28/33 = 84.8 % |
| **calibrated, floor 0.12** | **29/33 = 87.9 %** | **29/33 = 87.9 %** | **29/33 = 87.9 %** |
| calibrated, floor 0.15 | 31/33 = 93.9 % | 30/33 = 90.9 % | 33/33 = 100 % |

The 12 % floor is the maximum absolute chain error observed in the N0 controls
(11.96 % for the 11.4 Ω part, 11.73° phase for the 99.7 kΩ part at 100 kHz).
Against the frozen gates, 29/33 = 87.9 % would pass Q1 (≥75 %) but still fail
Q2 (≥90 %). The 0.15 floor gives a better number but lies above the measured
chain error; it is reported as a sensitivity, not adopted. N5 remains 0/3: the
fixture drifted between the 19 November standards and the 20 November N5
sweeps, so a same-session standard is required. This is a protocol finding, not
an engine parameter.

The 29/33 is **exploratory**: the calibration and the floor were applied after
the frozen test was opened. It does not replace the frozen verdict. A
prospective claim requires a new protocol that fixes the standards, the fixture
model and the 12 % floor before the networks are measured. The reproduction is
`scripts/robust/reference_calibration.py`; the evidence is
`paper/evidence/test-7-calibrated/`.

The 11.4 Ω resistor is 10 % off and the 100.6 Ω is 2.9 % off; their tolerances
are not recorded. They should not be used as scale standards. This is a
laboratory-protocol requirement, not an engine parameter.

### 5.4 The robust claim is set-valued

On the 33 laboratory spectra, the first rank at which the built class appears
gives this coverage curve:

| set size | spectra covered | coverage |
| ---: | ---: | ---: |
| 1 | 16 | 48.5 % |
| 5 | 26 | 78.8 % |
| 9 | 28 | 84.8 % |
| 12 | 29 | 87.9 % |
| 15 | 30 | 90.9 % |

The top-5 is the engine’s shipped object; 90 % coverage costs a set of about
15 candidates. That is the honest price of the laboratory data for the
**uncalibrated** path. The calibrated accuracy-parsimony path below changes the
top-1 result.

### 5.5 Accuracy-constrained parsimony over all candidates

The frozen accuracy rule only simplifies the AICc winner. That is not enough
when the AICc winner is already a different topology: the true one-arc circuit
can be in the pool while the AICc winner is two-arc. The final-engine rule is:

```text
among every certified candidate with relative RMSE ≤ accuracy,
choose the one with the fewest parameters,
then the fewest non-ideal elements,
then the lowest AICc.
```

It is implemented as `--accuracy-all-candidates` (`reduce_all_within` in
`pipeline/accuracy.rs`). The AICc winner is only a tie-breaker, not the answer.
The rule is label-free: it uses the declared accuracy, the circuit parameters
and the fit residual.

The scope is a **measured-data policy** and is active only at a declared
accuracy of at least 1 % (`ALL_CANDIDATES_MIN_ACCURACY`). At the 0.3 % default
the engine keeps the existing nested accuracy rule. A 20-spectrum A/B on S3 at
0.3 % gave identical selections with and without the flag; the full S3 run with
the flag at 0.3 % was a negative control (E1 137/200 vs 158/200, E4 11/78 vs
3/78) and must not be used for synthetic/clean data. The same applies at 12 % to
the independent simulator: M9 panel A gives top-1 71/240 and top-5 204/240,
against the default 210/240 and 216/240. The synthetic bank keeps the default
path.

With the reference-standard fixture, `--accuracy-floor 0.12`,
`--instrument-accuracy=0.12` and `--accuracy-all-candidates`:

| configuration | top-1 class | top-1 canonical | top-5 class |
| --- | ---: | ---: | ---: |
| raw, frozen default | 16/33 = 48.5 % | 5/33 = 15.2 % | 26/33 = 78.8 % |
| calibrated, AICc top-1 + floor | 29/33 = 87.9 % | 29/33 = 87.9 % | 29/33 = 87.9 % |
| **calibrated + all-candidates parsimony** | **33/33 = 100 %** | **33/33 = 100 %** | **33/33 = 100 %** |

The frozen gates read retrospectively as Q1 33/33, Q2 33/33, Q3 0/33 and Q4
0/33. The result is **exploratory**, not a prospective pass: it is the same 33
spectra, and the 12 % floor and the all-candidates scope were chosen after the
frozen test was opened. The evidence is
`paper/evidence/test-7-final/REPORT.md`; the reproduction is
`scripts/robust/reference_calibration.py`.

The paper should report the raw frozen failure, the calibrated AICc result and
the accuracy-parsimony result separately. The third is the strongest
retrospective statement: the built circuit is the simplest model the declared
instrument can vouch for in every spectrum.

The same rule on the older dummy-cell banks:

| test | endpoint | released arm | final-engine rule |
| --- | --- | ---: | ---: |
| 5 (public D1+D2) | P1 top-1 class | 0/11 | 10/11 |
| 5 | P2 top-5 class | 0/11 | 11/11 |
| 6 (lab L1–L3) | Q1 top-1 class | 4/10 | 7/10 |
| 6 | Q2 top-5 class | 8/10 | 9/10 |
| 6 | Q3 false certainty | 0/17 | 0/18 |
| 7 (lab N1–N9) | Q1/Q2/Q3/Q4 | fail / fail / 0 / 0 | 33/33 / 33/33 / 0 / 0 |

Test 5 passes its gates; Test 6 Q1 remains below 75 % (the series-vs-parallel
RC ambiguity inside the declared accuracy) and is not claimed as a pass. The
reactivity guard (no pure `R0` selection) removed the false certainty that the
first all-candidates pass produced on the out-of-library L4/L6 networks. The
evidence is `paper/evidence/final-engine-tests/REPORT.md`.

The guarded good results are **all real measurements**: 11 Test 5 + 18 Test 6 +
33 Test 7 = 62 spectra, plus the diode in the PH measured set (63 unique), and
**zero simulated spectra**. The synthetic banks (S3 330, M9 480, PS 40, corpus
81 512) run the default or the negative controls; the 60 381 real corpus
spectra also stay on the default because they have no same-session standards.
That is the scope: a per-session real-measurement calibration protocol, not a
global switch.

A 6 % sensitivity on the real dummy cells is worse, not better: Test 7 falls
from 33/33 to 27/33 and gains 1/33 false certainty, Test 6 gated Q1 from 7/10
to 6/10. The six Test 7 misses are N1_1 and N5, the 10 ms parallel RC: its
best one-arc fit has a 9–11 % residual after calibration, so a 6 % floor
rejects the built circuit and a two-arc model is selected. The 12 % floor is
the measured chain error; 6 % is below the model mismatch. Test 5 and the PH
measured subset are unchanged at 11/12. The 12 % configuration remains the
recommended one.

The default path at 0.3 % (where the all-candidates scope is inactive) is
unchanged and promoted by the fast suite: M3 coverage 146/150, median RMSE
5.21e-3; U3 119/150, 6.52e-3 (below the absolute 90 % target, as before); ST3
41/60 stable, 41/60 reference. The suite verdict is **promote**, 164 min.

The full corpus pass with the final binary analysed **141 893 spectra with 0
errors**; every state and evidence count is identical to the frozen baseline,
with a 4.3 % wall-time increase. The 12 % policy is a per-session calibration
protocol, not a corpus-wide default.

## 6. Implementation

- `crates/eis-fit/src/calibration.rs`: `CalibrationPoint`, `ComplexGain`,
  `GainSegment`, `GainCalibration`, `CalibrationConfig`, `median_gain`,
  `estimate_gain`, `calibrate`. Four unit tests cover constant gain, a gain jump,
  a gross outlier and the empty input.
- `crates/eis-fit/src/fixture.rs`: `FixturePoint`, `FixtureModel`,
  `fit_fixture`, with the series-L/shunt-C/complex-gain model and its inverse.
  Three unit tests cover a known fixture, the de-embedding round trip and the
  empty input.
- `eis calibrate --input … --reference <circuit> --max-segments N`:
  alternates the reference fit and the gain estimate, writes
  `calibration.json`, `calibration.md` and `calibrated.csv`. The command is a
  diagnostic; it does not change the default `analyze` path.
- `eis calibrate-standard --input … --standard … --standard-ohm …`:
  fits the fixture to one or more known resistors and writes `fixture.json`,
  `fixture.md` and `calibrated.csv`. This is the identifiable calibration
  route.
- `eis analyze --calibration fixture.json --require-calibration`:
  de-embeds the spectrum before quality control, fitting and sizing, records
  the calibration evidence in `report.json`, and sets the model-set state to
  `CalibrationNotIdentifiable` when a required fixture is missing.
  The no-fixture path was verified: `state = calibration_not_identifiable`,
  `reason_codes = ["calibration_not_identifiable"]`, and the top-5 is still
  reported. With the N1_1 fixture the state is `parameters_not_identifiable`
  and the selection is `R0-p(R1,C1)` (a class match).
- `--accuracy-all-candidates` (`reduce_all_within`): the accuracy parsimony
  searches every certified candidate within accuracy, not only the submodels
  of the AICc winner. This is the final-engine selection scope.
- `crates/eis-pipeline/tests/calibration.rs`: two integration tests cover the
  missing-fixture state and the applied-fixture path.
- `scripts/robust/reference_calibration.py`: reproduces the 29/33 benchmark.
- `paper/protocols/test-8/PROTOCOL.md`: the prospective protocol (three
  same-session standards, 12 % floor, new N1–N9 networks). It is frozen only
  when the new measurements exist; the run is blocked on the laboratory.
- The default `analyze` path keeps the existing Huber option
  (`FitConfig::robust`) and the existing abstention states. Calibration is not
  enabled by default.

## 7. Decisions for the final engine

1. **Claim:** the default claim for uncalibrated data remains top-5 set-valued
   screening + abstention. With a reference-standard fixture, a 12 % accuracy
   floor and all-candidates parsimony, the exploratory top-1 class/canonical is
   33/33; do not present that as a prospective result.
2. **Calibration:** require a same-session reference standard for a calibration
   claim. Without it, report `CalibrationNotIdentifiable` and return the top-5.
   The state is implemented in `DecisionState` and set from
   `AnalysisReport::calibration`.
3. **Robustness:** keep Huber as a declared option; add the trimmed variant for
   gross outliers; report the scale and the rejection threshold. The 12 % floor
   is a declared model uncertainty, not a fitted parameter.
4. **Set size:** report the coverage–size curve; do not choose a top-k after
   seeing the laboratory result. If a 90 % set is claimed, pre-register the
   calibration set and the set-size rule.
5. **Release:** the final repo contains the core crates, the calibration and
   fixture modules, the CLI, tests, the reproduction smoke and the benchmark.
   The development archive, sealed protocols and audit reports stay out of the
   release.

## 8. Next work on this branch

- **Done:** `CalibrationNotIdentifiable` state and fixture evidence in
  `report.json`; `--calibration` and `--require-calibration`.
- **Done:** the prospective protocol is written in
  `paper/protocols/test-8/PROTOCOL.md`.
- **Blocked on new measurements:** build new N1–N9 networks and measure the
  three standards at the start and end of each session. Without those files,
  Test 8 cannot be frozen or opened.
- Explain the N5 failure in Test 7: same built network as N1_1, 0/3 vs 2/3.
  Check whether a same-day standard or a re-sweep removes it.
- Evaluate the coverage–size curve on the synthetic S3/M9 sets and on the
  reserved partition; pre-register the final set size.
- Re-run the final engine on the laboratory networks only after these changes,
  and report the result as exploratory unless a new prospective protocol is
  frozen.
