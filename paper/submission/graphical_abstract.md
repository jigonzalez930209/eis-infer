# Graphical abstract

A three-panel figure.

**Left — the input.** A measured Nyquist and Bode spectrum on a neutral
background. The caption says: *one spectrum, several circuits that fit it*.

**Centre — three separate axes: topological instability, predictive disagreement, parameter identifiability.** A Top-5 candidate table with the
AICc order, and three labelled strips beneath it:

- *Topological* — seed stability of the selected circuit: Top-1 stable on
  79/100 spectra and raw Top-5 stable on 53/100 over 20 seeds.
- *Predictive* — the raw Top-5 disagreement on held-out frequencies, drawn as a
  band around the measured spectrum (a spread, not a calibrated interval).
- *Parametric* — per-parameter states over the Top-5 (within-model stable 3 066,
  topology-dependent 2 070, bound-limited 432, not identifiable 871).

A side branch labelled *reference fitted outside the ranking* points to a
separate comparison box. The caption says: *what the report separates, and why
a single circuit hides it*.

**Right — the decision contract.** The validity states (`DataInvalid`,
`TrainSubsetInsufficient`, `LibraryInsufficient`, `ParametersNotIdentifiable`,
`TopologyDependent`, `PredictivelyEquivalent`, `NoiseCorrelated`, `Resolved`) with a
reason code on every issued report, and the sealed-test results: `Resolved`
matching the generating topology in 59/65 synthetic spectra, and a model-set report issued for
97.3 % (146/150) and 76.0 % (114/150) of the unseen measured spectra. Under it,
the sentence: *reproducible is not unique*.

The visual message is that topology, prediction and parameters are different
questions, not a leaderboard. No other software logo appears.
