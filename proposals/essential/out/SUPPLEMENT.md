# Supplementary material

**Manuscript:** Topological instability and parameter identifiability in an
automated equivalent-circuit analysis engine.

## Guide to this supplement

The supplement is organised by section number (S1–S22). The table below points to the sections that answer the questions a reader is most likely to ask; terms are defined in Box 1 of the main text.

| if you want to know | see |
| --- | --- |
| how to reproduce a number, a table or a figure | S1, S14 |
| which datasets were used, and in which role | S2, S4 |
| how the decision thresholds change the verdicts | S7 |
| how reliable the parameter states are | S8 |
| how stable each rank, the support set and the fixed pool are, and why selections change | S10 |
| how the external tools were compared | S12 |
| the re-evaluation sets and the sealed test, endpoint by endpoint | S17 |
| the equations, the ranking statistic and its assumptions | S18 |
| what the report does and does not claim | S19 |
| how candidates are generated and refined | S20 |
| the dummy-cell test and the exploratory instrument-accuracy mode | S21 |
| the analyses not shown in the main text | S22 |

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| commit identifiers | the history was rewritten once on 2026-11-10 to edit commit messages, with every tree unchanged; `paper/manifests/COMMIT_MAP.md` maps the identifiers recorded in the protocols and manifests (released engine `f848220`, now `0393674`) and explains how to rebuild a recorded binary hash |
| Cargo lock | `Cargo.lock` |
| scientific build | `scripts/build-eval.sh` |
| method | `docs/METHOD.md` |
| data | `docs/DATA.md` |
| reproducibility | `docs/REPRODUCIBILITY.md` |
| threshold reclassification | `eis reclassify --support-window/--fit-limit`, offline from stored `report.json`; no refit, no rerank |

**Table S1. Frozen configuration.**

| item | value |
| --- | --- |
| optimiser | Levenberg–Marquardt multistart |
| initialisation | log-uniform over parameter boxes |
| scientific starts | 1 024 |
| screening starts | 32 |
| root seed | 42, with pure per-start derivation |
| split | random log-frequency, 20 %, seed 7 |
| measurement QC scope | full ingested spectrum |
| modelling scope | training indices only |
| ranking | AICc with the likelihood term scaled to the effective sample size (Lin-KK residual correlation, floor 0.2); raw Top-5 and production policy reported separately |
| parsimony window | ΔAICc 8 (production policy; raw AICc reported separately) |
| Top-5 | canonical unique admissible models; raw and production views |
| confidence set | ΔAICc 8, descriptive, `calibrated = false` |
| probabilistic intervals | disabled |
| universal abstention | disabled |
| DRT | auxiliary candidate generation |
| identifiability | topology-conditioned |
| decision states | 9 validity and 3 consensus states (main text, Table 3) |

The evaluation layer is Python; every refit experiment calls the Rust
binary. The per-spectrum reports are regenerable; the aggregate artefacts
and the tables are tracked.

## S2. Datasets and roles

| bank | split | n | circuit reference | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–$2 \times 10^{6}$ | development-in-library; model-generated, without measurement noise |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–$2.6 \times 10^{4}$ | development-in-library; synthetic, 2 % noise (published) |
| `frozen500` | development | 512 | generating circuit | 0.01–$1 \times 10^{6}$ | generating-topology recovery |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–$5 \times 10^{3}$ | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–$9.95 \times 10^{3}$ | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–$3.2 \times 10^{4}$ | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–$6.28 \times 10^{6}$ | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–$2 \times 10^{6}$ | held-out family; model-generated, without measurement noise |
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–$2 \times 10^{6}$ | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–$1 \times 10^{4}$ | 100 × 20 sample |
| `mustafa-lfp` | additional measured, unlabelled | 440 | none | 0.01–$1 \times 10^{3}$ | coverage only |
| `buchicchio` | additional measured, unlabelled | 80 | none | 0.05–$1 \times 10^{3}$ | coverage only |
| `bronze-conservation` | additional measured, unlabelled | 40 | none | 0.01–$1 \times 10^{5}$ | coverage only |
| `realhyfc-pem` | additional measured, unlabelled | 30 | none | 0.1–$5 \times 10^{3}$ | coverage only |
| `siox-pdms` | additional measured, unlabelled | 13 | none | 0.1–$1 \times 10^{5}$ | coverage only |
| `cobalt-corrosion` | additional measured, unlabelled | 13 | none | 0.001–$1.26 \times 10^{5}$ | coverage only |
| `wisconsin-panasonic` | additional measured, unlabelled | 20 | none | 0.001–$6 \times 10^{3}$ | coverage only |

Two development banks are not measurements. The source record of `corrosion-bayesian-sets` describes
spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV banks behave as
model-generated curves without measurement noise: in `paper/evidence/reevaluation/outcomes.csv` the
selected circuit fits 307 of 499 answered `batterydev500` spectra and 53 of 80 `batterydev-all` spectra
with a relative RMSE below $10^{-6}$ (458 and 79 below $10^{-4}$), whereas the lowest median of any
measured bank is $6.6 \times 10^{-4}$ (`galeotti-lipo`). The development partition is therefore
1 653 measured spectra, 812 synthetic spectra with noise and 504 noise-free spectra.

Full datasheets: `datasets/banks/*/manifest.json`. All spectra are archived, normalised and
with their provenance, in the public corpus [@gonzalez2026corpus]. The source dataset records are cited in the main
text and in the reference list: BatteryDEV/AutoECM [@schaeffer2023], corrosion
[@zhang2024corrosion], Galeotti [@galeotti2023], Leonardi [@leonardi2026],
NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa
[@mustafa2024], Buchicchio [@buchicchio2022], bronze [@bera2026bronze],
RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt
[@yang2026cobalt], Wisconsin/Panasonic [@kollmeyer2018] EIS-GPT
[@eisgpt2026], LG3500 [@kuhn2025lg3500] and Zenodo 21700 [@moertelmaier2025cells21700].

The 300-spectrum design sample of S10 draws from 15 banks: `batterydev-all`, `batterydev500`, `bronze-conservation`, `buchicchio`, `cobalt-corrosion`, `corrosion-bayesian-sets`, `frozen500`, `galeotti-lipo`, `leonardi-18650q`, `mustafa-lfp`, `nrel-capacity-eis`, `realhyfc-pem`, `single-dispersion`, `siox-pdms` and `wisconsin-panasonic`.

## S3. Outcome schema

Per spectrum: `decision_status`, `answered`, `candidate_exists`,
`selected_model`, `raw_aicc_winner`, `parsimony_moved`,
`reference_available`, `reference_fit_certified`,
`selection_fit_certified`, `label_eligible`, `exact_match`,
`canonical_match`, `class_match`, `response_equivalent`, `identity`,
`dominance_claim`, `historical_clause`,
`certified_reference_dominance`, `uncertified_reference_comparison`,
`outcome_class`, `parameter_identifiable`, `termination_reason`, `stalled`,
`iteration_cap_reached`, `bound_active_count`,
`normal_matrix_condition_indicator`, `selected_relative_rmse`,
`reference_relative_rmse`, `delta_aicc`, `reference_delta_aicc`,
`warnings`.

## S4. Decision and coverage by bank

| bank | n | answered | Qualified | Rejected | coverage | non-identifiable |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| `batterydev500` | 504 | 499 | 239 | 5 | 99.0 % | 42.5 % |
| `corrosion-bayesian-sets` | 300 | 299 | 293 | 1 | 99.7 % | 67.2 % |
| `frozen500` | 512 | 512 | 81 | 0 | 100 % | 7.2 % |
| `galeotti-lipo` | 549 | 549 | 234 | 0 | 100 % | 27.7 % |
| `leonardi-18650q` | 500 | 500 | 141 | 0 | 100 % | 17.6 % |
| `nrel-capacity-eis` | 402 | 398 | 206 | 4 | 99.0 % | 45.7 % |
| `single-dispersion` | 202 | 193 | 135 | 9 | 95.5 % | 63.7 % |
| `batterydev-all` | 80 | 80 | 24 | 0 | 100 % | 25.0 % |
| additional measured (7 banks) | 636 | 631 | 334 | 5 | 99.2 % | 44.8 % |

Fourteen bank spectra whose archived run kept only its report (one `corrosion-bayesian-sets`, six
`single-dispersion` and seven of the additional measured banks) are analysed with the settings recorded by every other run of
the same bank and split, so every stored spectrum is in the counts.

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 950 | 44.4 % (581/1 310) | 49.5 % (648/1 310) | 51.3 % (672/1 310) | 52.5 % (1 549/2 950) | 34.0 % (1 002/2 950) | 101 |
| internal held-out | 80 | 0.0 % (0/80) | 20.0 % (16/80) | 23.8 % (19/80) | 32.5 % (26/80) | 23.8 % (19/80) | 9 |
| additional measured, unlabelled | 631 | NA | NA | NA | NA | NA | 0 |

The internal held-out set is BatteryDEV data without measurement noise (S2): the selected
circuit fits 53 of its 80 spectra with a relative RMSE below $10^{-6}$. On such spectra the engine ranks
on a residual floor (main text), because the AICc differences would otherwise be set by the
convergence of the optimiser, not by an error model. The held-out labels are also partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

## S6. Certified-reference breakdown (BatteryDEV held-out)

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability. On development material the CPR is {{R-DEV-CPR}}; on the held-out set it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified, and the historical rule would report {{R-HELD-HISTORICAL}}. On the held-out set most reference fits are certified (63 of 80), so most comparisons are conclusive; the 35 that are not positive are mostly circuits that neither reproduce nor dominate the reference.

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 63 |
| uncertified references | 17 |
| response-equivalent among certified | 25 |
| certified dominance among certified | 19 |
| neither among certified | 19 |
| response-equivalent among uncertified | 1 |
| inconclusive among uncertified | 9 |
| neither among uncertified | 7 |
| historical rule | 53/80 (66.3 %) |
| certified positive relation | 45/80 (56.3 %) |
| inconclusive comparisons | 9/80 (11.3 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter and is reported only as a sensitivity analysis. The certified rate is a
secondary reference diagnostic under the multimodel scope of this paper. Both
are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 764 | 84 | 74 | 28 |
| held-out | 58 | 16 | 5 | 1 |

The development cells sum to 2 950 answered; the held-out cells to 80. The
19 development abstentions are `unknown`, not `failed`, and are outside the
table. Both fits are certified for most spectra (2 764 of 2 950 and 58 of 80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 950 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate with the noise allowance of the
dominance clause set to zero, so its 0.1 row (held-out 54/80, 67.5 %;
development 2 651/2 950, 89.9 %) is a sensitivity value. S6
reports the stored historical clause rate (held-out 53/80, 66.3 %; development
2 655/2 969, 89.4 %, over all reports). The two are different stored quantities
with different denominators, not different data, and neither is the certified
positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 77.5 % | 74.7 % | 67.5 % | 56.3 % |
| 0.01 | 80.6 % | 77.8 % | 67.5 % | 56.3 % |
| 0.02 | 81.8 % | 79.0 % | 67.5 % | 56.3 % |
| 0.03 | 84.5 % | 81.7 % | 67.5 % | 56.3 % |
| 0.05 | 87.5 % | 84.6 % | 67.5 % | 56.3 % |
| 0.075 | 89.0 % | 85.7 % | 67.5 % | 56.3 % |
| 0.1 | 89.9 % | 86.4 % | 67.5 % | 56.3 % |
| 0.15 | 89.9 % | 86.5 % | 67.5 % | 56.3 % |
| 0.2 | 89.9 % | 86.5 % | 67.5 % | 56.3 % |

The window curve re-ranks the stored candidates with the AICc window and the strict rule that never
promotes a candidate with fewer diffusion elements than the AICc leader. Production uses the
reproduction test of the main text instead, so the window-8 row is not identical to production.

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 76.2 % | 39.8 % | 42.8 % | 95.0 % |
| 2 | 80.6 % | 43.1 % | 45.3 % | 96.2 % |
| 4 | 84.3 % | 46.3 % | 48.2 % | 97.5 % |
| 6 | 87.4 % | 47.5 % | 49.3 % | 97.5 % |
| 8 | 90.6 % | 48.4 % | 50.3 % | 98.8 % |
| 10 | 88.7 % | 49.2 % | 51.4 % | 98.8 % |
| 16 | 83.3 % | 49.5 % | 51.9 % | 93.8 % |

**`Resolved` against the decision thresholds.** Reclassification of the 3 300
stored design runs with the engine's offline `reclassify` command (no refit;
`scripts/review/resolved_thresholds.py`,
`paper/evidence/review/resolved_thresholds.json`). The support-window curve
uses each run's stored effective fit limit. The fit-limit curve excludes the 594
noise-free runs, which keep the exact-fit limit $10^{-8}$.

| support window (ΔAICc) | `Resolved` | rate |
| ---: | ---: | ---: |
| 2 | 866/3 300 | 26.2 % |
| 4 | 515/3 300 | 15.6 % |
| 6 | 459/3 300 | 13.9 % |
| 8 (production) | 437/3 300 | 13.2 % |
| 10 | 424/3 300 | 12.8 % |
| 12 | 408/3 300 | 12.4 % |
| 16 | 355/3 300 | 10.8 % |

| relative-RMSE limit | `Resolved` (non-noise-free) | rate |
| ---: | ---: | ---: |
| 0.05 | 278/2 706 | 10.3 % |
| 0.075 | 300/2 706 | 11.1 % |
| 0.1 (production) | 300/2 706 | 11.1 % |
| 0.15 | 300/2 706 | 11.1 % |
| 0.2 | 300/2 706 | 11.1 % |

The support window, not the fit limit above 0.075, is the threshold that changes
the rate materially. The two offline options are `reclassify --support-window`
and `reclassify --fit-limit`; neither touches the default reports.

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points (`paper/evidence/identifiability_pilot/summary.json`).

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 0 | 0 | 50 | 49 |
| bootstrap instability | 5 | 0 | 45 | 49 |

Profile flatness: no parameter is flat, so the sensitivity is undefined; specificity 49.5 % (49/99).
Bootstrap instability: sensitivity 100 % (5/5), specificity 52.1 %
(49/94). Few parameters are flagged by either criterion, so the sensitivities rest on
zero and five cases. The local warning flags half of the parameters; it is a screen,
not a profile-likelihood test. The diagnostic states of the main text are therefore screening states, not
a classifier calibrated against a ground truth of identifiability.

A check against known parameters: in the identifiability campaign, 10 synthetic
`frozen500` spectra have the generating circuit in their Top-5 with the same spelling. Of
their parameters, 24 of 25 `within_model_stable` parameters lie within 10 % of the generating
value (median relative error 0.16 %), and 11 of 13 `topology_dependent` parameters
(median 0.14 %, 90th percentile 2.9 %); the one non-identifiable parameter in this subset is
53 % off and no bound-limited parameter falls in it (`paper/evidence/identifiability_truth.json`,
`scripts/paper/identifiability_truth.py`). The check is consistent with the screen but too
small to validate it.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (main text, Figure 4);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

The cross-topology flag compares parameters by positional name. Because the name is a label, two such parameters may describe different processes, and the flag can overstate the disagreement; matching parameters by time constant was not attempted.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 99.4 % | 39.8 % (524/1 316) | - |
| B7 no abstention | development | 100 % | 49.5 % (651/1 316) | 86.2 % |
| B8 production | development | 99.4 % | 49.5 % (648/1 310) | 86.5 % |
| B1 one start/no structural | development screen | 100 % | 45.5 % (5/11) | 80.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 45.5 % (5/11) | 90.0 % |
| B5 full pipeline | development screen | 100 % | 36.4 % (4/11) | 85.0 % |
| B1/B2/B5 | development, 140 spectra | 100/100/100 % | 53.3/56.7/45.0 % | 92.9/90.7/87.1 % |
| B1/B2/B5 | held-out full | 100/100/100 % | 17.5/17.5/20.0 % | 52.5/56.3/56.3 % |

B0, B6 and B7 are scored over the 1 316 label-eligible development spectra,
which are the 1 310 answered ones plus 6 labelled spectra on which production
abstains (`paper/evidence/reevaluation/outcomes.csv`); B8 is scored over the
1 310 answered. The development-screen rows use 20 spectra per split; the held-out rows use the
full 80-spectrum front. The exact numerators and denominators are in
`paper/evidence/internal_baselines/refit/summary.json`,
`refit_development_confirmation/summary.json` and `refit_holdout/summary.json`.

## S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 65, 65, 75, 80, 85, 90, 90 %; same top-1 as 1 024 starts on 15, 13, 16, 17, 18, 19, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on {{R-SEED-TOP1}}; same structural class on {{R-SEED-CLASS}}; seed 42 best on {{R-SEED42-BEST}}; quadrants {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median $1.6 \times 10^{-9}$, p95 $1.6 \times 10^{-7}$, max $4.9 \times 10^{-4}$ on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 14/30; CPR 16/20 → 14/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 16 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit {{R-SEED-TOP1}}, canonical topology
{{R-SEED-CANONICAL}} and structural class {{R-SEED-CLASS}} on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 251/304 spectra, on the canonical topology for
273/304 and on the structural class for 287/304. Across the seeds, five transitions are alias-only and
25 are genuinely topology-unstable. The selected pools contain 10 alias reductions;
the separate candidate-pool audit counts 91 aliases. Seed 42 is the best objective on
{{R-SEED42-BEST}}, with median rank 6 and median relative regret $2.0 \times 10^{-9}$. Median topology
entropy is 0 and median modal margin is 1.0.

Two further samples separate the multi-bank estimate from the stress test.
In the registry definitions (selected circuit after the parsimony window; first five distinct circuits of the full ranking; see "Stability by rank" below for the raw definitions of the main text), the 300-spectrum, 11-seed, 15-bank design gives {{R-DESIGN-300-CANONICAL}} selected-circuit
stability, {{R-DESIGN-300-TOP5}} ranked Top-5 stability and median Jaccard {{R-DESIGN-300-JACCARD}};
the 150-spectrum replication gives {{R-REPLICATION-150-CANONICAL}}, {{R-REPLICATION-150-TOP5}}
and {{R-REPLICATION-150-JACCARD}}. The 100-spectrum × 20-seed battery campaign gives
{{R-STAB-20-TOP1}} raw Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} policy Top-5 stability, median raw Jaccard {{R-STAB-20-JACCARD-RAW}}
and median policy Jaccard {{R-STAB-20-JACCARD-PROD}}. The three samples are not pooled:
the design sample is the multi-bank estimate, the 100 × 20 campaign is a two-source battery
stress test, and the `batterydev500` panel is deliberately enriched in hard cases. The 100 × 20
campaign ran in quick mode (`paper/evidence/stability_100x20_full/README.md`): 1 024 starts per
candidate, a library budget of four base candidates plus the reserved and evidence-gated circuits
(sixteen in full mode, `crates/eis-pipeline/src/config.rs`), no structural enumeration and no
uncertainty analysis. The `batterydev500` panel is noise-free data (S2), so its quadrants describe
the optimiser on exact curves.

The parsimony window is 8. On the development spectra, production differs from an
unprotected window-8 rule in {{R-PARSIMONY-CHANGES}} selections. The strict rule that never
promotes across a diffusion drop would lower agreement: on the 1 310 label-eligible answered
development spectra (canonical and class agreement need a published label), canonical
agreement is {{R-PARSIMONY-CANONICAL-ON}} with the strict rule and {{R-PARSIMONY-CANONICAL-OFF}}
without it, and class agreement {{R-PARSIMONY-CLASS-ON}} and {{R-PARSIMONY-CLASS-OFF}}; on all
2 950 answered spectra the diffusion-containing selection rate is {{R-PARSIMONY-DIFFUSION-ON}}
and {{R-PARSIMONY-DIFFUSION-OFF}}. The window is a declared policy trade, not an optimum.

### Stability by rank, support set and fixed candidate pool

Number of spectra whose circuit at each layer is the same in every seed
(`scripts/review/stability_layers.py`, `paper/evidence/review/stability_layers.json`).
Every topology is compared by the canonical signature of the results registry.
The fixed-pool column re-runs the critical campaign with every seed fitting the
union of the candidates generated by the 20 original seeds
(`scripts/review/union_rerun.py`; 2 000 runs, no failure).

Two definitions of the Top-1 and the Top-5 appear in the paper, and they are not
interchangeable. The **raw** definitions, used for every sample in the main text,
take the circuit at rank 1 of the raw AICc order, before the parsimony window, and
the engine's admissible raw Top-5. The **registry** counts of the design and
replication samples ({{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}} for the
design sample) take the selected circuit after the parsimony window and the first
five distinct circuits of the full stored ranking, which can include circuits that
are not admissible. In the design sample the selected circuit is stable more often
than the raw rank 1 (226 against 215), as expected when the parsimony window
promotes the same smaller circuit from different raw orders, and the ranked Top-5
more often than the raw Top-5 (160 against 143), as expected when a fit that
crosses the admissibility limit leaves the raw Top-5 but not the ranking. In the critical campaign both
the main text and the registry use the raw definitions.

| layer | critical 100 × 20 | fixed pool 100 × 20 | design 300 × 11 | replication 150 × 11 |
| --- | --- | --- | --- | --- |
| raw rank 1 (raw Top-1) | 79 | 94 | 215 | 108 |
| raw rank 2 | 74 | 90 | 184 | 86 |
| raw rank 3 | 71 | 83 | 166 | 78 |
| raw rank 4 | 51 | 62 | 156 | 76 |
| raw rank 5 | 46 | 53 | 139 | 72 |
| raw Top-5 as a set | 53 | 66 | 143 | 78 |
| selected circuit, after the parsimony window | 83 | 95 | 226 | 109 |
| first five distinct circuits of the full ranking | 50 | 64 | 160 | 83 |
| support set (ΔAICc ≤ 8, as the validity cascade reads it) | 58 | 75 | 169 | 89 |

Cause of each change of the **selected circuit** (not of every rank), over ordered
pairs of seeds: each unordered pair with a different selection counts twice, so the
critical campaign's 3 088 ordered pairs are the 1 544 pairs that Table 4 classifies
as candidate-set (1 524) or AICc-order (20) changes. Table 4 asks only whether each
seed's selection is in the other seed's raw Top-5; this decomposition looks into the
whole fitted pool. With $w_a$ the selection of seed $a$: $w_a$ was not generated by
seed $b$; it was generated but not certified there; or it was certified in $b$ and
ranked lower. Because the criterion is the same deterministic function of the fits
in every seed, a "ranked lower" change has one of two sources, both in the search:
$b$ certified a candidate that $a$ did not (new candidate), or both selections were
certified in both seeds and their fitted values differ (same candidates).

| sample | ordered pairs | not generated | not certified | ranked lower: new candidate | ranked lower: same candidates |
| --- | ---: | ---: | ---: | ---: | ---: |
| critical 100 × 20 | 3 088 | 1 920 (62 %) | 349 (11 %) | 707 (23 %) | 112 (4 %) |
| fixed pool 100 × 20 | 770 | 0 | 484 (63 %) | 126 (16 %) | 160 (21 %) |
| design 300 × 11 | 3 600 | 1 585 (44 %) | 1 268 (35 %) | 687 (19 %) | 60 (2 %) |
| replication 150 × 11 | 1 806 | 680 (38 %) | 476 (26 %) | 404 (22 %) | 246 (14 %) |

Ranking criterion (`scripts/review/criteria_states.py`,
`paper/evidence/review/criteria_states.json`). The criterion does not vary between
seeds, so its effect is measured by replacing it on the same stored fits. Over the
3 300 design runs, the effective-AICc winner is also the winner under nominal AICc in
2 874 (it changes in 426, 13 %), under effective BIC in 2 993 (307, 9 %) and under
nominal BIC in 2 902 (398, 12 %). In the unit of the fixed-pool result, the winner
changes in at least one of the 20 seeds for 19 of the 100 critical spectra under
nominal AICc, 14 under effective BIC and 4 under nominal BIC.

Validity conditions co-occur; the cascade records only the first that holds. The
engine's offline `reclassify` command evaluates every condition on its own, on the
same support set as the cascade (`scripts/review/criteria_states.py`). On the
2 912 design runs that reach the competition checks (not `DataInvalid`,
`TrainSubsetInsufficient` or `LibraryInsufficient`), the conditions are present as
follows; "alone" counts the runs in which that condition is the only one. Runs with
none of the conditions are exactly the 437 `Resolved` runs, and every reclassified state equals the
stored one; the script checks both. The design runs have no held-out frequencies, so the
held-out spread condition cannot hold there.
An earlier version of this table read a different object of the report (the
descriptive confidence set, without the rule that sets aside unsupported extensions
of the primary) and did not reconcile with the `Resolved` count; it is replaced.

| condition | runs where present | alone |
| --- | ---: | ---: |
| held-out spread above the limit among several supported topologies | 0 | 0 |
| undetermined parameter of the primary model | 1 329 | 146 |
| several supported topologies | 2 194 | 126 |
| mixed identifiability among the supported topologies | 2 047 | 0 (implies the previous row) |
| correlated residuals | 1 001 | 87 |
| none of them (`Resolved`) | 437 | 437 |

[[FIG03]]

[[FIG07]]

**Topology and parameter stability (Figure S1).** Topological instability and predictive disagreement are different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100; Figure S1), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free, so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter.

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | {{R-FH-INTERLEAVED-COVERAGE}} | {{R-FH-INTERLEAVED-RMSE}} |
| block | {{R-FH-BLOCK-COVERAGE}} | {{R-FH-BLOCK-RMSE}} |
| high tail | {{R-FH-HIGH-TAIL-COVERAGE}} | {{R-FH-HIGH-TAIL-RMSE}} |
| low tail | {{R-FH-LOW-TAIL-COVERAGE}} | {{R-FH-LOW-TAIL-RMSE}} |
| random 1–5 | 75.0–95.8 % | {{R-FH-RANDOM-RMSE}} |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers {{R-FH-PROD-EVALUATED}}
runs, with median relative RMSE {{R-FH-PROD-RMSE}}; the raw AICc winner is evaluated on {{R-FH-AICC-EVALUATED}},
with {{R-FH-AICC-RMSE}}. On the 198 runs that production answers, the two select the same circuit,
so the difference comes from the 18 runs on which production abstains. The
comparison is descriptive, not a leaderboard, and does not change the selector.

The 300-spectrum design campaign of the main text is a separate, larger
prediction study with six splitting schemes and 1 024 starts:

**Table S2. Held-frequency prediction on the 300-spectrum design sample.**

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | $6.74 \times 10^{-3}$ | 0.119 | 97.7 % | 7 |
| block | 300 | $4.68 \times 10^{-3}$ | 0.040 | 97.7 % | 7 |
| high-tail | 300 | $2.75 \times 10^{-2}$ | 0.782 | 100.0 % | 0 |
| low-tail | 300 | $1.70 \times 10^{-2}$ | 0.845 | 100.0 % | 0 |
| random-log-frequency | 300 | $4.60 \times 10^{-3}$ | 0.103 | 97.7 % | 7 |
| leave-one-decade-out | 300 | $6.23 \times 10^{-3}$ | 0.078 | 100.0 % | 0 |

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis]. They answer
three questions, and none is a performance ranking: whether the element equations are right
(`pyimpspec`), whether the fit of a given circuit is right (all three tools, same circuit and
data), and how much the ranking rule changes the answer (harmonised track). No comparison of
each tool's own workflow, budget or speed is reported: each tool searches its own library under
its own rule, and AutoEIS cannot express the W, Wo, Ws and Gerischer families.
The comparison summaries are in `paper/evidence/external_controls/`.
`impedance.py` same-topology audit, 48 synthetic spectra: median relative
RSS $3.111 \times 10^{-5}$ both sides, median Lin-KK 0.0040 both sides, median parameter
recovery 0.0055. AutoEIS 0.0.44 same-topology audit, 21 synthetic spectra:
median relative RMSE $5.59 \times 10^{-3}$ (AutoEIS) and $5.45 \times 10^{-3}$ (EIS-Infer oracle), median
parameter recovery $3.84 \times 10^{-3}$, 21/21 converged. The harmonized candidate
set (seven shared circuits drawn from seven `frozen500` families) is
reported once, on 147 spectra, further below.
`pyimpspec` 5.2.0 provides the equation-level control: 160/160 vectors
(20 per element, 60 frequencies) agree within $1.53 \times 10^{-15}$ maximum relative
complex error at a tolerance of $1 \times 10^{-6}$, and 480/480 same-topology fits succeed
with median relative RMSE $5.69 \times 10^{-3}$, median relative RSS $3.23 \times 10^{-5}$ and median
parameter recovery $5.92 \times 10^{-4}$. The harmonised track starts AutoEIS from the engine's stored fits of the shared circuits. Under the registered minimum-RMSE rule AutoEIS recovers the generating circuit more often than EIS-Infer; this is not evidence of a better fit, because its median selected RMSE is the higher one, and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. On the 147 harmonized spectra the top-1 agreement is {{R-HARMONIZED-147-TOP1}}, the
generating topology is recovered on {{R-HARMONIZED-147-ENGINE}} (EIS-Infer) vs {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS), and
the median selected relative RMSE is $5.40 \times 10^{-3}$ vs $5.73 \times 10^{-3}$. Ranking the same stored EIS-Infer fits by AICc instead of minimum RMSE recovers the generating topology on {{R-HARMONIZED-147-AICC}} (`paper/evidence/harmonized_150/aicc_rescore.json`); over the full stored pool without the parsimony window it is 99/147, and with the production parsimony window {{R-NATIVE-147-ENGINE-TRUTH}}. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery.

In AutoEIS 0.0.44 the one-call workflow `perform_full_analysis` raises `NotImplementedError` ("This function has some issues and is not yet ready to use"). The API reference lists the function, but the README and the example notebooks of that release do not use it; the controls use the step-by-step functions on given circuits.

## S13. Expert panel

No expert annotation was collected. The bank, workbook, protocol and scorer
are shipped; the absence is a principal limitation and no expert number is
used.

## S14. Reproduce

The public release ships the exact spectra, labels, manifests and aggregate
evidence. The public gates are:

```bash
cargo build --release -p eis-pipeline --bin eis
make smoke
make check
python3 scripts/reproduce/run_campaign.py \
  --campaign datasets/campaigns/sealed_final_test --limit 2 --mode quick --starts 32
```

The full evaluation layer is in `scripts/evaluation/`; it expects a local
`paper-evaluation/` tree of per-spectrum reports and normalised tables. The
working-archive commands are kept for audit:

```bash
python3 scripts/evaluation/run.py all
python3 scripts/evaluation/tables.py --write
python3 scripts/evaluation/sensitivity.py --write
python3 -m scripts.evaluation.denominators --write
python3 scripts/evaluation/audit.py
python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
```

**Where each result comes from.**

| result | script | evidence |
| --- | --- | --- |
| registry values (every number in the text) | `scripts/paper/registry_build.py` | `paper/results_registry.json` |
| tables and figures | `scripts/paper/tables.py`, `scripts/paper/figures.py` | `paper/tables/final/`, `paper/figures/final/` |
| Figure 2, case-study spectrum | `scripts/paper/case_study.py` | `paper/evidence/case_study/` |
| harmonised AICc ablation | `scripts/evaluation/harmonized_aicc.py` | `paper/evidence/harmonized_150/aicc_rescore.json` |
| consensus axis and decision states, 100 × 20 | `scripts/evaluation/aggregate_decisions.py` | `paper/evidence/stability_100x20_full/decision_states.json` |
| re-evaluation sets with and without tuning spectra | `scripts/paper/tuning_overlap.py` | `paper/evidence/tuning_overlap.json` |
| Lin-KK on the full spectra versus the stored states | `scripts/campaigns_v03/linkk_scope.py` | `paper/evidence/linkk_scope.json` |
| validity states of every stored run | `scripts/campaigns_v03/state_analysis.py` | `paper/evidence/state_analysis.json` |
| sealed test | `scripts/test4/freeze.py`, `scripts/test3/bind.py`, `scripts/test3/analyse.py` | `paper/manifests/test-4-*.json`, `paper/evidence/test-4/` |
| raw and policy Top-5 stability, 100 × 20 | `scripts/reproduce/stability_100x20_summary.py` | `paper/evidence/stability_100x20_full/summary.json` |
| campaign re-runs | `scripts/campaigns_v03/` | `evidence/v0.3/campaigns/` |

The public paper audit is `make check`; the capsule writes the twelve
artefacts for three spectra. The denominator audit is 9/9 in
`paper/audits/DENOMINATORS.md`; the full claim/consistency suites are part of
the evaluation layer.

## S15. Grammar, canonicalisation and aliases

The circuit DSL is a series/parallel expression grammar with `p(a,b)` for a
parallel group and element codes `R`, `C`, `L`, `CPE`, `W`, `Wo`, `Ws`
and `G`. Commutative children are sorted before comparison and numeric
instance labels are dropped. The canonical signature groups equivalent
spellings; it is not a claim of physical equivalence.

The seed campaign shows {{R-SEED-TOP1}} exact stability, {{R-SEED-CANONICAL}} canonical
stability and {{R-SEED-CLASS}} structural-class stability (see S10). Five transitions
disappear under canonicalisation and 25 remain genuine topology changes. The
candidate-pool audit counts {{R-ALIAS-CANDIDATES}} aliases across 100 spectra; the selected pools contain {{R-ALIAS-SELECTED}}.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Re-evaluation sets and the sealed test

The four re-evaluation sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. The opening record of each set pins the SHA-256 of its sealed manifest; for sets A, B and C these are the byte-exact originals in `paper/manifests/sealed-originals/`, whose relabelled copies sample the same spectra (`scripts/paper/seal_check.py`, run by `make check`). Every set was opened while the engine was developed, so its values are development estimates. The gates
(`paper/evidence/confirmation-set-b/gates.json`) are coverage of at least 90 %,
a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design
median, $5.93 \times 10^{-3}$) and a reason code on at least 99 % of the answers.

| set | report coverage | median held-out relative RMSE | Top-1 / Top-5 label agreement | structural insufficiencies | gates |
| --- | --- | --- | --- | --- | --- |
| First re-evaluation set (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | 4 | pass |
| Set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | pass |
| Set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | pass |
| Set C (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | pass |

MRR of set B: {{R-CORR2-MRR}}. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

The re-evaluation sets used in development agree with the sealed test (Figure S5): set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}), with and without the spectra used for tuning (below).

### Spectra used for tuning

The engine was tuned on 172 development spectra (`evidence/v0.3/real_truth.csv`): 72
noise-free `batterydev500` spectra, 36 synthetic `corrosion-bayesian-sets` spectra, 32 measured
spectra of development banks (eight each of `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`) and 32 measured spectra of the additional unlabelled banks
(eight each of `mustafa-lfp`, `buchicchio`, `wisconsin-panasonic` and `realhyfc-pem`). Of
these, 23 are members of the re-evaluation sets. The table gives every set with and
without them (`paper/evidence/tuning_overlap.json`, `scripts/paper/tuning_overlap.py`).
Removing them removes the direct tuning exposure only, not the exposure of the sets themselves.

| set | tuning spectra | answered | median RMSE | answered without them | median RMSE without them |
| --- | ---: | --- | ---: | --- | ---: |
| First re-evaluation set | 1 | 146/150 (97.3 %) | $4.79 \times 10^{-3}$ | 145/149 (97.3 %) | $4.89 \times 10^{-3}$ |
| Set A | 6 | 145/150 (96.7 %) | $5.38 \times 10^{-3}$ | 139/144 (96.5 %) | $4.88 \times 10^{-3}$ |
| Set B | 9 | 145/150 (96.7 %) | $5.27 \times 10^{-3}$ | 136/141 (96.5 %) | $5.40 \times 10^{-3}$ |
| Set C | 7 | 96/100 (96.0 %) | $6.39 \times 10^{-3}$ | 90/93 (96.8 %) | $6.14 \times 10^{-3}$ |

### Bank composition of sets B and C

| bank | set B | set C |
| --- | ---: | ---: |
| `batterydev500` | 21 | 13 |
| `bronze-conservation` | 3 | 3 |
| `buchicchio` | 5 | 4 |
| `cobalt-corrosion` | 1 | 2 |
| `corrosion-bayesian-sets` | 13 | 9 |
| `frozen500` | 10 | 6 |
| `galeotti-lipo` | 23 | 14 |
| `leonardi-18650q` | 21 | 13 |
| `mustafa-lfp` | 19 | 12 |
| `nrel-capacity-eis` | 17 | 11 |
| `realhyfc-pem` | 3 | 3 |
| `single-dispersion` | 9 | 6 |
| `siox-pdms` | 2 | 2 |
| `wisconsin-panasonic` | 3 | 2 |

### The sealed test

**Protocol and seal.** The protocol (`paper/protocols/test-4/PROTOCOL.md`) fixes the sample,
the endpoints, the gates, the run configuration and the analysis before the engine was built. Its
SHA-256 and the hash of every sealed spectrum are in `paper/manifests/test-4-manifest.json`. The
engine binary (SHA-256 `79d228d6…`), the comparator binary (`24fb7709…`, the engine's preceding
release) and the SHA-256 of the analysis code (`scripts/test3/analyse.py`, `runs.py`,
`endpoints.py` and `scripts/evaluation/reports.py`) were bound to the manifest by
`scripts/test3/bind.py` in a separate commit, pushed before the opening; `analyse.py open` refuses
to run if any of them differs. The test was opened once; the opening record is
`paper/manifests/test-4-opened.json` and the results are in `paper/evidence/test-4/`
(`summary.json`, `per_run.csv`, `stability.csv`).

**Numbering and earlier tests.** The protocol directories are numbered in the order in which the samples
were frozen; the sealed test reported here is `test-4` and the physical-circuit test is `test-5`. Three
sealed samples preceded them, each opened once on an earlier version of the engine: two samples of 100
measured spectra (`prospective-test`, opened 2026-11-03, and `prospective-test-2`, opened 2026-11-05),
both of which failed their gate, and `test-3` (opened 2026-11-05), whose candidate engine failed gates
E2, E3, E5, E7 and was not adopted. None of them is evidence for the released engine and none is reused:
an opened sample is closed. Their manifests, protocols and opening records stay in `paper/manifests/` and
`paper/protocols/`, and `scripts/paper/seal_check.py` checks every opening record against its manifest.
The released engine is the first one that passed a sealed test, so the sealed result is the last of four
attempts, not a single pre-registered trial; the pass must be read with that in mind.

**Sample.** All parts were frozen by `scripts/test4/freeze.py` (seed 311752086).
S is a sealed draw of the synthetic generator (`scripts/test3/synthetic.py`,
`paper/protocols/test-4/synthetic.json`): 240 spectra of 20 library circuits (12 each) and
90 of six out-of-library shapes (15 each), in five noise strata (none, proportional, floor,
serially correlated, drift). M holds the never-opened spectra of `soec-graz-stack` and
`metsupercap-edlc`, two measured banks of which other spectra were available during
development; U holds 150 never-opened spectra of 19 measured banks whose other spectra were
available during development. Allocation is proportional to the square root of the remaining pool,
with at least two spectra per bank. The stability subset is 30 spectra of M and 30 of U.

**Run configuration.** Both engines run every spectrum with no configuration flag: full mode,
1 024 starts, root seed 42 and the `random-log-frequency` split (20 %, seed 7) for S, M and U;
seeds 42 and 1–10, full mode and no split for the stability subset.

**Deviation.** One deviation was recorded before the opening
(`paper/protocols/test-4/DEVIATIONS.md`): the absolute coverage gate of E7 (answered ≥ 0.90 on
U) was replaced by superiority over the comparator (exact one-sided McNemar, $p < 0.05$); the
other two E7 gates and every other endpoint are unchanged. The analysis reports the original gate as
`gate_as_frozen`. Under it E7 fails (114/150 = 0.76); under the decision gate it passes. A
second deviation, recorded before the freeze, concerns only how the sealed generator seed was drawn.

**Secondary endpoints, both engines.**

| endpoint | engine | comparator |
| --- | ---: | ---: |
| Top-5 generating-topology recovery, S in-library KK-consistent (200) | 184 | 167 |
| Top-5 generating-topology recovery, S in-library (240) | 220 | 192 |
| Top-1 generating-topology recovery by stratum: none / proportional / floor / correlated / drift | 37/40, 58/80, 25/40, 36/40, 26/40 | 32/40, 58/80, 26/40, 25/40, 15/40 |
| `Resolved`, S in-library: none / proportional / floor / correlated / drift | 24/40, 31/80, 9/40, 1/40, 1/40 | 0/40, 0/80, 0/40, 0/40, 1/40 |
| `Resolved`, S out-of-library (90) | 2 | 0 |
| raw Top-5 identical in 11 seeds (60) | 28 | 8 |
| mean pairwise Top-5 Jaccard (60) | 0.890 | 0.708 |
| M bank-macro coverage / median RMSE | 0.968 / $5.52 \times 10^{-3}$ | 0.963 / $5.41 \times 10^{-3}$ |
| U bank-macro coverage / median RMSE | 0.732 / $9.07 \times 10^{-3}$ | 0.690 / $9.60 \times 10^{-3}$ |
| summed run time, S / M / U / stability (s) | 27 633 / 33 916 / 20 050 / 165 820 | 5 042 / 5 189 / 3 393 / 26 345 |

The engine takes about six times the comparator's wall time, mostly because each damped
Levenberg–Marquardt step is solved in column-scaled coordinates and a failed linear solve counts
as a rejected step, so that a start on a deep circuit is not abandoned after its first iteration.

**Computational cost.** On a 28-thread workstation running 28 spectra in parallel, about one core each, a
single-seed full-mode run took a median of 80 s per spectrum on S, 107 s on U and 130 s on M (90th
percentiles 121, 235 and 485 s), against 15 to 23 s for the comparator; a seed of the stability subset took
251 s on average. A multiseed report multiplies this by the number of seeds, and the profile-likelihood and
bootstrap analyses of the identifiability campaign add to it.

**`Resolved` by partition.** `Resolved` is reached by 47.9 % of the noisy synthetic development runs (245 of 512), 20.0 % of the held-out runs (16 of 80), 15.6 % of the runs on the additional measured banks (99 of 636), 13.2 % of the design runs (437 of 3 300), 10.0 % of the re-evaluation runs (40 of 400) 2.7 % of the measured development runs (44 of 1 653) and 18.5 % of the development runs on BatteryDEV curves without measurement noise and the generated corrosion set (149 of 804). On a synthetic development draw, floors of the effective fraction between 0.15 and 0.25 gave the same selections.

**Public corpus.** In a descriptive pass over the 142 691 spectra of the public corpus, 8.38 % of the
measured spectra and 0.02 % of the synthetic ones were not answered.

**States.**

| state | S | M | U | stability runs (660) |
| --- | ---: | ---: | ---: | ---: |
| `DataInvalid` | 51 | 12 | 38 | 132 |
| `TrainSubsetInsufficient` | 0 | 0 | 8 | 0 |
| `LibraryInsufficient` | 11 | 2 | 5 | 11 |
| `PredictionUnstable` | 0 | 0 | 1 | 0 |
| `ParametersNotIdentifiable` | 80 | 77 | 55 | 297 |
| `TopologyDependent` | 89 | 41 | 26 | 142 |
| `PredictivelyEquivalent` | 22 | 4 | 2 | 23 |
| `NoiseCorrelated` | 9 | 14 | 7 | 36 |
| `Resolved` | 68 | 0 | 8 | 19 |

**Measured parts by bank.** Answered counts for the engine and the comparator, the engine's median
held-out relative RMSE and its `Resolved` count.

| part | bank | spectra | answered | answered, comparator | median RMSE | `Resolved` |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| M | `metsupercap-edlc` | 105 | 103 | 102 | $6.73 \times 10^{-3}$ | 0 |
| M | `soec-graz-stack` | 45 | 43 | 43 | $4.31 \times 10^{-3}$ | 0 |
| U | `ammonia-gas-sensor` | 4 | 2 | 2 | $9.48 \times 10^{-3}$ | 0 |
| U | `bronze-conservation` | 4 | 4 | 4 | $3.08 \times 10^{-2}$ | 0 |
| U | `buchicchio` | 5 | 0 | 0 | — | 0 |
| U | `candida-aptasensor` | 10 | 10 | 10 | $5.26 \times 10^{-3}$ | 0 |
| U | `cavallaro-pathogens` | 4 | 4 | 3 | $2.94 \times 10^{-10}$ | 0 |
| U | `flexum-soec` | 5 | 5 | 5 | $6.13 \times 10^{-3}$ | 0 |
| U | `graphene-epoxy-corrosion` | 3 | 2 | 1 | $9.10 \times 10^{-4}$ | 0 |
| U | `jaric-mmp2` | 4 | 4 | 4 | $5.68 \times 10^{-3}$ | 0 |
| U | `liion-100kcycles` | 11 | 10 | 10 | $3.04 \times 10^{-2}$ | 0 |
| U | `multistage-aging` | 7 | 7 | 7 | $1.74 \times 10^{-2}$ | 0 |
| U | `nasa-pcoe` | 14 | 0 | 0 | — | 0 |
| U | `neural-electrode-eis` | 11 | 11 | 11 | $2.58 \times 10^{-3}$ | 1 |
| U | `organ-on-chip` | 4 | 4 | 4 | $1.17 \times 10^{-3}$ | 0 |
| U | `single-dispersion` | 11 | 11 | 11 | $1.79 \times 10^{-3}$ | 0 |
| U | `skin-contact-impedance` | 3 | 0 | 0 | — | 0 |
| U | `tissue-bioimpedance` | 3 | 0 | 0 | — | 0 |
| U | `wisconsin-panasonic` | 4 | 4 | 4 | $9.61 \times 10^{-3}$ | 0 |
| U | `zenodo-21700-eis` | 3 | 3 | 3 | $9.03 \times 10^{-3}$ | 0 |
| U | `zhu-zenodo` | 40 | 33 | 25 | $5.72 \times 10^{-3}$ | 7 |

**Sources of the measured banks of the sealed test.** Every bank is a public dataset; other spectra of
each bank were available during development (main text).

| bank | source |
| --- | --- |
| `metsupercap-edlc` | Zenodo MetSuperCap open database (INRIM and WE EDLC supercapacitors) [@zucca2025metsupercap] |
| `soec-graz-stack` | Mendeley Data 10.17632/n78tkm784n.1 [@subotic2023soec] |
| `ammonia-gas-sensor` | Zenodo 10.5281/zenodo.20341379 [@selim2026ammonia] |
| `bronze-conservation` | Mendeley Data 10.17632/tkdg8wvw4h.1 [@bera2026bronze] |
| `buchicchio` | Mendeley Data 10.17632/mbv3bx847g.3 [@buchicchio2022] |
| `candida-aptasensor` | Figshare 10.6084/m9.figshare.30986587 [@monrealtrigo2026candida] |
| `cavallaro-pathogens` | Zenodo 10.5281/zenodo.10719208 [@mclamore2024cavallaro] |
| `flexum-soec` | Figshare 10.11583/DTU.32852171 [@taubmann2026flexum] |
| `graphene-epoxy-corrosion` | Zenodo 10.5281/zenodo.4985780 [@xu2020graphene] |
| `jaric-mmp2` | Zenodo 10.5281/zenodo.13857064 [@jaric2024mmp2] |
| `liion-100kcycles` | Figshare 10.6084/m9.figshare.32787192 [@roy2026lic] |
| `multistage-aging` | Mendeley Data 10.17632/mn9fb7xdx6.3 [@rashid2023aging] |
| `nasa-pcoe` | NASA Ames Prognostics Data Repository, Battery Data Set [@saha2007nasa] |
| `neural-electrode-eis` | Zenodo 10.5281/zenodo.11624656 [@osullivan2024neural] |
| `organ-on-chip` | Zenodo 10.5281/zenodo.17085953 [@marrero2025organ] |
| `single-dispersion` | Zenodo 10.5281/zenodo.15795175 [@dellosa2025single] |
| `skin-contact-impedance` | Zenodo 10.5281/zenodo.17691766 [@wang2025skin] |
| `tissue-bioimpedance` | Zenodo 10.5281/zenodo.20408128 [@falagario2026tissue] |
| `wisconsin-panasonic` | Mendeley Data 10.17632/wykht8y7tg.1 [@kollmeyer2018] |
| `zenodo-21700-eis` | Zenodo 10.5281/zenodo.15422339 [@moertelmaier2025cells21700] |
| `zhu-zenodo` | Zenodo 10.5281/zenodo.3633835 [@zhang2020zhu] |

Of the 36 unanswered U spectra, 23 are `DataInvalid` (nine `nasa-pcoe`, seven `zhu-zenodo`,
three skin-contact, two `ammonia-gas-sensor`, one coating and one lithium-ion spectrum), 8 are
`TrainSubsetInsufficient` (five `buchicchio` spectra and three tissue sweeps, too short or too
sparse to hold out a test subset) and 5 are `LibraryInsufficient` (the other five `nasa-pcoe`
spectra). The source files of `nasa-pcoe` carry no frequency axis: the importer
(`scripts/adapters/nasa_pcoe.py`) reconstructs it as an ascending logarithmic grid from 0.1 Hz to
5 kHz, the range stated in the source documentation. On that axis the real part rises with frequency
while the imaginary part stays negative, which a sweep stored from high to low frequency would also
produce. The direction of the sweep cannot be verified from the source, so the rejection of these 14
spectra is a rejection of the reconstructed axis and says nothing about the measurement; the sealed
result is reported as frozen, and without this bank the coverage of U is 114/136 (83.8 %), still below
the original gate. Their Lin-KK residual is at least 2 % in each of the low, middle and high bands
(high band 4.7–25 %, middle 2.3–30 %, low 2.8–62 %), so the inconsistency is not confined to one
edge and the consistent-band trim (main text) cannot keep two thirds of the points.
Of the nine `DataInvalid` ones, six carry a significant sweep drift (F between 16.8 and 33.2,
drift fraction −26 % to −42 %), two fail Lin-KK outright and one is rejected by quality control;
the five `LibraryInsufficient` ones pass Lin-KK conditionally, but no identifiable library circuit
fits them within the absolute limit (`paper/evidence/test-4/unanswered_causes.json`). A `LibraryInsufficient` spectrum is one for which
no library candidate reaches an acceptable fit (`crates/eis-fit/src/decision/mod.rs`); the state
does not separate a missing circuit from a measurement the library cannot describe.

In the 132 measured spectra (77 of M, 55 of U) that stop at `ParametersNotIdentifiable`, the
undetermined parameters of the primary model include a resistance, a capacitance, a CPE
coefficient or a diffusion parameter in 103 (67 and 36) and are only CPE exponents in 29 (10 and
19). The primary model contains an inductance in 106 of them; the inductance is undetermined in 3
and is never the only undetermined parameter. In 40 of the 132, an undetermined parameter lies at
its bound, and in 20 of these it is a CPE exponent at the edge of its box [0.4, 1]
(`paper/evidence/test-4/unanswered_causes.json`). The profile check evaluates a side that would
leave the box at the box edge, and a parameter at its bound counts as not determined (main text).

The
`cavallaro-pathogens` spectra are model-generated curves: their held-out errors are near
$10^{-10}$, and the engine flags three of the four as noise-free.

**Further detail of the main-text results.** Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The 36 unanswered spectra of U are `DataInvalid` (23), `TrainSubsetInsufficient` (8 short sweeps that fail only because a fifth of their points is held out) and `LibraryInsufficient` (5). A parameter at its bound accounts for 40 of the 132 measured spectra of the sealed test that stop at `ParametersNotIdentifiable`; such a fit is admissible but not certified.

### Scope of the Lin-KK test

The engine evaluates quality control and Lin-KK on the full ingested spectrum, also when a
frequency split is used. In the four re-evaluation sets every spectrum passes Lin-KK or passes
conditionally; their 15 `DataInvalid` spectra are all flagged by the sweep-drift test, and all
15 are still answered. `eis diagnose` on the full spectra gives the same verdict as the stored state
on every spectrum (`paper/evidence/linkk_scope.json`).

### Validity states in the frozen sets

| state | first re-evaluation set | set A | set B | set C |
| --- | ---: | ---: | ---: | ---: |
| `DataInvalid` | 1 | 3 | 5 | 6 |
| `TrainSubsetInsufficient` | 4 | 5 | 5 | 4 |
| `LibraryInsufficient` | 18 | 14 | 17 | 6 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 |
| `PredictionUnstable` | 0 | 0 | 0 | 0 |
| `ParametersNotIdentifiable` | 57 | 61 | 58 | 40 |
| `TopologyDependent` | 40 | 42 | 47 | 32 |
| `PredictivelyEquivalent` | 6 | 5 | 3 | 4 |
| `NoiseCorrelated` | 1 | 1 | 2 | 0 |
| `Resolved` | 23 | 19 | 13 | 8 |

Each column sums to its sample. All runs use one seed, so they carry no consensus state
and `OptimizationUnresolved` cannot occur; a `Resolved` run is one that the engine labels with a
consensus state in a single-seed run. Coverage is an answered-spectrum count. A spectrum is
unanswered when its training subset is structurally insufficient or its status is `Rejected`: in
set B the five unanswered spectra are the five `TrainSubsetInsufficient`, in set C the four
`TrainSubsetInsufficient`. `LibraryInsufficient` spectra can be answered with a `Qualified` status.

### How often a spectrum is `Resolved`

`scripts/campaigns_v03/state_analysis.py` reads the state the engine assigned to every stored
single-seed report (`paper/evidence/state_analysis.json`). The re-evaluation row covers sets A, B
and C, whose runs use a frequency split.

| dataset | runs | `Resolved` | `ParametersNotIdentifiable` | `TopologyDependent` | `LibraryInsufficient` | other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| measured development | 1 653 | 44 | 662 | 833 | 1 | 113 |
| BatteryDEV (no measurement noise) and generated corrosion set | 804 | 149 | 283 | 48 | 275 | 49 |
| synthetic development (`frozen500`) | 512 | 245 | 145 | 102 | 0 | 20 |
| held-out | 80 | 16 | 5 | 2 | 41 | 16 |
| additional measured banks | 636 | 99 | 298 | 119 | 51 | 69 |
| design 300 × 11 | 3 300 | 437 | 1 329 | 912 | 344 | 278 |
| re-evaluation sets A–C | 400 | 40 | 159 | 121 | 37 | 43 |

On the design sample, 231 of 300 spectra receive the same validity state in all 11 seeds.

On the held-out set `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly.

### Consensus axis on the critical 100 × 20 sample

The 20 seeds of each spectrum are aggregated offline (`eis aggregate-top5`,
`scripts/evaluation/aggregate_decisions.py`;
`paper/evidence/stability_100x20_full/decision_states.json`). `StableSelection`
requires a modal Top-1 frequency of at least 0.80, the same structural class of the
modal circuit in at least 80 % of the seeds and a mean Top-5 Jaccard overlap of at least
0.80; `NoConsensus` a modal Top-1 frequency below 0.50; `AmbiguousSelection` covers the
rest. The engine's own aggregate rule requires instead that every model of the
aggregated Top-5 share one structural class; here the aggregated Top-5 spans 2 to 15
classes per spectrum, so that rule is never met.

| validity state (20 seeds) | `StableSelection` | `AmbiguousSelection` | `NoConsensus` | total |
| --- | ---: | ---: | ---: | ---: |
| `ParametersNotIdentifiable` | 56 | 11 | 1 | 68 |
| `TopologyDependent` | 22 | 3 | 4 | 29 |
| `NoiseCorrelated` | 2 | 1 | 0 | 3 |
| passes every validity check | 0 | 0 | 0 | 0 |
| total | 80 | 15 | 5 | 100 |

Eighty-three spectra have a modal Top-1 frequency of at least 0.80; three of them do
not keep the structural class of the modal circuit or their Top-5 set (mean Jaccard below 0.80).

## S18. Equations and implementation anchors

**Quick mode.** The critical 20-seed campaign of the main text runs in the engine's quick mode: 1 024 starts per candidate, but a library budget of four base candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. Of its 100 spectra, 83 have a modal Top-1 frequency of at least 0.80, and three of them change their structural class or their Top-5 set across seeds.

**Profile-likelihood sides at a bound.** A side that would leave the parameter's box is evaluated at the box edge: a CPE exponent, whose box is [0.4, 1], fitted at 0.62 is tested at 0.40 and at 1. A side that the box clamps onto the fitted value, as for a parameter fitted at its bound, and a failed refit count as not determined.

Frequencies are in Hz and the angular frequency is $\omega = 2\pi f$; the
capacitive convention is $Z'' < 0$.

| element | impedance |
| --- | --- |
| resistance | $Z_R = R$ |
| capacitance | $Z_C = 1/(j\omega C)$ |
| inductance | $Z_L = j\omega L$ |
| CPE | $Z_{CPE} = 1/(Q(j\omega)^\alpha)$, $0 < \alpha \le 1$ |
| semi-infinite Warburg (W) | $Z_W = (1 - j)\,\sigma/\sqrt{\omega}$ |
| finite Warburg, open (Wo) | $Z_{Wo} = R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| finite Warburg, short (Ws) | $Z_{Ws} = R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ |
| Gerischer (G) | $Z_G = R/\sqrt{1 + j\omega\tau}$ |

The extended distributed elements are opt-in (`extended_diffusion`); with
$x = (j\omega\tau)^{\phi}$:

| element | impedance | special cases |
| --- | --- | --- |
| anomalous finite Warburg, reflective (Wog) | $Z = R\coth(x)/x$ | $\phi = 1/2$ is Wo; the blocking transmission line with a CPE interface of exponent $2\phi$ |
| anomalous finite Warburg, transmissive (Wsg) | $Z = R\tanh(x)/x$ | $\phi = 1/2$ is Ws |
| fractal Gerischer (Gf) | $Z = R/(1 + j\omega\tau)^{\alpha}$, $\alpha \le 0.95$ | $\alpha = 1/2$ is G; $\alpha = 1$ would be a parallel RC |
| finite-length Gerischer (Gs) | $Z = R/\left(s\tanh(\phi s)\right)$, $s = \sqrt{1 + j\omega\tau}$ | $\phi \to \infty$ is G |
| bounded spherical diffusion (Wsph) | $Z = R\tanh(y)/(y - \tanh y)$, $y = \sqrt{j\omega\tau}$ | low frequency: $C = \tau/(3R)$ in series with $R/5$ |

Every distributed element tends to $R/x$ far above its corner (a Warburg for
$\phi = 1/2$, a CPE of exponent $\phi$ otherwise); the transmissive ones tend
to a resistance and the reflective ones to a capacitance below it. The analytic
gradients are checked against central differences
(`crates/eis-core/tests/derivative.rs`) and the identities above are tests
(`crates/eis-core/tests/diffusion.rs`).

Series and parallel composition: $Z_{series} = \sum_i Z_i$ and
$Z_{parallel}^{-1} = \sum_i Z_i^{-1}$.

The fit minimises the weighted complex residual sum of squares. With the
production modulus weighting $w_i = 1/|Z_i^{obs}|$ this is Eq. (1) of the
main text,

$$
\mathrm{RSS} = \sum_{i=1}^{n} w_i^2 \left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2
= \sum_{i=1}^{n} \frac{\left| Z_i^{obs} - Z_i^{model}(\theta) \right|^2}{\left| Z_i^{obs} \right|^2} ,
$$

and the information criteria below use this weighted RSS. Unit weighting
($w_i = 1$) is available in the engine and used only in the weighting
sensitivity analysis (S10).

The relative RMSE reported for the held-out points is

$$
\mathrm{RMSE}_{rel} =
\sqrt{ \frac{1}{n} \sum_{i=1}^{n}
\frac{\left| Z_i^{obs} - Z_i^{pred} \right|^2}{\left| Z_i^{obs} \right|^2} } ,
$$

which normalises each point by its own magnitude
(`test_relative_rmse` in `crates/eis-pipeline/src/pipeline/split.rs`); it is not
$\sqrt{\sum|\Delta|^2/\sum|Z|^2}$.

Information criteria use the scalar observation count $n = 2N$ (two real
residuals per complex frequency) and the free parameter count $k$:

$$
\mathrm{AIC} = n \ln(\mathrm{RSS}/n) + 2k, \qquad
\mathrm{AIC}_c = \mathrm{AIC} + \frac{2k(k+1)}{n-k-1}, \qquad
\mathrm{BIC} = n \ln(\mathrm{RSS}/n) + k \ln n ,
$$

with $n-k-1 > 0$ required for AICc
(`crates/eis-fit/src/stats.rs`). The ranking uses the effective form
(`statistics_effective`): the likelihood term is scaled by the effective fraction $f$ of the
Lin-KK residuals,

$$
\mathrm{AIC}_c^{\mathrm{eff}} = f\,n \ln(\mathrm{RSS}/n) + 2k + \frac{2k(k+1)}{n-k-1}, \qquad
f = \max\!\left(\frac{1-\rho}{1+\rho},\; 0.2\right), \quad \rho = \cos\!\left(\pi \min(p, 1/2)\right),
$$

where $p$ is the fraction of sign changes of the Lin-KK residuals (`crates/eis-fit/src/kk/mod.rs`,
`EFFECTIVE_FRACTION_FLOOR`); $f = 1$ on a noise-free spectrum, whose RSS is floored at a relative
residual of $10^{-5}$ per observation (`NOISE_FREE_RANKING_FLOOR`). The small-sample correction
keeps the nominal $n$. This follows the QAICc form of Burnham and Anderson with variance-inflation
factor $\hat c = 1/f$, used here as an approximate correction for serial correlation rather than for
classical overdispersion; the thresholds 2 and 8 are declared policy values on this adjusted scale and
are not re-calibrated for the correction. The estimator follows from Sheppard's formula for a bivariate normal
pair [@sheppard1899]: for a stationary Gaussian AR(1) process with lag-one correlation $\rho$,
two consecutive residuals change sign with probability $p = 1/2 - \arcsin(\rho)/\pi$, so
$\rho = \cos(\pi p)$, and $(1-\rho)/(1+\rho)$ is the effective fraction of independent
observations of that process. The Lin-KK residuals are used because they do not depend on the
candidate, so one $\hat c$ serves every candidate. The drift regressor of Lin-KK is $t_k \hat Z_k$, with $t_k$ the sweep
position of point $k$; drift is detected when its F statistic exceeds 15 (`SWEEP_DRIFT_F`) and the
relative change exceeds 2.5 % (`SWEEP_DRIFT_FRACTION`). A spectrum is noise-free when its Lin-KK
residual is below $10^{-5}$, or when it has at least 20 points, a residual below
$6 \times 10^{-4}$ and a residual below 0.4 times that of the half-size ladder. Relative support inside the candidate set is
$\Delta_i = \mathrm{IC}_i - \mathrm{IC}_{min}$ and
$w_i = e^{-\Delta_i/2} / \sum_j e^{-\Delta_j/2}$; the weights are conditional on
the candidate set and are not the probability of a physical circuit.

Top-5 set agreement is the Jaccard index $J(A,B) = |A \cap B| / |A \cup B|$;
the seed-vote entropy is $H = -\sum_m p_m \ln p_m$ with
$H_{norm} = H/\ln M$, and the modal margin is $p_{(1)} - p_{(2)}$. Coverage is
report coverage: the number of spectra that receive a model set and a reason code (status not
`Rejected`, training subset sufficient) over all spectra; it is not single-topology coverage, the
rate of `Resolved`;
$\mathrm{TopKRecall} = N_{eligible}^{-1} \sum_i \mathbf{1}\{y_i \in
\mathcal{T}_{i,K}\}$ and $\mathrm{MRR} = N_{eligible}^{-1} \sum_i 1/\mathrm{rank}_i$
over eligible labelled spectra.

The raw AICc Top-5 prediction envelope is defined per held-out frequency by the minimum
and maximum of the real and of the imaginary predictions of the raw AICc Top-5 models; the
relative spread is the modulus of the two ranges, $\sqrt{\Delta Z'^2 + \Delta Z''^2}$, divided by
the modulus of the median prediction at the same frequency.
It is a disagreement envelope, not a probabilistic interval.

Profile likelihood for parameter $j$ is
$\mathrm{PL}_j(\theta_j) = \min_{\theta_{-j}} \mathrm{RSS}(\theta_j,
\theta_{-j})$, evaluated on the frozen grid and classified as open or closed
against the model RSS plus the configured threshold.

The DRT representation is
$Z(\omega) = R_\infty + \int \gamma(\ln\tau)/(1+j\omega\tau)\,d\ln\tau$ with
$R_p = \int \gamma(\ln\tau)\,d\ln\tau$; trust-region non-negative least squares (TR-NNLS) with L-curve regularisation is
used for candidate generation only. The external Wo/Ws mapping applied in the
comparator is $Y = \tau/R^2$ and $B = \tau$.

### Measurement quality, Lin-KK and training sufficiency

This is the full description that the main text (Methods) summarises.

Measurement quality is computed on the full ingested spectrum before any split, so that deliberately held-out frequencies are not mistaken for acquisition gaps, as a descriptive penalty score (points, span, density, duplicates, gaps, outliers, noise, continuity, drift, saturation and sign mix), not a probability. The Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model of Agarwal et al. [@agarwal1992], is also evaluated on the full spectrum. It decides consistency: a Wald–Wolfowitz runs test on the signs of its residuals separates structure from noise, and a residual above the pass limit whose signs look random ($z > -1.96$) is a conditional pass. When the violation is confined to one edge, the band that remains consistent (at least two-thirds of the points and two decades) is fitted. One extra regressor, $t_k \hat Z_k$, detects an impedance that changes linearly over the sweep (F > 15 and a change above 2.5 %). A Lin-KK residual below $10^{-5}$, or one that still falls with the ladder size below $6 \times 10^{-4}$, flags a spectrum without measurement noise.

Training sufficiency applies only when a held-out split is requested. It is computed on the training indices: a subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. A spectrum analysed without a split is fitted on all its points and cannot receive this state.

### Assumptions of the effective AICc

This completes the description of equation (2) of the main text.

The engine measures $p$, the fraction of sign changes, on the residuals of the Lin-KK fit, not of each candidate. The Lin-KK model is a flexible Kramers–Kronig-consistent description of the same spectrum and does not depend on the candidate, so one common factor is applied to every candidate, preserving comparability of the adjusted scores [@burnham2002]; a factor estimated from each candidate's own residuals would reward the circuits that fit worst. Negative correlation is not credited ($p$ is capped at 1/2), and $f$ is floored at 0.2, that is $\hat c \le 5$, because a variance-inflation factor much above about 4 points to a structural lack of fit rather than to correlated noise [@burnham2002]. A spectrum without measurement noise keeps $f = 1$, and a residual floor of $10^{-5}$ per observation is added to its RSS, so fits below that floor tie on likelihood and the parameter count decides. The common error variance is profiled out and adds the same constant to every candidate, so it does not change the order.

Two further approximations are declared. First, the residuals of the Lin-KK model are not pure measurement noise: its ladder of RC terms leaves a small oscillation of its own, so $p$ is a pragmatic proxy of the correlation, not a clean estimator. Second, $(1-\rho)/(1+\rho)$ is the effective sample fraction for estimating a mean under AR(1) errors; it is used here as a heuristic discount of the likelihood term, not as an exact effective size for a nonlinear fit.

The errors of the real and the imaginary part at one frequency are taken as independent, so each frequency contributes two observations; the Kramers–Kronig relations couple the expected values of the two parts, not their measurement errors, and independent errors of equal variance are the usual description of potentiostat noise [@orazem2008; @agarwal1992].

### Held-out spread and profile likelihood: further detail

The held-out spread $\Delta Z$ of equation (3) of the main text combines the spread of the real and of the imaginary parts. The split is an evaluation device; a report without a split is fitted on every point. The profile-likelihood threshold uses the nominal $2N$ observations rather than the effective number of the ranking, a deliberately permissive choice: the effective number would widen the interval and leave more parameters undetermined. Parasitic and electrochemical elements have the same veto; on the measured spectra of the sealed test, the inductance is never the only undetermined parameter.

## S19. Scope of the report

For compatibility with the released report schema, a single-seed run that passes all nine checks keeps the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which for one seed is not a consensus. In this paper, consensus states are assigned only to multiseed analyses, and a run that passes all validity checks is reported as `Resolved`.

The report offers no calibrated probabilistic interval, no universal abstention threshold and
no calibrated probability of a topology. The prediction output is the disagreement of the Top-5
on held-out frequencies (main text); abstention is decided per spectrum by the
validity cascade and carries a reason; the support set and its Akaike weights are descriptive and
conditional on the candidate set. The sealed test (S17) measures the precision of `Resolved`
only on synthetic spectra of known circuit.

How the answer moves with the engine's own choices is in Table S4: the start budget, the error
weighting, the DRT candidate source, the ranking rule and the parsimony window, all measured with
the released engine. The start budget has no adaptive rule, and the engine keeps the fixed budget
of 1 024 starts.

**Table S4. Sensitivity of the answer to the engine's own choices.** Each row changes one choice
and keeps the others at their released values. The samples differ between rows, so the rows are
not comparable with each other.

| choice | sample | change | effect |
| --- | --- | --- | --- |
| start budget | 50 spectra × 20 seeds | 512 / 128 / 32 starts instead of 1 024 | same Top-1 as with 1 024 starts in 93.5 % / 84.0 % / 77.0 % of 1 000 spectrum–seed pairs |
| error weighting | 30 spectra | unit instead of modulus weighting | same Top-1 in 14 of 30 |
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 equals the generating circuit in {{R-DRT-TOP1-DEFAULT}} → {{R-DRT-TOP1-NODRT}} |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc on shared candidates / AICc on the full pool / production | Top-1 equals the generating circuit in 28 / 117 / 99 / 129 |
| parsimony window | 1 310 labelled development spectra | strict rule off → on | canonical agreement {{R-PARSIMONY-CANONICAL-OFF}} → {{R-PARSIMONY-CANONICAL-ON}} |

Sources: `paper/evidence/seed_budget/summary.json`, `paper/evidence/robustness/weighting/`,
the DRT ablation (Figure S2), `paper/evidence/harmonized_150/aicc_rescore.json` and the
parsimony evidence of S10.

## S20. Candidate sources, neighbourhood search and nesting-consistent fitting

**Candidate sources.** The literature shapes always include a charge-transfer arc with a Warburg
or a Gerischer element, both in series (`R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-G1`) and in the
classical Randles arrangement with the diffusion element in the faradaic branch
(`R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`), and the two-arc circuit with a finite-length Warburg
tail, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`. When at least two of the lowest-frequency fifth of the
points are inductive (above 1 % of the largest capacitive $|Z''|$), two adsorption-loop circuits
are added. An optional machine-learning proposal can add candidates but never remove them.

**Neighbourhood search.** After the library is fitted, a neighbourhood search fits the circuits one edit away from the three best distinct models and from the best model carrying a diffusion element. An edit replaces an element by its in-band limit or by a physically related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` to `CPE`), removes an element, a branch or a whole arc, or adds a series inductance or a Warburg tail. Every neighbour is warm-started from its parent's optimum, with 256 random starts beside the warm start instead of 1 024. A reduction is proposed only when, with the replaced element matched to the parent inside the band, it reproduces the parent within twice the parent's relative RMSE at every frequency. A neighbour must beat its parent by Akaike evidence (ΔAICc ≥ 2), and one that adds a diffusion element must beat it by more than the parsimony window. At the end of the search, a neighbour is kept only if it also beats the best library model by ΔAICc ≥ 2. The search therefore changes the answer only when it finds evidence beyond the library, never inside its tie.

**Nesting-consistent fitting.** A circuit B contains a circuit A when one edit (removing an element or a whole arc and merging the series resistances left behind) turns B into A. At the global optimum B then fits at least as well as A, and the weighted RSS of equation (1) of the main text of two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant. A violation proves that the multistart missed B's optimum. After the library pass, every model is refitted one nesting level at a time, starting from the **embedding** of its best submodel (A's optimum on the shared elements, and the removed element at its null) and from three branches of it (the removed element at three magnitudes of its range). The refit uses local refinement only, without random starts. Inverted models are repaired the same way until no fit improves, and a new fit is kept only if its RSS is lower. Because the data-derived parameter ranges depend on the circuit's structure, the embedding widens B's ranges to contain A's optimum and searches the removed element's null beyond its range. The library's own ranges and random starts are unchanged. Two fits equal within $10^{-6}$ relative (plus $10^{-16}$ per point) count as equal, and every surviving inversion is reported as a warning, so the invariant can be audited.

## S21. Physical circuits of known topology

**Protocol and seal.** The protocol (`paper/protocols/test-5/PROTOCOL.md`) fixed the populations, the
run configuration, the gates P1–P4, the secondary endpoints and the analysis code
(`scripts/test5/physical.py`) before any engine run on these spectra. The source files, the imported
banks (`datasets/banks/dummy-randles-miranda`, `dummy-beaunier-lentka`, `dummy-diode-lentka`), the
importer (`scripts/test5/import_sources.py`) and the engine binary were then bound by their SHA-256 in
a separate pushed commit (`paper/manifests/test-5-manifest.json`), and the test was opened once
(`paper/manifests/test-5-opened.json`). The engine is the released binary; it cannot have been tuned on
these spectra. Before the freeze, the D1 files were opened only for format checks and summary values.

**Populations.** D1: eight potentiostat exports of a Randles dummy cell, `R0-p(R1,C1)`, nominal
R0 = 100 Ω, R1 = 1 kΩ, C1 = 1 µF, 60 points from 100 kHz to 0.1 Hz (Zenodo 10.5281/zenodo.22178264,
CC BY 4.0). The spectrum names are the file names of the source archive (`r-1kohm`, `r-3kohm`,
`r-10kohm`, `r-47kohm`, with or without `c-1microfarad`, and `sin-protoboard`, "without breadboard").
The source record does not document what the resistance in the name denotes, the instrument or the
tolerance of the components. It is not R1: the fitted R1 is within 1.3 % of 1 kΩ and the main
relaxation lies at 159 to 163 Hz in all eight exports, so one nominal network was assumed for all, and
the label is taken as a setting or component outside the measured network. D2: the Beaunier coating model `p(C1,R1-p(R2,C2))` (after Beaunier et al. [@beaunier1976]; the name is corrected in brackets in the titles of the analyser datasets), measured by a square-pulse method
(Cc = 314.6 pF, Rp = 9.935 GΩ, Cdl = 2.22 nF, Rct = 4.969 GΩ; 50 points, 1 mHz to 992 Hz; CC BY) and by
a high-impedance analyser with two- and three-wire probes (41 points, 1 mHz to 100 kHz; no component
values published; CC BY-NC). D3: R0 = 1 kΩ in series with C1 = 999.1 nF shunted by a 1N4148 diode at
0 V, measured between the reference terminals; the diode is taken as its dynamic resistance in parallel
with a junction capacitance that merges with C1 (22 points, 10 mHz to 100 kHz; CC BY-NC).

**Deviations** (`paper/protocols/test-5/DEVIATIONS.md`, both recorded before the opening). For D3 the
repeated readings at each frequency are averaged as complex numbers, the two frequencies outside the
documented range are left out, and the impedance is taken from the modulus and phase columns because
the log's real-part column has the opposite sign; D3 enters no gate. The licences of D2 and D3 are
recorded with each bank.

**Gates** (released engine, primary run with seed 42; D1 and D2, 11 spectra):

| gate | criterion | result |
| --- | --- | --- |
| P1 | Top-1 has the constructed canonical topology in ≥ 75 % | {{R-T5-P1}}, fail |
| P2 | constructed topology in the raw Top-5 of every spectrum | {{R-T5-P2}}, fail |
| P3 | no `Resolved` verdict on a wrong network | {{R-T5-P3}}, pass |
| P4 | no noise-free flag on a physical measurement | 0/11, pass |

**Per spectrum.** The fourth column is the rank of the constructed topology in the stored ranking of the
primary run and its ΔAICc behind the selection; for D2 the response-equivalent Voigt form
`R0-p(R1,C1)-p(R2,C2)` is searched instead (canonical form `p(C,R)-p(C,R)`), and it is not ranked for
the two analyser spectra. The fifth column is the post-hoc reading: the element of the selection
closest to each nominal value (a resistance, or a capacitance or CPE with $n \ge 0.98$) and its relative
error. The last column is canonical Top-1 stability across the 11 seeds.

| population | spectrum | Top-1 | validity state | built topology: rank, ΔAICc | built elements in the Top-1 | stable in 11 seeds |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm` | `R0-p(R1,CPE1)-p(R2,C2)` | `parameters_not_identifiable` | 22 / 25, +75.8 | R0 -0.2 %, R1 -1.2 %, C1 -0.6 % | yes |
| D1 | `r-10kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` | 22 / 25, +269.8 | R0 -18.4 %, R1 -1.3 %, C1 -1.0 % | no |
| D1 | `r-1kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 23 / 26, +193.7 | R0 +0.5 %, R1 -1.4 %, C1 -1.0 % | no |
| D1 | `r-1kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 19 / 22, +69.1 | R0 +0.5 %, R1 -2.3 %, C1 -0.9 % | yes |
| D1 | `r-3kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 22 / 25, +175.2 | R0 +0.6 %, R1 -1.3 %, C1 -1.1 % | yes |
| D1 | `r-3kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 23 / 26, +203.0 | R0 +0.6 %, R1 -1.3 %, C1 -1.0 % | no |
| D1 | `r-47kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | 21 / 26, +71.0 | R0 -7.6 %, R1 -1.2 %, C1 +0.0 % | no |
| D1 | `sin-protoboard` | `R0-L0-p(R1,CPE1)` | `parameters_not_identifiable` | 26 / 30, +48.5 | R0 +0.7 %, R1 -1.1 %, C1 -0.9 % | yes |
| D2 | `hiadac-2-wire` | `R0-p(R1,CPE1)-p(R2,CPE2)` | `predictively_equivalent` | — | — | yes |
| D2 | `hiadac-3-wire` | `R0-p(R1,CPE1)-p(R2,C2)` | `parameters_not_identifiable` | — | — | yes |
| D2 | `pulse-excitation` | none | `data_invalid` | 3 / 29, +0.8 | — | yes |
| D3 | `diode-0v` | `R0-L0-p(R1,C1)` | `predictively_equivalent` | 9 / 34, +9.7 | R0 +0.3 %, C1 -0.7 % | yes |

**Stage by stage** (`scripts/test5/stages.py`, `paper/evidence/test-5/stages.json`; written after the
opening, read from the stored reports, not an endpoint). For each primary run: whether quality control
keeps the spectrum, the Lin-KK status and relative residual, the DRT peaks, whether the built network
(for D2 also its Voigt and ladder forms with ideal capacitors) was fitted, its rank among the ranked
models, its relative RMSE over the Lin-KK residual, the root-mean-square relative residual of its fit
below 1 Hz and above 1 kHz, and the validity state.

| population | spectrum | QC usable | Lin-KK | DRT peaks (Hz) | built network fitted | built rank | built RMSE / Lin-KK | built residual < 1 Hz / > 1 kHz | validity state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm` | yes | pass, $5.1 \times 10^{-4}$ | 163 | yes | 22 / 25 | 4.1 | $7.6 \times 10^{-4}$ / $3.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-10kohm---c-1microfarad` | yes | pass, $5.3 \times 10^{-4}$ | 163 | yes | 22 / 25 | 4.0 | $7.5 \times 10^{-4}$ / $3.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-1kohm` | yes | pass, $2.6 \times 10^{-4}$ | 1796, 159 | yes | 23 / 26 | 6.9 | $7.9 \times 10^{-4}$ / $2.3 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-1kohm---c-1microfarad` | yes | pass, $2.3 \times 10^{-4}$ | 1799, 159 | yes | 19 / 22 | 7.4 | $6.6 \times 10^{-4}$ / $2.3 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-3kohm` | yes | pass, $3.1 \times 10^{-4}$ | 163 | yes | 22 / 25 | 5.3 | $8.2 \times 10^{-4}$ / $2.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-3kohm---c-1microfarad` | yes | pass, $2.5 \times 10^{-4}$ | 1801, 159 | yes | 23 / 26 | 6.6 | $8.1 \times 10^{-4}$ / $2.0 \times 10^{-3}$ | `parameters_not_identifiable` |
| D1 | `r-47kohm` | yes | pass, $2.8 \times 10^{-3}$ | 162 | yes | 21 / 26 | 2.5 | $9.0 \times 10^{-4}$ / $1.2 \times 10^{-2}$ | `parameters_not_identifiable` |
| D1 | `sin-protoboard` | yes | pass, $9.9 \times 10^{-4}$ | 162 | yes | 26 / 30 | 2.0 | $7.1 \times 10^{-4}$ / $1.8 \times 10^{-3}$ | `parameters_not_identifiable` |
| D2 | `hiadac-2-wire` | yes | pass, $5.8 \times 10^{-3}$ | none | no | — | — | — | `predictively_equivalent` |
| D2 | `hiadac-3-wire` | yes | pass, $1.1 \times 10^{-3}$ | none | no | — | — | — | `parameters_not_identifiable` |
| D2 | `pulse-excitation` | no | conditional pass, $1.3 \times 10^{-1}$ | 0.023 | yes | 3 / 29 | 1.5 | — | `data_invalid` |
| D3 | `diode-0v` | yes | pass, $6.6 \times 10^{-3}$ | 0.046 | yes | 9 / 34 | 2.9 | $1.3 \times 10^{-2}$ / $3.0 \times 10^{-2}$ | `predictively_equivalent` |

On D1 every check before the ranking passes and the built network is always fitted; it loses in the
ranking, with a systematic residual that is largest above 1 kHz. On the two analyser spectra the DRT
resolves no peak and the ideal two-arc network is never fitted, in either of its equivalent forms. The
pulse measurement fails quality control. The misfit of the built network on the D1 spectra whose Lin-KK
residual is below $10^{-3}$ (residuals {{R-T5-D1-KK}}; built-network residual {{R-T5-D1-RESID-LF}} below 1 Hz and
{{R-T5-D1-RESID-HF}} above 1 kHz; relative RMSE {{R-T5-D1-BUILT-RMSE}}) is below the tightest impedance-accuracy contour that
instrument makers publish (0.3 % in magnitude, 0.3° in phase [@biologic2019an54]) and {{R-T5-D1-BUILT-OVER-KK}} times the
Lin-KK residual.

**Post-hoc reading** (`scripts/test5/posthoc.py`, `paper/evidence/test-5/posthoc.json`; written after
the opening, not an endpoint). In {{R-T5-D1-ELEMENTS}} D1 runs all three built elements are in the
selection within 5 % (resistors) and 20 % (capacitors); in the other two, the series resistance is 7.6 %
and 18.4 % low, where the selection adds an inductance of 5.5 to 5.6 µH and splits part of the series
resistance into a further arc. The additions are a series inductance of 0.24 to 5.6 µH (7 of 8 runs) and
one or two small arcs of 0.4 to 19 Ω (7 of 8), some with a CPE exponent above 1 (at most 1.005). The box of a CPE exponent is [0.4, 1] in the library pass, but the nesting refit (S20) widens the box of any shared parameter whose embedded value sits on its edge, exponents included, so a refitted exponent can leave the physical range. This is a defect of the released engine, kept because the engine is frozen; an exponent above 1 has no physical reading and such a fit should be read as an ideal capacitor. The built network alone
fits with a relative RMSE of $1.6 \times 10^{-3}$ to $7.0 \times 10^{-3}$, 1.4 to 5.1 times that of the
selection. On the analyser, the D2 selections are two RC pairs (CPE exponents 0.986 to 1.005) with resistances
3.5–3.7 GΩ and 11.2 GΩ, summing to 14.7–14.9 GΩ, and a series resistance of 340 to 480 Ω; the pulse
measurement passes Lin-KK only conditionally and is `DataInvalid`. The protocol's canonical match counts
both a parasitic element and a response-equivalent form as a miss; the post-hoc reading shows that the
misses are of these two kinds, and it does not change the outcome of the gates.

**Exploratory instrument-accuracy mode** (`scripts/test5/accuracy_mode.py`,
`paper/evidence/accuracy-mode/summary.json`, `precondition.json` and `figure_d1.json`; an optional mode of
the engine, not part of the protocol and not used anywhere else in the paper). It combines
the accuracy-aware selection rule and the ideal-network reserve candidate. Ties between submodels of equal size go to fewer
non-ideal elements, then to the lower AICc; the validity cascade takes the selected submodel as its
primary model, with the models that fit within $a$ and have no more parameters as its support set. The mode is off in the default engine; the code that implements it
leaves the default reports byte-identical (checked on the 52 spectra of the dummy cells and the synthetic
bank below and on 150 measured spectra). It was specified with the D1 and D2 spectra in view, so the
values below are a re-evaluation that generates a hypothesis, not a prospective test. The same 12 spectra were run with the run configuration of the
protocol, the same 11 seeds and `--instrument-accuracy` (declared relative accuracy floor 0.003, an assumed generic
value, not the accuracy of the instruments that made these measurements; the rule applies when the
Lin-KK residual is at most 0.00075). Columns: whether the rule applied in the primary run, the Top-1
and validity state, whether the Top-1 is the built network up to a response-equivalent form, a series
lead inductance and a CPE read as a capacitor, the error of each built element in that Top-1, canonical
Top-1 stability in 11 seeds, and the default engine's Top-1 (table above).

| population | spectrum | rule applied | Top-1 (mode) | validity state | built network (equivalence, leads, loss) | built elements | stable in 11 seeds | Top-1 (default) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | `r-10kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.8 %, R1 -1.3 %, C1 -2.4 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` |
| D1 | `r-10kohm` | yes | `R0-p(R1,C1)` | `noise_correlated` | yes | R0 +0.8 %, R1 -1.3 %, C1 -2.4 % | yes | `R0-p(R1,CPE1)-p(R2,C2)` |
| D1 | `r-1kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `noise_correlated` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-1kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-3kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-3kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 -1.3 %, C1 -2.3 % | yes | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `r-47kohm` | no | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | no | — | no | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` |
| D1 | `sin-protoboard` | no | `R0-p(R1,C1)-p(R2,C2)` | `parameters_not_identifiable` | no | — | yes | `R0-L0-p(R1,CPE1)` |
| D2 | `pulse-excitation` | no | none | `data_invalid` | no | — | yes | none |
| D2 | `hiadac-2-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | `predictively_equivalent` | yes | — | yes | `R0-p(R1,CPE1)-p(R2,CPE2)` |
| D2 | `hiadac-3-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | `parameters_not_identifiable` | yes | — | yes | `R0-p(R1,CPE1)-p(R2,C2)` |
| D3 | `diode-0v` | no | `R0-L0-p(R1,C1)` | `predictively_equivalent` | yes | — | yes | `R0-L0-p(R1,C1)` |

On D1 and D2, the built network up to these equivalences is the Top-1 of {{R-ACC-PHYS-CLASS}} spectra
with the mode and {{R-ACC-PHYS-CLASS-DEFAULT}} without; the protocol's gates would read P1
{{R-ACC-PHYS-TOP1}}, P2 {{R-ACC-PHYS-TOP5}}, P3 {{R-ACC-PHYS-FALSE}} wrong `Resolved` runs and P4 0/11.
The rule applies to the six D1 spectra whose Lin-KK residual is $2.3 \times 10^{-4}$ to
$5.3 \times 10^{-4}$; at $9.9 \times 10^{-4}$ (breadboard) and $2.8 \times 10^{-3}$ (47 kΩ range) it does not.
The two analyser spectra are selected in the Voigt form because the mode reserves a slot for the ideal
two-arc network, not because of the rule; the breadboard spectrum gains an ideal arc for the same reason.

**Synthetic instrument-like bank** (`scripts/fastsuite/physical_synth.py`, seed 20261109, ten networks of
each of `R0-p(R1,C1)`, `R0-p(R1,C1)-p(R2,C2)`, `R0-p(C1,R1-p(R2,C2))` and `R0-p(R1,C1)-C2`, with element
equations written independently of the engine). Each network is seen through a modelled instrument: a
series lead inductance of 0.05 to 2 µH, a dielectric loss of every capacitor (a CPE with
$0.995 \le n \le 1$ and the same admittance magnitude at the corner frequency), a gain error up to
$10^{-3}$ and a single-pole phase lag at 5 to 50 MHz, and proportional Gaussian noise of $10^{-4}$ to
$5 \times 10^{-4}$ of $|Z|$. One run per spectrum (seed 42, full mode, no split).

| endpoint (40 spectra) | default engine | instrument-accuracy mode |
| --- | --- | --- |
| Top-1 is the built network up to equivalence, leads and loss | {{R-ACC-PS-DEFAULT}} | {{R-ACC-PS-MODE}} |
| Top-1 equals the canonical built topology | 0/40 | {{R-ACC-PS-STRICT-MODE}} |
| `Resolved` with a Top-1 other than the schematic (equivalence and leads accepted) | {{R-ACC-PS-FALSE-DEFAULT}} | {{R-ACC-PS-FALSE-MODE}} |
| the same, a CPE also read as a capacitor | 2/40 | {{R-ACC-PS-FALSE-CLASS-MODE}} |

The class match is gained on {{R-ACC-PS-GAINED}} spectra and lost on {{R-ACC-PS-LOST}} (exact one-sided
McNemar $p = 3 \times 10^{-8}$).

**Fits of Figure 5** (`paper/evidence/accuracy-mode/figure_d1.json`, D1 `r-1kohm`, seed 42; SI units: Ω, F,
H; a CPE is $Z = 1/(Q (j\omega)^n)$). The JSON file also holds the model impedance and the relative
residual at every measured frequency, so the curves of the figure can be redrawn without the engine.

| fit | circuit | parameters | relative RMSE |
| --- | --- | --- | --- |
| default Top-1 | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | L0 = $6.828 \times 10^{-7}$; R0 = 100.5; R1 = 1.24; CPE1.Q = 0.0005534; CPE1.n = 0.8482; R2 = 986.3; CPE2.Q = $9.897 \times 10^{-7}$; CPE2.n = 0.9988 | $3.956 \times 10^{-4}$ |
| built network, default run | `R0-p(R1,C1)` | R0 = 100.7; R1 = 986.9; C1 = $9.767 \times 10^{-7}$ | $1.763 \times 10^{-3}$ |
| mode Top-1 | `R0-p(R1,C1)` | R0 = 100.7; R1 = 986.9; C1 = $9.767 \times 10^{-7}$ | $1.763 \times 10^{-3}$ |

**The two interventions** (`--accuracy-parts rule` and `--accuracy-parts reserve`, same runs otherwise).
Physical columns: D1 and D2, 11 seeds, primary run; "equivalent" accepts a response-equivalent form and a
series lead inductance with ideal capacitors, "class" also reads a CPE as a capacitor. The synthetic bank
is scored at the class level; the battery columns are the applications of the rule and those that removed
an arc on the clean battery sample below.

| arm | equivalent | class | canonical (P1) | `Resolved` | synthetic bank, class | battery: rule applied | battery: arc removed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| default engine | 0/11 | 3/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| selection rule only | 6/11 | 9/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |
| reserve candidate only | 2/11 | 2/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| both (the mode) | 8/11 | 8/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |

The selection rule accounts for the D1 spectra and for every change on the synthetic bank and the battery
spectra; the reserve candidate accounts for the two analyser spectra at the equivalent level. At the class
level the reserve candidate alone gives {{R-ACC-ABL-RESERVE-CLASS}}, adds nothing to the rule and costs the
breadboard spectrum, to which it adds an ideal arc. With both, the canonical Top-1 is stable in all 11 seeds
for {{R-ACC-PHYS-STABLE}} spectra.

**Declared accuracy floor** (primary runs, seed 42, of the 12 dummy-cell spectra, D3 included, and the 40
spectra of the synthetic bank, the mode at four floors; the fourth column of each set counts `Resolved`
runs whose Top-1 is not the nominal network at the class level).

| floor $a$ | dummy: canonical | dummy: class | dummy: wrong `Resolved` | bank: canonical | bank: class | bank: wrong `Resolved` |
| --- | --- | --- | --- | --- | --- | --- |
| 0.001 | 0/12 | 4/12 | 0 | 4/40 | 28/40 | 2 |
| 0.003 | 6/12 | 9/12 | 0 | 15/40 | 39/40 | 1 |
| 0.005 | 7/12 | 10/12 | 0 | 21/40 | 40/40 | 0 |
| 0.01 | 7/12 | 10/12 | 0 | 27/40 | 39/40 | 1 |

A floor of 0.001 leaves most of the dummy-cell structure to the information criterion; floors of 0.005 and
0.01 recover the nominal network on one more dummy-cell spectrum and on more of the synthetic bank; their
effect on real cells was not measured. The floor was not tuned on these values: 0.003 is the declared generic
value.

**Sealed-test sets with the mode** (`scripts/fastsuite/replay_test4.py` with the 11 seeds of the sealed
test, scored with the sealed test's endpoint code and paired against the stored outputs of the default
engine).

| endpoint | default engine | instrument-accuracy mode |
| --- | --- | --- |
| E1, Top-1 recovery on S | 156/200 | {{R-ACC-T4-E1}} |
| raw Top-5 recovery on S | 184/200 | 184/200 |
| E2, stable selections (11 seeds) | {{R-ACC-T4-E2-DEFAULT}} | {{R-ACC-T4-E2}} (2 gained, 0 lost) |
| E3, correct `Resolved` on S | 59/65 | {{R-ACC-T4-E3}} |
| M, answered / median held-out RMSE | 146/150 / $5.66 \times 10^{-3}$ | 146/150 / $5.66 \times 10^{-3}$ |
| U, answered / median held-out RMSE | 114/150 / $6.11 \times 10^{-3}$ | 114/150 / $6.11 \times 10^{-3}$ |
| U, `Resolved` | {{R-ACC-T4-U-RESOLVED-DEFAULT}} | {{R-ACC-T4-U-RESOLVED}} |

**Clean battery spectra.** The precondition of the rule holds for {{R-ACC-CAMPAIGN}} stored runs of the
default engine in the paper's campaigns (`precondition.json`, per tree). From the stored bank runs whose
Lin-KK residual is at most 0.00075, 80 spectra were drawn (seed 7): 30 `batterydev500`, 15 `mustafa-lfp`,
10 `galeotti-lipo`, 10 `batterydev-all`, 10 `buchicchio` and 5 `single-dispersion`. Each was run once with
the default engine and once with the mode, with the held-out split of the paper's single runs. The rule
applied to {{R-ACC-BATT-APPLIED}} (10 `galeotti-lipo`, 8 `buchicchio`, 4 `single-dispersion`, 3
`mustafa-lfp`). Label agreement was
{{R-ACC-BATT-LABEL-DEFAULT}} and {{R-ACC-BATT-LABEL}}, answered spectra 69 and 69, `Resolved`
{{R-ACC-BATT-RESOLVED-DEFAULT}} and {{R-ACC-BATT-RESOLVED-MODE}}. {{R-ACC-BATT-FEWER-ARCS}} applications
removed an arc (6 `galeotti-lipo`, 3 `single-dispersion`, 2 `mustafa-lfp`); for example, two ZARC arcs of
a lithium-polymer cell become one. Where the rule applied, the held-out relative RMSE had a median of
{{R-ACC-BATT-RMSE}} and a maximum of {{R-ACC-BATT-RMSE-MAX}}, above the accuracy in 3 of 17 spectra with a
held-out subset.

### The instrument-accuracy mode and its exploratory results

This is the full text that the main text (Methods; Results, physical circuits) summarises.

**Definition.** Equation (2) judges a model against the measurement noise only; it has no term for the accuracy of the measurement. An optional, exploratory mode (`--instrument-accuracy`) adds one; it is off by default, its prospective test on laboratory dummy cells did not support it, every result outside the physical-circuit analysis and this section is from the default engine, and the mode's code leaves the default reports byte-identical. It uses a **declared relative accuracy floor** $a$, by default 0.003 of $|Z|$: an assumed generic floor of the order of the tightest contours that instrument makers publish [@biologic2019an54], neither a vendor contour, which varies with frequency, impedance and current range, nor the accuracy of the experiment; a deployed version would take $a(f, |Z|, \text{range})$. The mode combines two interventions. The **accuracy-aware selection rule** applies to a measured spectrum that passes Lin-KK with a relative residual of at most $a/4$: among the submodels of the AICc winner (the reductions and CPE-to-capacitor specialisations that keep its series resistance), the one with the fewest parameters whose relative RMSE is at most $a$ becomes the primary model; the raw Top-5 is kept and the replaced winner is named in a warning. The **ideal-network reserve candidate** keeps a slot for the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)`, which the DRT does not always resolve. Structure that changes the impedance by less than $a$ is then not attributed to the cell, whether it comes from the measurement chain or from the cell itself.

**The built network under the default engine.** On the seven D1 spectra whose Lin-KK residual is below $10^{-3}$, the built network fits with a relative RMSE of {{R-T5-D1-BUILT-RMSE}}, {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, and its residual is systematic and largest above 1 kHz ({{R-T5-D1-RESID-HF}}; Figure 5B of the main text). The built network alone ranks far behind the selection. On the two high-impedance analyser spectra of D2 the ideal two-arc network enters the pool in neither of its response-equivalent forms, only in CPE versions.

**Exploratory re-evaluation.** The mode was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. With the protocol's configuration and seeds, its selection rule applies to {{R-ACC-PHYS-RULE}} spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within {{R-ACC-PHYS-ELEMENT-ERR}} of their nominal values. With ideal capacitors, and a response-equivalent form and a lead inductance accepted, the nominal network is the Top-1 for {{R-ACC-PHYS-EQUIV-DEFAULT}} spectra of D1 and D2 by default, {{R-ACC-ABL-RULE-EQUIV}} with the accuracy-aware selection rule alone (the D1 spectra), {{R-ACC-ABL-RESERVE-EQUIV}} with the ideal-network reserve candidate alone (the two analyser spectra) and {{R-ACC-PHYS-EQUIV}} with both. Accepting a capacitor's loss as well, it is the Top-1 for {{R-ACC-PHYS-CLASS}} with both against {{R-ACC-PHYS-CLASS-DEFAULT}} by default, and for {{R-ACC-ABL-RULE-CLASS}} with the rule alone, because the reserve candidate gives the breadboard spectrum an extra ideal arc. Under the frozen canonical gates, P1 and P2 would still fail ({{R-ACC-PHYS-TOP1}} and {{R-ACC-PHYS-TOP5}}), with {{R-ACC-PHYS-RESOLVED}} `Resolved` runs, {{R-ACC-PHYS-FALSE}} of them on a wrong network. The re-evaluation with an instrument-accuracy-aware policy indicates that the error model is an important contributor to the departure. On the analyser spectra, the reserved ideal two-arc candidate also shows that candidate availability contributes. On a synthetic dataset of 40 instrument-like networks, a regime that the paper's synthetic draws never reach, the nominal network is the Top-1 for {{R-ACC-PS-MODE}} with the policy and {{R-ACC-PS-DEFAULT}} without it. On the same dataset, `Resolved` was issued with a Top-1 that is not the canonical built topology on {{R-ACC-PS-FALSE-DEFAULT}} spectra by default and on {{R-ACC-PS-FALSE-MODE}} with the policy ({{R-ACC-PS-FALSE-CLASS-MODE}} when a CPE in place of a capacitor is accepted): on precise spectra of ideal networks the verdict certifies over-parameterised relatives of the built circuit. Finally, the registered numerical endpoints of the sealed test were not degraded when its sets were replayed with the policy.

**Cost on real cells.** The policy has a cost on clean measurements of real cells, which is why it is off by default. Its precondition holds for {{R-ACC-CAMPAIGN}} stored runs of the paper's campaigns. On 80 clean battery spectra the rule applied to {{R-ACC-BATT-APPLIED}}, removed an arc in {{R-ACC-BATT-FEWER-ARCS}} of these applications, and left a held-out relative RMSE of up to {{R-ACC-BATT-RMSE-MAX}}: a process of the cell whose contribution is smaller than the accuracy floor cannot be told from the instrument's.

### The laboratory dummy-cell test (sealed)

Protocol `paper/protocols/test-6/PROTOCOL.md`; freeze, binding and opening are
separate pushed commits (`paper/manifests/test-6-manifest.json`,
`test-6-opened.json`); analysis `scripts/test6/lab.py`, counts
`scripts/test6/summary.py`, evidence `paper/evidence/test-6/`. The 18 spectra
were measured on 5 May 2026 with the laboratory potentiostat and imported from
its `.teq4Z` exports (frequency, |Z|, phase) without re-gridding
(`scripts/test6/import_teq4z.py`). The nominal component values were not
recorded, so no element value is compared with a nominal one. The protocol's
candidate is the instrument-accuracy mode; the released engine, the paper's
engine, is its comparator. Gates on the ten in-library networks (L1–L3), with
the effective-network match of S21 (response-equivalent form, series lead
inductance and every CPE read as a capacitor accepted): Q1 Top-1 match ≥ 75 %,
Q2 constructed network in the raw Top-5 ≥ 90 %, Q3 no `Resolved` on a wrong
network (L1–L5), Q4 no noise-free flag.

| endpoint | released engine | accuracy mode | gate |
| --- | --- | --- | --- |
| Q1 Top-1 is the effective network | {{R-T6-CLASS}} | {{R-T6-ACC-CLASS}} | ≥ 75 % (both fail) |
| Q2 constructed network in the raw Top-5 | {{R-T6-TOP5}} | {{R-T6-ACC-TOP5}} | ≥ 90 % (released fails, mode passes) |
| Q3 `Resolved` on a wrong network | {{R-T6-FALSE}} | {{R-T6-ACC-FALSE}} | none (released passes, mode fails) |
| Q4 noise-free flag | 0/18 | 0/18 | none (both pass) |
| Top-1 is the exact schematic (no gate) | {{R-T6-CANON}} | {{R-T6-ACC-CANON}} | — |

Q1 is paired: each engine is right on one spectrum where the other is not
(exact McNemar $p$ = 1). The accuracy rule applied to two spectra. Its wrong
`Resolved` is `p(r1,c1)`, whose measured impedance is flat at about 23 Ω from
1 Hz to 100 kHz: the arc of the parallel RC lies above the band, and the rule
reduced the selection to `R0-L0`. The released engine selected
`R0-L0-p(R1,CPE1)` there and did not certify it. Per spectrum, primary run
(seed 42; "match" = effective-network match):

| population | spectrum | constructed | released engine: Top-1 | state | accuracy mode: Top-1 | state |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | `r1-c1` | `R0-C1` | `R0-CPE1` (match) | `parameters_not_identifiable` | `R0-CPE1` (match) | `parameters_not_identifiable` |
| L1 | `r1-c2` | `R0-C1` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-Wo1` | `parameters_not_identifiable` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-Wo1` | `parameters_not_identifiable` |
| L1 | `r1-c3` | `R0-C1` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-W1` | `parameters_not_identifiable` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-W1` | `parameters_not_identifiable` |
| L1 | `r1-c4` | `R0-C1` | `L0-R0-CPE1` (match) | `topology_dependent` | `L0-R0-CPE1` (match) | `topology_dependent` |
| L2 | `p_r1_c1` | `p(R1,C1)` | `R0-L0-p(R1,CPE1)` (match) | `parameters_not_identifiable` | `R0-L0` | `stable_selection` |
| L2 | `p_r1_c2` | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | `parameters_not_identifiable` | `R0-p(R1,C1)` (match) | `stable_selection` |
| L2 | `p_r1_c3` | `p(R1,C1)` | `R0-L0-p(R1,C1)-p(R2,C2)` | `topology_dependent` | `R0-L0-p(R1,C1)-p(R2,C2)` | `topology_dependent` |
| L2 | `p_r1_c4` | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` |
| L3 | `p_r3.3k_c0.1uF_-p_3.3k_c1uF_-r330` | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` (match) | `parameters_not_identifiable` | `R0-p(R1,C1)-p(R2,C2)` (match) | `parameters_not_identifiable` |
| L3 | `r3-p_r5_c4_-p_r2_c3` | `R0-p(R1,C1)-p(R2,C2)` | `R0-L0-p(R1,CPE1)` | `parameters_not_identifiable` | `R0-L0-p(R1,CPE1)` | `parameters_not_identifiable` |
| L4 | `r1-p_c4_l1` | `R0-p(C1,L1)` | `R0-p(R1,C1)` | `parameters_not_identifiable` | `R0-p(R1,C1)` | `parameters_not_identifiable` |
| L4 | `r1-p_c4_l4` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-W1)` | `parameters_not_identifiable` | `R0-p(CPE1,R1-W1)` | `parameters_not_identifiable` |
| L4 | `r1-p_c4_l4_1kHz_-_500KHz` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-p(R2,L1))` | `parameters_not_identifiable` | `R0-p(CPE1,R1-p(R2,L1))` | `parameters_not_identifiable` |
| L4 | `r1-p_c4_l4_5kHz_-_100KHz_100pts` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-p(R2,L1))` | `topology_dependent` | `R0-p(CPE1,R1-p(R2,L1))` | `topology_dependent` |
| L5 | `r1-p_L3_C4_-p_c3_r5` | `R0-p(C1,L1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | `parameters_not_identifiable` | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | `parameters_not_identifiable` |
| L5 | `r1-p_L3_C4_-p_c3_r5_250KHza5000` | `R0-p(C1,L1)-p(R2,C2)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | `parameters_not_identifiable` |
| L5 | `r1-p_L3_C4_-p_c3_r5_500KHz` | `R0-p(C1,L1)-p(R2,C2)` | `R0-L0-p(R1,C1)-p(R2,C2)-p(R3,C3)` | `parameters_not_identifiable` | `R0-L0-p(R1,C1)-p(R2,C2)-p(R3,C3)` | `parameters_not_identifiable` |
| L6 | `r23-22+-10` | not recorded | `L0-R0-p(R1,CPE1)` | `parameters_not_identifiable` | `L0-R0` | `parameters_not_identifiable` |

## S22. Analyses reported outside the main text

The main text reports three experiments. The analyses below support them and are reported here in full.

### The ranking rule changes the answer

The harmonised track asks one question: with the same seven simple candidate circuits, the same 147 synthetic spectra and the same starting points, how much does the rule change the answer? Its registered rule is the minimum relative RMSE, a rule that can be applied identically to the fits of both tools. An unpenalised error favours the larger of nested circuits, and the result shows how strongly: the generating circuit is selected for {{R-HARMONIZED-147-ENGINE}} of the spectra by the engine and {{R-HARMONIZED-147-AUTOEIS}} by AutoEIS (Figure S3C). This difference should not be read as evidence of a better fit: AutoEIS has the higher median selected relative RMSE ($5.73 \times 10^{-3}$ against $5.40 \times 10^{-3}$), and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. Ranked by AICc, the same stored fits of the engine give {{R-HARMONIZED-147-AICC}} (the full candidate pool and the parsimony window are in S12). The AICc rows are a post-hoc analysis of the same fits. Together with the weighting test, the track shows that a reported circuit is conditional on the ranking rule and the error model; it is not a comparison of tools.

[[FIG06]]

### Predictive spread against held-out error

The spread of the five models tracks the held-out error without bounding it (main text).

[[FIG04]]

### Coverage and prediction error of the re-evaluation sets

[[FIG08]]

### Candidate sources and what the report does not offer

DRT is kept only as a source of candidates: removing it lowers the Top-1 generating-topology recovery on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2). The start budget, the error weighting, the ranking rule and the parsimony window change the answer by the amounts in Table S4 (S19). The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology: the prediction output is a disagreement, abstention is reasoned per spectrum, and the support set is descriptive (S19).

[[REFERENCES]]

## S23. Detail condensed in the main text

The main text of this version states each method and result once, at the level needed to follow the argument. The passages below keep the detail it leaves out, in the order of the main text.

**Software.** Every result of the default engine comes from one build, the version released with the paper (repository commit `0393674`, binary SHA-256 `79d228d6…`; Data and code availability). The exploratory accuracy-aware re-evaluation uses a later build of the same engine (commit `e7e6566`; its binary hash is recorded with the evidence), whose default reports are byte-identical to the released build on the 202 spectra checked (S21). The equation-equivalence and `pyimpspec` same-topology controls do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test also runs a comparator build named in its protocol.

**Development-exposed partitions.** Every partition other than the sealed test was available while the engine was developed: the development datasets, the internal held-out set (a leave-family-out set that was not fitted during development, although its results were consulted), the additional measured datasets, the stability samples and the re-evaluation sets.

**Candidates.** A capacitive arc has $Z'' < 0$. Five generalised distributed elements are implemented but off by default, and every result uses the classical set. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element (in series and in the Randles arrangement) and a two-arc circuit with a finite-length Warburg tail, plus two adsorption-loop circuits when inductive low-frequency points are present (S20).

**Fitting.** Starting points are drawn log-uniformly within the parameter bounds from root seed 42. A fit is admissible when it converged, its residuals are finite, it was not discarded and its relative RMSE is at most 0.1; certified when its objective, residuals and parameters are finite, the optimiser converged, its relative RMSE is at most 0.1 and no parameter sits at a bound. A primary model with a parameter at a bound stops at `ParametersNotIdentifiable`.

**Ranking.** The factor $\hat c$ of equation (2) is the variance-inflation factor of the QAICc form of Burnham and Anderson [@burnham2002], used here as an approximate correction for serial correlation rather than for overdispersion; the small-sample term keeps the nominal $n$, and $k$ counts the circuit parameters only. A spectrum without measurement noise keeps $f = 1$ with a residual floor, so that among exact fits the parameter count decides. In the policy Top-5, if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. A model is set aside from the support set when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Instrument-accuracy mode.** An optional, exploratory mode (`--instrument-accuracy`), off by default, also judges the models against a declared relative accuracy floor of the measurement, 0.003 of $|Z|$ [@biologic2019an54]. On precise measured spectra it prefers the smallest submodel of the AICc winner that fits within that floor, and it reserves a candidate slot for the ideal two-arc network. Every result outside the dummy-cell analysis comes from the default engine, whose reports the mode leaves byte-identical (S21).

**Testing the competitors.** Each seed has its own random stream. The quick mode of the critical campaign uses a smaller library budget and no structural enumeration. Besides AICc-order and candidate-set changes, a change between seeds can be an alias. In the held-out split, band tails and extrapolation are reported separately. Profile likelihood is applied to every parameter, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. The cross-topology flag (`topology_dependent` in the report) is an interpretational flag, distinct from the `TopologyDependent` validity state.

**Report status.** `Valid` is a certified, identifiable fit that separates the competing hypotheses; `Qualified` a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses. A spectrum counts as answered unless it is `Rejected` or its training subset is structurally insufficient. `StableSelection` requires the modal Top-1 circuit in at least 80 % of the seeds, its structural class in at least 80 % and a mean Top-5 Jaccard overlap of at least 0.80. In a single run without held-out frequencies, several supported topologies give `PredictivelyEquivalent`, because one run cannot single one out.

**Controls and sealed tests.** AutoEIS is used only for the same-topology and harmonised-ranking controls; no comparison of each tool's workflow, budget or speed is reported, because AutoEIS cannot express the W, Wo, Ws and Gerischer families. A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6). The parts of the sealed test were frozen with a recorded seed; the spectra of part S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent), and M is `soec-graz-stack` and `metsupercap-edlc`. The stability subset is 30 spectra of M and 30 of U; S, M and U are run once with the split of the re-evaluation sets. The endpoints are generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). In the dummy-cell test every spectrum is run with 11 seeds, full mode and no split; D2 was measured by a pulse method and by a high-impedance analyser.

**Identifiability campaign.** Each model was fitted with 128 starts, 20 bootstrap resamples and 11 profile points. A 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (S8).

**`Resolved`.** On the noise-free held-out set `Resolved` does not imply agreement with the label. On the 20-seed critical sample three spectra fail only the last check, because their residuals are correlated. The fit-limit curve is computed on the 2 706 runs that are not noise-free: 10.3 % at a relative RMSE of 0.05 and 11.1 % at 0.075, 0.1, 0.15 and 0.2.

**Limitations in full.** The accuracy floor is a declared constant, not the specification of each instrument, and the mode removes real arcs smaller than that constant; its prospective test needs the leads and the instrument characterised separately. Treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The state counts are order-dependent (co-occurrence in S10). The ablations cover candidate source, start budget, weighting, ranking rule and parsimony window, not every stage of the pipeline. Whether other automated tools show the same instability across seeds was not tested, although the full-mode samples show the same contrast as the quick-mode critical campaign; 1 316 of the 2 969 development spectra, and the whole held-out set, are synthetic or noise-free.
