# Test 7 — reference-standard calibration and a declared accuracy floor

> **Superseded by the final retrospective result:** with the same fixture and
> the all-candidates accuracy parsimony, the built topology is selected in
> 33/33 spectra. See `paper/evidence/test-7-final/REPORT.md`. The 29/33 below is
> the AICc-top-1 intermediate result and is kept for the comparison.

**Status: exploratory, post hoc.** The frozen test-7 protocol and its primary
verdict are unchanged: Q1 8/15 and Q2 13/15 fail the 75 %/90 % gates; Q3 and Q4
are 0/33. This report asks a different question: what happens when the
measurement chain is characterised with a **reference standard measured in the
same campaign** and the ranking is told the real instrument accuracy?

## 1. Protocol

- **Standards:** 1 kΩ, 9.97 kΩ and 99.7 kΩ precision resistors, sweep S1.
  The 11.4 Ω and 100.6 Ω parts are not used as scale standards: their
  deviations are 10 % and 2.9 %, and their tolerances are not recorded.
- **Fixture model:** `Z_obs = g (Z + jωL) / (1 + jωC (Z + jωL))`, with a complex
  gain `g`, series `L` and shunt `C`, fitted to the three standards jointly.
- **Fit:** `g = 0.99475 ∠ +0.0032°`, `L = 1.408 µH`, `C = 4.14 pF`,
  RSS `2.76 × 10⁻¹⁰` over 150 points.
- **De-embedding:** `Z = 1/(1/(Z_obs/g) − jωC) − jωL` applied to every network
  spectrum.
- **Accuracy floor:** `0.12` (12 % of |Z|), the maximum absolute chain error
  observed in the N0 controls (11.96 % for the 11.4 Ω part; 11.73° phase for the
  99.7 kΩ part at 100 kHz). The floor is a **declared model uncertainty**, not
  a fitted parameter. It is passed as `--accuracy-floor 0.12`.
- **Engine:** frozen `1dda2ea` binary, full mode, seed 42, no uncertainty.

The fixture is stable across the three standard sweeps for the gain
(`0.99475 / 0.99462 / 0.99469`) and the capacitance (`4.14 / 3.91 / 3.77 pF`);
the inductance varies more (`1.41 / 0.85 / 1.11 µH`). The fixture is therefore a
campaign-level estimate, not a per-spectrum truth.

## 2. Result

| set | top-1 class | top-1 canonical | top-5 class |
| --- | ---: | ---: | ---: |
| raw, no calibration (previous analysis) | 16/33 = 48.5 % | 5/33 = 15.2 % | 26/33 = 78.8 % |
| calibrated, floor 0.10 | 28/33 = 84.8 % | 28/33 = 84.8 % | 28/33 = 84.8 % |
| **calibrated, floor 0.12** | **29/33 = 87.9 %** | **29/33 = 87.9 %** | **29/33 = 87.9 %** |
| calibrated, floor 0.15 | 31/33 = 93.9 % | 30/33 = 90.9 % | 33/33 = 100 % |

Per network at floor 0.12:

| network | class match | canonical | top-5 |
| --- | ---: | ---: | ---: |
| N1 | 3/3 | 3/3 | 3/3 |
| N1_1 | 2/3 | 2/3 | 2/3 |
| N1_2 | 3/3 | 3/3 | 3/3 |
| N2 | 3/3 | 3/3 | 3/3 |
| N3 | 3/3 | 3/3 | 3/3 |
| N4 | 3/3 | 3/3 | 3/3 |
| N5 | 0/3 | 0/3 | 0/3 |
| N6 | 3/3 | 3/3 | 3/3 |
| N7 | 3/3 | 3/3 | 3/3 |
| N8 | 3/3 | 3/3 | 3/3 |
| N9 | 3/3 | 3/3 | 3/3 |

The exact built topology (canonical) is recovered in 29/33, not only the
effective class. That is the strongest result in the laboratory data so far.
Against the frozen gates, 29/33 = 87.9 % would pass Q1 (≥75 %) but still fail
Q2 (≥90 %). The 90 % top-5 gate is not met even with the 12 % floor; the 15 %
floor reaches 33/33 but lies above the measured N0 error and is not adopted.

## 3. Reading

- The raw failures were dominated by **structure below the real instrument
  accuracy**: with the declared 12 % floor, the engine stops attributing that
  structure to the cell and selects the simpler built circuit.
- The fixture calibration is **necessary but not sufficient**: the floor is what
  prevents the extra arcs. A calibration alone (floor 0) still selects
  three-arc models.
- N5 remains 0/3. It is the same built `p(R1,C1)` as N1_1 (which reaches 2/3).
  The likely cause is that the fixture drifted between the 19 November
  standards and the 20 November N5 sweeps; a same-session standard is required.
  This is a protocol finding, not an engine parameter.
- The 0.15 floor gives 31/33 but is above the measured N0 error; it is not
  adopted. The 0.12 value is the measured upper bound, and the result is
  reported with the sensitivity table rather than the best number.
- The result is **exploratory**: the calibration and the floor were applied
  after the frozen test was opened. It does not replace the frozen verdict. A
  prospective claim requires a new protocol that fixes the standard, the
  fixture model and the 12 % floor **before** measuring new networks.

## 4. Reproduce

```bash
# fixture from the N0 standards
target/release/eis calibrate-standard \
  --input datasets/banks/dummy-lab-test7/spectra/N1_1_S1_14-Pot_Z.csv \
  --output /tmp/fixture \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_1000ohms_S1_14-Pot_Z.csv \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_9.97Kohms_S1_14-Pot_Z.csv \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_99.7Kohms_S1_14-Pot_Z.csv \
  --standard-ohm 1000 --standard-ohm 9970 --standard-ohm 99700
```

The calibrated spectra are generated from `fixture.json` with the inverse in
§1. The engine is run with `--accuracy-floor 0.12`; the scorer is
`scripts/robust/score_runs.py`. The JSON files next to this report are the
scores at floors 0.10, 0.12 and 0.15.

The same calibration is now integrated in the engine:

```bash
eis analyze --input <spectrum>.csv --output <run> \
  --calibration fixture.json --require-calibration --accuracy-floor 0.12
```

Without a fixture, the report carries `calibration.identifiable = false` and
the model-set state `calibration_not_identifiable`; the top-5 is still
reported. With the N1_1 fixture the state is `parameters_not_identifiable`
and the selection is `R0-p(R1,C1)`, a class match.

**Do not present the 29/33 as a prospective pass.** It is a post-hoc
reanalysis that identifies the mechanism of the raw failure and the protocol
needed for the final test.
