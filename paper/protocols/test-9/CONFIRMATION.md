# Test 9 — confirmation run with graded drift

Written and committed before the run it describes.

## 1. Standing

Test 9 was frozen in `fe4364b` and opened once in `5c8f9dd` with the frozen
engine. It failed: the sweep-drift test made 26 of its 29 spectra
`DataInvalid`. That failure motivated a change of the engine (graded drift,
commit `a058d00`): a drift that dividing by a linear drift removes is
corrected, and the corrected spectrum is analysed without a commitment
(`DriftCorrected`). By the withdrawal clause of the protocol (§1), test 9 is
withdrawn as a prospective test of the frozen engine.

This run is therefore a **confirmation**, not a blind test. The spectra had
been seen: the correction `Z / (1 + β t)` was first tried on them during the
exploration of the failure. They were not used afterwards: the engine change
was developed and checked on the synthetic and public sets (unit tests, the
fast suite against `sw4`, the measured corpus and the labelled measured
banks), and test 9 was not run again until this confirmation.

## 2. Engine and configuration

Engine `a058d00`, binary SHA-256
`7cdf5e4d1afebbed6c10f0896dce1fa4a510cd129a895a4a4b8b5ffc7c68a904`.
Everything else as in `PROTOCOL.md` §3–§6: the same 29 spectra
(`paper/protocols/test-9/source-sha256.txt`), populations, run configuration
(`scripts/test9/ferri.py`, default and rule arms), endpoints T1–T5 and gates.
No endpoint, gate or population is changed.

## 3. Reporting

The result is written to `paper/evidence/test-9/confirmation.json` beside the
result of the first opening (`result.json`, which is kept unchanged). Both are
reported: the first opening as a failure of the frozen engine, this run as a
confirmation of the changed engine on data that motivated the change. A pass
here is not evidence of prospective performance.

## 4. Post hoc subset (added after the run)

After the confirmation result was seen, the authors restricted the analysis
to the spectra they judge free of spurious features: GC and Au at 110 mV of
the main group; the two blanks (KCl only) are described without a gate. GC at
170 mV, Au at 135 and 140 mV and the oldRE group were excluded for spurious
features in the spectra and removed from the published dataset (their
SHA-256 stay in `source-sha256.txt`). Because the subset was chosen after the
result, it is reported as a post hoc description
(`paper/evidence/test-9/posthoc-subset.json`), not as a test outcome, and the
verdict of §3 (fail) stands. In it, GC selects a diffusion element in 4 of 5
spectra (all 5 among the five best), with a slope of ln Z_diff(1 Hz) against
ln c of −0.99 ± 0.20 (4 spectra; physics −1); Au selects none in 4 and
returns three- and four-arc ladders; no spectrum receives a commitment.
