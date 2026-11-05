# Supporting Information

**Manuscript:** Topological instability, predictive disagreement and parameter
identifiability in automated equivalent-circuit analysis of impedance spectra.

## S1. Reproducibility

| item | value |
| --- | --- |
| toolchain | `rust-toolchain.toml` |
| Cargo lock | `Cargo.lock` |
| scientific build | `scripts/build-eval.sh` |
| method | `docs/METHOD.md` |
| data | `docs/DATA.md` |
| reproducibility | `docs/REPRODUCIBILITY.md` |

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
| ranking | AICc; raw Top-5 and production policy reported separately |
| parsimony window | ΔAICc 8 (production policy; raw AICc reported separately) |
| Top-5 | canonical unique certified models; raw and production views |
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

| bank | split | n | circuit truth | frequency band (Hz) | role |
| --- | --- | ---: | --- | --- | --- |
| `batterydev500` | development | 504 | published label | 0.01–2e6 | development-in-library; model-generated, without measurement noise |
| `corrosion-bayesian-sets` | development | 300 | published label | 0.001–2.6e4 | development-in-library; synthetic, 2 % noise (published) |
| `frozen500` | development | 512 | synthetic truth | 0.01–1e6 | synthetic truth |
| `galeotti-lipo` | development | 549 | literature reference | 0.199–5e3 | development, not a label test |
| `leonardi-18650q` | development | 500 | literature reference | 0.1–9.95e3 | development, not a label test |
| `nrel-capacity-eis` | development | 402 | literature reference | 0.005–3.2e4 | development, not a label test |
| `single-dispersion` | development | 202 | literature reference | 1–6.28e6 | development, not a label test |
| `batterydev-all` | internal held-out | 80 | published label | 0.01–2e6 | held-out family; model-generated, without measurement noise |
| `lg3500-cathode-eis` | stability stress test | 72 | none | 0.01–2e6 | 100 × 20 sample |
| `zenodo-21700-eis` | stability stress test | 28 used | none | 0.05–1e4 | 100 × 20 sample |
| `mustafa-lfp` | external unlabeled | 440 | none | 0.01–1e3 | coverage only |
| `buchicchio` | external unlabeled | 80 | none | 0.05–1e3 | coverage only |
| `bronze-conservation` | external unlabeled | 40 | none | 0.01–1e5 | coverage only |
| `realhyfc-pem` | external unlabeled | 30 | none | 0.1–5e3 | coverage only |
| `siox-pdms` | external unlabeled | 13 | none | 0.1–1e5 | coverage only |
| `cobalt-corrosion` | external unlabeled | 13 | none | 0.001–1.26e5 | coverage only |
| `wisconsin-panasonic` | external unlabeled | 20 | none | 0.001–6e3 | coverage only |

Two development banks are not measurements. The source record of `corrosion-bayesian-sets` describes
spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV banks behave as
model-generated curves without measurement noise: in `paper/evidence/reevaluation/outcomes.csv` the
selected circuit fits 311 of 499 answered `batterydev500` spectra and 60 of 80 `batterydev-all` spectra
with a relative RMSE below $10^{-6}$ (434 and 75 below $10^{-4}$), whereas the lowest median of any
measured bank is $6.8 \times 10^{-4}$ (`galeotti-lipo`). The development partition is therefore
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
| `batterydev500` | 504 | 499 | 278 | 5 | 99.0 % | 55.7 % |
| `corrosion-bayesian-sets` | 300 | 299 | 289 | 1 | 99.7 % | 67.6 % |
| `frozen500` | 512 | 512 | 68 | 0 | 100 % | 7.2 % |
| `galeotti-lipo` | 549 | 549 | 272 | 0 | 100 % | 44.8 % |
| `leonardi-18650q` | 500 | 500 | 166 | 0 | 100 % | 28.8 % |
| `nrel-capacity-eis` | 402 | 398 | 219 | 4 | 99.0 % | 51.0 % |
| `single-dispersion` | 202 | 174 | 98 | 28 | 86.1 % | 56.3 % |
| `batterydev-all` | 80 | 80 | 43 | 0 | 100 % | 53.8 % |
| external (7 banks) | 636 | 626 | 371 | 10 | 98.4 % | 58.1 % |

Fourteen bank spectra whose archived run kept only its report (one `corrosion-bayesian-sets`, six
`single-dispersion` and seven external) are analysed with the settings recorded by every other run of
the same bank and split, so every stored spectrum is in the counts.

## S5. Hierarchical agreement

| split | answered | exact label | canonical label | class | response-equivalent | certified dominance | inconclusive |
| --- | ---: | --- | --- | --- | --- | --- | ---: |
| development | 2 931 | 53.8 % (705/1 310) | 60.5 % (792/1 310) | 63.7 % (834/1 310) | 50.5 % (1 481/2 931) | 34.0 % (996/2 931) | 417 |
| internal held-out | 80 | 0.0 % (0/80) | 30.0 % (24/80) | 43.8 % (35/80) | 30.0 % (24/80) | 2.5 % (2/80) | 53 |
| external unlabeled | 626 | NA | NA | NA | NA | NA | 0 |

The internal held-out front is BatteryDEV data without measurement noise (S2): the selected
circuit fits 60 of its 80 spectra with a relative RMSE below $10^{-6}$. On such spectra the AICc
differences are set by the convergence of the optimiser, not by an error model. The held-out labels are also partly degenerate: 68 % of the three-arc
`RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra
carry a second block below 10 % of the largest resistance. The strict
exact/canonical rates are conservative lower bounds on topological agreement.

## S6. Certified-reference breakdown (BatteryDEV held-out)

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability. On development material the CPR is {{R-DEV-CPR}}; on the held-out front it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified, and the historical rule would report {{R-HELD-HISTORICAL}}. The held-out result therefore says that most reference fits cannot support a dominance claim, not that the framework fails to fit.

| quantity | count |
| --- | ---: |
| total | 80 |
| certified references | 12 |
| uncertified references | 68 |
| response-equivalent among certified | 5 |
| certified dominance among certified | 2 |
| uncertified selected fit among certified | 4 |
| neither among certified | 1 |
| response-equivalent among uncertified | 19 |
| inconclusive among uncertified | 49 |
| historical rule | 79/80 (98.8 %) |
| certified positive relation | 26/80 (32.5 %) |
| inconclusive comparisons | 53/80 (66.2 %) |

The CPR counts identity, canonical equivalence, indistinguishability or
certified dominance; only the dominance clause requires both fits to be
certified. The historical rule adds dominance without that certification
filter. It is sensitivity A; the certified rate is a secondary reference
diagnostic under the multimodel scope of this paper. Both are reported together.

### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 282 | 345 | 126 | 178 |
| held-out | 4 | 38 | 8 | 30 |

The development cells sum to 2 931 answered; the held-out cells to 80. The
38 development abstentions are `unknown`, not `failed`, and are outside the
table. The dominant held-out cell is certified selection with an uncertified
reference (38/80).

## S7. Threshold curves

Every cell in these two curves uses the fixed denominator of the split:
development 2 931 answered spectra with a reference; held-out 80. The curves
are recomputations from the stored reports, not refits. The frozen grid is
`paper/evidence/reevaluation/thresholds/thresholds.json`. The RMSE-floor
curve recomputes the historical functional rate with the noise allowance of the
dominance clause set to zero, so its 0.1 row (held-out 79/80, 98.8 %;
development 2 890/2 931, 98.6 %) is a sensitivity value. The main text and S6
report the stored historical clause rate (held-out 79/80, 98.8 %; development
2 905/2 969, 97.8 %, over all reports). The two are different stored quantities
with different denominators, not different data, and neither is the certified
positive relation.

| RMSE floor | development historical | development certified | held-out historical | held-out certified |
| ---: | --- | --- | --- | --- |
| 0.005 | 81.5 % | 72.7 % | 98.8 % | 32.5 % |
| 0.01 | 89.2 % | 79.1 % | 98.8 % | 32.5 % |
| 0.02 | 90.6 % | 79.8 % | 98.8 % | 32.5 % |
| 0.03 | 94.3 % | 82.7 % | 98.8 % | 32.5 % |
| 0.05 | 96.6 % | 83.8 % | 98.8 % | 32.5 % |
| 0.075 | 97.5 % | 84.3 % | 98.8 % | 32.5 % |
| 0.1 | 98.6 % | 84.5 % | 98.8 % | 32.5 % |
| 0.15 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |
| 0.2 | 98.7 % | 84.5 % | 98.8 % | 32.5 % |

The window curve re-ranks the stored candidates with the AICc window and the strict rule that never
promotes a candidate with fewer diffusion elements than the AICc leader. Production uses the
reproduction test of Section 2.4 instead, so the window-8 row is not identical to production.

| AICc window | development same top-1 | canonical | class | held-out same top-1 |
| ---: | --- | --- | --- | --- |
| 0 | 79.8 % | 48.3 % | 53.6 % | 92.5 % |
| 2 | 83.5 % | 53.2 % | 57.1 % | 95.0 % |
| 4 | 86.5 % | 56.1 % | 59.7 % | 96.2 % |
| 6 | 88.8 % | 57.4 % | 60.9 % | 97.5 % |
| 8 | 90.8 % | 58.5 % | 61.8 % | 100 % |
| 10 | 89.5 % | 59.5 % | 62.6 % | 100 % |
| 16 | 84.8 % | 60.0 % | 63.0 % | 96.2 % |

## S8. Identifiability pilot

100 spectra, 50 bootstrap samples, 21 profile points (`paper/evidence/identifiability_pilot/summary.json`).

| criterion | local warns / criterion positive | local silent / positive | local warns / negative | local silent / negative |
| --- | ---: | ---: | ---: | ---: |
| profile flatness | 0 | 1 | 50 | 49 |
| bootstrap instability | 3 | 3 | 47 | 47 |

Profile flatness: sensitivity 0.0 % (0/1), specificity 49.5 % (49/99).
Bootstrap instability: sensitivity 50.0 % (3/6), specificity 50.0 %
(47/94). Few parameters are flagged by either criterion, so the sensitivities rest on
one and six cases. The local warning flags half of the parameters; it is a screen,
not a profile-likelihood test. The diagnostic states of the main text are therefore screening states, not
a classifier calibrated against a ground truth of identifiability.

A check against known parameters: in the identifiability campaign, 9 synthetic
`frozen500` spectra have the generating circuit in their Top-5 with the same spelling. Of
their parameters, 20 of 21 `within_model_stable` parameters lie within 10 % of the generating
value (median relative error 0.19 %), and 10 of 12 `topology_dependent` parameters
(median 0.2 %, 90th percentile 2.9 %); the one non-identifiable parameter in this subset is
53 % off and no bound-limited parameter falls in it (`paper/evidence/identifiability_truth.json`,
`scripts/paper/identifiability_truth.py`). The check is consistent with the screen but too
small to validate it.

The 150-spectrum per-model campaign in the main text is a separate screening
campaign at 128 starts, 20 bootstrap samples and 11 profile points (final table 8, `paper/tables/final/table08_identifiability.md`);
the 100-spectrum pilot above uses 50 samples and 21 points. The two campaigns
are not pooled.

## S9. Internal baselines

| baseline | split | coverage | canonical | CPR |
| --- | --- | --- | --- | --- |
| B0 fixed model | development | 100 % | 10.0 % (132/1 316) | - |
| B6 pure AICc | development | 98.7 % | 48.4 % (637/1 316) | - |
| B7 no abstention | development | 100 % | 60.5 % (796/1 316) | 83.8 % |
| B8 production | development | 98.7 % | 60.5 % (792/1 310) | 84.5 % |
| B1 one start/no structural | development screen | 100 % | 45.5 % (5/11) | 70.0 % |
| B2 1 024 starts/no structural | development screen | 100 % | 63.6 % (7/11) | 75.0 % |
| B5 full pipeline | development screen | 100 % | 63.6 % (7/11) | 80.0 % |
| B1/B2/B5 | development, 140 spectra | 100/100/100 % | 45.0/48.3/48.3 % | 46.4/82.9/82.9 % |
| B1/B2/B5 | held-out full | 97.5/100/100 % | 6.2/22.5/30.0 % | 6.2/25.0/32.5 % |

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
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 40, 40, 50, 70, 80, 75, 70 %; same top-1 as 1 024 starts on 13, 13, 13, 13, 13, 18, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on {{R-SEED-TOP1}}; same structural class on {{R-SEED-CLASS}}; seed 42 best on {{R-SEED42-BEST}}; quadrants {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median 1.6e-9, p95 1.6e-7, max 4.9e-4 on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 13/30; CPR 10/20 → 9/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 17 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit {{R-SEED-TOP1}}, canonical topology
{{R-SEED-CANONICAL}} and structural class {{R-SEED-CLASS}} on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 261/304 spectra, on the canonical topology for
277/304 and on the structural class for 290/304. Ten transitions are alias-only and
51 are genuinely topology-unstable. The selected pools contain 18 alias reductions;
the separate candidate-pool audit counts 127 aliases. Seed 42 is the best objective on
{{R-SEED42-BEST}}, with median rank 6 and median relative regret 8.3e-7. Median topology
entropy is 0.474 and median modal margin is 0.636.

Two further samples separate the population estimate from the stress test.
The 300-spectrum, 11-seed, 15-bank design gives {{R-DESIGN-300-CANONICAL}} canonical Top-1
stability, {{R-DESIGN-300-TOP5}} raw Top-5 stability and median Jaccard {{R-DESIGN-300-JACCARD}};
the 150-spectrum replication gives {{R-REPLICATION-150-CANONICAL}}, {{R-REPLICATION-150-TOP5}}
and {{R-REPLICATION-150-JACCARD}}. The 100-spectrum × 20-seed battery campaign gives
{{R-STAB-20-TOP1}} production Top-1 stability, {{R-STAB-20-RAW-TOP5}} raw Top-5 stability,
{{R-STAB-20-PROD-TOP5}} production Top-5 stability, median raw Jaccard {{R-STAB-20-JACCARD-RAW}}
and median production Jaccard {{R-STAB-20-JACCARD-PROD}}. The three samples are not pooled:
the design sample is the population estimate, the 100 × 20 campaign is a two-source battery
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
2 931 answered spectra the diffusion-containing selection rate is {{R-PARSIMONY-DIFFUSION-ON}}
and {{R-PARSIMONY-DIFFUSION-OFF}}. The window is a declared policy trade, not an optimum.

[[FIG03]]

[[FIG07]]

## S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | 4.61e-3 |
| block | 79.2 % (19/24) | 1.24e-3 |
| high tail | 100 % (24/24) | 3.44e-2 |
| low tail | 100 % (24/24) | 2.28e-2 |
| random 1–5 | 75.0–95.8 % | 1.16e-3–2.40e-3 |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers 198 of the 216
runs, with median relative RMSE 2.36e-3; the raw AICc winner is evaluated on all 216,
with 3.41e-3. On the 198 runs that production answers, the two select the same circuit,
so the difference comes from the 18 runs on which production abstains. The
comparison is descriptive, not a leaderboard, and does not change the selector.

The 300-spectrum design campaign of the main text (Section 3.4) is a separate, larger
prediction study with six splitting schemes and 1 024 starts:

**Table S2. Held-frequency prediction on the 300-spectrum design sample.**

| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| interleaved | 300 | 6.69e-3 | 0.235 | 97.3 % | 7 |
| block | 300 | 4.47e-3 | 0.090 | 97.0 % | 7 |
| high-tail | 300 | 2.33e-2 | 1.397 | 98.7 % | 0 |
| low-tail | 300 | 1.75e-2 | 1.287 | 99.0 % | 0 |
| random-log-frequency | 300 | 4.37e-3 | 0.188 | 96.7 % | 7 |
| leave-one-decade-out | 300 | 6.14e-3 | 0.142 | 99.0 % | 0 |

## S12. External tools

The controls use `impedance.py` [@murbach2020], `pyimpspec`
[@yrjana2022pyimpspec] and AutoEIS [@zhang2023autoeis; @sadeghi2025autoeis].
The comparison summaries are in `paper/evidence/external_controls/`.
`impedance.py` same-topology audit, 48 synthetic spectra: median relative
RSS 3.111e-5 both sides, median Lin-KK 0.0040 both sides, median parameter
recovery 0.0055. AutoEIS 0.0.44 same-topology audit, 21 synthetic spectra:
median relative RMSE 5.59e-3 (AutoEIS) and 5.45e-3 (EIS-Infer oracle), median
parameter recovery 3.84e-3, 21/21 converged. The harmonized candidate
set (seven shared circuits drawn from seven `frozen500` families) is
reported once, on 147 spectra, further below. AutoEIS native
workflow on 6 spectra, reduced budget: 6/6 produced a candidate, canonical
top-1 1/6, class top-1 2/6, median relative RMSE 3.46e-2, median 61.7 s.
A one-spectrum check at the default per-iteration hyperparameters found the
generating topology with RMSE 5.49e-3 in 56 s (one iteration).
`pyimpspec` 5.2.0 provides the equation-level control: 160/160 vectors
(20 per element, 60 frequencies) agree within 1.53e-15 maximum relative
complex error at a tolerance of 1e-6, and 480/480 same-topology fits succeed
with median relative RMSE 5.69e-3, median relative RSS 3.23e-5 and median
parameter recovery 5.92e-4. The harmonised and native EIS-Infer rows come from the stored reports of the build that preceded the final one (3 November 2026). Under the registered minimum-RMSE rule AutoEIS recovers the generating circuit more often than EIS-Infer. On the 147 harmonized spectra the top-1 agreement is {{R-HARMONIZED-147-TOP1}}, the
generating truth is recovered on {{R-HARMONIZED-147-ENGINE}} (EIS-Infer) vs {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS), and
the median selected relative RMSE is 5.45e-3 vs 5.76e-3. Ranking the same stored EIS-Infer fits by AICc instead of minimum RMSE recovers the truth on {{R-HARMONIZED-147-AICC}} (`paper/evidence/harmonized_150/aicc_rescore.json`); over the full stored pool without the parsimony window it is 100/147, and the production answer is {{R-NATIVE-147-ENGINE-TRUTH}}. The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery. The native workflow at 147 supported-family
spectra answered {{R-NATIVE-147-ENGINE}} (EIS-Infer) vs {{R-NATIVE-147-AUTOEIS}} (AutoEIS), with canonical truth
{{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}}; the 14-spectrum equal-CPU subset answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at
60 CPU-s per process. AutoEIS reached the CPU cap on all 14 spectra on the evaluation machine; because the cap is in CPU
seconds, this count depends on the speed of the machine.

**Table S5. Native workflow and equal-CPU subset.** Each tool uses its own candidates, rule and
budget, so these rows test operational compatibility, not performance. AutoEIS cannot express
the W, Wo, Ws and Gerischer families; those families are unsupported by it, not failed. The
equal-CPU count depends on the speed of the machine, because the cap is in CPU seconds, and the
full-sample equal-CPU extension was not run.

| track | tool | sample | result |
| --- | --- | ---: | --- |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |

`perform_full_analysis` is not implemented in 0.0.44; the step-by-step path
is used and the budget reduction is declared.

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
| prospective sealed test | `scripts/campaigns_v03/prospective_test.py` | `paper/manifests/prospective-test-*.json`, `paper/evidence/prospective-test*/` |
| raw and production Top-5 stability, 100 × 20 | `scripts/reproduce/stability_100x20_summary.py` | `paper/evidence/stability_100x20_full/summary.json` |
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
stability and {{R-SEED-CLASS}} structural-class stability (see S10). Ten transitions
disappear under canonicalisation and 51 remain genuine topology changes. The
candidate-pool audit counts 127 aliases across 100 spectra; the selected pools contain 18.
Aliases are reported, not hidden.

## S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

## S17. Re-evaluation sets and the prospective test

The four re-evaluation sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. The opening record of each set pins the SHA-256 of its sealed manifest; for sets A, B and C these are the byte-exact originals in `paper/manifests/sealed-originals/`, whose relabelled copies sample the same spectra (`scripts/paper/seal_check.py`, run by `make check`). They were frozen before the final engine existed, but every one was opened while the
engine was developed, and earlier configurations of the engine did not pass the GO
gates on the first set and on set A. All values below are from the final engine. The GO
gates (`paper/evidence/confirmation-set-b/gates.json`) are coverage of at least 90 %,
a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design
median, $5.93 \times 10^{-3}$) and a reason code on at least 99 % of the answers.

| set | coverage | median held-out relative RMSE | Top-1 / Top-5 truth | structural insufficiencies | GO gates |
| --- | --- | --- | --- | --- | --- |
| First re-evaluation set (150) | {{R-FIRST-COVERAGE}} | {{R-FIRST-RMSE}} | - / {{R-FIRST-TOP5}} | 4 | pass |
| Set A (150) | {{R-CORR1-COVERAGE}} | {{R-CORR1-RMSE}} | - / - | {{R-CORR1-TRAIN}} | pass |
| Set B (150) | {{R-CORR2-COVERAGE}} | {{R-CORR2-RMSE}} | {{R-CORR2-TOP1}} / {{R-CORR2-TOP5}} | {{R-CORR2-TRAIN}} | pass |
| Set C (100) | {{R-FINAL-COVERAGE}} | {{R-FINAL-RMSE}} | - / {{R-FINAL-TOP5}} | {{R-FINAL-TRAIN}} | pass |
| First prospective sample, replay (100) | {{R-PROSP-REPLAY-COVERAGE}} | {{R-PROSP-REPLAY-RMSE}} | no labels | 3 | fail |
| Prospective sealed test (100) | {{R-PROSP2-COVERAGE}} | {{R-PROSP2-RMSE}} | no labels | 3 | fail |

MRR of set B: {{R-CORR2-MRR}}. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

### Spectra used for tuning

The final engine was tuned on 172 development spectra (`evidence/v0.3/real_truth.csv`): 72
noise-free `batterydev500` spectra, 36 synthetic `corrosion-bayesian-sets` spectra, 32 measured
spectra of development banks (eight each of `galeotti-lipo`, `leonardi-18650q`,
`nrel-capacity-eis` and `single-dispersion`) and 32 measured spectra of external unlabelled banks
(eight each of `mustafa-lfp`, `buchicchio`, `wisconsin-panasonic` and `realhyfc-pem`). Of
these, 23 are members of the re-evaluation sets. The table gives every set with and
without them (`paper/evidence/tuning_overlap.json`, `scripts/paper/tuning_overlap.py`).

| set | tuning spectra | answered | median RMSE | answered without them | median RMSE without them |
| --- | ---: | --- | ---: | --- | ---: |
| First re-evaluation set | 1 | 146/150 (97.3 %) | 4.70e-03 | 145/149 (97.3 %) | 4.70e-03 |
| Set A | 6 | 145/150 (96.7 %) | 4.88e-03 | 139/144 (96.5 %) | 4.35e-03 |
| Set B | 9 | 145/150 (96.7 %) | 5.24e-03 | 136/141 (96.5 %) | 5.38e-03 |
| Set C | 7 | 96/100 (96.0 %) | 6.14e-03 | 90/93 (96.8 %) | 6.05e-03 |

Removing these spectra removes the direct tuning exposure only. The final configuration was
chosen among four engine variants with sets B and C in view (`paper/evidence/engine_comparison.json`):

| variant | set B answered | set C answered | held-out `Resolved` | 100 × 20 Top-1 stable |
| --- | ---: | ---: | ---: | ---: |
| frozen engine before the changes | 144/150 | 96/100 | 24/80 | 46/100 |
| all seven changes | 141/150 | 91/100 | 50/80 | 42/100 |
| chosen (changes 1, 2, 4, 5 and 7) | 145/150 | 96/100 | 50/80 | 47/100 |

Before this comparison, the prediction spread was normalised by $|Z|$ because the per-component
ratio produced most of the `PredictionUnstable` states of the re-evaluation runs, and the
topology-dependence check was restricted to the AICc support set (commit `02ea22a`). Sets B and
C are therefore development estimates of the configuration that was chosen with them.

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

### The prospective sealed tests

Both samples come from the 23 measured banks of the corpus that no partition used,
excluding `batterydev-unlabeled` and `buchicchio-allsoc` (same source as used banks), in
proportion to the square root of the bank size with at least two spectra per bank. Each
manifest (`paper/manifests/prospective-test-manifest.json`,
`paper/manifests/prospective-test-2-manifest.json`) records every spectrum with the SHA-256
of its points, the SHA-256 of the engine binary and the gates, and each opening record
(`*-opened.json`) is written once by the run.

The first sample (seed 20261104) was committed and pushed before its run (repository
commit `9d3d952`) and opened once with an earlier build of the engine, which answered
{{R-PROSP-COVERAGE}} (median held-out relative RMSE {{R-PROSP-RMSE}}); its manifest and
opening record are unmodified. Because the final engine was completed after that opening,
the first sample is reported for the final engine only as a replay
(`paper/evidence/prospective-test-replay/`): {{R-PROSP-REPLAY-COVERAGE}} answered, median
{{R-PROSP-REPLAY-RMSE}}. A replay is not prospective.

The prospective test of the final engine (seed 73421905, an arbitrary integer) draws 100
spectra from the same pool without the 100 spectra of the first sample; `kana-aptasensor`,
`oect-il6`, `rgo-egt-immunosensor` and `tullii-p3ht` have fewer than two remaining spectra and
drop out. Its manifest was committed and pushed before the run (repository commit `76a954c`,
pushed at 00:06:38 UTC on 5 November 2026 according to the repository's activity log; the opening
record is stamped 00:11:26 UTC)
and the set was opened once (`paper/evidence/prospective-test-2/`).

| bank | spectra |
| --- | ---: |
| `ammonia-gas-sensor` | 3 |
| `candida-aptasensor` | 7 |
| `cavallaro-pathogens` | 4 |
| `copper-inhibitors` | 2 |
| `flexum-soec` | 4 |
| `gas-evolution-eis` | 2 |
| `graphene-epoxy-corrosion` | 3 |
| `jaric-mmp2` | 3 |
| `liion-100kcycles` | 8 |
| `multistage-aging` | 5 |
| `nasa-pcoe` | 9 |
| `neural-electrode-eis` | 8 |
| `organ-on-chip` | 4 |
| `porous-microelectrode-eis` | 2 |
| `skin-contact-impedance` | 3 |
| `textrode-mxene` | 2 |
| `tissue-bioimpedance` | 3 |
| `zhu-zenodo` | 26 |
| `zr-alloys-14981665` | 2 |

Of the 28 unanswered spectra, 16 are `DataInvalid` (all fail the Lin-KK test on the full
spectrum: eight `zhu-zenodo`, three `ammonia-gas-sensor`, three `skin-contact-impedance` and
two `nasa-pcoe` spectra), 9 are `LibraryInsufficient` (7 of the 9 NASA spectra, one
`cavallaro-pathogens` and one `textrode-mxene` spectrum) and 3 are `TrainSubsetInsufficient`
(the nine-frequency `tissue-bioimpedance` sweeps). In every `LibraryInsufficient` spectrum no
library candidate reaches an acceptable fit (`crates/eis-fit/src/decision/mod.rs`); the stored
reason adds that all candidates are non-identifiable in seven spectra and that the best candidate
is non-identifiable in one, and gives a relative RMSE of 0.125 in the last. The state does not
separate a missing circuit from a measurement the library cannot describe.

The pool had been seen before this sample was drawn. The Lin-KK failures of the first sample were
analysed on the full spectra (`scripts/campaigns_v03/linkk_scope.py`, commit `2423b90`), and the
engine's Lin-KK was then moved to the full spectrum with a runs test (commit `c1ca079`); that rule
produces the 16 `DataInvalid` spectra of this test. The `cavallaro-pathogens` bank, part of the
measured pool, contains model-generated curves: its three answered spectra have held-out errors
near $10^{-10}$. Without them the median held-out relative RMSE is $6.88 \times 10^{-3}$.

### Scope of the Lin-KK test

The engine evaluates quality control and Lin-KK on the full ingested spectrum, also when a
frequency split is used, and a Lin-KK failure yields `DataInvalid`. In the four re-evaluation
sets all 550 spectra pass or pass conditionally. Every `DataInvalid` spectrum of the
prospective test (16) and of the replay of the first sample (18) fails Lin-KK on the full
spectrum, and `eis diagnose` gives the same verdict as the stored state on every spectrum
(`paper/evidence/linkk_scope.json`).

### Validity states in the frozen sets

| state | first re-evaluation set | set A | set B | set C | first prospective sample (replay) | prospective test |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `DataInvalid` | 0 | 0 | 0 | 0 | 18 | 16 |
| `TrainSubsetInsufficient` | 4 | 5 | 5 | 4 | 3 | 3 |
| `LibraryInsufficient` | 0 | 0 | 1 | 2 | 10 | 9 |
| `OptimizationUnresolved` | 0 | 0 | 0 | 0 | 0 | 0 |
| `PredictionUnstable` | 1 | 1 | 5 | 4 | 5 | 3 |
| `ParametersNotIdentifiable` | 65 | 85 | 79 | 45 | 44 | 40 |
| `TopologyDependent` | 41 | 33 | 35 | 28 | 9 | 14 |
| `PredictivelyEquivalent` | 39 | 25 | 25 | 17 | 11 | 15 |
| `Resolved` | 0 | 1 | 0 | 0 | 0 | 0 |

Each column sums to its sample. All runs use one seed, so they carry no consensus state
and `OptimizationUnresolved` cannot occur; the one `Resolved` spectrum of set A is the
spectrum the engine labels `StableSelection` in a single-seed run. Coverage is an
answered-spectrum count. A spectrum is unanswered when its training subset is
structurally insufficient or its status is `Rejected`: in set B the five unanswered
spectra are the five `TrainSubsetInsufficient`, in set C the four `TrainSubsetInsufficient`.

### How often the validity cascade reaches `Resolved`

`scripts/campaigns_v03/state_analysis.py` re-runs the validity cascade offline on every stored
single-seed report and reproduces the engine's state in 7585 of 7585 runs
(`paper/evidence/state_analysis.json`). The table gives the runs that reach `Resolved` with the
engine's cascade and with three variants: the topology-dependence check extended from the AICc
support set (ΔAICc ≤ 8) to the whole Top-5, that check removed, and both it and the
primary-identifiability check removed. The re-evaluation row covers sets A, B and C, whose runs
use a frequency split. The development row is the sum of the two development groups of
`state_analysis.json`, whose split grouped the measured `single-dispersion` bank (202 runs) with
the synthetic `frozen500`; only the pooled row is reported.

| dataset | runs | engine | whole Top-5 | no topology check | no topology or identifiability check |
| --- | ---: | ---: | ---: | ---: | ---: |
| held-out | 80 | 50 | 21 | 61 | 80 |
| development | 2969 | 680 | 175 | 1576 | 2916 |
| external | 636 | 174 | 9 | 276 | 626 |
| design 300 x 11 | 3300 | 700 | 99 | 1497 | 3280 |
| re-evaluation sets | 400 | 1 | 1 | 1 | 2 |
| first prospective sample (replay) | 100 | 0 | 0 | 1 | 1 |
| prospective test | 100 | 0 | 0 | 0 | 1 |

On the design sample, 164 of 300 spectra receive the same validity state in all
11 seeds.

### Consensus axis on the critical 100 × 20 sample

The 20 seeds of each spectrum are aggregated offline (`eis aggregate-top5`,
`scripts/evaluation/aggregate_decisions.py`;
`paper/evidence/stability_100x20_full/decision_states.json`). `StableSelection`
requires a modal Top-1 frequency of at least 0.80, the same structural class of the
modal circuit in at least 80 % of the seeds and a mean Top-5 Jaccard overlap of at least
0.80; `NoConsensus` a modal Top-1 frequency below 0.50; `AmbiguousSelection` covers the
rest. The engine's own aggregate rule requires instead that every model of the
aggregated Top-5 share one structural class; here the aggregated Top-5 spans 3 to 20
classes per spectrum, so that rule is never met.

| validity state (20 seeds) | `StableSelection` | `AmbiguousSelection` | `NoConsensus` | total |
| --- | ---: | ---: | ---: | ---: |
| `ParametersNotIdentifiable` | 39 | 41 | 8 | 88 |
| `TopologyDependent` | 2 | 2 | 1 | 5 |
| passes every validity check | 1 | 3 | 3 | 7 |
| total | 42 | 46 | 12 | 100 |

Seventy-four spectra have a modal Top-1 frequency of at least 0.80; thirty-two of them do
not keep the structural class of the modal circuit or their Top-5 set (mean Jaccard below 0.80).

## S18. Equations and implementation anchors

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
(`crates/eis-fit/src/stats.rs`). Relative support inside the candidate set is
$\Delta_i = \mathrm{IC}_i - \mathrm{IC}_{min}$ and
$w_i = e^{-\Delta_i/2} / \sum_j e^{-\Delta_j/2}$; the weights are conditional on
the candidate set and are not the probability of a physical circuit.

Top-5 set agreement is the Jaccard index $J(A,B) = |A \cap B| / |A \cup B|$;
the seed-vote entropy is $H = -\sum_m p_m \ln p_m$ with
$H_{norm} = H/\ln M$, and the modal margin is $p_{(1)} - p_{(2)}$. Coverage is
the number of spectra with a valid final decision over all spectra;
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
$R_p = \int \gamma(\ln\tau)\,d\ln\tau$; TR-NNLS with L-curve regularisation is
used for candidate generation only. The external Wo/Ws mapping applied in the
comparator is $Y = \tau/R^2$ and $B = \tau$.

## S19. Negative decisions

Calibrated probabilistic intervals were not adopted, because no level stayed within the ±5-point
band on both split schemes. A universal abstention threshold was not adopted, because cross-bank
transfer failed. A calibrated topology probability was not adopted, because the 192-spectrum audit
gave an expected calibration error of 0.055–0.078, above the 0.05 gate. Adaptive start budgets,
alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not promoted.

These audits were run during development, on earlier builds of the engine, and were not repeated
with the final engine; they record why a design was rejected, not a final-engine estimate. The
adaptive-budget replay in particular uses the earlier seed-budget runs: its fixed 512-start arm
agrees with 1 024 starts on 88.5 % of the trajectories, against 87.7 % for the final engine
(`paper/evidence/seed_budget/summary.json`), and no policy reaches the 95 % gate in either.

The start-generator pilot (50 spectra each) behind the "alternative optimisers" row:

**Table S3. Start generators.**

| strategy | runs | median best AICc | median relative RMSE | median duration (ms) | abstentions |
| --- | ---: | ---: | ---: | ---: | ---: |
| log-uniform | 50 | -1018.68 | 5.98e-3 | 1898.5 | 0 |
| latin-hypercube | 50 | -980.93 | 5.98e-3 | 1736.0 | 0 |
| halton | 50 | -1001.72 | 5.98e-3 | 1803.0 | 0 |
| basin-hopping | 50 | -966.18 | 6.48e-3 | 1777.5 | 0 |
| sobol | 50 | -968.41 | 6.37e-3 | 1687.0 | 0 |
| cma-es | 50 | -996.34 | 5.98e-3 | 1852.5 | 0 |

**Table S4. Negative decisions.**

| proposal | evidence | decision |
| --- | --- | --- |
| calibrated probabilistic intervals | `paper/evidence/negative/calibration/`; ±5-point band | not adopted |
| universal abstention | `paper/evidence/negative/abstention/`; cross-bank transfer | not adopted |
| calibrated topology probability | `paper/evidence/negative/topology_calibration/`; ECE 0.055–0.078 > 0.05 | not adopted |
| adaptive start budget | `paper/evidence/negative/adaptive_budget/`; 93.0 % at 0.98× cost | rejected |
| alternative optimisers | `paper/evidence/optimizer_pilot/`; six-strategy pilot | not promoted |
| alternative DRT solvers | `paper/evidence/negative/drt_*/`; 100-spectrum audit | not promoted |
| predictive tie-break | `paper/evidence/negative/policy/`; policy grid | not promoted |
| universal superiority | external tracks | forbidden claim |

## S20. Neighbourhood search and nesting-consistent fitting

**Neighbourhood search.** After the library is fitted, a neighbourhood search fits the circuits one edit away from the three best distinct models and from the best model carrying a diffusion element. An edit replaces an element by its in-band limit or by a physically related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` to `CPE`), removes an element, a branch or a whole arc, or adds a series inductance or a Warburg tail. Every neighbour is warm-started from its parent's optimum. A reduction is proposed only when, with the replaced element matched to the parent inside the band, it reproduces the parent within twice the parent's relative RMSE at every frequency. A neighbour must beat its parent by Akaike evidence (ΔAICc ≥ 2), and one that adds a diffusion element must beat it by more than the parsimony window. At the end of the search, a neighbour is kept only if it also beats the best library model by ΔAICc ≥ 2. The search therefore changes the answer only when it finds evidence beyond the library, never inside its tie.

**Nesting-consistent fitting.** A circuit B contains a circuit A when one edit (removing an element or a whole arc and merging the series resistances left behind) turns B into A. At the global optimum B then fits at least as well as A, and the weighted RSS of equation (1) of the main text of two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant. A violation proves that the multistart missed B's optimum. After the library pass, every model is refitted one nesting level at a time, starting from the **embedding** of its best submodel (A's optimum on the shared elements, and the removed element at its null) and from three branches of it (the removed element at three magnitudes of its range). The refit uses local refinement only, without random starts. Inverted models are repaired the same way until no fit improves, and a new fit is kept only if its RSS is lower. Because the data-derived parameter ranges depend on the circuit's structure, the embedding widens B's ranges to contain A's optimum and searches the removed element's null beyond its range. The library's own ranges and random starts are unchanged. Two fits equal within $10^{-6}$ relative (plus $10^{-16}$ per point) count as equal, and every surviving inversion is reported as a warning, so the invariant can be audited.

[[REFERENCES]]
