# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological instability, predictive disagreement and parameter identifiability | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| Top-1 selection is not stable across seeds; the raw Top-5 is also unstable and the production Top-5 is not universal | `R-STAB-20-TOP1`, `R-STAB-20-RAW-TOP5`, `R-STAB-20-PROD-TOP5` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| Re-evaluation sets B and C pass coverage and prediction gates; the prospective sealed test does not | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE`, `R-PROSP-COVERAGE` | confirmation, final test | supported |
| The certified positive relation is a secondary reference diagnostic; most held-out references are inconclusive | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The 300x11 design is the stability population estimate; the 100x20 campaign is a two-source battery stress test | `R-DESIGN-300-CANONICAL`, `R-DESIGN-300-TOP5`, `R-STAB-20-TOP1` | stability | supported |
| Coverage counts answered spectra, not stable selections | `paper/evidence/confirmation-set-b/summary.json`, `paper/SUPPLEMENT.md` S17 | confirmation | supported |
| The frequency-holdout pilot uses exact-spelling fit matching | `paper/evidence/frequency_holdout/summary.json` | prediction | supported |
| The four frozen sets are re-evaluations of opened sets, not prospective tests | `paper/SUPPLEMENT.md` S17, `paper/evidence/confirmation-set-b/gates.json` | governance | supported |
| QC before the split leaves no `data_invalid` spectrum in the frozen sets | `paper/tables/final/table07_confirmations.md` | all frozen sets | supported |
| DRT is auxiliary candidate generation only | `paper/tables/final/table09_drt.md` | DRT ablation | supported |
| Parameters are topology-conditioned | `paper/tables/final/table08_identifiability.md` | identifiability | supported |
| No universal superiority over external tools | `paper/tables/final/table10_external.md` | external tracks | forbidden claim |
| No calibrated probabilistic intervals | `paper/tables/final/table11_negative.md` | calibration campaigns | forbidden claim |
| No universal abstention operating point | `paper/tables/final/table11_negative.md` | abstention campaigns | forbidden claim |
| No calibrated topology probability | `paper/tables/final/table11_negative.md` | topology calibration | forbidden claim |

`secondary` claims use a labelled denominator below 20 and are not pass/fail
gates. `forbidden claim` rows record claims that the evidence does not support
and that the manuscript must not make.
