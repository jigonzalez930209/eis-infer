# Graphical abstract

A three-panel figure.

**Left — the input.** A measured Nyquist and Bode spectrum on a neutral
background. The caption says: *one spectrum, several circuits that fit it*.

**Centre — three separate axes: topological instability, predictive disagreement, parameter identifiability.** A Top-5 candidate table with the
AICc order, and three labelled strips beneath it:

- *Topological* — seed stability of the selected circuit: Top-1 stable on
  47/100 spectra and raw Top-5 stable on 17/100 over 20 seeds.
- *Predictive* — the raw Top-5 disagreement on held-out frequencies, drawn as a
  band around the measured spectrum (a spread, not a calibrated interval).
- *Parametric* — per-parameter states over the Top-5 (within-model stable 2 813,
  topology-dependent 2 061, bound-limited 310, not identifiable 1 030).

A side branch labelled *reference fitted outside the ranking* points to a
separate comparison box. The caption says: *what the report separates, and why
a single circuit hides it*.

**Right — the decision contract.** The states observed on the frozen sets
(`TopologyDependent`, `PredictionUnstable`, `ParametersNotIdentifiable`,
`LibraryInsufficient`, `TrainSubsetInsufficient`, `PredictivelyEquivalent`) with a
reason code on every answered spectrum, and the two promotion results:
re-evaluation sets B and C 96.7 % (145/150) and 96.0 % (96/100), and the prospective sealed test 72.0 % (72/100). Under it,
the sentence: *reproducible is not unique*.

The visual message is that topology, prediction and parameters are different
questions, not a leaderboard. No other software logo appears.
