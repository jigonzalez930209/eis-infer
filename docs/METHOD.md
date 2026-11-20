# Method

**Status:** public release  
**Scope:** the method implemented by the workspace and reported in
`paper/MANUSCRIPT.md` and `paper/SUPPLEMENT.md`.

This document is the compact technical contract. The manuscript is the
authoritative statement of the results; the supplement carries the full
derivations and the campaign tables. The code is the implementation of record.

## 1. Purpose

The framework analyses electrochemical impedance spectra inside a declared
library of equivalent circuits. It does not search every possible circuit and
it does not claim to identify a unique physical mechanism. It makes the
following objects explicit and auditable:

- the candidate set and the raw Top-5;
- the quality of the ingested measurement;
- the sufficiency of the training subset left by a predictive split;
- stability across seeds and starts;
- disagreement across competitive predictions;
- identifiability conditioned on the selected topology;
- a descriptive decision state and a reason code.

The output is a preferred topology, a qualified answer or an abstention. A
better fit is not, by itself, evidence of a better mechanism.

## 2. Pipeline

```text
ingest and normalise
  -> measurement QC on the full spectrum
  -> Lin-KK
  -> deterministic frequency split
  -> train-sufficiency report
  -> DRT (auxiliary)
  -> candidate generation (library)
  -> CNLS fitting and certification
  -> nesting-consistent continuation and repair
  -> neighbourhood search (evidence-gated)
  -> AICc ranking (raw order and production policy)
  -> raw Top-5, production Top-5 and confidence set
  -> held-out prediction envelope
  -> identifiability, decision state and report
```

The measurement is never modified in place. A failure at any stage is recorded
with a reason code and remains in the denominator.

## 3. Frozen defaults

| component | value |
| --- | --- |
| scientific start budget | 1 024 LM starts per candidate |
| screening budget | 32 starts |
| optimizer | Levenberg–Marquardt multistart |
| initialisation | log-uniform over parameter boxes |
| root seed | 42, with pure per-start derivation |
| split | random log-frequency, 20 %, seed 7 |
| measurement QC scope | full ingested spectrum |
| modelling scope | training indices only |
| ranking | AICc; raw and production orders reported separately |
| parsimony window | ΔAICc 8 (production policy) |
| Top-5 | canonical unique certified models; raw and production views |
| confidence set | ΔAICc 8, certified fits, identifiability warning |
| probabilistic intervals | disabled |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| distributed elements | W, Wo, Ws, G (default); Wog, Wsg, Gf, Gs, Wsph opt-in |
| nesting-consistent fitting | on: no model fits worse than a model it contains |
| neighbourhood search | on: 3 best + best diffusion model; ΔAICc ≥ 2 over parent and library |
| neighbour / continuation starts | warm only (default `--neighbour-starts 1`; 256 random + warm before 2026-11-20) / warm only |
| identifiability | topology-conditioned |
| decision states | 11 |

A change to any of these defaults is a new scientific version, not a silent
edit.

## 4. Measurement QC and train sufficiency

The two quality questions are separate.

| layer | question | input | report |
| --- | --- | --- | --- |
| measurement QC | is the ingested spectrum a valid measurement? | full spectrum | `AnalysisReport::quality` |
| train sufficiency | can the training subset support a fit? | train indices only | `SplitEvidence::train_sufficiency` |

Measurement QC is computed by `eis_fit::quality::assess_imported` on the full
spectrum. Its score is a descriptive penalty sum, not a probability. Outliers
are reported by index and are never removed silently.

Train sufficiency is computed by `eis_fit::quality::assess_train_sufficiency`
from the full spectrum and the split plan. The parameter-ratio clause is a
warning: below four training points per fitted parameter the subset becomes
`marginal` and the reason code is recorded, but the fit and selection continue.
Parameter reliability is handled by the identifiability layer.

| state | meaning | effect |
| --- | --- | --- |
| `sufficient` | no structural caveat | fit and select normally |
| `marginal` | thin density, narrow band or a ratio warning | fit and select, emit warnings |
| `insufficient` | too few points, too narrow, too sparse or overlapping split | selection withheld |

Frozen thresholds:

| parameter | value |
| --- | ---: |
| minimum points | 10 |
| minimum density | 3 points/decade |
| density guide for training | 5 points/decade |
| minimum training span | 1 decade |
| marginal training span | < 2 decades |
| minimum train fraction | 0.5 |
| minimum points per fitted parameter | 4 (warning) |
| usability score | ≥ 0.50 |
| Lin-KK pass / conditional | < 0.02 / < 0.05 |

The measurement-QC sequence is the quality-control correction. The earlier pipeline assessed quality on the
training subset after the split, so deliberately removed frequencies looked
like acquisition gaps and valid measurements were rejected as `data_invalid`.
The corrected pipeline computes measurement QC before the split and keeps the two layers
separate. The correction is summarised in the supplement and in
`docs/LIMITATIONS.md`.

## 5. Decision states

The first matching rule wins.

| # | state | condition | reason code |
| ---: | --- | --- | --- |
| 1 | `DataInvalid` | measurement QC unusable or Lin-KK failed | `data_invalid` |
| 2 | `TrainSubsetInsufficient` | measurement valid, train subset structurally insufficient | `train_subset_insufficient` |
| 3 | `LibraryInsufficient` | no candidate, no certified candidate, or best fit above the absolute limit | `library_insufficient`, `no_certified_candidate`, `best_fit_above_absolute_limit` |
| 4 | `OptimizationUnresolved` | unresolved seed-transition rate above 5 % | `optimization_unresolved` |
| 5 | `PredictionUnstable` | envelope relative spread above 0.20 | `prediction_spread_above_limit` |
| 6 | `ParametersNotIdentifiable` | the selection is not locally identifiable | `primary_not_identifiable` |
| 7 | `TopologyDependent` | the Top-5 mixes identifiable and non-identifiable models | `topology_dependent_identifiability` |
| 8 | `PredictivelyEquivalent` | competitive models agree within the response spread | `prediction_spread_within_limit` |
| 9 | `NoConsensus` | modal top-1 frequency below 0.50 | `no_modal_consensus` |
| 10 | `AmbiguousSelection` | modal top-1 frequency below 0.80 | `multiple_structural_classes` or `weak_modal_top1` |
| 11 | `StableSelection` | modal top-1 frequency at or above 0.80 | `stable_modal_top1` |

The states are descriptive. `calibrated` is always false. No parameter vector
is reported for `TrainSubsetInsufficient`, `DataInvalid` or
`LibraryInsufficient`.

## 6. Metrics and denominators

Every rate reports its numerator and denominator. Failures stay in the
denominator unless a metric is explicitly named answered-only.

| metric | definition | denominator |
| --- | --- | --- |
| coverage | spectra with a non-abstaining final decision | all spectra |
| `data_invalid` rate | measurement-QC rejections | all spectra |
| `train_subset_insufficient` rate | valid measurements whose training subset cannot fit | all spectra |
| median train-only RMSE | median of `split.test_relative_rmse` | answered spectra with a held-out evaluation |
| Top-1/3/5 truth | canonical truth in the first 1/3/5 ranked models | labelled answered spectra |
| MRR | mean reciprocal rank of the canonical truth | labelled answered spectra |
| reason-code completeness | answered spectra with at least one reason code | answered spectra |

Micro averages pool the numerator and denominator. Macro averages are the
unweighted mean of per-domain rates and are reported beside the micro value,
never instead of it. A failed domain is never averaged into a global success
rate.

## 7. Top-5, confidence set and prediction

- **Raw Top-5** is the AICc order after certification and canonical deduplication, before any policy.
- **Policy Top-5** moves the selected model first and keeps the remaining raw order.
- **Production Top-5** applies the frozen window-8 parsimony policy.
- **Aggregated Top-5** merges seeds by canonical signature and reports
  frequency, rank, AICc, prediction and feature consensus.
- **Confidence set** is a descriptive set of certified candidates within the
  ΔAICc window. It is not a coverage statement and does not assign a
  probability of truth.

Prediction uses train-only frequency splits: interleaved, block, high/low
tail, random log-frequency and leave-one-decade. The test points never enter
candidate generation, fitting or selection. The adopted output is the
disagreement envelope of the Top-5. Split-conformal, combined and parametric
intervals were tested and are retained as negative evidence; no interval is
called a calibrated 95 % predictive interval.

## 8. Identifiability

Every parameter of every model in the per-model Top-5 campaign receives one state:

- `within_model_stable`;
- `topology_dependent`;
- `bound_limited`;
- `not_identifiable`.

The assessment combines the weighted Jacobian rank, the relative covariance
and profile likelihood/bootstrap diagnostics. Parameters are never averaged
across non-homologous models. A mixed Top-5 that contains both locally
identifiable and non-identifiable models emits `TopologyDependent`.

## 9. DRT

DRT is auxiliary candidate generation, not physical-mechanism evidence:

- TR-NNLS with L-curve is the production solver;
- TR-RBF is an audit/sensitivity solver;
- BHT, Loewner and m(RQ)fit are audit implementations;
- GCV, modified GCV and LOO-CV were rejected as production selectors on the
  current grid;
- peaks require independent evidence before a mechanism is claimed.

The 304-spectrum ablation (final engine) reports Top-5 recall 228/304 with DRT
vs 200/304 without it, Top-1 truth 222 vs 195, at +6.9 % median time. This is a
candidate-generation effect.

## 10. Fitting, certification and ranking

Each candidate is fitted with LM. The fit records convergence, certification,
parameter intervals, Jacobian rank and relative covariance. The raw AICc ranking is the reference. The production policy applies the frozen
parsimony window and is reported separately from the raw order. `LibraryInsufficient` is an absolute-fit and
certification gate evaluated before information criteria.

The library pass is followed by the nesting-consistent continuation: a model
`B` that contains `A` (one edit away) must satisfy `RSS_B ≤ RSS_A`; every model
is refitted from the embedding of its best submodel, one nesting level at a
time, by local refinement only, and surviving inversions are reported as
warnings. The evidence-gated neighbourhood search then fits one-edit variants of
the best models; a neighbour is kept only if it beats its parent and the best
library model by ΔAICc ≥ 2 (`docs/DIFFUSION_ENGINE.md`).

## 11. Determinism

All scientific functions are deterministic for the same input, seed and
configuration. Seeds are explicit; per-start streams are pure and
context-sensitive. Rayon parallelism preserves output order or sorts
explicitly. The reproduction checks compare one-thread runs after the five
documented volatile fields and compare 1/2/4/8 threads.

## 12. Implementation map

| area | code |
| --- | --- |
| ingest, spectra, circuit AST | `crates/eis-core/` |
| QC, Lin-KK, DRT, fitting, ranking, decision | `crates/eis-fit/` |
| orchestration, reports, CLI, traces | `crates/eis-pipeline/` |
| MLP generation, training, features, inference | `crates/eis-ml/` |
| WASM surface for the D4.2 annotator | `crates/eis-wasm/` |
| result and decision schemas | `schemas/` |

The JSON contracts are in `schemas/`. The registry of published numbers is
`paper/results_registry.json`; every token in the manuscript resolves to it.

## 13. Claim boundary

The method supports claims about auditable, library-constrained,
topology-conditioned analysis. It does not support a claim of a unique physical
mechanism, universal superiority over other tools, calibrated probabilistic
intervals, a universal abstention operating point or structural
identifiability. The complete boundary is in `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.
