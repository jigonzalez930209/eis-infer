# Campaign map

**Status:** public release  
**Scope:** every evaluated sample, its role and its budget. The same table is
the guard against mixing a two-source battery stress test with a population estimate.

## 1. Why this table exists

The paper reports several kinds of evidence. They do not share a sample, a seed
panel or a start budget. A result is only interpretable with all three attached.
The exact spectra used by every campaign are in `datasets/`; the evaluation
summary is in `paper/evidence/`.

## 2. Evaluated samples

| campaign | bank(s) | spectra | seeds | starts | purpose |
| --- | --- | ---: | ---: | ---: | --- |
| development | 7 tier-B banks | 2 969 | 1 | 1 024 | fitting, ranking, QC, CPR |
| internal held-out | `batterydev-all` | 80 | 1 | 1 024 | leave-family-out front |
| external unlabeled | 7 unseen sources | 636 | 1 | 1 024 | coverage; 32 spectra in the tuning set |
| synthetic truth | `frozen500` | 512 | 1 | 1 024 | exact generating circuit |
| critical stability | `lg3500-cathode-eis` (72) + `zenodo-21700-eis` (28) | 100 | 20 | 1 024 | two-source battery stress test |
| hard-case stability | `batterydev500` | 100 | 11 | 1 024 | stratified hard cases; quadrants |
| design stability | 15 banks | 300 | 11 | 1 024 | population estimate |
| replication stability | 15 banks | 150 | 11 | 1 024 | fresh replication |
| start budget | 15 banks | 50 | 20 | 32-1 024 | budget policy |
| optimizer pilot | 15 banks | 50 | 1 | 128 | start-generator pilot |
| prediction envelope | 15 banks | 300 | 1 | 1 024 | 6 split schemes, 1 800 runs |
| frequency holdout | 10 banks | 24 | 1 | 1 024 | 9 split schemes, 216 runs |
| identifiability states | first confirmation set | 150 | 1 | 128 | 5 models, 5 956 parameters |
| DRT ablation | `frozen500` | 304 | 1 | 128 | candidate source |
| first re-evaluation set | 14 banks | 150 | 1 | 1 024 | development estimate |
| re-evaluation set A | 14 banks | 150 | 1 | 1 024 | development estimate |
| re-evaluation set B | 14 banks | 150 | 1 | 1 024 | development estimate; reported endpoint |
| re-evaluation set C | 14 banks | 100 | 1 | 1 024 | development estimate; reported endpoint |
| sealed test, part S | sealed generator draw | 330 | 1 | 1 024 | prospective: verdict precision, drift, noise-free flag |
| sealed test, parts M and U | 2 + 19 measured banks | 150 + 150 | 1 | 1 024 | prospective: report coverage and held-out error |
| sealed test, stability subset | M and U | 60 | 11 | 1 024 | prospective: seed stability |
| physical-circuit test | 3 public dummy-cell sources | 12 | 11 | 1 024 | prospective stress test; fails |
| external controls | synthetic + real | 21-480 | 1 | declared | equation and same-topology controls |

`development` includes `frozen500`; the synthetic row is a role, not a
disjoint sample. The four re-evaluation sets are pairwise disjoint. The sealed
test and the physical-circuit test are the only prospective evaluations; their
protocols are in `paper/protocols/test-4/` and `paper/protocols/test-5/`. The
table and figure of each campaign are mapped in the Supporting Information
(S14). The 100 × 20 stress test, the
100 × 11 hard-case panel and the 300 × 11 design are different samples and are
never pooled.

## 3. Dataset tree

| path | content |
| --- | --- |
| `datasets/banks/<bank>/spectra/` | exact CSV inputs used by the engine |
| `datasets/banks/<bank>/truth.csv` | published or synthetic circuit label |
| `datasets/banks/<bank>/manifest.json` | source, licence and checksum record |
| `datasets/banks/<bank>/params.csv` | published fitted parameters, where available |
| `datasets/campaigns/<campaign>/spectra/` | exact campaign sample |
| `datasets/README.md` | source table and licence notes |

The three-spectrum capsule is `reproduction/data/spectrum-01.csv`,
`spectrum-02.csv` and `spectrum-03.csv`.

## 4. Budgets and settings

- Measurement QC: full ingested spectrum.
- Modelling: training indices only.
- Fit: Levenberg-Marquardt multistart, log-uniform boxes, analytic Jacobian.
- Scientific starts: 1 024. Screening/ablation starts: 128; declared per row.
- Split: random log-frequency, 20 %, seed 7 unless a scheme is named.
- Identifiability campaign: 128 starts, 20 bootstrap samples, 11 profile points;
  it is a screening budget and is reported as such.
- DRT ablation: 128 starts.
- Seed budget: 50 spectra × 20 seeds × 4 budgets = 4 000 runs.
- Frequency holdout: 24 spectra × 9 schemes = 216 runs.
- Prediction envelope: 300 spectra × 6 schemes = 1 800 runs.

## 5. What is not in this repository

The raw per-spectrum campaign trees (one report directory per seed and
spectrum) are large and are not committed. The exact inputs, labels, manifests
and aggregate summaries are committed; the engine and the evaluation layer
regenerate the reports from the inputs. External-tool environments are not
vendored; their frozen summaries are in `paper/evidence/`.
