# Extended supplementary material

This document keeps, unchanged, the material that the JES versions of the
manuscript and the supplementary material no longer print. Nothing was
deleted: Part A holds the passages moved out of the supplementary material
in the cut to 16 pages; Part B is the previous supplementary material,
complete; Part C holds the passages of the previous manuscript that are in
neither of the new documents. Registry values are rendered from
`paper/results_registry.json`; citations keep their keys of
`paper/references.json`. Section numbers (S1, S2, ...) in Parts B and C refer
to the previous supplementary material, reproduced in Part B.

## Part A. Passages moved out of the supplementary material

**Table A1. What common practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; the five best circuits |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1 024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | effective AICc, adjusted for correlated residuals; the support set is reported |
| prediction | in-band residual of the chosen fit | disagreement of the five best circuits at held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-circuit interpretation, kept apart |
| no answer | rarely reported | validity states with reasons; sealed prospective tests |

**Table A2. The mode on the public dummy cells (11 seeds, primary run).** Effective: the built network up to a response-equivalent form, a series lead inductance and a CPE read as a capacitor.

| spectrum | rule applied | Top-1 (mode) | state | effective | built elements |
| --- | --- | --- | --- | --- | --- |
| D1 `r-10kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.8 %, R1 −1.3 %, C1 −2.4 % |
| D1 `r-10kohm` | yes | `R0-p(R1,C1)` | noise correlated | yes | R0 +0.8 %, R1 −1.3 %, C1 −2.4 % |
| D1 `r-1kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | noise correlated | yes | R0 +0.7 %, R1 −1.3 %, C1 −2.3 % |
| D1 `r-1kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 −1.3 %, C1 −2.3 % |
| D1 `r-3kohm---c-1microfarad` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 −1.3 %, C1 −2.3 % |
| D1 `r-3kohm` | yes | `R0-p(R1,C1)` | `Resolved` | yes | R0 +0.7 %, R1 −1.3 %, C1 −2.3 % |
| D1 `r-47kohm` | no | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | no | – |
| D1 `sin-protoboard` | no | `R0-p(R1,C1)-p(R2,C2)` | not identifiable | no | – |
| D2 `pulse-excitation` | no | none | `DataInvalid` | no | – |
| D2 `hiadac-2-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | predictively equivalent | yes | – |
| D2 `hiadac-3-wire` | no | `R0-p(R1,C1)-p(R2,C2)` | not identifiable | yes | – |
| D3 `diode-0v` | no | `R0-L0-p(R1,C1)` | predictively equivalent | yes | – |

**Table A3. Secondary endpoints of the sealed test.**

| endpoint | engine | preceding release |
| --- | ---: | ---: |
| Top-5 contains the generating circuit, S in-library KK-consistent (200) | 184 | 167 |
| Top-1 recovery by stratum: none / proportional / floor / correlated / drift (40/80/40/40/40) | 37, 58, 25, 36, 26 | 32, 58, 26, 25, 15 |
| `Resolved`, S in-library, by the same strata | 24, 31, 9, 1, 1 | 0, 0, 0, 0, 1 |
| `Resolved`, S out-of-library (90) | 2 | 0 |
| five best circuits identical in 11 seeds (60) | 28 | 8 |
| mean pairwise Top-5 Jaccard (60) | 0.890 | 0.708 |
| summed run time, S / M / U / stability (s) | 27 633 / 33 916 / 20 050 / 165 820 | 5 042 / 5 189 / 3 393 / 26 345 |

**Candidates and pool refinement.** The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element, in series and in the Randles arrangement, and a two-arc circuit with a finite-length Warburg tail; inductive low-frequency points add two adsorption-loop circuits. The DRT is computed by Tikhonov-regularised non-negative least squares with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019]. A neighbourhood search fits the circuits one edit away from the three best distinct models and the best diffusion model and keeps a neighbour only if it beats its parent and the best library model by ΔAICc ≥ 2. Nesting-consistent fitting refits every model from the embedding of its best submodel (the submodel's optimum on the shared elements, the removed element at its null), so that $B \supset A \Rightarrow RSS_B \le RSS_A$; a surviving inversion is reported.

Frequency bands read from the exports: 14 spectra span 1 Hz to 100 kHz with 50 points (about ten per decade); the other four span 1 Hz to 500 kHz (100 points), 1 kHz to 499 kHz (50 points), 5 kHz to 100 kHz (100 points) and 5 kHz to 245 kHz (100 points). Each file is one sweep; no repeated measurement of a network is in the repository.

## Part B. The previous supplementary material

**Manuscript:** Topological instability and parameter identifiability in an
automated equivalent-circuit analysis engine.

### S1. Reproducibility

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

### S2. Datasets and roles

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

### S3. Outcome schema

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

### S4. Decision and coverage by bank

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

### S5. Hierarchical agreement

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

### S6. Certified-reference breakdown (BatteryDEV held-out)

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability. On development material the CPR is 86.5 % (2 551/2 950); on the held-out set it is 56.3 % (45/80), with 11.3 % (9/80) comparisons inconclusive because the reference fit is not certified, and the historical rule would report 66.3 % (53/80). On the held-out set most reference fits are certified (63 of 80), so most comparisons are conclusive; the 35 that are not positive are mostly circuits that neither reproduce nor dominate the reference.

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

#### Selection/reference 2 × 2

| split | both certified | selection only | reference only | neither |
| --- | ---: | ---: | ---: | ---: |
| development | 2 764 | 84 | 74 | 28 |
| held-out | 58 | 16 | 5 | 1 |

The development cells sum to 2 950 answered; the held-out cells to 80. The
19 development abstentions are `unknown`, not `failed`, and are outside the
table. Both fits are certified for most spectra (2 764 of 2 950 and 58 of 80).

### S7. Threshold curves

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

### S8. Identifiability pilot

100 spectra, 50 bootstrap samples [@efron1979], 21 profile points [@raue2009] (`paper/evidence/identifiability_pilot/summary.json`).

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

### S9. Internal baselines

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

### S10. Robustness

| experiment | sample | result |
| --- | --- | --- |
| multistart 16→1 024 | 20 spectra | within 1 % of the best objective on 65, 65, 75, 80, 85, 90, 90 %; same top-1 as 1 024 starts on 15, 13, 16, 17, 18, 19, 20 of 20 |
| seed 42 + 1–10 | 100 `batterydev500` spectra | same top-1 on 70.0 % (70/100); same structural class on 78.0 % (78/100); seed 42 best on 13.0 % (13/100); quadrants 70/0/30/0 stable/stable, stable/unstable, unstable/stable, unstable/unstable |
| Jacobian | 5 circuits, 3 scales, 4 steps | median $1.6 \times 10^{-9}$, p95 $1.6 \times 10^{-7}$, max $4.9 \times 10^{-4}$ on meaningful entries |
| weighting modulus vs unit | 30 spectra | same top-1 14/30; CPR 16/20 → 14/20 |

The multistart, weighting and Jacobian summaries are in
`paper/evidence/robustness/`; the seed quadrants are in
`paper/evidence/robustness/seeds/quadrants.json`. The best objective is the best
over all budgets, so the 1 024-start run does not always reach it. The top-1
changes with the weighting in 16 of 30 spectra: the ranking is sensitive to the
weighting, which is one more reason to report the model set.

Stability has three views: exact selected circuit 70.0 % (70/100), canonical topology
75.0 % (75/100) and structural class 78.0 % (78/100) on the 100-spectrum
`batterydev500` panel. The structural class is order-invariant, so a canonically
equal pair is always in the same class and the three counts are nested
(`scripts/reproduce/class_agreement.py`, from the per-run rows in
`paper/evidence/robustness/seeds/results.jsonl`). In the DRT ablation the two arms
agree on the selected circuit for 251/304 spectra, on the canonical topology for
273/304 and on the structural class for 287/304. Across the seeds, five transitions are alias-only and
25 are genuinely topology-unstable. The selected pools contain 10 alias reductions;
the separate candidate-pool audit counts 91 aliases. Seed 42 is the best objective on
13.0 % (13/100), with median rank 6 and median relative regret $2.0 \times 10^{-9}$. Median topology
entropy is 0 and median modal margin is 1.0.

Two further samples separate the multi-bank estimate from the stress test.
In the registry definitions (selected circuit after the parsimony window; first five distinct circuits of the full ranking; see "Stability by rank" below for the raw definitions of the main text), the 300-spectrum, 11-seed, 15-bank design gives 75.3 % (226/300) selected-circuit
stability, 53.3 % (160/300) ranked Top-5 stability and median Jaccard 1.000;
the 150-spectrum replication gives 72.7 % (109/150), 55.3 % (83/150)
and 1.000. The 100-spectrum × 20-seed battery campaign gives
79/100 raw Top-1 stability, 53/100 raw Top-5 stability,
53/100 policy Top-5 stability, median raw Jaccard 1.000
and median policy Jaccard 1.000. The three samples are not pooled:
the design sample is the multi-bank estimate, the 100 × 20 campaign is a two-source battery
stress test, and the `batterydev500` panel is deliberately enriched in hard cases. The 100 × 20
campaign ran in quick mode (`paper/evidence/stability_100x20_full/README.md`): 1 024 starts per
candidate, a library budget of four base candidates plus the reserved and evidence-gated circuits
(sixteen in full mode, `crates/eis-pipeline/src/config.rs`), no structural enumeration and no
uncertainty analysis. The `batterydev500` panel is noise-free data (S2), so its quadrants describe
the optimiser on exact curves.

The parsimony window is 8. On the development spectra, production differs from an
unprotected window-8 rule in 0.9 % (27/2 950) selections. The strict rule that never
promotes across a diffusion drop would lower agreement: on the 1 310 label-eligible answered
development spectra (canonical and class agreement need a published label), canonical
agreement is 48.4 % (634/1 310) with the strict rule and 49.9 % (654/1 310)
without it, and class agreement 50.3 % (659/1 310) and 51.8 % (679/1 310); on all
2 950 answered spectra the diffusion-containing selection rate is 38.3 % (1 129/2 950)
and 41.8 % (1 234/2 950). The window is a declared policy trade, not an optimum.

#### Stability by rank, support set and fixed candidate pool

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
replication samples (75.3 % (226/300) and 53.3 % (160/300) for the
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

![fig03_quadrant](../paper/figures/final/fig03_quadrant.png)

![fig07_drt](../paper/figures/final/fig07_drt.png)

### S11. Frequency holdout

| scheme | coverage | median relative RMSE |
| --- | ---: | ---: |
| interleaved | 100.0 % (24/24) | $4.61 \times 10^{-3}$ |
| block | 79.2 % (19/24) | $8.78 \times 10^{-4}$ |
| high tail | 100.0 % (24/24) | $3.34 \times 10^{-2}$ |
| low tail | 100.0 % (24/24) | $1.39 \times 10^{-2}$ |
| random 1–5 | 75.0–95.8 % | $6.70 \times 10^{-4}$–$4.95 \times 10^{-3}$ |

Each scheme attempted 24 spectra; the per-spectrum errors are in
`paper/evidence/frequency_holdout/per_spectrum.csv` and the summary is
`paper/evidence/frequency_holdout/summary.json`. Production answers 198/216
runs, with median relative RMSE $2.63 \times 10^{-3}$; the raw AICc winner is evaluated on 216/216,
with $3.72 \times 10^{-3}$. On the 198 runs that production answers, the two select the same circuit,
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

### S12. External tools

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
parameter recovery $5.92 \times 10^{-4}$. The harmonised track starts AutoEIS from the engine's stored fits of the shared circuits. Under the registered minimum-RMSE rule AutoEIS recovers the generating circuit more often than EIS-Infer; this is not evidence of a better fit, because its median selected RMSE is the higher one, and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. On the 147 harmonized spectra the top-1 agreement is 35.4 % (52/147), the
generating topology is recovered on 19.0 % (28/147) (EIS-Infer) vs 40.1 % (59/147) (AutoEIS), and
the median selected relative RMSE is $5.40 \times 10^{-3}$ vs $5.73 \times 10^{-3}$. Ranking the same stored EIS-Infer fits by AICc instead of minimum RMSE recovers the generating topology on 79.6 % (117/147) (`paper/evidence/harmonized_150/aicc_rescore.json`); over the full stored pool without the parsimony window it is 99/147, and with the production parsimony window 87.8 % (129/147). The shared set holds
only seven simple topologies (blocking, one-arc and two-arc) drawn from the same families
that the EIS-Infer library contains, so this track tests ranking among given
candidates and not circuit discovery.

In AutoEIS 0.0.44 the one-call workflow `perform_full_analysis` raises `NotImplementedError` ("This function has some issues and is not yet ready to use"). The API reference lists the function, but the README and the example notebooks of that release do not use it; the controls use the step-by-step functions on given circuits.

### S13. Expert panel

No expert annotation was collected. The bank, workbook, protocol and scorer
are shipped; the absence is a principal limitation and no expert number is
used.

### S14. Reproduce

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

### S15. Grammar, canonicalisation and aliases

The circuit DSL is a series/parallel expression grammar with `p(a,b)` for a
parallel group and element codes `R`, `C`, `L`, `CPE`, `W`, `Wo`, `Ws`
and `G`. Commutative children are sorted before comparison and numeric
instance labels are dropped. The canonical signature groups equivalent
spellings; it is not a claim of physical equivalence.

The seed campaign shows 70.0 % (70/100) exact stability, 75.0 % (75/100) canonical
stability and 78.0 % (78/100) structural-class stability (see S10). Five transitions
disappear under canonicalisation and 25 remain genuine topology changes. The
candidate-pool audit counts 91 aliases across 100 spectra; the selected pools contain 10.
Aliases are reported, not hidden.

### S16. Diagnostic consensus

The four diagnostic selectors are modal topology, best observed objective,
median AICc by topology and frequency prediction. Their agreement with seed
42, median relative RMSE and complexity are in
the stability evidence under `paper/evidence/`. None is a production
policy. The independent stability-confirmation set does not exist; the
consensus thresholds remain provisional.

### S17. Re-evaluation sets and the sealed test

The four re-evaluation sets are pairwise disjoint by construction; the manifests in
`paper/manifests/` record the exclusions. The opening record of each set pins the SHA-256 of its sealed manifest; for sets A, B and C these are the byte-exact originals in `paper/manifests/sealed-originals/`, whose relabelled copies sample the same spectra (`scripts/paper/seal_check.py`, run by `make check`). Every set was opened while the engine was developed, so its values are development estimates. The gates
(`paper/evidence/confirmation-set-b/gates.json`) are coverage of at least 90 % (every rate carries a Wilson 95 % interval [@wilson1927]),
a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design
median, $5.93 \times 10^{-3}$) and a reason code on at least 99 % of the answers.

| set | report coverage | median held-out relative RMSE | Top-1 / Top-5 label agreement | structural insufficiencies | gates |
| --- | --- | --- | --- | --- | --- |
| First re-evaluation set (150) | 97.3 % (146/150) | $4.79 \times 10^{-3}$ | - / 95.0 % (19/20) | 4 | pass |
| Set A (150) | 96.7 % (145/150) | $5.38 \times 10^{-3}$ | - / - | 3.3 % (5/150) | pass |
| Set B (150) | 96.7 % (145/150) | $5.27 \times 10^{-3}$ | 50.0 % (5/10) / 80.0 % (8/10) | 3.3 % (5/150) | pass |
| Set C (100) | 96.0 % (96/100) | $6.39 \times 10^{-3}$ | - / 100.0 % (6/6) | 4.0 % (4/100) | pass |

MRR of set B: 0.650. The Top-k endpoints are secondary because the
labelled denominators are 10 and 6 spectra.

#### Spectra used for tuning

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

#### Bank composition of sets B and C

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

#### The sealed test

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
| `graphene-epoxy-corrosion` | Zenodo 10.5061/dryad.mkkwh70vk [@xu2020graphene] |
| `jaric-mmp2` | Zenodo 10.5281/zenodo.13857064 [@jaric2024mmp2] |
| `liion-100kcycles` | Figshare 10.6084/m9.figshare.32787192 [@roy2026lic] |
| `multistage-aging` | Mendeley Data 10.17632/mn9fb7xdx6.3 [@rashid2023aging] |
| `nasa-pcoe` | NASA Ames Prognostics Data Repository, Battery Data Set [@saha2007nasa] |
| `neural-electrode-eis` | Zenodo 10.5061/dryad.8931zcrvw [@osullivan2024neural] |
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

#### Scope of the Lin-KK test

The engine evaluates quality control and Lin-KK on the full ingested spectrum, also when a
frequency split is used. In the four re-evaluation sets every spectrum passes Lin-KK or passes
conditionally; their 15 `DataInvalid` spectra are all flagged by the sweep-drift test, and all
15 are still answered. `eis diagnose` on the full spectra gives the same verdict as the stored state
on every spectrum (`paper/evidence/linkk_scope.json`).

#### Validity states in the frozen sets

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

#### How often a spectrum is `Resolved`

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

#### Consensus axis on the critical 100 × 20 sample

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

### S18. Equations and implementation anchors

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

### S19. Scope of the report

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
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 equals the generating circuit in 70.7 % (215/304) → 61.2 % (186/304) |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc on shared candidates / AICc on the full pool / production | Top-1 equals the generating circuit in 28 / 117 / 99 / 129 |
| parsimony window | 1 310 labelled development spectra | strict rule off → on | canonical agreement 49.9 % (654/1 310) → 48.4 % (634/1 310) |

Sources: `paper/evidence/seed_budget/summary.json`, `paper/evidence/robustness/weighting/`,
the DRT ablation (Figure S2), `paper/evidence/harmonized_150/aicc_rescore.json` and the
parsimony evidence of S10.

### S20. Candidate sources, neighbourhood search and nesting-consistent fitting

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

### S21. Physical circuits of known topology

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
| P1 | Top-1 has the constructed canonical topology in ≥ 75 % | 0/11, fail |
| P2 | constructed topology in the raw Top-5 of every spectrum | 0/11, fail |
| P3 | no `Resolved` verdict on a wrong network | 0/11, pass |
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
residual is below $10^{-3}$ (residuals $2.3 \times 10^{-4}$–$9.9 \times 10^{-4}$; built-network residual $6.6 \times 10^{-4}$–$8.2 \times 10^{-4}$ below 1 Hz and
$1.8 \times 10^{-3}$–$3.0 \times 10^{-3}$ above 1 kHz; relative RMSE $1.6 \times 10^{-3}$–$2.1 \times 10^{-3}$) is below the tightest impedance-accuracy contour that
instrument makers publish (0.3 % in magnitude, 0.3° in phase [@biologic2019an54]) and 2.0–7.4 times the
Lin-KK residual.

**Post-hoc reading** (`scripts/test5/posthoc.py`, `paper/evidence/test-5/posthoc.json`; written after
the opening, not an endpoint). In 6/8 D1 runs all three built elements are in the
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

On D1 and D2, the built network up to these equivalences is the Top-1 of 8/11 spectra
with the mode and 3/11 without; the protocol's gates would read P1
6/11, P2 6/11, P3 0/11 wrong `Resolved` runs and P4 0/11.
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
| Top-1 is the built network up to equivalence, leads and loss | 14/40 | 39/40 |
| Top-1 equals the canonical built topology | 0/40 | 15/40 |
| `Resolved` with a Top-1 other than the schematic (equivalence and leads accepted) | 7/40 | 13/40 |
| the same, a CPE also read as a capacitor | 2/40 | 1/40 |

The class match is gained on 25 spectra and lost on 0 (exact one-sided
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
level the reserve candidate alone gives 2/11, adds nothing to the rule and costs the
breadboard spectrum, to which it adds an ideal arc. With both, the canonical Top-1 is stable in all 11 seeds
for 10/11 spectra.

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
| E1, Top-1 recovery on S | 156/200 | 156/200 |
| raw Top-5 recovery on S | 184/200 | 184/200 |
| E2, stable selections (11 seeds) | 43/60 | 45/60 (2 gained, 0 lost) |
| E3, correct `Resolved` on S | 59/65 | 59/65 |
| M, answered / median held-out RMSE | 146/150 / $5.66 \times 10^{-3}$ | 146/150 / $5.66 \times 10^{-3}$ |
| U, answered / median held-out RMSE | 114/150 / $6.11 \times 10^{-3}$ | 114/150 / $6.11 \times 10^{-3}$ |
| U, `Resolved` | 8/150 | 13/150 |

**Clean battery spectra.** The precondition of the rule holds for 7 089/28 067 stored runs of the
default engine in the paper's campaigns (`precondition.json`, per tree). From the stored bank runs whose
Lin-KK residual is at most 0.00075, 80 spectra were drawn (seed 7): 30 `batterydev500`, 15 `mustafa-lfp`,
10 `galeotti-lipo`, 10 `batterydev-all`, 10 `buchicchio` and 5 `single-dispersion`. Each was run once with
the default engine and once with the mode, with the held-out split of the paper's single runs. The rule
applied to 25/80 (10 `galeotti-lipo`, 8 `buchicchio`, 4 `single-dispersion`, 3
`mustafa-lfp`). Label agreement was
10/80 and 10/80, answered spectra 69 and 69, `Resolved`
13/80 and 23/80. 11/25 applications
removed an arc (6 `galeotti-lipo`, 3 `single-dispersion`, 2 `mustafa-lfp`); for example, two ZARC arcs of
a lithium-polymer cell become one. Where the rule applied, the held-out relative RMSE had a median of
$2.54 \times 10^{-3}$ and a maximum of $4.49 \times 10^{-3}$, above the accuracy in 3 of 17 spectra with a
held-out subset.

#### The laboratory dummy-cell test (sealed)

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
| Q1 Top-1 is the effective network | 4/10 | 4/10 | ≥ 75 % (both fail) |
| Q2 constructed network in the raw Top-5 | 8/10 | 9/10 | ≥ 90 % (released fails, mode passes) |
| Q3 `Resolved` on a wrong network | 0/17 | 1/17 | none (released passes, mode fails) |
| Q4 noise-free flag | 0/18 | 0/18 | none (both pass) |
| Top-1 is the exact schematic (no gate) | 0/10 | 2/10 | — |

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

### S22. Analyses reported outside the main text

The main text reports three experiments. The analyses below support them and are reported here in full.

#### The ranking rule changes the answer

The harmonised track asks one question: with the same seven simple candidate circuits, the same 147 synthetic spectra and the same starting points, how much does the rule change the answer? Its registered rule is the minimum relative RMSE, a rule that can be applied identically to the fits of both tools. An unpenalised error favours the larger of nested circuits, and the result shows how strongly: the generating circuit is selected for 19.0 % (28/147) of the spectra by the engine and 40.1 % (59/147) by AutoEIS (Figure S3C). This difference should not be read as evidence of a better fit: AutoEIS has the higher median selected relative RMSE ($5.73 \times 10^{-3}$ against $5.40 \times 10^{-3}$), and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. Ranked by AICc, the same stored fits of the engine give 79.6 % (117/147) (the full candidate pool and the parsimony window are in S12). The AICc rows are a post-hoc analysis of the same fits. Together with the weighting test, the track shows that a reported circuit is conditional on the ranking rule and the error model; it is not a comparison of tools.

![fig06_external](../paper/figures/final/fig06_external.png)

#### Predictive spread against held-out error

The spread of the five models tracks the held-out error without bounding it (main text).

![fig04_top5](../paper/figures/final/fig04_top5.png)

#### Coverage and prediction error of the re-evaluation sets

![fig08_confirmation](../paper/figures/final/fig08_confirmation.png)

#### Candidate sources and what the report does not offer

DRT is kept only as a source of candidates: removing it lowers the Top-1 generating-topology recovery on 304 synthetic spectra from 70.7 % (215/304) to 61.2 % (186/304) (Figure S2). The start budget, the error weighting, the ranking rule and the parsimony window change the answer by the amounts in Table S4 (S19). The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology: the prediction output is a disagreement, abstention is reasoned per spectrum, and the support set is descriptive (S19).

## Part C. Passages moved out of the previous manuscript

#### Introduction: existing practice, scope and terms

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1 024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc, a quasi-likelihood form adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism: its only physical check is a small sealed test on public measurements of dummy cells built from resistors, capacitors and a diode, and no mechanism-controlled electrochemical measurement was made. The instability is measured with one engine; the external controls fix the circuit and compare fits, not searches.

#### Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions; it is an internal check, not a physical validation. On synthetic spectra, **generating-topology recovery** (Top-1 or Top-5 recovery) means that the selected circuit, or one of the Top-5, has the canonical topology of the generating circuit, that is, the syntax that produced the data; it is not the identification of a mechanism, and a circuit with the same response but another topology counts as a miss. On measured spectra with a published circuit, the same comparison is called **label agreement**.

A report carries three separate objects, never mixed here (Table 3, Figure 1B): the **operational status** (`Valid`, `Qualified` or `Rejected`), which decides whether a report is issued; the **validity state**, the first of nine checks that gives a reason not to trust a single circuit, where a run that passes all nine is **`Resolved`**: one topology survives the computational cascade under the declared library and error model, which does not mean that a mechanism has been identified; and the **consensus state** across seeds (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which describes agreement between seeds, not validity.

#### Methods: software, data, ranking assumptions, instrument-accuracy mode and evaluation

**Software.** Every result of the default engine comes from one build, the version released with the paper (repository commit `0393674`, binary SHA-256 `79d228d6…`; Data and code availability). The exploratory accuracy-aware re-evaluation uses a later build of the same engine (commit `e7e6566`; its binary hash is recorded with the evidence), whose default reports are byte-identical to the released build on the 202 spectra checked (supplementary material, S21). The equation-equivalence and `pyimpspec` same-topology controls do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test also runs a comparator build named in its protocol.

#### Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Every partition except the sealed test was available while the engine was developed, so its results are development estimates: the development datasets, the internal held-out set, the additional measured datasets (unlabelled), the stability samples and the re-evaluation sets. The internal held-out set, a leave-family-out dataset, was not fitted during development but its results were consulted. The sealed test is the only prospective evaluation.

Two further datasets are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of the 499 answered development spectra and 53 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these datasets are results on synthetic data. The engine recognises such spectra and ranks them on a separate basis. Table 2 therefore separates measured, synthetic and noise-free spectra.

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out set, development-exposed | prediction and reference agreement |
| additional measured datasets | 636 measured | unlabelled, development-exposed | report coverage and workflow |
| synthetic, known generator | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds, quick mode; development data | stress test (not a multi-dataset estimate) |
| design / replication | 300 + 150 | 15 datasets, 11 seeds, full mode | multi-dataset stability estimate |
| re-evaluation sets | 150 + 150 + 150 + 100 | frozen sets, development-exposed | identifiability campaign; coverage and prediction |
| sealed test | 330 synthetic + 150 + 150 measured; 60 for stability | frozen and pushed before it was run, opened once; measured parts from known datasets | prospective verdict precision, report coverage, stability |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion dataset [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

#### Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (supplementary material, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes and a structural enumeration. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element, both in series and in the classical Randles arrangement, and a two-arc circuit with a finite-length Warburg tail; inductive low-frequency points add two adsorption-loop circuits (supplementary material, S20). The DRT is computed by Tikhonov-regularised non-negative least squares (TR-NNLS) with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms. Several of these sources and the ranking and pool-refinement policies described below are domain rules; how much each contributes is measured for DRT, the parsimony window and the start budget (supplementary material, Table S4).

#### Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before any split, so that deliberately held-out frequencies are not mistaken for acquisition gaps, as a descriptive penalty score (points, span, density, duplicates, gaps, outliers, noise, continuity, drift, saturation and sign mix), not a probability. The Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model of Agarwal et al. [@agarwal1992], is also evaluated on the full spectrum. It decides consistency: a Wald–Wolfowitz runs test on the signs of its residuals separates structure from noise, and a residual above the pass limit whose signs look random ($z > -1.96$) is a conditional pass. When the violation is confined to one edge, the band that remains consistent (at least two-thirds of the points and two decades) is fitted. One extra regressor, $t_k \hat Z_k$, detects an impedance that changes linearly over the sweep (F > 15 and a change above 2.5 %). A Lin-KK residual below $10^{-5}$, or one that still falls with the ladder size below $6 \times 10^{-4}$, flags a spectrum without measurement noise. The thresholds are in the supplementary material (S18).

`DataInvalid` therefore records a **measurement-validity concern**: failed quality control, a Kramers–Kronig inconsistency that is not confined to one edge, or drift. It does not prove the measurement wrong, and a drifting spectrum still receives its model set.

Training sufficiency applies only when a held-out split is requested. It is computed on the training indices: a subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. A spectrum analysed without a split is fitted on all its points and cannot receive this state.

#### Fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart (1 024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is stricter than **admissibility**, the bar for ranking and for the support set: a fit is admissible when it converged, its residuals are finite, it was not discarded and its relative RMSE is at most 0.1. A parameter at a bound therefore removes a fit from the certified set but not from the ranking. It counts as not determined, so a primary model that carries one stops at `ParametersNotIdentifiable` (40 of the 132 measured spectra of the sealed test that stop there; such a fit is admissible but not certified). Certification is an internal acceptance check, not a physical validation; the results that depend on the 0.1 limit are reported over a range of limits (supplementary material, S7).

#### Ranking and its assumptions

**The ranking statistic.** Candidates are ranked by an effective AICc, a quasi-likelihood form of the corrected Akaike information criterion [@akaike1974; @hurvich1989; @burnham2002] adjusted for serially correlated residuals, with two real observations per frequency. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019]; equation (2) adds to that setting an approximate correction for serial correlation:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

Equation (2) follows the QAICc form described by Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by a variance-inflation factor $\hat c$, and the small-sample term keeps the nominal $n$. In the classical QAICc, $\hat c$ measures overdispersion with respect to a base likelihood; here it is used as an approximate correction for serial correlation of the errors across frequency, so equation (2) is an adaptation of that form, not the classical criterion. If the residuals follow a stationary Gaussian AR(1) process with lag-one correlation $\rho$, the probability that two consecutive residuals change sign is $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$; the effective fraction of independent observations of such a process is $f = (1-\rho)/(1+\rho)$. The engine measures $p$ on the residuals of the Lin-KK fit, not of each candidate. The Lin-KK model is a flexible Kramers–Kronig-consistent description of the same spectrum and does not depend on the candidate, so one common factor is applied to every candidate, preserving comparability of the adjusted scores [@burnham2002]; a factor estimated from each candidate's own residuals would reward the circuits that fit worst. Negative correlation is not credited ($p$ is capped at 1/2), and $f$ is floored at 0.2, that is $\hat c \le 5$, because a variance-inflation factor much above about 4 points to a structural lack of fit rather than to correlated noise [@burnham2002] (supplementary material, S17). A spectrum without measurement noise keeps $f = 1$, and a residual floor of $10^{-5}$ per observation is added to its RSS, so fits below that floor tie on likelihood and the parameter count decides. The conventional thresholds 2 and 8 are adopted as declared policy thresholds on this adjusted scale; they are not re-calibrated for the correlation correction. Throughout the paper, AICc and ΔAICc denote the effective values of equation (2). Here $k$ counts the circuit parameters only; the common error variance is profiled out and adds the same constant to every candidate, so it does not change the order. Two further approximations are declared. First, the residuals of the Lin-KK model are not pure measurement noise: its ladder of RC terms leaves a small oscillation of its own, so $p$ is a pragmatic proxy of the correlation, not a clean estimator. Second, $(1-\rho)/(1+\rho)$ is the effective sample fraction for estimating a mean under AR(1) errors; it is used here as a heuristic discount of the likelihood term, not as an exact effective size for a nonlinear fit. Equation (2) is a declared, approximate correction, not a full error model.

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model in which the real and imaginary residuals at each frequency are zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Three assumptions follow. Proportional noise is assumed, not measured. The errors of the real and the imaginary part at one frequency are taken as independent, so each frequency contributes two observations; the Kramers–Kronig relations couple the expected values of the two parts, not their measurement errors, and independent errors of equal variance are the usual description of potentiostat noise [@orazem2008; @agarwal1992]. Errors across frequencies may be correlated, and equation (2) discounts that correlation through one lag of the Lin-KK residual signs only; when the correlation is significant (runs test $z < -1.96$ on a noisy spectrum), the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to these choices is measured directly: changing to unit weighting changes the Top-1 for 16 of 30 spectra (supplementary material, S10), and ranking the same fits by AICc instead of minimum RMSE changes the generating-topology recovery from 19.0 % (28/147) to 79.6 % (117/147).

The **raw Top-5** is the order of equation (2) after admissibility and removal of duplicates. The default parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop. Adequacy comes before parsimony: if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. The **policy Top-5** applies this window and is reported beside the raw one.

The **support set** is the admissible candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Instrument-accuracy mode.** Equation (2) judges a model against the measurement noise only; it has no term for the accuracy of the measurement. An optional, exploratory mode (`--instrument-accuracy`) adds one; it is off by default, its prospective test on laboratory dummy cells did not support it (Results), every result outside the physical-circuit analysis and supplementary material S21 is from the default engine, and the mode's code leaves the default reports byte-identical. It uses a **declared relative accuracy floor** $a$, by default 0.003 of $|Z|$: an assumed generic floor of the order of the tightest contours that instrument makers publish [@biologic2019an54], neither a vendor contour, which varies with frequency, impedance and current range, nor the accuracy of the experiment; a deployed version would take $a(f, |Z|, \text{range})$. The mode combines two interventions. The **accuracy-aware selection rule** applies to a measured spectrum that passes Lin-KK with a relative residual of at most $a/4$: among the submodels of the AICc winner (the reductions and CPE-to-capacitor specialisations above that keep its series resistance), the one with the fewest parameters whose relative RMSE is at most $a$ becomes the primary model; the raw Top-5 is kept and the replaced winner is named in a warning. The **ideal-network reserve candidate** keeps a slot for the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)`, which the DRT does not always resolve. Structure that changes the impedance by less than $a$ is then not attributed to the cell, whether it comes from the measurement chain or from the cell itself (supplementary material, S21).

#### Refining the pool

A neighbourhood search (supplementary material, S20) fits the circuits one edit away from the best models and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$. A violation proves a missed optimum, so every model is refitted from the embedding of its best submodel, and an inversion that survives is reported. This turns a property of the global optimum into an auditable check of the multistart.

#### Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1 024 starts and its own random stream, aggregated by canonical topology. The design and replication samples and the sealed stability subset run in full mode. The critical 20-seed campaign runs in the engine's quick mode, with 1 024 starts but a smaller library budget and no structural enumeration (supplementary material, S18). Every pair of seeds whose selected circuit differs is classified by the engine as an **AICc-order change** (each seed's selection is in the other seed's raw Top-5, in a different order), a **candidate-set change** (one seed's selection is absent from the other seed's raw Top-5) or an alias. A candidate can be absent from a Top-5 because it was not generated, not certified or ranked below fifth, so a finer decomposition over the whole fitted pool is also reported (supplementary material, S10). Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (supplementary material, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$, with $\Delta Z$ the spread of the real and imaginary parts combined. The held-out layer has a limited role, stated here once. It does not validate a topology: an in-band held-out point is an interpolation that a flexible circuit passes easily. It does not calibrate uncertainty: the spread is not an interval. It answers one question, whether the competing hypotheses have observable consequences inside the measured band, and so separates an ambiguity that changes predictions from one that does not. The 20 % limit on the spread is a declared value, not one calibrated against error. The split is an evaluation device; a report without a split is fitted on every point.

**Parameters** are diagnosed on two separate layers. For the decision, profile likelihood is the criterion: every admissible model within ΔAICc 8 of the best (at most five) receives a check in which each parameter is fixed at half and at twice its value and the others are refitted; the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, with the nominal $2N$ observations rather than the effective number of the ranking (a deliberately permissive choice: the effective number would widen the interval and leave more parameters undetermined), that is, when the data determine it within a factor of two. A parameter at its bound, or with a failed refit, counts as not determined (supplementary material, S18). A model is identifiable only when all its parameters are, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. Parasitic and electrochemical elements thus have the same veto; on the measured spectra of the sealed test, the inductance is never the only undetermined parameter. For the descriptive identifiability campaign, the weighted Jacobian rank, the relative covariance and the bootstrap [@raue2009; @efron1979] add auxiliary evidence and assign `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, a **cross-topology flag** (`topology_dependent` in the report) marks a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. It is an interpretational flag, not an identifiability state, and it does not enter the validity cascade (the `TopologyDependent` validity state is a different check, Table 3). Both layers are screening states, not calibrated against a ground truth of identifiability (supplementary material, S8). Parameters are never averaged across circuits.

#### External controls

The external tools answer three separate questions, and no row is a performance ranking. **Are the equations right?** The element equations are evaluated by an independent implementation (`pyimpspec`). **Is the fit right?** The same circuit and data are fitted by each tool (`pyimpspec`, `impedance.py`, AutoEIS). **Does the rule matter?** The same candidates and starting points are ranked by one rule (harmonised ranking). AutoEIS is used only for the same-topology and harmonised-ranking controls; no comparison of each tool's own workflow, budget or speed is reported, because the tools search different libraries and AutoEIS cannot express the W, Wo, Ws and Gerischer families. A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

#### Re-evaluation sets and the sealed tests

Four re-evaluation sets of 100 to 150 spectra were frozen apart from the development data and opened while the engine was developed; their values are development estimates, not confirmations, and they are reported in the supplementary material (S17).

The **sealed test** is the only prospective evaluation, and it is a within-domain test. Its protocol fixed the sample, the endpoints, the gates and the analysis code before the engine was built, and was committed to the public repository; the engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It was the fourth sealed sample of the project: three earlier samples, opened once each on earlier versions of the engine, failed their gates (supplementary material), and the released engine is the first that passed. It has three parts, frozen with a recorded seed: S, 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes, with no noise or with proportional, floor-type, serially correlated or drifting noise); M, 150 never-opened spectra of two measured datasets (`soec-graz-stack` [@subotic2023soec], `metsupercap-edlc` [@zucca2025metsupercap]); and U, 150 never-opened spectra of 19 further measured datasets [@selim2026ammonia; @bera2026bronze; @buchicchio2022; @monrealtrigo2026candida; @mclamore2024cavallaro; @taubmann2026flexum; @xu2020graphene; @jaric2024mmp2; @roy2026lic; @rashid2023aging; @saha2007nasa; @osullivan2024neural; @marrero2025organ; @dellosa2025single; @wang2025skin; @falagario2026tissue; @kollmeyer2018; @moertelmaier2025cells21700; @zhang2020zhu]. Every dataset of M and U had other spectra available during development, so the test measures transfer to unseen spectra of known measurement domains, not to a new laboratory, instrument or chemistry. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets. Spectra of S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent).

Each endpoint has a pass criterion fixed in the protocol (its gate), and all of them had to pass (Table 5): generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). The comparator is a build named in the protocol, the engine's preceding release, run with the same configuration. **One gate was amended.** The protocol's coverage gate for U was an absolute 90 %; before the opening, and without access to the sealed spectra, it was replaced in a recorded deviation by superiority over the comparator. Both gates are reported, and under the original one E7 fails.

**The physical-circuit test.** A second sealed test, a prospective stress test rather than a performance validation, runs the released engine on public measurements of electrical networks built from discrete components, whose topology is known by construction and whose noise and parasitics are those of a real instrument. Its protocol, analysis code and populations were committed before any run; the source files, the imported spectra and the engine binary were bound in a separate pushed commit; and it was opened once. D1 is a Randles dummy cell, `R0-p(R1,C1)` with nominal 100 Ω, 1 kΩ and 1 µF, measured eight times with a potentiostat from 100 kHz to 0.1 Hz [@miranda2026dummy]. D2 is the Beaunier model of a coating [@beaunier1976], `p(C1,R1-p(R2,C2))` with resistances of gigaohms, measured by a pulse method and by a high-impedance analyser with two- and three-wire probes [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]. D3, a secondary population with no gate, adds a diode to a series RC [@lentka2021diode]. Every spectrum is run with 11 seeds, full mode and no split. The test passes when, on the 11 spectra of D1 and D2, the Top-1 has the constructed canonical topology for at least 75 % (P1), the constructed topology is in the raw Top-5 of every spectrum (P2), no `Resolved` verdict names a wrong network (P3), and no spectrum is flagged as noise-free (P4). Two deviations, on the import of D3 and on the licences, were recorded before the opening (supplementary material, S21).

**The laboratory dummy-cell test.** A third sealed test was frozen and pushed before any engine had seen its spectra: 18 spectra of networks built from discrete components and measured in the authors' laboratory, with their topology written in each file name; their nominal values were not recorded. Ten are networks the library can name, series RC, parallel RC and two RC arcs in series (L1–L3); seven place an inductor in parallel with a capacitor (L4, L5), which the library cannot express; one network was not recorded (L6). The protocol tests the instrument-accuracy mode as the candidate and runs the released engine as its comparator, both with 11 seeds, full mode and no split. Its yardstick is the effective network: the Top-1 counts as correct when it is the constructed network up to a response-equivalent form, a series lead inductance and a lossy capacitor. It passes when the Top-1 is correct in this sense for at least 75 % of L1–L3 (Q1), the constructed network is in the raw Top-5 of at least 90 % (Q2), no `Resolved` verdict names a wrong network (Q3) and no spectrum is flagged as noise-free (Q4) (supplementary material, S21).

#### Report status and decision states

The operational status is `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A report is issued, and the spectrum counts as answered, unless its status is `Rejected` or its training subset is structurally insufficient. **Coverage** in this paper is report coverage, the share of spectra that receive a model set and a reason code; it is not single-topology coverage, the share that is `Resolved`, which is reported separately. A spectrum can therefore be answered and still carry a validity state such as `DataInvalid` or `LibraryInsufficient`: the status says whether a model set is returned, the validity state says whether one circuit of it can be trusted.

The **validity state** applies to every run: nine checks run in a fixed order, the first that holds sets the state, and a run that passes all nine is `Resolved` (Figure 1B, Table 3). The competition checks (5, 7 and 8) read the support set and apply only when it contains more than one topology. State counts describe the first check that holds and are therefore order-dependent: only that check is recorded as the state, so a run counted as `ParametersNotIdentifiable` may also meet the conditions of later checks. Every condition is also evaluated on its own, on the same support set, and their co-occurrence on the design sample is tabulated in the supplementary material (S10). The **consensus state** needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. A stable consensus is agreement between seeds, not a validity verdict.

**Table 3. Validity states and consensus states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | a measurement-validity concern: quality control, a Kramers–Kronig inconsistency or drift |
| validity | 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate passes the ranking acceptance check, the best fit is above the absolute limit, or no candidate reproduces a noise-free spectrum exactly |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the support set holds several topologies whose spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model, parasitic elements included, is not determined within a factor of two or lies at its bound |
| validity | 7 | `TopologyDependent` | the support set holds several topologies, and some identify their parameters while others do not (spectrum level; distinct from the parameter-level cross-topology flag of Figure 4) |
| validity | 8 | `PredictivelyEquivalent` | the support set holds several topologies whose held-out spread is within the limit; in a single run without held-out frequencies, several supported topologies give this state as well, because one run cannot single one out |
| validity | 9 | `NoiseCorrelated` | the residuals are serially correlated, so the ranking's independence assumption fails |
| validity | – | `Resolved` | one topology survives all nine checks under the declared library and error model |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

---

#### Results as previously written

Table 4 gives the headline outcomes. The main text reports three experiments: the stability of the selection across seeds, with its causes; the sealed test of the verdicts; and the test on physical circuits of known construction. Two short sections on prediction and on parameters support the reading of the first. The ablations of the ranking rule, the error weighting, the start budget and the candidate sources, and the re-evaluation sets opened during development, are in the supplementary material (S22, Table S4); they change the selected circuit, which is one more reason to report the competing set.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Raw Top-1 stable in all 20 seeds | 79/100 |
| Raw Top-5 stable in all 20 seeds | 53/100 |
| Policy Top-5 stable in all 20 seeds | 53/100 |
| Seed pairs with a candidate-set change / an AICc-order change | 8.0 % (1 524/19 000) / 0.1 % (20/19 000) |
| Harmonised generating-topology recovery: minimum-RMSE rule / AICc rule, same fits | 19.0 % (28/147) / 79.6 % (117/147) |
| Parameter states (within-model stable / cross-topology flag / bound / non-identifiable) | 3 066 / 2 070 / 432 / 871 |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | 80/100 / 15/100 / 5/100 |
| Re-evaluation sets B and C, report coverage | 96.7 % (145/150) and 96.0 % (96/100) |
| Sealed test: synthetic-topology precision of `Resolved` / report coverage on M / on U | 90.8 % (59/65) / 97.3 % (146/150) / 76.0 % (114/150) |
| Physical-circuit test: Top-1 is the schematic topology / wrong `Resolved` | 0/11 / 0/11 |
| Dummy cells, nominal network up to equivalence, leads and capacitor loss: default / exploratory accuracy-aware re-evaluation | 3/11 / 8/11 |
| Laboratory dummy cells (sealed): effective network is the Top-1 / in the Top-5 / wrong `Resolved` | 4/10 / 8/10 / 0/17 |

#### Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most $1.53 \times 10^{-15}$, against a tolerance of $10^{-6}$. With the same circuit and data, `pyimpspec` fits 100.0 % (480/480) synthetic spectra with a median relative RMSE of $5.69 \times 10^{-3}$, `impedance.py` reaches the same median relative RSS as the engine ($3.111 \times 10^{-5}$) on 48 spectra, and AutoEIS reaches $5.59 \times 10^{-3}$ against $5.45 \times 10^{-3}$ for the engine on 21 (Figure S3A–B; supplementary material, S12). These controls support the fitting implementation; they say nothing about selection.

#### A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (supplementary material, S14). The three best circuits, `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$); the first two are the same response, because R2 fits at about forty times the largest measured impedance, so its parallel branch reduces to CPE2. Beyond the band, the three circuits depart from each other by up to 2.4 % in |Z| one decade below the lowest measured frequency, an extrapolation that the in-band data cannot arbitrate. The primary model's parameters fall into all three cases a reader must tell apart: four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable. The report is `Valid`: the selection passes its acceptance checks, while the parameter states tell the reader which of its values to read and which not.

![fig_case_nyquist_bode](../paper/figures/final/fig_case_nyquist_bode.png)

#### The best-ranked circuit is more stable than the model set

The contrast between the winner and the competing set holds in every sample evaluated here (Table 4, Figure 3). In the critical campaign, 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) fitted with 20 seeds in quick mode, the raw Top-1 is the same in every seed for 79/100 spectra, the support set (ΔAICc ≤ 8) for 58, the raw Top-5 for 53/100 and the policy Top-5 for 53/100 (median raw Jaccard 1.000, median seed entropy 0.000 nats). By rank, the circuit at ranks 1 to 5 is identical in all 20 seeds for 79, 74, 71, 51 and 46 of the 100 spectra. A five-model set cannot be more stable than its first element, and the raw Top-5 is a fixed-size list that can include models far outside the support window; the informative comparisons are therefore these per-rank counts, the support-set count above and the fixed-pool rerun below (supplementary material, S10). In full mode with 11 seeds, with the same definitions (the raw Top-1 and the admissible raw Top-5), the Top-1 and the Top-5 are stable for 215/300 and 143/300 spectra of a 300-spectrum design sample from 15 datasets and for 108/150 and 78/150 of a 150-spectrum replication sample. The registry's earlier counts for these samples, 75.3 % (226/300) and 53.3 % (160/300), and 72.7 % (109/150) and 55.3 % (83/150), use the selected circuit after the parsimony window and the first five distinct circuits of the full ranking; both definitions give the same contrast (supplementary material, S10). On the never-opened stability subset of the sealed test, the protocol's endpoints give 43/60 for the canonical Top-1 and 28/60 for the Top-5. The samples are not pooled. The critical campaign is a stress test on development data; the design, replication and sealed samples, all in full mode, show that the contrast is not an artefact of the quick mode.

All 19 000 seed pairs of the critical campaign are classified by cause: 91.9 % (17 456/19 000) are stable, 8.0 % (1 524/19 000) are candidate-set changes, in which one seed's selected circuit is absent from the other seed's raw Top-5, and only 0.1 % (20/19 000) reorder the same Top-5. Looking past the Top-5 into the whole fitted pool shows why a selection is absent. Counting each pair of seeds with a different selected circuit in both directions (3 088 ordered pairs, twice the 1 544 pairs above), the selection of the first seed was not generated by the second in 1 920 (62 %), generated but not certified (its fit failed an acceptance check) in 349 (11 %), and certified but ranked lower in 819 (27 %); in the 300 × 11 design sample the counts are 1 585 (44 %), 1 268 (35 %) and 747 (21 %) of 3 600. "Ranked lower" is not an effect of the criterion, which is the same deterministic function of the fits in every seed: the second seed either certified a candidate that the first did not (707 of the 819) or fitted the same candidates to different optima (112; supplementary material, S10). Generation and fitting, the two stages of the search, thus account directly for about three quarters of the changes in the critical campaign and four fifths in the design sample, and indirectly for the rest. To separate the search from the data, the critical campaign was re-run with every seed fitting the same pool, the union of the candidates generated by the 20 original seeds (2 000 runs, no failure). The spectra with an unstable raw Top-1 then fall from 21 to 6 of 100 (stable for 94 instead of 79), the support set (the circuits within the ΔAICc window) is stable for 75 of 100 instead of 58 of 100 and the raw Top-5 for 66 of 100 instead of 53 of 100; of the 770 remaining ordered changes, 484 are a circuit certified by one seed and not by another, a difference of optimisation, and 286 a different order: in 160 both circuits were certified in both seeds, so only their fitted values differ, and in 126 the second seed certified a circuit that the first did not. The criterion's own effect is a different question, because it does not vary between seeds: on the same fits, replacing the effective AICc changes the winner in at least one seed of 19, 14 and 4 of the 100 critical spectra under nominal AICc, effective BIC and nominal BIC, and of 426 (13 %), 307 (9 %) and 398 (12 %) of the 3 300 design runs. That sensitivity is not negligible, and it is a further reason to report the competing set. None of this establishes convergence to the global optimum, and the residual instability with a fixed pool cannot by itself separate an intrinsic ambiguity of the data from an incomplete optimisation. It is a property of this engine's search; other search algorithms were not tested. The start budget matters less than discovery: 512 starts reproduce the 1 024-start Top-1 on 93.5 % of 1 000 spectrum–seed pairs, and 32 starts on 77.0 % (supplementary material, Table S4).

![fig02_stability](../paper/figures/final/fig02_stability.png)

#### Competing circuits can predict alike or differently

On 1 800 train-only splits of the design sample (300 spectra × 6 schemes), 1 779 runs answered. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (supplementary material, Table S2). Disagreement tracks error but does not bound it (Figure S4): the Spearman rank correlation between the largest spread and the held-out error is 0.52 over all splits (0.24 for the high-frequency tail to 0.62 for block holds), and some splits with a small spread have a large error while some with a large spread predict equally well. The spread is therefore a divergence between hypotheses, not an error estimate. When the alternatives disagree, the model set is the honest output.

#### Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set (750 models, 6 439 parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, 3 066 (48 %) are within-model stable, 432 (7 %) are bound-limited and 871 (14 %) are not identifiable; 2 070 (32 %) carry the cross-topology flag, and the Top-5 of 136/150 spectra contains at least one flagged parameter (Figure 4). Because the flag compares parameters by positional name, part of this 32 % may compare different processes; it is an upper bound on cross-model disagreement, not a count of errors. These are screening states. On the 10 synthetic spectra of the campaign whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters lie within 10 % of their generating values; so do 11 of 13 flagged parameters, which shows that the flag marks a dependence on the circuit, not an error of the estimate, and none of the one non-identifiable parameter. The check is small, and a 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (supplementary material, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

![fig05_identifiability](../paper/figures/final/fig05_identifiability.png)

#### How often a spectrum is Resolved

`Resolved` is reached by 47.9 % of the noisy synthetic development runs, by 2.7 % of the measured development runs (44 of 1 653), and by 10 % to 20 % of the runs of the other partitions (supplementary material, S17). On the held-out set `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly. Most of the other runs stop at `ParametersNotIdentifiable` (1 329 of the 3 300 design runs: a parameter of the primary model is not determined within a factor of two by its profile likelihood) or at `TopologyDependent` (912). The state is seed-dependent: 231 of the 300 design spectra receive the same state in all 11 seeds. `PredictionUnstable` decided once in the 630 spectra of the sealed test: competing circuits that fit the same band within ΔAICc 8 rarely differ by 20 % inside it, so predictive disagreement is reported as a descriptive envelope (equation 3), not as an effective decision axis.

`Resolved` depends on the decision thresholds. Reclassifying the 3 300 stored design runs without refitting gives 26.2 % at a support window of ΔAICc 2, 15.6 % at 4, 13.2 % at the default 8 and 10.8 % at 16. The relative-RMSE limit is less consequential above the default value: on the 2 706 runs that are not noise-free, the rate is 10.3 % at 0.05 and 11.1 % at 0.075, 0.1, 0.15 and 0.2. The default fit limit therefore sits on a plateau, while the support window is the threshold that decides most single-circuit verdicts (supplementary material, S7).

On the 20-seed critical sample the consensus axis gives 80/100 `StableSelection`, 15/100 `AmbiguousSelection` and 5/100 `NoConsensus`, but no spectrum passes every check of the validity axis; three fail only the last, because their residuals are correlated. Agreement between seeds is not validity: 56 stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent. Where the circuit is known, in the sealed test, 59 of the 65 `Resolved` verdicts on in-library KK-consistent synthetic spectra name the generating circuit, and 2 of 78 out-of-library spectra receive one.

#### The sealed test

Seven of the eight endpoints passed their gates as frozen; E7, report coverage on U, failed its frozen absolute gate and passed only the superiority gate that replaced it before the opening (Table 5). On the 200 in-library KK-consistent synthetic spectra the engine selects the generating circuit for 78.0 % (156/200), against 70.5 % (141/200) for the comparator (difference +7.5 points, 95 % Newcombe interval for paired proportions +1.7 to +13.3). Its single-circuit verdict is rare but precise on these spectra: `Resolved` was issued 65 times and named the generating topology in 90.8 % (59/65) (Wilson lower bound 0.81), and was issued for only 2/78 out-of-library spectra. This is a synthetic-topology precision: it measures recovery of the generating syntax under the declared library, not the identification of a mechanism. The Lin-KK judgements work as intended on known data: 41/52 drifting spectra are `DataInvalid` against 10/278 KK-consistent ones, and the noise-free flag marks 51/52 exact spectra and 0/278 noisy ones. Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The canonical Top-1 is stable in all 11 seeds for 43/60 spectra of the stability subset, against 27/60 (one-sided exact McNemar $p$ = $7.72 \times 10^{-4}$).

On measured spectra the engine issued a report for 97.3 % (146/150) of M (median held-out relative RMSE $5.66 \times 10^{-3}$) and 76.0 % (114/150) of U ($6.11 \times 10^{-3}$), against 69.3 % (104/150) for the comparator, which answered no spectrum that the engine left unanswered ($p$ = $9.77 \times 10^{-4}$). The 90 % report-coverage target is reached on M and not on U. The 36 unanswered spectra of U are `DataInvalid` (23), `TrainSubsetInsufficient` (8 short sweeps that fail only because a fifth of their points is held out) and `LibraryInsufficient` (5); they include all 14 NASA battery spectra, whose Lin-KK residual is at least 2 % across the whole band (supplementary material, S17). Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`, and most stop at `ParametersNotIdentifiable` (55 and 77) or `TopologyDependent` (26 and 41). In the 132 measured spectra that stop at `ParametersNotIdentifiable`, the undetermined parameters include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103; the parasitic inductance is never the only cause (supplementary material, S17).

**Table 5. The sealed test. Gates fixed in the protocol before the engine was built; the comparator is the build named there. For E7 both the original and the amended gate are shown. Coverage is report coverage (a model set and a reason code issued), not single-topology coverage.**

| endpoint | population | engine | comparator | gate | result |
| --- | --- | --- | --- | --- | --- |
| E1 Top-1 generating-topology recovery | S in-library, KK-consistent (200) | 78.0 % (156/200) | 70.5 % (141/200) | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 canonical Top-1 stable in 11 seeds | stability subset (60) | 43/60 | 27/60 | superior, McNemar $p$ < 0.05 | pass ($p$ = $7.72 \times 10^{-4}$) |
| E3 synthetic-topology precision of `Resolved` | `Resolved` runs of E1's population | 90.8 % (59/65) | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 false certainty | S out-of-library, KK-consistent (78) | 2/78 | 0/78 | ≤ 10 % | pass |
| E5 drift detection | S drift (52) / KK-consistent (278) | 41/52 / 10/278 | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 report coverage, error | M (150) | 97.3 % (146/150), $5.66 \times 10^{-3}$ | 145/150 | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | pass |
| E7 report coverage, error, original gate | U (150) | 76.0 % (114/150), $6.11 \times 10^{-3}$ | 69.3 % (104/150) | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | **fail** (76.0 % < 90 %) |
| E7 report coverage, error, amended gate | U (150) | 76.0 % (114/150), $6.11 \times 10^{-3}$ | 69.3 % (104/150) | superior, McNemar $p$ < 0.05; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | pass ($p$ = $9.77 \times 10^{-4}$) |
| E8 noise-free flag | S exact (52) / noisy (278) | 51/52 / 0/278 | no flag | ≥ 90 % / ≤ 5 % | pass |

The re-evaluation sets used in development agree (Figure S5): set B answered 96.7 % (145/150) of its spectra (median held-out relative RMSE $5.27 \times 10^{-3}$) and set C 96.0 % (96/100) ($6.39 \times 10^{-3}$), with and without the spectra used for tuning (supplementary material, S17). A single-seed full-mode run took a median of 80 to 130 s per spectrum on one core, about six times the comparator, and a multiseed report multiplies this: the full report is an offline analysis (supplementary material, S17).

#### Physical circuits of known topology

Three references are kept apart in this section. The **schematic topology** is the network as drawn and built from nominal components. The **effective electrical network** is the schematic with the measurable parasitic elements of the assembly: lead inductance, the dielectric loss of a capacitor and the response of the instrument. A **response-equivalent representation** is another circuit syntax with the same impedance for every parameter set, such as the Voigt and ladder forms of a two-arc network. The frozen gates compare the Top-1 with the schematic topology under canonical equality, so both count as misses.

The physical-circuit test fails (supplementary material, S21). On the 11 spectra of D1 and D2 the Top-1 is never the schematic topology (0/11), and the schematic topology is in no raw Top-5 (0/11). P3 and P4 pass: no run is `Resolved`, so no single-circuit verdict names a wrong network, and no measurement is taken for a model-generated curve.

**Where the analysis departs from the schematic.** A post-hoc reading of each stage of the primary runs (supplementary material, S21) places the departure on D1 in the ranking. Every D1 spectrum passes quality control and Lin-KK, the DRT places the main relaxation at 159 to 163 Hz, where $1/(2\pi R_1 C_1)$ is 159 Hz, and the built network is fitted in every run. On the seven D1 spectra whose Lin-KK residual is below $10^{-3}$, it fits with a relative RMSE of $1.6 \times 10^{-3}$–$2.1 \times 10^{-3}$, 2.0–7.4 times the Lin-KK residual, and its residual is systematic and largest above 1 kHz ($1.8 \times 10^{-3}$–$3.0 \times 10^{-3}$; Figure 5B), where the leads, the dielectric loss of the capacitor and the phase response of the instrument act. The information criterion counts that structure: the selection keeps the built elements within part tolerance in 6/8 runs and adds a series inductance and a small arc (Figure 5C), and the built network alone ranks far behind. On the two high-impedance analyser spectra of D2 the departure comes earlier, in candidate generation: the DRT resolves no peak, and the ideal two-arc network enters the pool in neither of its response-equivalent forms, only in CPE versions.

The misfit of the built network, about 0.2 % of |Z|, is below the tightest accuracy contours that instrument makers publish, 0.3 % in magnitude and 0.3° in phase [@biologic2019an54], yet several times the noise, and the default error model has a noise term and no accuracy term. The impedance of the measured assembly includes the nominal cell, leads and instrument response, so the statistically preferred effective circuit need not equal the nominal schematic. The test therefore does not show that the engine recovers schematic topologies, and the validity cascade certified none of these selections.

![fig09_physical](../paper/figures/final/fig09_physical.png)

**Exploratory re-evaluation with an accuracy-aware policy.** The instrument-accuracy mode was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. With the protocol's configuration and seeds, its selection rule applies to 6/11 spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within 2.4 % of their nominal values (Figure 5). With ideal capacitors, and a response-equivalent form and a lead inductance accepted, the nominal network is the Top-1 for 0/11 spectra of D1 and D2 by default, 6/11 with the accuracy-aware selection rule alone (the D1 spectra), 2/11 with the ideal-network reserve candidate alone (the two analyser spectra) and 8/11 with both. Accepting a capacitor's loss as well, it is the Top-1 for 8/11 with both against 3/11 by default, and for 9/11 with the rule alone, because the reserve candidate gives the breadboard spectrum an extra ideal arc (supplementary material, S21). Under the frozen canonical gates, P1 and P2 would still fail (6/11 and 6/11), with 4/11 `Resolved` runs, 0/11 of them on a wrong network. The re-evaluation with an instrument-accuracy-aware policy indicates that the error model is an important contributor to the departure. On the analyser spectra, the reserved ideal two-arc candidate also shows that candidate availability contributes. On a synthetic dataset of 40 instrument-like networks, a regime that the paper's synthetic draws never reach, the nominal network is the Top-1 for 39/40 with the policy and 14/40 without it. On the same dataset, `Resolved` was issued with a Top-1 that is not the canonical built topology on 7/40 spectra by default and on 13/40 with the policy (1/40 when a CPE in place of a capacitor is accepted): on precise spectra of ideal networks the verdict certifies over-parameterised relatives of the built circuit. Finally, the registered numerical endpoints of the sealed test were not degraded when its sets were replayed with the policy (supplementary material, S21).

The policy has a cost on clean measurements of real cells, which is why it is off by default. Its precondition holds for 7 089/28 067 stored runs of the paper's campaigns. On 80 clean battery spectra the rule applied to 25/80, removed an arc in 11/25 of these applications, and left a held-out relative RMSE of up to $4.49 \times 10^{-3}$: a process of the cell whose contribution is smaller than the accuracy floor cannot be told from the instrument's.

**The laboratory dummy-cell test.** The prospective test of the policy did not support it, and it confirms the reading of the public dummy cells with the released engine (supplementary material, S21). Neither engine passes. On the ten in-library networks the released engine's Top-1 is the effective network for 4/10 spectra and never the exact schematic (0/10), the built network is in its raw Top-5 for 8/10, and it issued no `Resolved` verdict on any of the 18 spectra, so none on a wrong network (0/17); Q1 and Q2 fail, Q3 and Q4 pass. The policy gives the same Q1 (4/10; the exact schematic for 2/10), places the built network in the Top-5 for 9/10, and issued one wrong `Resolved` (1/17): on a parallel RC whose arc lies above the measured band, the spectrum is a flat 23 Ω, and the rule reduced the selection to a resistor and a lead inductance. The rule applied to two of the 18 spectra. On the seven networks with an inductor in parallel with a capacitor, which the library cannot express, neither engine issued a `Resolved` verdict. The policy therefore stays off, and the paper's engine is the released engine.

---

#### Discussion and limitations as previously written

#### Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters (30 of 100; Figure S1), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free, so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter. A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

#### Why a single circuit is rarely supported on measured spectra

On measured spectra `Resolved` is rare: none of 150 in part M, 8 of 150 in part U, 2.7 % of the measured development runs and no spectrum of the 20-seed critical sample. This is not a failure to answer. Every one of these spectra that was answered received its model set, its support set and the reason why no single circuit is singled out; most stop because a parameter of the best circuit is not determined within a factor of two, or because the competing circuits of the support set disagree on what they can determine. The stop is not an artefact of parasitic elements. The checks are strict by design, and the factor-of-two criterion and the ΔAICc 8 window are declared choices: a looser criterion would name more circuits, and the report states which criterion stopped each spectrum so that a reader can apply another. Under the declared, conservative cascade, `Resolved` is rare on measured spectra, which supports the practical value of a multimodel report: with a finite band and real noise, a measurement seldom supports one circuit with every parameter determined. It also limits what the sealed tests show: the precision of `Resolved` is known on synthetic spectra, but the default engine issued no `Resolved` verdict on the dummy cells, so its precision on physical measurements remains unmeasured.

#### What the controls and the sealed tests establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The sealed test establishes three things on unseen data: the single-circuit verdict recovers the generating topology of synthetic spectra with high precision, the abstention states fire on the defects they name (drift, correlated noise, noise-free curves), and the engine answers more unseen measured spectra than its comparator. It does not establish that the verdict is correct on measured spectra, and it does not test a new measurement domain. The physical-circuit test, a prospective negative stress test, establishes the opposite of a recovery claim: on dummy cells measured with real instruments, the engine did not select the schematic topology, it selected the built elements with additional structure consistent with the leads and the instrument, and it withheld a single-circuit verdict. The laboratory dummy-cell test repeats this prospectively on 18 further networks: the released engine named the effective network in four of ten in-library cases, kept the built network in its Top-5 in eight, and certified no network, right or wrong. Across both physical tests, 30 spectra, the default engine never certified a wrong network. The exploratory re-evaluation points to the error model and, on the analyser spectra, to candidate availability as contributors; its prospective test did not reproduce the gain and added one wrong certification, so it remains a hypothesis. The work validates computational inference, not electrochemical mechanism.

#### Limitations

**Pre-registration.** The evidence that the protocols preceded the runs is the history of the authors' own repository, in which the protocol, the binding and the opening are separate commits. No third party timestamped them at the time; the commit identifiers were rewritten once, with every tree unchanged (supplementary material, S1), and the repository is archived with a DOI only as of submission. The sealed test was also the fourth sealed sample: three earlier ones failed between 3 and 5 November 2026, the engine was revised after each, and the released engine passed the fourth, opened on 7 November. The pass is therefore prospective for the released engine only, and it is the last of four attempts made within one week, not a single pre-registered trial.

**Physical validation.** The physical check is small: 12 public spectra of three dummy networks measured by others and 18 laboratory spectra of networks whose nominal values were not recorded, and the engine failed its topology gates on both. No dummy cell with distributed elements, no mechanism-controlled experiment, no expert panel and no third-party reproduction was performed. The precision of `Resolved` was measured on synthetic spectra generated from the element equations that the engine fits; on measured spectra `Resolved` is rare in the default engine and its correctness is unknown. The exploratory accuracy-aware policy was evaluated on the dummy-cell spectra it was specified with, on one synthetic dataset and on clean battery spectra; its accuracy floor is a declared constant, not the specification of each instrument, and it removes real arcs smaller than that constant. Its prospective test on laboratory dummy cells did not support it. Next is a dummy-cell protocol that records the nominal values and measures the leads and the instrument separately, so that the effective network can be adjudicated element by element.

**Statistics of the ranking.** The ranking assumes proportional noise, independent real and imaginary errors, and an AR(1)-like correlation across frequency estimated from one lag of the Lin-KK residual signs; the thresholds 2 and 8 are applied on the adjusted scale without re-calibration. Equation (2) was compared with the nominal AICc and with the effective and nominal BIC on the stored fits of the design and critical samples (Results), but not with generalised least squares under an explicit covariance, and not on the other partitions. The harmonised ranking rule (minimum RMSE) favours larger circuits by construction, and its AICc reanalysis is post hoc.

**Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known measurement domains only. Coverage on part U did not reach the original 90 % gate. The stability results come from one engine, and whether other automated tools show the same instability across seeds was not tested; the critical 20-seed campaign ran in quick mode on development data, although the full-mode samples show the same contrast. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out set. The labelled denominators of the measured re-evaluation sets are small (10 and 6 spectra for the set-B and set-C Top-k endpoints).

**Diagnostics and design.** The parameter states are screens, not calibrated against a ground truth of identifiability, and the cross-topology flag compares parameters by positional name. Every parameter, parasitic inductances and CPE exponents included, has the same veto in the identifiability check; treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. `PredictionUnstable` almost never decides: it was issued once in the 630 spectra of the sealed test, because circuits that fit the same band within the ΔAICc window rarely differ by 20 % inside it; predictive disagreement is therefore reported here as a descriptive envelope (equation 3, over the Top-5), not as an effective decision axis. The rate of `Resolved` was measured against the ΔAICc window and the fit limit (Results; supplementary material, S7), but not against the profile factor, the 20 % spread limit or the order of the checks. The state counts are order-dependent; the co-occurrence of the conditions is given in S10. The library and several policies are domain rules. A stage-by-stage ablation of the pipeline was not run; the ablations reported cover the factors that bear on the five propositions (candidate source, start budget, weighting, ranking rule, parsimony window).

#### A practical recommendation for EIS reporting

An automated EIS report can be issued at three levels of cost. A **minimum per-spectrum report**, from one seed, gives the selected circuit, the Top-5 set, the validity state with its reason code, an identifiability state for each parameter read inside its circuit, and the library and configuration. An **audit-grade report** adds multiseed stability and prediction disagreement on held-out frequencies, at several times the cost. A **campaign-level audit** runs the audit-grade report on a stratified sample of a large campaign, so that the stability of the whole campaign is measured without multiplying the cost of every spectrum. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

#### Conclusion and data availability as previously written

Five propositions are supported by the evidence of this engine. The best-ranked circuit is far more stable across seeds than the five-model set, in every sample evaluated here. Most of the instability comes from the search, which candidates a seed generates and fits acceptably: fixing the candidate pool reduced the spectra with an unstable Top-1 from 21 to 6 of 100. The ranking criterion, which does not vary between seeds, is a separate sensitivity: replacing it on the same fits changes the winner of 13 % of the design runs. A stable topology can carry parameters that the data do not determine. Predictive disagreement is a divergence between hypotheses, related to but not a measure of predictive error. And abstention is part of the inference: a single computationally supported circuit is precise on synthetic spectra of known circuit, but measured spectra rarely support one, coverage on unseen measured spectra of known datasets stayed below its original target, and on 30 measured dummy-cell spectra in two sealed tests the default engine selected the built elements inside larger circuits and certified none of them. A policy that also judges the models against a declared accuracy floor recovers the nominal network on the cleanest public dummy-cell spectra, but its prospective test on laboratory cells did not reproduce the gain and added a wrong certification; it stays off.

A single circuit reported without its competing models and validity evidence is not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and its verdicts still need validation on measurements of known mechanism, with the measurement chain characterised, and on an independent corpus.

---

### Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The submitted version of the repository is archived at Zenodo (doi: [to be inserted on deposit]). The protocol of the sealed test, its recorded deviation, the binding and opening records, and every protocol of the project are in `paper/protocols/` and `paper/manifests/`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the supplementary material (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.25241406): 145 672 engine-ready spectra in 59 banks (the 142 691 spectra of the 48 source datasets evaluated in the corpus passes, plus the laboratory, reference-circuit and synthetic test sets), with the source reference, adapter and transformation recorded for every dataset. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

