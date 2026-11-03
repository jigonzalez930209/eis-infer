# Final numbers — EIS

> Every numeric row resolves to `paper/results_registry.json` unless marked as
> a suite result. The registry is the canonical source; this sheet is a human
> index.

## Primary endpoints and reference diagnostics

The CPR rows are secondary reference diagnostics under the multimodel scope of
this paper; the stability, prediction, identifiability and confirmation rows are
the primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-COVERAGE | Development coverage | 98.9 % (2 928/2 962); 95 % CI 98.4–99.2 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 98.0 % (2 904/2 962); 95 % CI 97.5–98.5 |
| R-DEV-CPR | Development certified positive relation | 84.5 % (2 474/2 928); 95 % CI 83.1–85.8 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 14.2 % (417/2 928); 95 % CI 13.0–15.6 |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 98.8 % (79/80); 95 % CI 93.3–99.8 |
| R-HELD-CPR | Held-out certified positive relation | 32.5 % (26/80); 95 % CI 23.2–43.4 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 66.2 % (53/80); 95 % CI 55.4–75.7 |
| R-EXT-COVERAGE | External unlabeled coverage | 99.5 % (626/629); 95 % CI 98.6–99.8 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 27.0 % (792/2 928); 95 % CI 25.5–28.7 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 23.8 % (19/80); 95 % CI 15.8–34.1 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 29.9 % (187/626); 95 % CI 26.4–33.6 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 27.5 % (998/3 634); 95 % CI 26.0–28.9 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 39.0 % (39/100); 95 % CI 30.0–48.8 |
| R-SEED-CANONICAL | Seed-stable canonical topology | 49.0 % (49/100); 95 % CI 39.4–58.7 |
| R-SEED-CLASS | Seed-stable class | 50.0 % (50/100); 95 % CI 40.4–59.6 |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 13.0 % (13/100); 95 % CI 7.8–21.0 |
| R-ALIAS-ONLY | Alias-only stability transitions | 10 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 18 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 127 |
| R-QUADRANT-SS | Stable topology and stable parameters | 39 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 0 |
| R-QUADRANT-US | Unstable topology and stable parameters | 57 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 4 |

## Critical 100 × 20 battery stress test

| ID | quantity | value |
| --- | --- | --- |
| R-STAB-20-TOP1 | Critical 100x20 production Top-1 stable | 46/100 |
| R-STAB-20-RAW-TOP5 | Critical 100x20 raw Top-5 stable | 17/100 |
| R-STAB-20-PROD-TOP5 | Critical 100x20 production Top-5 stable | 17/100 |
| R-STAB-20-JACCARD-RAW | Critical 100x20 median raw Top-5 Jaccard | 0.776 |
| R-STAB-20-JACCARD-PROD | Critical 100x20 median production Top-5 Jaccard | 0.765 |
| R-STAB-20-ENTROPY | Critical 100x20 median seed entropy | 0.199 |
| R-STAB-20-MODAL | Critical 100x20 median modal frequency | 0.95 |

## Design and replication stability (11 seeds)

| ID | quantity | value |
| --- | --- | --- |
| R-DESIGN-300-CANONICAL | 300x11 design canonical Top-1 stable | 53.0 % (159/300); 95 % CI 47.4–58.6 |
| R-DESIGN-300-TOP5 | 300x11 design raw Top-5 stable | 24.7 % (74/300); 95 % CI 20.1–29.8 |
| R-DESIGN-300-JACCARD | 300x11 design median Top-5 Jaccard | 0.667 |
| R-REPLICATION-150-CANONICAL | 150x11 replication canonical Top-1 stable | 48.0 % (72/150); 95 % CI 40.2–55.9 |
| R-REPLICATION-150-TOP5 | 150x11 replication raw Top-5 stable | 20.0 % (30/150); 95 % CI 14.4–27.1 |
| R-REPLICATION-150-JACCARD | 150x11 replication median Top-5 Jaccard | 0.667 |

## Full corpus descriptive pass

Descriptive `quick` pass over all 142,691 spectra. Not used by the
confirmation or final-test primary evidence.

| ID | quantity | value |
| --- | --- | --- |
| R-CORPUS-SPECTRA | Full-corpus descriptive pass: spectra | 142 691 |
| R-CORPUS-ANSWERED | Full-corpus descriptive pass: answered | 132 686 |
| R-CORPUS-ABSTAINED | Full-corpus descriptive pass: abstained | 7.01 % (10 005/142 691); 95 % CI 6.9–7.1 |
| R-CORPUS-VALID | Full-corpus descriptive pass: Valid | 80 135 |
| R-CORPUS-QUALIFIED | Full-corpus descriptive pass: Qualified | 52 551 |
| R-CORPUS-REJECTED | Full-corpus descriptive pass: Rejected | 10 005 |
| R-CORPUS-REAL-ABSTAINED | Full-corpus descriptive pass: real abstained | 16.55 % (9 630/58 179); 95 % CI 16.3–16.9 |
| R-CORPUS-SYNTHETIC-ABSTAINED | Full-corpus descriptive pass: synthetic abstained | 0.44 % (375/84 512); 95 % CI 0.4–0.5 |
| R-CORPUS-KK-FAIL | Full-corpus descriptive pass: Lin-KK failures | 5.33 % (7 606/142 691); 95 % CI 5.2–5.4 |
| R-CORPUS-ERRORS | Full-corpus descriptive pass: errors | 0 |


## Identifiability (raw AICc Top-5)

| ID | quantity | value |
| --- | --- | --- |
| R-IDENT-SPECTRA | Spectra in the per-model campaign | 150 |
| R-IDENT-MODELS | Models in the per-model campaign | 750 |
| R-IDENT-PARAMS | Parameters in the per-model campaign | 6 096 |
| R-IDENT-STABLE | Within-model stable parameters | 2 906 |
| R-IDENT-TOPOLOGY | Topology-dependent parameters | 2 113 |
| R-IDENT-BOUND | Bound-limited parameters | 300 |
| R-IDENT-NONID | Not-identifiable parameters | 777 |
| R-IDENT-BOOTSTRAP | Bootstrap success | 65.4 % (9 805/15 000); 95 % CI 64.6–66.1 |
| R-IDENT-PROFILES | Finite profile likelihoods | 97.9 % (5 968/6 096); 95 % CI 97.5–98.2 |
| R-IDENT-TOPO-SPECTRA | Spectra with at least one topology-dependent parameter | 140/150 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 4.61e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 79.2 % (19/24); 95 % CI 59.5–90.8 |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 1.24e-3 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.44e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24); 95 % CI 86.2–100.0 |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 2.28e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 95.8 % (23/24); 95 % CI 79.8–99.3 |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24); 95 % CI 74.2–97.7 |
| R-FH-PROD-EVALUATED | Frequency holdout production evaluated | 198/216 |
| R-FH-AICC-EVALUATED | Frequency holdout AICc-winner evaluated | 216/216 |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 2.36e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 3.41e-3 |

## Evaluation history

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First re-evaluation set coverage | 97.3 % (146/150); 95 % CI 93.3–99.0 |
| R-FIRST-RMSE | First re-evaluation set median held-out relative RMSE (train-only fit) | 4.70e-3 |
| R-FIRST-TOP5 | First re-evaluation set Top-5 truth on the labelled subset | 95.0 % (19/20); 95 % CI 76.4–99.1 |
| R-CORR1-COVERAGE | Re-evaluation set A confirmation coverage | 96.7 % (145/150); 95 % CI 92.4–98.6 |
| R-CORR1-RMSE | Re-evaluation set A median held-out relative RMSE (train-only fit) | 4.88e-3 |
| R-CORR1-TRAIN | Re-evaluation set A train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-CORR2-COVERAGE | Re-evaluation set B confirmation coverage | 96.0 % (144/150); 95 % CI 91.5–98.2 |
| R-CORR2-RMSE | Re-evaluation set B median held-out relative RMSE (train-only fit) | 5.10e-3 |
| R-CORR2-TOP1 | Re-evaluation set B Top-1 truth | 50.0 % (5/10); 95 % CI 23.7–76.3 |
| R-CORR2-TOP5 | Re-evaluation set B Top-5 truth | 90.0 % (9/10); 95 % CI 59.6–98.2 |
| R-CORR2-MRR | Re-evaluation set B mean reciprocal rank | 0.667 |
| R-CORR2-TRAIN | Re-evaluation set B train-subset-insufficient spectra | 3.3 % (5/150); 95 % CI 1.4–7.6 |
| R-FINAL-COVERAGE | Re-evaluation set C coverage | 96.0 % (96/100); 95 % CI 90.2–98.4 |
| R-FINAL-RMSE | Re-evaluation set C median held-out relative RMSE (train-only fit) | 6.14e-3 |
| R-FINAL-TOP5 | Re-evaluation set C Top-5 truth | 100.0 % (6/6); 95 % CI 61.0–100.0 |
| R-FINAL-TRAIN | Re-evaluation set C train-subset-insufficient spectra | 4.0 % (4/100); 95 % CI 1.6–9.8 |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 46.2 % (37/80); 95 % CI 35.7–57.1 |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 84.0 % (2 487/2 962); 95 % CI 82.6–85.2 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 0.1 % (3/2 928); 95 % CI 0.0–0.3 |
| R-PARSIMONY-CANONICAL-ON | Development canonical agreement with diffusion protection | 58.8 % (770/1 309); 95 % CI 56.1–61.5 |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 60.8 % (796/1 309); 95 % CI 58.1–63.4 |
| R-PARSIMONY-CLASS-ON | Development class agreement with diffusion protection | 62.0 % (812/1 309); 95 % CI 59.4–64.6 |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 63.9 % (837/1 309); 95 % CI 61.3–66.5 |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 40.0 % (1 171/2 928); 95 % CI 38.2–41.8 |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 42.0 % (1 229/2 928); 95 % CI 40.2–43.8 |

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
| R-HARMONIZED-147-TOP1 | Harmonized 147 top-1 agreement | 42.2 % (62/147); 95 % CI 34.5–50.3 |
| R-HARMONIZED-147-ENGINE | Harmonized 147 workspace truth | 23.1 % (34/147); 95 % CI 17.0–30.6 |
| R-HARMONIZED-147-AUTOEIS | Harmonized 147 AutoEIS truth | 38.1 % (56/147); 95 % CI 30.6–46.2 |
| R-NATIVE-147-ENGINE | Native 147 workspace answered | 100.0 % (147/147); 95 % CI 97.5–100.0 |
| R-NATIVE-147-AUTOEIS | Native 147 AutoEIS answered | 74.1 % (109/147) |
| R-NATIVE-147-ENGINE-TRUTH | Native 147 workspace canonical truth | 85.7 % (126/147); 95 % CI 79.1–90.5 |
| R-NATIVE-147-AUTOEIS-TRUTH | Native 147 AutoEIS canonical truth | 7.5 % (11/147) |
| R-EQUALCPU-14-ENGINE | Equal-CPU 14 workspace answered | 100.0 % (14/14); 95 % CI 78.5–100.0 |
| R-EQUALCPU-14-AUTOEIS | Equal-CPU 14 AutoEIS answered | 0.0 % (0/14); 95 % CI 0.0–21.5 |

## Certification 2 × 2 (answered spectra)

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 096 | 293 | 318 | 221 |
| held-out | 9 | 49 | 3 | 19 |

The development cells sum to 2 928; the held-out cells sum to 80. The
41 development abstentions are `unknown` and are outside the table.

## Audit suites

| suite | result |
| --- | --- |
| `make check` (tokens, tables, references, schemas, checksums) | pass |
| `make smoke` (three-spectrum capsule) | 3/3 pass |
| `cargo test --workspace` | 415 passed, 0 failed |
| `cargo clippy --workspace --all-targets -- -D warnings` | clean |
| `scripts/evaluation/audit.py` (full evaluation layer) | 22/22 in the working archive |
| `scripts/evaluation/audit_consistency.py` (Group 2) | 21/21 in the working archive |

The canonical parameter-vector flag is 1 479/2 928 on development and
1 702/3 634 pooled. A covariance-threshold recomputation at 0.5 defines a
different estimand and is not used here.

## Prospective test, consensus axis and harmonised ablation

| ID | quantity | value |
| --- | --- | --- |
| R-PROSP-COVERAGE | Prospective sealed test coverage | 70.0 % (70/100); 95 % CI 60.4–78.1 |
| R-PROSP-RMSE | Prospective sealed test median held-out relative RMSE | 9.35e-3 |
| R-HARMONIZED-147-AICC | Harmonised set: EIS-Infer truth under the AICc rule | 78.2 % (115/147); 95 % CI 70.9–84.1 |
| R-CONSENSUS-STABLE | Critical 100x20 consensus axis: StableSelection | 43/100 |
| R-CONSENSUS-AMBIGUOUS | Critical 100x20 consensus axis: AmbiguousSelection | 44/100 |
| R-CONSENSUS-NONE | Critical 100x20 consensus axis: NoConsensus | 13/100 |
