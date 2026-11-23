# Test 8 — prospective reference-standard calibration on new dummy cells

**Status:** draft for freeze. No engine has run on the sample. The protocol is
frozen only when the sample files, the standards and the engine binary are
hashed and committed; after the opening no gate, population or analysis is
changed.

## 1. Purpose

Test 7 showed that the raw top-1 rate is dominated by structure below the real
instrument accuracy: with a same-session reference standard and a declared 12 %
accuracy floor, the exploratory top-1 class rate on the existing 33 spectra is
29/33 = 87.9 % (canonical 29/33; top-5 29/33). The result is post hoc. Test 8
asks the prospective question on **new networks**:

> With a fixture fitted from three same-session standards and a pre-registered
> 12 % accuracy floor, does the engine name the built class in at least 75 % of
> the gated spectra and put it in the top-5 in at least 90 %?

## 2. Sample

- **Networks:** new builds of the N1–N9 families, three sweeps each, 27 spectra
  minimum. A network is one independent unit; the three sweeps are replicates.
- **Standards:** 1 kΩ, 9.97 kΩ and 99.7 kΩ precision resistors, measured at the
  **start and at the end** of every session, with the same cables, terminals and
  mounting as the networks. The 11.4 Ω and 100.6 Ω parts are not scale
  standards.
- **Metadata:** record the excitation amplitude, DC bias, cable type and length,
  terminal configuration, mounting, Faraday cage, temperature, potentiostat
  model/serial and software version. Fields not recorded are written
  `not recorded`; they are not silently omitted.
- **Components:** every part measured before assembly with an LCR meter at
  1 kHz, including the dissipation factor for capacitors and the meter accuracy
  for the range. The recorded values, not the nominal values, define the build.

## 3. Calibration

1. Fit the fixture `Z_obs = g (Z + jωL) / (1 + jωC (Z + jωL))` to the three
   standards of the session with `eis calibrate-standard`.
2. The fixture must satisfy: `|g|` within 2 % of 1, `|phase|` below 1°,
   `L` between 0.2 and 5 µH, `C` between 0.5 and 10 pF. A fixture outside these
   boxes is a calibration failure, not a network failure.
3. Analyse every spectrum with
   `eis analyze --calibration fixture.json --require-calibration --accuracy-floor 0.12 --instrument-accuracy=0.12 --accuracy-all-candidates`.
   The run must record `calibration.identifiable = true`; a missing or failed
   fixture is `CalibrationNotIdentifiable` and stays in the denominator. The
   all-candidates accuracy scope selects the simplest certified model within
   12 %; the AICc winner is only a tie-breaker.
4. The 12 % floor is the maximum absolute chain error measured in the N0
   controls (11.96 % |Z|, 11.73° phase). It is not tuned on the test sample.

## 4. Endpoints and gates

Gated population G: every primary sweep of the new networks.

| id | endpoint | population | gate |
| --- | --- | --- | --- |
| Q1 | top-1 class match | G | at least 75 % |
| Q2 | built class in the raw Top-5 | G | at least 90 % |
| Q3 | a selection state whose top-1 is not a class match | every spectrum | none |
| Q4 | noise-free flag on a physical measurement | every spectrum | none |
| C1 | calibration identifiable | every spectrum | 100 % (a missing fixture is a failure) |

The test passes when Q1–Q4 and C1 pass. Secondary endpoints, no gate: canonical
top-1, top-1 stability across 11 seeds, fitted element values against the LCR
measurements (resistors within 2 %, capacitors within 5 %), and the top-k
coverage curve.

## 5. Statistics

- The unit is the network. Report the per-spectrum rate with a Wilson 95 %
  interval and the network-majority rate with a cluster bootstrap (20 000
  resamples).
- Do not move a gate after the opening. If a gate fails, report the failure and
  the estimate; do not choose a new threshold on the same sample.
- The 12 % floor is fixed before the run. A sensitivity at 0.10 and 0.15 is
  reported but is not the primary result.

## 6. Freeze and opening

1. Copy the unedited exports and the two metadata CSVs into
   `datasets/<YYYYMMDD>/`; record the SHA-256 of every file.
2. Freeze this protocol and the analysis code (`scripts/robust/reference_calibration.py`,
   `scripts/robust/score_runs.py`, `scripts/test7/lab.py` for the import) in one
   commit.
3. Bind the engine binary hash in a second commit.
4. Open once: run the calibration and the analysis, write
   `paper/evidence/test-8/results.json`, and record the opening.
5. The seal is light unless a third-party deposit is made; state which in the
   paper.

## 7. Analysis commands

```bash
# fixture from the session standards
eis calibrate-standard \
  --input datasets/<date>/spectra/<first>.csv \
  --output runs/test8/fixture \
  --standard datasets/<date>/chain/standard-1k.csv \
  --standard datasets/<date>/chain/standard-10k.csv \
  --standard datasets/<date>/chain/standard-100k.csv \
  --standard-ohm 1000 --standard-ohm 9970 --standard-ohm 99700

# calibrated analysis of every spectrum
eis analyze --input <spectrum>.csv --output runs/test8/<id> \
  --calibration runs/test8/fixture/fixture.json --require-calibration \
  --accuracy-floor 0.12 --instrument-accuracy=0.12 --accuracy-all-candidates \
  --seed 42 --mode full
```

The scorer is `scripts/robust/score_runs.py`. The benchmark wrapper is
`scripts/robust/reference_calibration.py`.

## 8. Decision and reporting

- The frozen test passes only if Q1–Q4 and C1 pass. A failure is reported as a
  failure.
- The calibrated top-1 is reported only with the fixture of the same session.
  A cross-session fixture is a sensitivity analysis, not a result.
- If Q1 passes but Q2 fails, the paper reports the set-valued claim (top-5) and
  the calibrated top-1 as a secondary result.
- The final paper does not claim a universal top-1 recovery; it claims what Test
  8 measures on the new networks.
