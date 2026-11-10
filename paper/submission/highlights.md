# Highlights

- Reports a Top-5 model set with a reason code instead of a single equivalent circuit.
- The selected circuit is stable across 20 seeds on 79/100 battery spectra; the raw Top-5 only on 53/100, mostly through seed-dependent candidate discovery.
- Held-out-frequency disagreement among the Top-5 is reported as a spread, never as a calibrated interval.
- Parameter diagnostics separate within-circuit identifiability from cross-circuit interpretation.
- In a sealed test, the single-circuit verdict matched the generating topology in 59/65 synthetic spectra; a model-set report was issued for 76 % of unseen measured spectra, below a 90 % target.
- On measured dummy cells the default ranking preferred larger circuits than the built network, consistent with lead and instrument structure, and certified no single circuit.
- Engine, schemas, result registry, tables and reproduction capsule are open and auditable.
