# Claim matrix

| claim | evidence | scope | status |
| --- | --- | --- | --- |
| Multimodel reporting separates topological instability, predictive disagreement and parameter identifiability | `docs/METHOD.md` | framework | supported |
| A deterministic seed panel is the inferential unit; seed frequency is not a probability | `docs/MULTISEED_CONSENSUS_PROTOCOL.md` | multiseed protocol | supported |
| The selected circuit is stable across seeds for most spectra, the raw Top-5 much less, and the production Top-5 is not universal | `R-STAB-20-TOP1`, `R-STAB-20-RAW-TOP5`, `R-STAB-20-PROD-TOP5`, `R-T4-E2-ENGINE` | stability | supported |
| Element equations and same-topology fitting agree with independent implementations | `R-EQ-SUCCESS`, `R-PYIMPSPEC-COVERAGE`, `R-IMP-RSS-OURS` | external controls | supported |
| Re-evaluation sets B and C pass coverage and prediction gates (development estimates) | `R-CORR2-COVERAGE`, `R-FINAL-COVERAGE`, `paper/evidence/tuning_overlap.json` | re-evaluation sets | supported |
| The sealed test passes every registered gate; coverage on U stays below the absolute 90 % target | `R-T4-E1-ENGINE` to `R-T4-E8-FALSE`, `paper/evidence/test-4/summary.json`, `paper/protocols/test-4/DEVIATIONS.md` | sealed test | supported |
| The remaining seed instability is mainly seed-dependent candidate discovery, measured with one engine; the 100 × 20 campaign ran in quick mode on development data | `R-CAUSE-CANDIDATE`, `R-CAUSE-AICC`, `paper/evidence/stability_100x20_full/README.md` | stability | supported, one engine |
| BatteryDEV (development and held-out) is noise-free and `corrosion-bayesian-sets` is synthetic | `paper/evidence/reevaluation/outcomes.csv`, `datasets/banks/corrosion-bayesian-sets/manifest.json` | data | disclosed |
| Every partition except the sealed test is development-exposed | `paper/MANUSCRIPT.md` Section 2.1, `paper/protocols/test-4/PROTOCOL.md` §4 | governance | disclosed |
| `LibraryInsufficient` means no acceptable fit within the library, not a circuit shown to be missing | `paper/evidence/test-4/per_run.csv`, `crates/eis-fit/src/decision/mod.rs` | sealed test | supported |
| `Resolved` names the generating circuit on synthetic spectra of known circuit | `R-T4-E3`, `R-T4-E4` | sealed test, synthetic part | supported |
| `Resolved` is correct on measured spectra | none | measured spectra | not tested |
| The certified positive relation is a secondary reference diagnostic | `R-HELD-CPR`, `R-HELD-INCONCLUSIVE` | certified references | supported |
| The 300x11 design is the stability population estimate; the 100x20 campaign is a two-source battery stress test | `R-DESIGN-300-CANONICAL`, `R-DESIGN-300-TOP5`, `R-STAB-20-TOP1` | stability | supported |
| Coverage counts answered spectra, not stable selections | `paper/evidence/confirmation-set-b/summary.json`, `paper/SUPPLEMENT.md` S17 | confirmation | supported |
| The frequency-holdout pilot uses exact-spelling fit matching | `paper/evidence/frequency_holdout/summary.json` | prediction | supported |
| The four re-evaluation sets are development estimates, not prospective tests | `paper/SUPPLEMENT.md` S17, `paper/evidence/confirmation-set-b/gates.json` | governance | supported |
| Every `DataInvalid` spectrum of the re-evaluation sets is flagged by the sweep-drift test and still answered | `paper/evidence/linkk_scope.json`, `paper/tables/final/table07_confirmations.md` | re-evaluation sets | supported |
| DRT is auxiliary candidate generation only | `paper/tables/final/table09_drt.md` | DRT ablation | supported |
| Parameters are topology-conditioned | `paper/tables/final/table08_identifiability.md` | identifiability | supported |
| No universal superiority over external tools | `paper/tables/final/table10_external.md` | external tracks | forbidden claim |
| No calibrated probabilistic intervals | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |
| No universal abstention operating point | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |
| No calibrated topology probability | `paper/SUPPLEMENT.md` S19 | report scope | forbidden claim |

`secondary` claims use a labelled denominator below 20 and are not pass/fail
gates. `forbidden claim` rows record claims that the evidence does not support
and that the manuscript must not make.
