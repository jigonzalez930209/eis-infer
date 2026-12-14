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
