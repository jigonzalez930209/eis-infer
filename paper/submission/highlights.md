# Highlights

- Reports a Top-5 model set with a reason code instead of a single equivalent circuit.
- The selected circuit is stable across 20 seeds on 79/100 battery spectra; the raw Top-5 only on 53/100, mostly through seed-dependent candidate discovery.
- Held-out-frequency disagreement among the Top-5 is reported as a spread, never as a calibrated interval.
- Parameter diagnostics separate within-circuit identifiability from cross-circuit interpretation.
- In a sealed test, the single-circuit verdict was correct in 59/65 labelled synthetic spectra; unseen measured spectra were answered at 76 %, below a 90 % target.
- Engine, schemas, result registry, tables and reproduction capsule are open and auditable.
