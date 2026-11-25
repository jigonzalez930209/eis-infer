# Reference-standard calibration of the laboratory measurement chain

`eis calibrate-standard` fitted the fixture of equation (3) to the 1 kΩ,
9.97 kΩ and 99.7 kΩ precision resistors of the chain bank
(`datasets/banks/dummy-lab-test7/chain/`), one fit per sweep:

- `fixture.json`, `fixture.md`: sweep S1, the fixture used to de-embed the
  laboratory spectra;
- `replicate-S2/`, `replicate-S3/`: sweeps S2 and S3.

Each `fixture.json` records, per standard, the largest and RMS relative
deviation after de-embedding, and their maximum as `chain_floor`. The declared
accuracy of the calibrated reanalysis is the largest chain floor of the three.
