# Final numbers — EIS

> Every numeric row resolves to `paper/results_registry.json` unless marked as
> a suite result. The registry is the canonical source; this sheet is a human
> index.

## Primary endpoints and reference diagnostics

The CPR rows are secondary reference diagnostics under the multimodel scope of
this paper; the stability, prediction, identifiability and sealed-test rows are
the primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-COVERAGE | Development coverage | 99.4 % (2 950/2 969); 95 % CI 99.0–99.6 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 89.4 % (2 655/2 969); 95 % CI 88.3–90.5 |
| R-DEV-CPR | Development certified positive relation | 86.5 % (2 551/2 950); 95 % CI 85.2–87.7 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 3.4 % (101/2 950); 95 % CI 2.8–4.1 |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 66.3 % (53/80); 95 % CI 55.4–75.7 |
| R-HELD-CPR | Held-out certified positive relation | 56.3 % (45/80); 95 % CI 45.3–66.6 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 11.3 % (9/80); 95 % CI 6.0–20.0 |
| R-EXT-COVERAGE | External unlabeled coverage | 99.2 % (631/636); 95 % CI 98.2–99.7 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 33.7 % (995/2 950); 95 % CI 32.0–35.5 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 25.0 % (20/80); 95 % CI 16.8–35.5 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 44.8 % (283/631); 95 % CI 41.0–48.7 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 35.5 % (1 298/3 661); 95 % CI 33.9–37.0 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 70.0 % (70/100); 95 % CI 60.4–78.1 |
| R-SEED-CANONICAL | Seed-stable canonical topology | 75.0 % (75/100); 95 % CI 65.7–82.5 |
| R-SEED-CLASS | Seed-stable class | 78.0 % (78/100); 95 % CI 68.9–85.0 |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 13.0 % (13/100); 95 % CI 7.8–21.0 |
| R-ALIAS-ONLY | Alias-only stability transitions | 5 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 10 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 91 |
| R-QUADRANT-SS | Stable topology and stable parameters | 70 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 0 |
| R-QUADRANT-US | Unstable topology and stable parameters | 30 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 0 |

## Critical 100 × 20 battery stress test

| ID | quantity | value |
| --- | --- | --- |
| R-STAB-20-TOP1 | Critical 100x20 raw Top-1 stable | 79/100 |
| R-STAB-20-RAW-TOP5 | Critical 100x20 raw Top-5 stable | 53/100 |
| R-STAB-20-PROD-TOP5 | Critical 100x20 production Top-5 stable | 53/100 |
| R-STAB-20-JACCARD-RAW | Critical 100x20 median raw Top-5 Jaccard | 1.000 |
| R-STAB-20-JACCARD-PROD | Critical 100x20 median production Top-5 Jaccard | 1.000 |
| R-STAB-20-ENTROPY | Critical 100x20 median seed entropy | 0.000 |
| R-STAB-20-MODAL | Critical 100x20 median modal frequency | 1.00 |

## Design and replication stability (11 seeds)

| ID | quantity | value |
| --- | --- | --- |
| R-DESIGN-300-CANONICAL | 300x11 design canonical Top-1 stable | 75.3 % (226/300); 95 % CI 70.2–79.9 |
| R-DESIGN-300-TOP5 | 300x11 design raw Top-5 stable | 53.3 % (160/300); 95 % CI 47.7–58.9 |
| R-DESIGN-300-JACCARD | 300x11 design median Top-5 Jaccard | 1.000 |
| R-REPLICATION-150-CANONICAL | 150x11 replication canonical Top-1 stable | 72.7 % (109/150); 95 % CI 65.0–79.2 |
| R-REPLICATION-150-TOP5 | 150x11 replication raw Top-5 stable | 55.3 % (83/150); 95 % CI 47.3–63.1 |
| R-REPLICATION-150-JACCARD | 150x11 replication median Top-5 Jaccard | 1.000 |

## Full corpus descriptive pass

Descriptive `quick` pass over all 142,691 spectra. Not used by the
re-evaluation sets or the sealed test.

| ID | quantity | value |
| --- | --- | --- |
| R-CORPUS-SPECTRA | Full-corpus descriptive pass: spectra | 142 691 |
| R-CORPUS-ANSWERED | Full-corpus descriptive pass: answered | 137 801 |
| R-CORPUS-ABSTAINED | Full-corpus descriptive pass: abstained | 3.43 % (4 890/142 691); 95 % CI 3.3–3.5 |
| R-CORPUS-VALID | Full-corpus descriptive pass: Valid | 52 155 |
| R-CORPUS-QUALIFIED | Full-corpus descriptive pass: Qualified | 85 646 |
| R-CORPUS-REJECTED | Full-corpus descriptive pass: Rejected | 4 890 |
| R-CORPUS-REAL-ABSTAINED | Full-corpus descriptive pass: real abstained | 8.38 % (4 875/58 179); 95 % CI 8.2–8.6 |
| R-CORPUS-SYNTHETIC-ABSTAINED | Full-corpus descriptive pass: synthetic abstained | 0.02 % (15/84 512); 95 % CI 0.0–0.0 |
| R-CORPUS-KK-FAIL | Full-corpus descriptive pass: Lin-KK failures | 1.89 % (2 702/142 691); 95 % CI 1.8–2.0 |
| R-CORPUS-ERRORS | Full-corpus descriptive pass: errors | 0 |


## Identifiability (raw AICc Top-5)

| ID | quantity | value |
| --- | --- | --- |
| R-IDENT-SPECTRA | Spectra in the per-model campaign | 150 |
| R-IDENT-MODELS | Models in the per-model campaign | 750 |
| R-IDENT-PARAMS | Parameters in the per-model campaign | 6 439 |
| R-IDENT-STABLE | Within-model stable parameters | 3 066 |
| R-IDENT-TOPOLOGY | Topology-dependent parameters | 2 070 |
| R-IDENT-BOUND | Bound-limited parameters | 432 |
| R-IDENT-NONID | Not-identifiable parameters | 871 |
| R-IDENT-BOOTSTRAP | Bootstrap success | 95.0 % (14 253/15 000); 95 % CI 94.7–95.4 |
| R-IDENT-PROFILES | Finite profile likelihoods | 98.7 % (6 356/6 439); 95 % CI 98.4–99.0 |
| R-IDENT-TOPO-SPECTRA | Spectra with at least one topology-dependent parameter | 136/150 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 4.61e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 79.2 % (19/24); 95 % CI 59.5–90.8 |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 8.78e-4 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.34e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 1.39e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 95.8 % (23/24); 95 % CI 79.8–99.3 |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24); 95 % CI 74.2–97.7 |
| R-FH-PROD-EVALUATED | Frequency holdout production evaluated | 198/216 |
| R-FH-AICC-EVALUATED | Frequency holdout AICc-winner evaluated | 216/216 |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 2.63e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 3.72e-3 |

## Re-evaluation sets (development estimates)

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First re-evaluation set coverage | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-FIRST-RMSE | First re-evaluation set median held-out relative RMSE (train-only fit) | 4.79e-3 |
| R-FIRST-TOP5 | First re-evaluation set Top-5 truth on the labelled subset | 95.0 % (19/20); 95 % CI 76.4–99.1 |
| R-CORR1-COVERAGE | Re-evaluation set A coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR1-RMSE | Re-evaluation set A median held-out relative RMSE (train-only fit) | 5.38e-3 |
| R-CORR1-TRAIN | Re-evaluation set A train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-CORR2-COVERAGE | Re-evaluation set B coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR2-RMSE | Re-evaluation set B median held-out relative RMSE (train-only fit) | 5.27e-3 |
| R-CORR2-TOP1 | Re-evaluation set B Top-1 truth | 50.0 % (5/10); 95 % CI 23.7–76.3 |
| R-CORR2-TOP5 | Re-evaluation set B Top-5 truth | 80.0 % (8/10); 95 % CI 49.0–94.3 |
| R-CORR2-MRR | Re-evaluation set B mean reciprocal rank | 0.650 |
| R-CORR2-TRAIN | Re-evaluation set B train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-FINAL-COVERAGE | Re-evaluation set C coverage | 96.0 % (96/100); 95 % CI 90.2–98.4 |
| R-FINAL-RMSE | Re-evaluation set C median held-out relative RMSE (train-only fit) | 6.39e-3 |
| R-FINAL-TOP5 | Re-evaluation set C Top-5 truth | 100.0 % (6/6); 95 % CI 61.0–100.0 |
| R-FINAL-TRAIN | Re-evaluation set C train-subset-insufficient spectra | 4.0 % (4/100); 95 % CI 1.6–9.8 |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 20.0 % (16/80); 95 % CI 12.7–30.0 |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 86.2 % (2 560/2 969); 95 % CI 84.9–87.4 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 0.9 % (27/2 950); 95 % CI 0.6–1.3 |
| R-PARSIMONY-CANONICAL-ON | Development canonical agreement with diffusion protection | 48.4 % (634/1 310); 95 % CI 45.7–51.1 |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 49.9 % (654/1 310); 95 % CI 47.2–52.6 |
| R-PARSIMONY-CLASS-ON | Development class agreement with diffusion protection | 50.3 % (659/1 310); 95 % CI 47.6–53.0 |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 51.8 % (679/1 310); 95 % CI 49.1–54.5 |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 38.3 % (1 129/2 950); 95 % CI 36.5–40.0 |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 41.8 % (1 234/2 950); 95 % CI 40.1–43.6 |

## External controls

| ID | quantity | value |
| --- | --- | --- |
| R-AUTOEIS-SAME-RMSE | AutoEIS same-topology median RMSE | 5.59e-3 |
| R-AUTOEIS-SAME-ORACLE | Workspace oracle same-topology median RMSE | 5.45e-3 |
| R-AUTOEIS-NATIVE-TOP1 | AutoEIS native canonical top-1 | 16.7 % (1/6) |
| R-AUTOEIS-NATIVE-CLASS | AutoEIS native class top-1 | 33.3 % (2/6) |
| R-IMP-RSS-OURS | impedance.py control: workspace median relative RSS | 3.111e-5 |
| R-EQ-SUCCESS | Equation-equivalence successful vectors | 100.0 % (160/160) |
| R-EQ-MAX | Maximum relative complex error against pyimpspec | 1.53e-15 |
| R-PYIMPSPEC-COVERAGE | pyimpspec same-topology coverage | 100.0 % (480/480) |
| R-PYIMPSPEC-RMSE | pyimpspec same-topology median relative RMSE | 5.69e-3 |
| R-PYIMPSPEC-RSS | pyimpspec same-topology median relative RSS | 3.23e-5 |
| R-PYIMPSPEC-PARAM | pyimpspec same-topology median parameter recovery | 5.92e-4 |
| R-HARMONIZED-147-TOP1 | Harmonized 147 top-1 agreement | 35.4 % (52/147); 95 % CI 28.1–43.4 |
| R-HARMONIZED-147-ENGINE | Harmonized 147 workspace truth | 19.0 % (28/147); 95 % CI 13.5–26.2 |
| R-HARMONIZED-147-AUTOEIS | Harmonized 147 AutoEIS truth | 40.1 % (59/147); 95 % CI 32.6–48.2 |

## Certification 2 × 2 (answered spectra)

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 764 | 84 | 74 | 28 |
| held-out | 58 | 16 | 5 | 1 |

The development cells sum to 2 950; the held-out cells sum to 80. The
19 development abstentions are `unknown` and are outside the table.

## Audit suites

| suite | result |
| --- | --- |
| `make check` (tokens, tables, references, schemas, checksums) | pass |
| `make smoke` (three-spectrum capsule) | 3/3 pass |
| `cargo test --workspace` | pass |
| `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| `scripts/evaluation/audit.py` (full evaluation layer) | 22/22 in the working archive |
| `scripts/evaluation/audit_consistency.py` (Group 2) | 21/21 in the working archive |


## Sealed test, consensus axis and harmonised ablation

The sealed test was frozen and committed before the engine was built and opened once
(`paper/protocols/test-4/`, `paper/evidence/test-4/`). The comparator is the build named in
its protocol.

| ID | quantity | value |
| --- | --- | --- |
| R-T4-E1-ENGINE | Sealed test, Top-1 truth, in-library KK-consistent synthetic spectra | 78.0 % (156/200); 95 % CI 71.8–83.2 |
| R-T4-E1-COMPARATOR | Sealed test, Top-1 truth of the comparator build | 70.5 % (141/200); 95 % CI 63.8–76.4 |
| R-T4-E2-ENGINE | Sealed test, canonical Top-1 identical in 11 seeds | 43/60 |
| R-T4-E2-COMPARATOR | Sealed test, canonical Top-1 identical in 11 seeds, comparator build | 27/60 |
| R-T4-E2-P | Sealed test, one-sided exact McNemar p of the seed-stability gain | 7.72e-4 |
| R-T4-E3 | Sealed test, precision of Resolved on in-library KK-consistent synthetic spectra | 90.8 % (59/65); 95 % CI 81.3–95.7 |
| R-T4-E4 | Sealed test, Resolved on out-of-library KK-consistent synthetic spectra | 2/78 |
| R-T5-P1 | Physical-circuit test, Top-1 equals the constructed topology (D1 and D2) | 0/11 |
| R-T5-P2 | Physical-circuit test, constructed topology in the raw Top-5 (D1 and D2) | 0/11 |
| R-T5-P3 | Physical-circuit test, Resolved verdicts on a wrong network (D1 and D2) | 0/11 |
| R-T5-D1-ELEMENTS | Physical-circuit test, post hoc: D1 selections containing the three built elements within part tolerance | 6/8 |
| R-T5-D1-KK | Physical-circuit test, post hoc: Lin-KK relative residual of the D1 spectra below 1e-3 | 2.3e-4–9.9e-4 |
| R-T5-D1-BUILT-RMSE | Physical-circuit test, post hoc: relative RMSE of the built network on the same D1 spectra | 1.6e-3–2.1e-3 |
| R-T5-D1-BUILT-OVER-KK | Physical-circuit test, post hoc: built-network relative RMSE over the Lin-KK residual, same D1 spectra | 2.0–7.4 |
| R-T5-D1-RESID-HF | Physical-circuit test, post hoc: built-network relative residual (RMS) above 1 kHz, same D1 spectra | 1.8e-3–3.0e-3 |
| R-T5-D1-RESID-LF | Physical-circuit test, post hoc: built-network relative residual (RMS) below 1 Hz, same D1 spectra | 6.6e-4–8.2e-4 |
| R-ACC-PHYS-RULE | Instrument-accuracy mode, physical circuits: spectra on which the rule applied (D1 and D2) | 6/11 |
| R-ACC-PHYS-CLASS | Instrument-accuracy mode, physical circuits: Top-1 is the built network up to equivalence, lead inductance and capacitor loss (D1 and D2) | 8/11 |
| R-ACC-PHYS-CLASS-DEFAULT | Default engine, physical circuits: Top-1 is the built network up to equivalence, lead inductance and capacitor loss (D1 and D2) | 3/11 |
| R-ACC-PHYS-EQUIV | Instrument-accuracy mode, physical circuits: Top-1 is the built network up to equivalence and lead inductance (D1 and D2) | 8/11 |
| R-ACC-PHYS-TOP1 | Instrument-accuracy mode, physical circuits: Top-1 equals the constructed canonical topology (P1 criterion, D1 and D2) | 6/11 |
| R-ACC-PHYS-TOP5 | Instrument-accuracy mode, physical circuits: constructed topology in the raw Top-5 (P2 criterion, D1 and D2) | 6/11 |
| R-ACC-PHYS-RESOLVED | Instrument-accuracy mode, physical circuits: Resolved runs (D1 and D2) | 4/11 |
| R-ACC-PHYS-FALSE | Instrument-accuracy mode, physical circuits: Resolved runs whose Top-1 is not the built network up to equivalence, leads and capacitor loss | 0/11 |
| R-ACC-PHYS-STABLE | Instrument-accuracy mode, physical circuits: canonical Top-1 stable in 11 seeds (D1 and D2) | 10/11 |
| R-ACC-PS-MODE | Instrument-accuracy mode, synthetic physical bank: Top-1 is the built network up to equivalence, leads and capacitor loss | 39/40 |
| R-ACC-PS-DEFAULT | Default engine, synthetic physical bank: Top-1 is the built network up to equivalence, leads and capacitor loss | 14/40 |
| R-ACC-PS-STRICT-MODE | Instrument-accuracy mode, synthetic physical bank: Top-1 equals the constructed canonical topology | 15/40 |
| R-ACC-PS-FALSE-MODE | Instrument-accuracy mode, synthetic physical bank: Resolved runs whose Top-1 is not the canonical built topology (equivalence and leads accepted) | 13/40 |
| R-ACC-PS-FALSE-DEFAULT | Default engine, synthetic physical bank: Resolved runs whose Top-1 is not the canonical built topology (equivalence and leads accepted) | 7/40 |
| R-ACC-PS-FALSE-CLASS-MODE | Instrument-accuracy mode, synthetic physical bank: Resolved runs whose Top-1 is not the built network up to equivalence, leads and capacitor loss | 1/40 |
| R-ACC-T4-E1 | Instrument-accuracy mode, sealed-test sets replayed: Top-1 recovery on S | 156/200 |
| R-ACC-T4-E2 | Instrument-accuracy mode, sealed-test sets replayed: stable selections in 11 seeds | 45/60 |
| R-ACC-T4-E3 | Instrument-accuracy mode, sealed-test sets replayed: correct Resolved verdicts on S | 59/65 |
| R-ACC-T4-U-RESOLVED | Instrument-accuracy mode, sealed-test sets replayed: Resolved on U | 13/150 |
| R-ACC-BATT-APPLIED | Instrument-accuracy mode, clean battery sample: spectra on which the rule applied | 25/80 |
| R-ACC-BATT-FEWER-ARCS | Instrument-accuracy mode, clean battery sample: applications that removed an arc | 11/25 |
| R-ACC-BATT-RESOLVED-MODE | Instrument-accuracy mode, clean battery sample: Resolved | 23/80 |
| R-ACC-BATT-RESOLVED-DEFAULT | Default engine, clean battery sample: Resolved | 13/80 |
| R-ACC-BATT-RMSE | Instrument-accuracy mode, clean battery sample: median held-out relative RMSE where the rule applied | 2.54e-3 |
| R-ACC-BATT-RMSE-MAX | Instrument-accuracy mode, clean battery sample: largest held-out relative RMSE where the rule applied | 4.49e-3 |
| R-ACC-PHYS-ELEMENT-ERR | Instrument-accuracy mode, physical circuits: largest error of a built element in a matching Top-1 (D1 and D2) | 2.4 % |
| R-ACC-PS-GAINED | Instrument-accuracy mode, synthetic physical bank: spectra gained on the class match against the default engine | 25 |
| R-ACC-PS-LOST | Instrument-accuracy mode, synthetic physical bank: spectra lost on the class match against the default engine | 0 |
| R-ACC-T4-E2-DEFAULT | Default engine, sealed-test sets: stable selections in 11 seeds (paired comparator of the replay) | 43/60 |
| R-ACC-T4-U-RESOLVED-DEFAULT | Default engine, sealed-test sets: Resolved on U (paired comparator of the replay) | 8/150 |
| R-ACC-BATT-LABEL | Instrument-accuracy mode, clean battery sample: Top-1 agrees with the published label | 10/80 |
| R-ACC-BATT-LABEL-DEFAULT | Default engine, clean battery sample: Top-1 agrees with the published label | 10/80 |
| R-ACC-ABL-RULE-CLASS | Accuracy-aware selection rule alone, physical circuits: Top-1 is the nominal network up to equivalence, leads and capacitor loss (D1 and D2) | 9/11 |
| R-ACC-ABL-RESERVE-CLASS | Ideal-network reserve candidate alone, physical circuits: Top-1 is the nominal network up to equivalence, leads and capacitor loss (D1 and D2) | 2/11 |
| R-ACC-PHYS-EQUIV-DEFAULT | Default engine, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 0/11 |
| R-ACC-ABL-RULE-EQUIV | Accuracy-aware selection rule alone, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 6/11 |
| R-ACC-ABL-RESERVE-EQUIV | Ideal-network reserve candidate alone, physical circuits: Top-1 is the nominal network up to equivalence and lead inductance, ideal capacitors (D1 and D2) | 2/11 |
| R-ACC-CAMPAIGN | Stored campaign runs of the default engine that meet the instrument-accuracy precondition | 7 089/28 067 |
| R-T4-E5-DETECTED | Sealed test, drift spectra set DataInvalid | 41/52 |
| R-T4-E5-FALSE | Sealed test, KK-consistent spectra set DataInvalid | 10/278 |
| R-T4-E6-COVERAGE | Sealed test, coverage on unseen spectra of two measured banks (M) | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-T4-E6-RMSE | Sealed test, median held-out relative RMSE on M | 5.66e-3 |
| R-T4-E7-COVERAGE | Sealed test, coverage on unseen spectra of the development banks (U) | 76.0 % (114/150); 95 % CI 68.6–82.1 |
| R-T4-E7-COMPARATOR | Sealed test, coverage on U, comparator build | 69.3 % (104/150); 95 % CI 61.5–76.2 |
| R-T4-E7-P | Sealed test, one-sided exact McNemar p of the coverage gain on U | 9.77e-4 |
| R-T4-E7-RMSE | Sealed test, median held-out relative RMSE on U | 6.11e-3 |
| R-T4-E8-FLAGGED | Sealed test, noise-free synthetic spectra flagged as noise-free | 51/52 |
| R-T4-E8-FALSE | Sealed test, noisy synthetic spectra flagged as noise-free | 0/278 |
| R-HARMONIZED-147-AICC | Harmonised set: EIS-Infer truth under the AICc rule | 79.6 % (117/147); 95 % CI 72.4–85.3 |
| R-NATIVE-147-ENGINE | Native 147 workspace answered | 100.0 % (147/147); 95 % CI 97.5–100.0 |
| R-NATIVE-147-ENGINE-TRUTH | Native 147 workspace canonical truth | 87.8 % (129/147); 95 % CI 81.5–92.1 |
| R-CONSENSUS-STABLE | Critical 100x20 consensus axis: StableSelection | 80/100 |
| R-CONSENSUS-AMBIGUOUS | Critical 100x20 consensus axis: AmbiguousSelection | 15/100 |
| R-CONSENSUS-NONE | Critical 100x20 consensus axis: NoConsensus | 5/100 |

## Other registry values

Registry values not listed in the sections above, so that every registry row has an index entry.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-EXACT | Development exact label agreement | 44.4 % (581/1 310); 95 % CI 41.7–47.1 |
| R-DEV-CLASS | Development class agreement | 51.3 % (672/1 310); 95 % CI 48.6–54.0 |
| R-DEV-RESPONSE | Development response equivalence | 52.5 % (1 549/2 950); 95 % CI 50.7–54.3 |
| R-DEV-DOMINANCE | Development certified dominance | 34.0 % (1 002/2 950); 95 % CI 32.3–35.7 |
| R-HELD-RESPONSE | Held-out response equivalence | 32.5 % (26/80); 95 % CI 23.2–43.4 |
| R-HELD-DOMINANCE | Held-out certified dominance | 23.8 % (19/80); 95 % CI 15.8–34.1 |
| R-AUTOEIS-NATIVE-RMSE | AutoEIS native median relative RMSE | 3.46e-2 |
| R-AUTOEIS-NATIVE-SECONDS | AutoEIS native median seconds | 61.7 s |
| R-AUTOEIS-DEFAULT-RMSE | AutoEIS default-hyperparameter check relative RMSE | 5.49e-3 |
| R-AUTOEIS-SAME-PARAM | AutoEIS same-topology median parameter recovery | 3.84e-3 |
| R-FH-RANDOM-RMSE | Frequency holdout random-split RMSE range | 6.70e-4–4.95e-3 |
| R-FROZEN500-CANONICAL | frozen500 canonical label agreement | 85.9 % (440/512); 95 % CI 82.7–88.7 |
| R-CAUSE-STABLE | Seed pairs classified stable (100 x 20) | 91.9 % (17 456/19 000); 95 % CI 91.5–92.3 |
| R-CAUSE-AICC | Seed pairs with an AICc-order change (100 x 20) | 0.1 % (20/19 000); 95 % CI 0.1–0.2 |
| R-CAUSE-CANDIDATE | Seed pairs with a candidate-set change (100 x 20) | 8.0 % (1 524/19 000); 95 % CI 7.6–8.4 |
| R-STAB-20-SUPPORT | Critical 100x20: support set (ΔAICc ≤ 8) stable in all 20 seeds | 58/100 |
| R-FIXED-TOP1 | Fixed candidate pool 100x20: raw Top-1 stable in all 20 seeds | 94/100 |
| R-FIXED-SUPPORT | Fixed candidate pool 100x20: support set stable in all 20 seeds | 75/100 |
| R-FIXED-TOP5 | Fixed candidate pool 100x20: raw Top-5 stable in all 20 seeds | 66/100 |
| R-DESIGN-RAW-TOP1 | Design 300x11: raw Top-1 stable in all 11 seeds | 215/300 |
| R-DESIGN-RAW-TOP5 | Design 300x11: raw Top-5 stable in all 11 seeds | 143/300 |
| R-DESIGN-SUPPORT | Design 300x11: support set stable in all 11 seeds | 169/300 |
| R-REPLICATION-RAW-TOP1 | Replication 150x11: raw Top-1 stable in all 11 seeds | 108/150 |
| R-REPLICATION-RAW-TOP5 | Replication 150x11: raw Top-5 stable in all 11 seeds | 78/150 |
| R-REPLICATION-SUPPORT | Replication 150x11: support set stable in all 11 seeds | 89/150 |
| R-CAUSE-ORDERED | Critical 100x20: ordered seed pairs with a change of selected circuit | 3 088 |
| R-CAUSE-NOT-GENERATED | Critical 100x20: change because the selection was not generated by the other seed | 62 % (1 920/3 088); 95 % CI 60.5–63.9 |
| R-CAUSE-NOT-CERTIFIED | Critical 100x20: change because the selection was generated but not certified by the other seed | 11 % (349/3 088); 95 % CI 10.2–12.5 |
| R-CAUSE-RANKED-LOWER | Critical 100x20: change because the selection was certified but ranked lower | 27 % (819/3 088); 95 % CI 25.0–28.1 |
| R-DESIGN-CAUSE-ORDERED | Design 300x11: ordered seed pairs with a change of selected circuit | 3 600 |
| R-DESIGN-CAUSE-NOT-GENERATED | Design 300x11: change because the selection was not generated | 44 % (1 585/3 600); 95 % CI 42.4–45.7 |
| R-DESIGN-CAUSE-NOT-CERTIFIED | Design 300x11: change because the selection was not certified | 35 % (1 268/3 600); 95 % CI 33.7–36.8 |
| R-DESIGN-CAUSE-RANKED-LOWER | Design 300x11: change because the selection was certified but ranked lower | 21 % (747/3 600); 95 % CI 19.5–22.1 |
| R-FIXED-CAUSE-ORDERED | Fixed candidate pool 100x20: ordered seed pairs with a change of selected circuit | 770 |
| R-FIXED-CAUSE-NOT-CERTIFIED | Fixed candidate pool 100x20: change because the selection was not certified | 484/770 |
| R-DRT-TOP5-DEFAULT | DRT ablation: Top-5 truth recall with DRT | 71.1 % (216/304); 95 % CI 65.7–75.9 |
| R-DRT-TOP5-NODRT | DRT ablation: Top-5 truth recall without DRT | 62.2 % (189/304); 95 % CI 56.6–67.4 |
| R-DRT-TOP1-DEFAULT | DRT ablation: Top-1 truth with DRT | 70.7 % (215/304); 95 % CI 65.4–75.6 |
| R-DRT-TOP1-NODRT | DRT ablation: Top-1 truth without DRT | 61.2 % (186/304); 95 % CI 55.6–66.5 |
