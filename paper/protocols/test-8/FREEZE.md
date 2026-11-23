# Test 8 — freeze record

**Date:** 2026-11-23  
**Status:** protocol and analysis code hashed; sample and engine binary pending.

The SHA-256 of `PROTOCOL.md` and the analysis code is in `PROTOCOL.sha256`.
The protocol is fixed for the future run. The sample hashes, the metadata CSVs
and the engine binary hash are added in the freeze/bind commits when the new
networks are measured.

No engine has run on the Test 8 sample. The test cannot be opened until the
laboratory provides:

1. the unedited exports of the new N1–N9 networks (three sweeps each);
2. the 1 kΩ / 9.97 kΩ / 99.7 kΩ standards measured at the start and end of
   every session;
3. the completed `metadata.csv` and `components.csv`.

The command path is already implemented:

```bash
eis calibrate-standard ... --output fixture
eis analyze --input <spectrum>.csv --output <run> \
  --calibration fixture/fixture.json --require-calibration --accuracy-floor 0.12
```
