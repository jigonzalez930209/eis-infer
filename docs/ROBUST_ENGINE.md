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

### 5.3 The robust claim is set-valued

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
15 candidates. That is the honest price of the laboratory data. The final paper
should report the curve, not a relaxed top-1 gate.

## 6. Implementation

- `crates/eis-fit/src/calibration.rs`: `CalibrationPoint`, `ComplexGain`,
  `GainSegment`, `GainCalibration`, `CalibrationConfig`, `median_gain`,
  `estimate_gain`, `calibrate`. Four unit tests cover constant gain, a gain jump,
  a gross outlier and the empty input.
- `eis calibrate --input … --reference <circuit> --max-segments N`:
  alternates the reference fit and the gain estimate, writes
  `calibration.json`, `calibration.md` and `calibrated.csv`. The command is a
  diagnostic; it does not change the default `analyze` path.
- The default `analyze` path keeps the existing Huber option
  (`FitConfig::robust`) and the existing abstention states. Calibration is not
  enabled by default.

## 7. Decisions for the final engine

1. **Claim:** top-5 set-valued screening + abstention. No top-1 physical
   identification claim.
2. **Calibration:** diagnostic; require a same-session reference standard for a
   calibration claim. Without it, report `CalibrationNotIdentifiable`.
3. **Robustness:** keep Huber as a declared option; add the trimmed variant for
   gross outliers; report the scale and the rejection threshold.
4. **Set size:** report the coverage–size curve; do not choose a top-k after
   seeing the laboratory result. If a 90 % set is claimed, pre-register the
   calibration set and the set-size rule.
5. **Release:** the final repo contains the core crates, the calibration module,
   the CLI, tests, the reproduction smoke and the benchmark. The development
   archive, sealed protocols and audit reports stay out of the release.

## 8. Next work on this branch

- Add a `CalibrationNotIdentifiable` decision reason and surface the
  `eis calibrate` diagnostic in `report.json` when the user requests it.
- Add a synthetic benchmark with a **known reference standard** to show when
  calibration is identifiable (and when it is not).
- Evaluate the coverage–size curve on the synthetic S3/M9 sets and on the
  reserved partition; pre-register the final set size.
- Re-run the final engine on the laboratory networks only after these changes,
  and report the result as exploratory unless a new prospective protocol is
  frozen.
