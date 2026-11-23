# Test 8 — status

**Blocked on new measurements.** The protocol is written and the engine
integration is ready. `PROTOCOL.md` and the analysis code are hashed in
`PROTOCOL.sha256`; the sample and the engine binary are not bound yet. No new
networks have been measured. The next step needs the laboratory:

1. Build new N1–N9 networks.
2. Measure the 1 kΩ / 9.97 kΩ / 99.7 kΩ standards at the start and end of each
   session.
3. Export the spectra and the metadata, then freeze `PROTOCOL.md` and the
   analysis code in one commit.

Until then, the test-7 calibrated result remains exploratory. The engine
commands are:

```bash
eis calibrate-standard ...
eis analyze --calibration fixture.json --require-calibration \
  --accuracy-floor 0.12 --instrument-accuracy=0.12 --accuracy-all-candidates
```

The `CalibrationNotIdentifiable` state is implemented and tested; a missing
fixture is a reported failure, not a silent fallback.
