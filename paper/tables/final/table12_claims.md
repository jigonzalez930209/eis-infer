# Table 12 — claims matrix

| claim | evidence ID | value | scope | status |
| --- | --- | --- | --- | --- |
| Re-evaluation set B coverage | `R-CORR2-COVERAGE` | 96.7 % (145/150) | confirmation-set-b | certified |
| Re-evaluation set B median held-out relative RMSE (train-only fit) | `R-CORR2-RMSE` | 5.27e-3 | confirmation-set-b | certified |
| Re-evaluation set B Top-5 truth | `R-CORR2-TOP5` | 80.0 % (8/10) | confirmation-set-b | certified |
| Re-evaluation set C coverage | `R-FINAL-COVERAGE` | 96.0 % (96/100) | sealed-final-test | certified |
| Re-evaluation set C median held-out relative RMSE (train-only fit) | `R-FINAL-RMSE` | 6.39e-3 | sealed-final-test | certified |
| Re-evaluation set C Top-5 truth | `R-FINAL-TOP5` | 100.0 % (6/6) | sealed-final-test | certified |
| First re-evaluation set coverage | `R-FIRST-COVERAGE` | 97.3 % (146/150) | first-confirmation | certified |
| First re-evaluation set Top-5 truth on the labelled subset | `R-FIRST-TOP5` | 95.0 % (19/20) | first-confirmation | certified |
| Seed-stable canonical topology | `R-SEED-CANONICAL` | 75.0 % (75/100) | seed_stability | certified |
| Seed-stable canonical top-1 | `R-SEED-TOP1` | 70.0 % (70/100) | seed_stability | certified |
| Development certified positive relation | `R-DEV-CPR` | 86.5 % (2 551/2 950) | development | certified |
| Held-out certified positive relation | `R-HELD-CPR` | 56.2 % (45/80) | internal_held_out | certified |
| Sealed test, Top-1 truth, in-library KK-consistent synthetic spectra | `R-T4-E1-ENGINE` | 78.0 % (156/200) | sealed-test | certified |
| Sealed test, canonical Top-1 identical in 11 seeds | `R-T4-E2-ENGINE` | 43/60 | sealed-test | certified |
| Sealed test, precision of Resolved on in-library KK-consistent synthetic spectra | `R-T4-E3` | 90.8 % (59/65) | sealed-test | certified |
| Sealed test, Resolved on out-of-library KK-consistent synthetic spectra | `R-T4-E4` | 2/78 | sealed-test | certified |
| Sealed test, coverage on unseen spectra of two measured banks (M) | `R-T4-E6-COVERAGE` | 97.3 % (146/150) | sealed-test | certified |
| Sealed test, coverage on unseen spectra of the development banks (U) | `R-T4-E7-COVERAGE` | 76.0 % (114/150) | sealed-test | certified |

Every value resolves to `paper/results_registry.json`.
