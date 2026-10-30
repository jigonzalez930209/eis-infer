# Final numbers — EIS

> Every row resolves to `paper/results_registry.json`.
> The registry is the canonical source; this sheet is a human index.

## Primary endpoints

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-COVERAGE | Development coverage | 98.6 % (2 928/2 969); 95 % CI 98.1–99.0 |
| R-DEV-HISTORICAL | Development historical functional rule (all reports) | 96.7 % (2 872/2 969); 95 % CI 96.0–97.3 |
| R-DEV-CPR | Development certified positive relation | 77.3 % (2 264/2 928); 95 % CI 75.8–78.8 |
| R-DEV-INCONCLUSIVE | Development inconclusive comparisons | 20.0 % (585/2 928) |
| R-HELD-COVERAGE | Held-out coverage | 100.0 % (80/80); 95 % CI 95.4–100.0 |
| R-HELD-HISTORICAL | Held-out historical functional rule | 95.0 % (76/80); 95 % CI 87.8–98.0 |
| R-HELD-CPR | Held-out certified positive relation | 20.0 % (16/80); 95 % CI 12.7–30.0 |
| R-HELD-INCONCLUSIVE | Held-out inconclusive comparisons | 77.5 % (62/80) |
| R-EXT-COVERAGE | External unlabeled coverage | 98.4 % (626/636); 95 % CI 97.1–99.1 |

## Identifiability

| ID | quantity | value |
| --- | --- | --- |
| R-DEV-NONID | Development non-identifiable answered spectra | 50.5 % (1 479/2 928); 95 % CI 48.7–52.3 |
| R-HELD-NONID | Held-out non-identifiable answered spectra | 38.8 % (31/80); 95 % CI 28.8–49.7 |
| R-EXT-NONID | External unlabeled non-identifiable answered spectra | 30.7 % (192/626); 95 % CI 27.2–34.4 |
| R-POOLED-NONID | Pooled non-identifiable answered spectra | 46.8 % (1 702/3 634); 95 % CI 45.2–48.5 |

## Seed stability (100 spectra × 11 seeds = 1 100 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-SEED-TOP1 | Seed-stable canonical top-1 | 25.0 % (25/100) |
| R-SEED-CANONICAL | Seed-stable canonical topology | 32.0 % (32/100) |
| R-SEED-CLASS | Seed-stable class | 29.0 % (29/100) |
| R-SEED42-BEST | Spectra where seed 42 is the best seed | 10.0 % (10/100) |
| R-ALIAS-ONLY | Alias-only stability transitions | 7 |
| R-ALIAS-SELECTED | Selected-circuit alias reductions | 20 |
| R-ALIAS-CANDIDATES | Candidate-pool aliases | 104 |
| R-QUADRANT-SS | Stable topology and stable parameters | 22 |
| R-QUADRANT-SU | Stable topology and unstable parameters | 3 |
| R-QUADRANT-US | Unstable topology and stable parameters | 64 |
| R-QUADRANT-UU | Unstable topology and unstable parameters | 11 |

## Predictive validation (24 spectra × 9 schemes = 216 runs)

| ID | quantity | value |
| --- | --- | --- |
| R-FH-INTERLEAVED-COVERAGE | Frequency holdout interleaved coverage | 95.8 % (23/24) |
| R-FH-INTERLEAVED-RMSE | Frequency holdout interleaved median relative RMSE | 6.6e-3 |
| R-FH-BLOCK-COVERAGE | Frequency holdout block coverage | 75.0 % (18/24) |
| R-FH-BLOCK-RMSE | Frequency holdout block median relative RMSE | 1.9e-3 |
| R-FH-HIGH-TAIL-COVERAGE | Frequency holdout high_tail coverage | 100.0 % (24/24) |
| R-FH-HIGH-TAIL-RMSE | Frequency holdout high_tail median relative RMSE | 3.7e-2 |
| R-FH-LOW-TAIL-COVERAGE | Frequency holdout low_tail coverage | 100.0 % (24/24) |
| R-FH-LOW-TAIL-RMSE | Frequency holdout low_tail median relative RMSE | 2.4e-2 |
| R-FH-RANDOM-1-COVERAGE | Frequency holdout random-1 coverage | 91.7 % (22/24) |
| R-FH-RANDOM-5-COVERAGE | Frequency holdout random-5 coverage | 91.7 % (22/24) |
| R-FH-PROD-RMSE | Held-frequency production median relative RMSE | 4.74e-3 |
| R-FH-AICC-RMSE | Held-frequency AICc-winner median relative RMSE | 6.16e-3 |

## Evaluation history

| ID | quantity | value |
| --- | --- | --- |
| R-FIRST-COVERAGE | First confirmation coverage | 86.7 % (130/150) |
| R-FIRST-RMSE | First confirmation median train-only relative RMSE | 2.49e-3 |
| R-FIRST-TOP5 | First confirmation Top-5 truth on the labelled subset | 100.0 % (20/20) |
| R-REPLAY-COVERAGE | Diagnostic replay coverage | 100.0 % (150/150) |
| R-REPLAY-RMSE | Diagnostic replay median train-only relative RMSE | 4.31e-3 |
| R-CORR1-COVERAGE | Corrected run 1 coverage | 54.7 % (82/150) |
| R-CORR1-RMSE | Corrected run 1 median train-only relative RMSE | 7.52e-3 |
| R-CORR1-TRAIN | Corrected run 1 train-subset-insufficient spectra | 45.3 % (68/150) |
| R-CORR2-COVERAGE | Corrected run 2 coverage | 96.0 % (144/150) |
| R-CORR2-RMSE | Corrected run 2 median train-only relative RMSE | 5.29e-3 |
| R-CORR2-TOP1 | Corrected run 2 Top-1 truth | 50.0 % (5/10) |
| R-CORR2-TOP5 | Corrected run 2 Top-5 truth | 90.0 % (9/10) |
| R-CORR2-MRR | Corrected run 2 mean reciprocal rank | 0.642 |
| R-CORR2-TRAIN | Corrected run 2 train-subset-insufficient spectra | 3.3 % (5/150) |
| R-FINAL-COVERAGE | Sealed final test coverage | 96.0 % (96/100) |
| R-FINAL-RMSE | Sealed final test median train-only relative RMSE | 6.14e-3 |
| R-FINAL-TOP5 | Sealed final test Top-5 truth | 100.0 % (6/6) |
| R-FINAL-TRAIN | Sealed final test train-subset-insufficient spectra | 4.0 % (4/100) |

## Certification and ablations

| ID | quantity | value |
| --- | --- | --- |
| R-CERT-HELDOUT-SEL-ONLY | Held-out certified selection with uncertified reference | 61.3 % (49/80) |
| R-B7-DEV-CPR | B7 no-abstention development CPR | 77.1 % (2 290/2 969); 95 % CI 75.6–78.6 |
| R-PARSIMONY-CHANGES | Development selections changed without diffusion protection | 12.9 % (377/2 928) |
| R-PARSIMONY-CANONICAL-OFF | Development canonical agreement without diffusion protection | 59.6 % (1 746/2 928) |
| R-PARSIMONY-CLASS-OFF | Development class agreement without diffusion protection | 61.9 % (1 813/2 928) |
| R-PARSIMONY-DIFFUSION-ON | Development diffusion-containing selection with protection | 35.3 % (1 035/2 928) |
| R-PARSIMONY-DIFFUSION-OFF | Development diffusion-containing selection without protection | 39.1 % (1 144/2 928) |

## External controls

| ID | quantity | value |
| --- | --- | --- |
| R-AUTOEIS-SAME-RMSE | AutoEIS same-topology median RMSE | 5.59e-3 |
| R-AUTOEIS-SAME-ORACLE | Workspace oracle same-topology median RMSE | 5.45e-3 |
| R-AUTOEIS-NATIVE-TOP1 | AutoEIS native canonical top-1 | 16.7 % (1/6) |
| R-AUTOEIS-NATIVE-CLASS | AutoEIS native class top-1 | 33.3 % (2/6) |
| R-HARMONIZED-TOP1 | Harmonized candidate-set top-1 agreement | 47.6 % (10/21) |
| R-IMP-RSS-OURS | impedance.py control: workspace median relative RSS | 3.111e-5 |
| R-EQ-SUCCESS | pyimpspec equation-equivalence vectors | 100.0 % (160/160) |
| R-EQ-MAX | maximum relative complex error against pyimpspec | 1.53e-15 |
| R-PYIMPSPEC-COVERAGE | pyimpspec same-topology coverage | 100.0 % (480/480) |
| R-PYIMPSPEC-RMSE | pyimpspec same-topology median relative RMSE | 5.69e-3 |
| R-PYIMPSPEC-RSS | pyimpspec same-topology median relative RSS | 3.23e-5 |
| R-PYIMPSPEC-PARAM | pyimpspec same-topology median parameter recovery | 5.92e-4 |
| R-HARMONIZED-147-TOP1 | harmonized 147 top-1 agreement | 46.9 % (69/147) |
| R-HARMONIZED-147-ENGINE | harmonized 147 workspace truth | 33.3 % (49/147) |
| R-HARMONIZED-147-AUTOEIS | harmonized 147 AutoEIS truth | 39.5 % (58/147) |
| R-NATIVE-147-ENGINE | native 147 workspace answered | 100.0 % (147/147) |
| R-NATIVE-147-AUTOEIS | native 147 AutoEIS answered | 74.1 % (109/147) |
| R-NATIVE-147-ENGINE-TRUTH | native 147 workspace canonical truth | 82.3 % (121/147) |
| R-NATIVE-147-AUTOEIS-TRUTH | native 147 AutoEIS canonical truth | 7.5 % (11/147) |
| R-EQUALCPU-14-ENGINE | equal-CPU 14 workspace answered | 100.0 % (14/14) |
| R-EQUALCPU-14-AUTOEIS | equal-CPU 14 AutoEIS answered | 14.3 % (2/14) |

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
| `audit_consistency.py --check` (Group 2 invariants) | 21/21 pass |
| `audit.py` (claims and denominators) | 22/22 pass |
| `finalize_data.py` final denominator audit | 9/9 pass |

The 21 and 22 suites are different sets; see `audits/AUDIT_SUITES.md`.

`1 400/2 928` is not a canonical count; the canonical parameter-vector
flag is 1 479/2 928 on development and 1 702/3 634 pooled. The 1 400
value is a covariance-threshold recomputation at 0.5.
