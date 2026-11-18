# Supplementary material

**Manuscript:** Topological instability and parameter identifiability in an
automated equivalent-circuit analysis engine.

This supplement holds what a reader needs to check the results of the
manuscript. Output schemas, script paths, reproduction maps, internal
baselines, full threshold curves, code anchors and the development
re-evaluation sets are in `docs/SUPPLEMENT_EXTENDED.md` of the repository.

## Terms and the scope of the report

**Table S1. Terms used in the paper.**

| term | meaning |
| --- | --- |
| seed | one run of the optimiser (1 024 starts) from its own random stream |
| best-ranked circuit (Top-1), five best circuits (Top-5) | rank 1, and ranks 1–5 after duplicates are removed, of the effective-AICc order of the admissible fits |
| admissible fit | converged, finite residuals, relative RMSE ≤ 0.1; it can be ranked |
| certified fit | admissible, with finite parameters and none at a bound; an internal check, not a physical validation |
| support set | the admissible candidates within ΔAICc 8 of the best, the primary model included; descriptive, it assigns no probability |
| generating-topology recovery | on synthetic spectra, the selected circuit has the topology that generated the data; an equivalent circuit written with another topology is a miss |
| label agreement | the same comparison on measured spectra with a published circuit |
| report coverage | the share of spectra that receive a report (status not `Rejected`, training subset sufficient), not the share that is `Resolved` |
| validity state, `Resolved`, consensus state | Table S5; `Resolved` means that one circuit survives all nine checks under the declared library and error model, not an identified mechanism |
| effective network | the built network with lead inductance and capacitor loss accepted, up to a response-equivalent form |

The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology. A practical reporting guide (minimum per-spectrum report, audit-grade report, campaign-level audit) is in the extended supplement.

**Table S2. Frozen configuration of the released engine.**

| item | value |
| --- | --- |
| optimiser | Levenberg–Marquardt multistart, analytic Jacobian |
| starts | 1 024 per candidate (32 in screening), log-uniform over the parameter boxes; root seed 42 |
| split | random log-frequency, 20 % held out, seed 7; quality control and Lin-KK on the full spectrum |
| ranking | effective AICc, equation (2) of the manuscript, effective fraction floored at 0.2 |
| parsimony window | ΔAICc 8, never across an evidenced diffusion drop |
| support set | ΔAICc 8, descriptive |
| identifiability | profile check at half and twice each value; parameters never averaged across circuits |
| DRT | candidate generation only |
| states | nine validity states, three consensus states |

## Data

The BatteryDEV spectra behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of 499 answered `batterydev500` spectra and 53 of the 80 held-out spectra below a relative RMSE of $10^{-6}$, whereas the lowest median of any measured dataset is $6.6 \times 10^{-4}$. Every rate carries a Wilson 95 % interval [@wilson1927]; all spectra are archived with their provenance in a public corpus [@gonzalez2026corpus].

**Table S3. Data partitions and roles. Only the sealed tests are prospective.**

| partition | spectra | role |
| --- | --- | --- |
| development | 2 969 (1 653 measured, 812 synthetic with noise, 504 without measurement noise) | method development |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out set, seen during development |
| additional measured datasets | 636 | unlabelled, report coverage only |
| 20-seed stability sample | 100 (two battery sources, 20 seeds, reduced candidate budget) | stress test on development data |
| 300-spectrum sample / replication | 300 + 150 (15 datasets, 11 seeds) | multi-dataset stability, prediction and states |
| re-evaluation sets | 150 + 150 + 150 + 100 | frozen but opened during development; identifiability campaign |
| sealed test | 330 synthetic + 150 + 150 measured; 60 for stability | prospective |
| dummy-cell tests | 12 public, 18 laboratory | prospective |

**Table S4. Datasets of the development and stability partitions.**

| dataset | spectra | reference | source |
| --- | ---: | --- | --- |
| `batterydev500` | 504 | published label; no measurement noise | [@schaeffer2023] |
| `batterydev-all` (held-out) | 80 | published label; no measurement noise | [@schaeffer2023] |
| `corrosion-bayesian-sets` | 300 | published label; generated, 2 % noise | [@zhang2024corrosion] |
| `frozen500` | 512 | generating circuit | this work |
| `galeotti-lipo` | 549 | literature circuit | [@galeotti2023] |
| `leonardi-18650q` | 500 | literature circuit | [@leonardi2026] |
| `nrel-capacity-eis` | 402 | literature circuit | [@gasper2022nrel] |
| `single-dispersion` | 202 | literature circuit | [@dellosa2025single] |
| `mustafa-lfp` | 440 | none | [@mustafa2024] |
| `buchicchio` | 80 | none | [@buchicchio2022] |
| `bronze-conservation` | 40 | none | [@bera2026bronze] |
| `realhyfc-pem` | 30 | none | [@fensterle2026realhyfc] |
| `siox-pdms` | 13 | none | [@prussner2026siox] |
| `cobalt-corrosion` | 13 | none | [@yang2026cobalt] |
| `wisconsin-panasonic` | 20 | none | [@kollmeyer2018] |
| `lg3500-cathode-eis` | 72 | none; 20-seed sample | [@kuhn2025lg3500] |
| `zenodo-21700-eis` | 28 used | none; 20-seed sample | [@moertelmaier2025cells21700] |

The synthetic EIS-GPT corpus [@eisgpt2026] is part of the public corpus. The 300-spectrum sample draws from the first 15 datasets of Table S4.

## Validity and consensus states

**Table S5. Validity states, checked in order, and consensus states, evaluated across seeds.** The competition checks (5, 7 and 8) apply only when the support set holds more than one topology.

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | quality control, a Kramers–Kronig inconsistency not confined to one edge, or drift |
| validity | 2 | `TrainSubsetInsufficient` | the training part of a requested split has fewer than ten points, spans less than a decade, is sparser than three points per decade or keeps less than half of the points |
| validity | 3 | `LibraryInsufficient` | no admissible candidate, the best fit above the absolute limit, or no exact reproduction of a noise-free spectrum |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed (several seeds only) |
| validity | 5 | `PredictionUnstable` | several supported topologies whose held-out spread exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model, parasitic elements included, is not determined within a factor of two or lies at its bound |
| validity | 7 | `TopologyDependent` | several supported topologies, some identifiable and some not |
| validity | 8 | `PredictivelyEquivalent` | several supported topologies within the spread limit, or a single run without held-out frequencies |
| validity | 9 | `NoiseCorrelated` | serially correlated residuals (runs test $z < -1.96$ on a noisy spectrum) |
| validity | – | `Resolved` | one topology survives all nine checks |
| consensus | – | `StableSelection` | modal circuit and its structural class in ≥ 80 % of the seeds, mean Top-5 Jaccard overlap ≥ 0.80 |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but its class or the Top-5 set changes |
| consensus | – | `NoConsensus` | the modal circuit appears in fewer than half of the seeds |

[[FIGURE figureS1 wrap | **The validity cascade: the first check that holds sets the state, and a run that passes all nine is `Resolved`.** The consensus axis is evaluated separately across seeds and is not a validity verdict.]]

The cascade records only the first condition that holds. The engine's offline `reclassify` command evaluates every condition on its own, on the same support set; Table S6 gives the result on the 2 912 runs of the 300-spectrum sample that reach the competition checks. Runs with none of the conditions are exactly the 437 `Resolved` runs, and every reclassified state equals the stored one. These runs have no held-out frequencies, so the spread condition cannot hold.

**Table S6. Co-occurrence of the validity conditions, 300-spectrum sample (2 912 runs).**

| condition | runs where present | alone |
| --- | ---: | ---: |
| held-out spread above the limit among several supported topologies | 0 | 0 |
| undetermined parameter of the primary model | 1 329 | 146 |
| several supported topologies | 2 194 | 126 |
| mixed identifiability among the supported topologies | 2 047 | 0 (implies the previous row) |
| correlated residuals | 1 001 | 87 |
| none of them (`Resolved`) | 437 | 437 |

**Table S7. Consensus state against validity state, 100 battery spectra, 20 seeds (Figure 3A of the manuscript).**

| validity state (20 seeds) | `StableSelection` | `AmbiguousSelection` | `NoConsensus` | total |
| --- | ---: | ---: | ---: | ---: |
| `ParametersNotIdentifiable` | 56 | 11 | 1 | 68 |
| `TopologyDependent` | 22 | 3 | 4 | 29 |
| `NoiseCorrelated` | 2 | 1 | 0 | 3 |
| passes every validity check | 0 | 0 | 0 | 0 |
| total | 80 | 15 | 5 | 100 |

Eighty-three spectra have a modal Top-1 in at least 80 % of the seeds; three of them change their structural class or their Top-5 set.

**Table S8. `Resolved` by partition (single-seed runs).**

| partition | runs | `Resolved` | `ParametersNotIdentifiable` | `TopologyDependent` | `LibraryInsufficient` | other |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| measured development | 1 653 | 44 | 662 | 833 | 1 | 113 |
| BatteryDEV and generated corrosion | 804 | 149 | 283 | 48 | 275 | 49 |
| synthetic development (`frozen500`) | 512 | 245 | 145 | 102 | 0 | 20 |
| internal held-out | 80 | 16 | 5 | 2 | 41 | 16 |
| additional measured datasets | 636 | 99 | 298 | 119 | 51 | 69 |
| 300-spectrum sample, 11 seeds | 3 300 | 437 | 1 329 | 912 | 344 | 278 |
| re-evaluation sets A–C | 400 | 40 | 159 | 121 | 37 | 43 |

On the held-out set, `Resolved` does not mean that the selected circuit is the labelled one: the selection agrees with the label exactly on 0 of 80 spectra and canonically on 16. On the 300-spectrum sample, 231 of 300 spectra receive the same state in all 11 seeds.

**Table S9. `Resolved` against the decision thresholds, 300-spectrum sample, reclassified without refitting.** The fit-limit column excludes the 594 noise-free runs.

| support window (ΔAICc) | `Resolved` | relative-RMSE limit | `Resolved` (non-noise-free) |
| ---: | ---: | ---: | ---: |
| 2 | 866/3 300 (26.2 %) | 0.05 | 278/2 706 (10.3 %) |
| 4 | 515/3 300 (15.6 %) | 0.075 | 300/2 706 (11.1 %) |
| 8 (default) | 437/3 300 (13.2 %) | 0.1 (default) | 300/2 706 (11.1 %) |
| 16 | 355/3 300 (10.8 %) | 0.2 | 300/2 706 (11.1 %) |

## A worked example

Figure S2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule. Several circuits fit: `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1` overlap within the noise (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$); the first two give the same response, because R2 fits at about forty times the largest measured impedance. One decade below the lowest frequency the circuits differ by up to 2.4 % in |Z|, which the in-band data cannot arbitrate. Of the primary model's parameters, four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable. The report is `Valid`, and the parameter states tell the reader which values to read.

[[FIGURE figureS2 wrap | **Several circuits fit one measured spectrum within the noise, and their parameters fall into three cases.** `galeotti-lipo`, `LiPO_2-c020-s009`. (A) Measurement and the fits of the three best circuits; the first two give the same response. (B) Relative residual of each fit. (C) Difference in |Z| from the rank-1 circuit inside the measured band (shaded) and one decade beyond it. The parameter values and their states are in the extended supplement.]]

## Ranking, fitting and candidates

**Effective AICc.** Equation (2) of the manuscript follows the QAICc form of Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by $\hat c = 1/f$ and the small-sample term keeps the nominal $n = 2N$; $\hat c$ is used as an approximate correction for serial correlation across frequency, not for classical overdispersion. For a stationary Gaussian AR(1) process with lag-one correlation $\rho$, two consecutive residuals change sign with probability $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$, and $f = (1-\rho)/(1+\rho)$ is the effective fraction of independent observations. The engine measures $p$ on the Lin-KK residuals [@boukamp1995; @schonleber2014; @agarwal1992], which do not depend on the candidate, so one factor serves every candidate (a factor from each candidate's residuals would reward the worst fits). Negative correlation is not credited ($p \le 1/2$) and $f \ge 0.2$, because a larger inflation points to lack of fit [@burnham2002]; a noise-free spectrum keeps $f = 1$ and a residual floor of $10^{-5}$ per observation. The thresholds 2 and 8 are declared, not re-calibrated; $k$ counts the circuit parameters. The Lin-KK residuals are not pure noise and $(1-\rho)/(1+\rho)$ is the effective fraction for a mean, so equation (2) is a declared approximation, not a full error model. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019].

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for zero-mean Gaussian errors of the real and imaginary parts, independent of each other, with a standard deviation proportional to $|Z|$ [@orazem2008]. Proportional noise is assumed, not measured. When the correlation across frequency is significant, the ranking is reported but no single circuit is named (`NoiseCorrelated`). ΔAICc values are conditional on the library and this error model and are not probabilities.

**Measurement checks.** Lin-KK is evaluated on the full spectrum; a runs test on its residual signs separates structure from noise, and a residual above the pass limit with random-looking signs ($z > -1.96$) is a conditional pass. A violation confined to one edge leaves the consistent band (at least two thirds of the points and two decades) to be fitted. A regressor $t_k \hat Z_k$ ($t_k$ the sweep position) detects drift (F > 15 and a change above 2.5 %). A spectrum is noise-free when its Lin-KK residual is below $10^{-5}$, or when it has at least 20 points and a residual below $6 \times 10^{-4}$ and below 0.4 times that of the half-size ladder.

**Profile check.** Each parameter of every admissible model within ΔAICc 8 (at most five) is fixed at half and at twice its value and the others are refitted; it is identifiable when both refits exceed $RSS + 3.84\,RSS/(2N-k)$, with the nominal $2N$ observations (a permissive choice). A side that would leave the parameter's box is evaluated at the box edge; a side clamped onto the fitted value and a failed refit count as not determined.

**Element impedances** ($\omega = 2\pi f$; capacitive arcs have $Z'' < 0$): $R$; $1/(j\omega C)$; $j\omega L$; CPE $1/(Q(j\omega)^n)$ with $0 < n \le 1$; Warburg $(1 - j)\,\sigma/\sqrt{\omega}$; finite Warburg open (Wo) $R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ and short (Ws) $R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$; Gerischer $R/\sqrt{1 + j\omega\tau}$. Five generalised distributed elements are implemented but opt-in and unused here.

## Stability across seeds

The 20-seed sample holds 100 spectra of two battery sources (`lg3500-cathode-eis`, 72; `zenodo-21700-eis`, 28) run with 1 024 starts per candidate and a reduced candidate budget: four base library candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. The fixed-pool rerun gives every seed the union of the candidates generated by the 20 original seeds (2 000 runs, no failure). Every topology is compared by its canonical signature.

**Table S10. Spectra whose circuit at each layer is identical in every seed.**

| layer | 20-seed sample | fixed pool | 300-spectrum sample | replication |
| --- | ---: | ---: | ---: | ---: |
| rank 1 (best-ranked circuit) | 79 | 94 | 215 | 108 |
| rank 2 | 74 | 90 | 184 | 86 |
| rank 3 | 71 | 83 | 166 | 78 |
| rank 4 | 51 | 62 | 156 | 76 |
| rank 5 | 46 | 53 | 139 | 72 |
| five best circuits as a set | 53 | 66 | 143 | 78 |
| support set (ΔAICc ≤ 8) | 58 | 75 | 169 | 89 |
| selected circuit after the parsimony window | 83 | 95 | 226 | 109 |
| first five distinct circuits of the full ranking | 50 | 64 | 160 | 83 |
| spectra | 100 | 100 | 300 | 150 |

The manuscript uses the raw definitions (rank 1 and the five best admissible circuits). The last two rows use the selected circuit and the full stored ranking, which can include inadmissible fits; they give the same contrast ({{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}} in the 300-spectrum sample, {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}} in the replication). Of the 19 000 seed pairs of the 20-seed sample, {{R-CAUSE-STABLE}} keep their selection, {{R-CAUSE-CANDIDATE}} change it to a circuit absent from the other seed's five best and {{R-CAUSE-AICC}} reorder the same five.

**Table S11. Cause of each change of the selected circuit, over ordered seed pairs.** With $w_a$ the selection of seed $a$: $w_a$ was not generated by seed $b$, generated but not certified there, or certified and ranked lower, because $b$ certified a candidate that $a$ did not (new candidate) or fitted the same candidates to different optima (same candidates).

| sample | ordered pairs | not generated | not certified | ranked lower: new candidate | ranked lower: same candidates |
| --- | ---: | ---: | ---: | ---: | ---: |
| 20-seed sample | 3 088 | 1 920 (62 %) | 349 (11 %) | 707 (23 %) | 112 (4 %) |
| fixed pool | 770 | 0 | 484 (63 %) | 126 (16 %) | 160 (21 %) |
| 300-spectrum sample | 3 600 | 1 585 (44 %) | 1 268 (35 %) | 687 (19 %) | 60 (2 %) |
| replication | 1 806 | 680 (38 %) | 476 (26 %) | 404 (22 %) | 246 (14 %) |

**The ranking criterion.** It is the same function of the fits in every seed, so its effect is measured by replacing it on the same stored fits. Over the 3 300 runs of the 300-spectrum sample, the effective-AICc winner changes under nominal AICc in 426 (13 %), under effective BIC in 307 (9 %) and under nominal BIC in 398 (12 %). In the 20-seed sample the winner changes in at least one seed for 19, 14 and 4 of the 100 spectra. None of this establishes convergence to the global optimum.

## Prediction and identifiability

**Table S12. Held-out prediction on the 300-spectrum sample (1 024 starts).** The tails are extrapolations.

| scheme | runs | median held-out relative RMSE | median largest spread | abstentions |
| --- | ---: | ---: | ---: | ---: |
| interleaved | 300 | $6.74 \times 10^{-3}$ | 0.119 | 7 |
| block | 300 | $4.68 \times 10^{-3}$ | 0.040 | 7 |
| high-frequency tail | 300 | $2.75 \times 10^{-2}$ | 0.782 | 0 |
| low-frequency tail | 300 | $1.70 \times 10^{-2}$ | 0.845 | 0 |
| random log-frequency | 300 | $4.60 \times 10^{-3}$ | 0.103 | 7 |
| leave one decade out | 300 | $6.23 \times 10^{-3}$ | 0.078 | 0 |

[[FIGURE figureS3 pair | **The spread of the five best circuits tracks the held-out error without bounding it.** 1 779 splits with a defined spread (300 spectra, six schemes). Each point is one split: the largest relative spread of the five best circuits at held-out frequencies against the held-out relative RMSE. Spearman correlation 0.52 overall, 0.24 (high-frequency tail) to 0.62 (block). The spread is a disagreement, not a confidence interval.]]

[[FIGURE figureS4 pair | **The fitting agrees with independent tools; the ranking rule, not the fit, changes the answer.** (A) Maximum relative complex error of each element against `pyimpspec` (tolerance dashed). (B) Same circuit, same data: share of spectra fitted by each tool. (C) Same seven candidates and fits: generating circuit recovered by the minimum-RMSE rule (both tools) and by AICc (engine).]]

**Identifiability campaign.** Five models were fitted to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples [@efron1979], 11 profile points [@raue2009]); the bootstrap succeeded for {{R-IDENT-BOOTSTRAP}} resamples and the profile for {{R-IDENT-PROFILES}} parameters. On the 10 synthetic spectra whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters and 11 of 13 parameters flagged across circuits lie within 10 % of their generating values; the one non-identifiable parameter is 53 % off. The states are screens, not calibrated against a ground truth.

## Sensitivity to the engine's own choices

**Table S13. Each row changes one choice and keeps the others; the samples differ between rows.**

| choice | sample | change | effect |
| --- | --- | --- | --- |
| start budget | 50 spectra × 20 seeds | 512 / 128 / 32 starts instead of 1 024 | same Top-1 in 93.5 % / 84.0 % / 77.0 % of 1 000 spectrum–seed pairs |
| error weighting | 30 spectra | unit instead of modulus weighting | same Top-1 in 14 of 30 |
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 is the generating circuit in {{R-DRT-TOP1-DEFAULT}} → {{R-DRT-TOP1-NODRT}} |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc on shared candidates / AICc on the full pool / default | Top-1 is the generating circuit in 28 / 117 / 99 / 129 |
| parsimony window | 1 310 labelled development spectra | strict rule off → on | canonical agreement {{R-PARSIMONY-CANONICAL-OFF}} → {{R-PARSIMONY-CANONICAL-ON}} |

## External controls

The external tools answer three questions, none of them a performance ranking. **Are the equations right?** Across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the element equations agree with the independent `pyimpspec` 5.2.0 implementation [@yrjana2022pyimpspec] within {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. **Is the fit right?** Given the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` [@murbach2020] matches the engine's median relative RSS ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS 0.0.44 [@zhang2023autoeis; @sadeghi2025autoeis] reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21. **Does the rule matter?** With the same seven candidates, 147 synthetic spectra and the engine's stored fits as starting points, the minimum-RMSE rule selects the generating circuit for {{R-HARMONIZED-147-ENGINE}} (engine) and {{R-HARMONIZED-147-AUTOEIS}} (AutoEIS); this is not evidence of a better fit, because AutoEIS has the higher median selected RMSE ($5.73 \times 10^{-3}$ against $5.40 \times 10^{-3}$) and an unpenalised rule favours larger nested circuits. Ranked by AICc, the same fits give {{R-HARMONIZED-147-AICC}}, a post-hoc analysis. Each tool's own workflow, budget and speed are not compared, because the tools search different libraries and AutoEIS cannot express the W, Wo, Ws and Gerischer families.

## The sealed test

**Table S14. The sealed samples of the project, each opened once.** Opened samples are closed and never reused.

| sample | opened | engine | outcome |
| --- | --- | --- | --- |
| `prospective-test` (100 measured) | 2026-11-03 | earlier version | failed its criterion |
| `prospective-test-2` (100 measured) | 2026-11-05 | earlier version | failed its criterion |
| `test-3` | 2026-11-05 | candidate engine | failed E2, E3, E5 and E7; not adopted |
| `test-4`, the sealed test | 2026-11-07 | released engine | seven of eight criteria as frozen; E7 only under the amended criterion |
| `test-5`, public dummy-cell test | 2026-11-09 | released engine | failed P1 and P2 |
| `test-6`, laboratory dummy-cell test | 2026-11-11 | instrument-accuracy default, released engine as comparator | failed Q1 and Q3 |

**Protocol and sample.** The protocol (`paper/protocols/test-4/PROTOCOL.md`) fixed the sample, endpoints, criteria, run configuration and analysis before the engine was built (freeze on 5 November 2026); the engine binary (`79d228d6…`), the preceding release (`24fb7709…`) and the analysis code were bound in a separate commit on 7 November, and the test was opened once that day. All parts were drawn with seed 311752086. S: 240 spectra of 20 library circuits (12 each) and 90 of six out-of-library shapes (15 each), in five strata (no noise, proportional, floor, serially correlated, drift). M: the never-opened spectra of two measured datasets. U: 150 never-opened spectra of 19 measured datasets, allocated by the square root of the remaining pool, at least two per dataset (Table S16). Both engines ran without flags (full mode, 1 024 starts, seed 42, 20 % split); the 60-spectrum stability subset (30 of M, 30 of U) ran with seeds 42 and 1–10 without split. **Deviations:** before the opening, the absolute coverage criterion of E7 (≥ 0.90 on U) was replaced by superiority over the preceding release (exact one-sided McNemar, $p < 0.05$); under the original criterion E7 fails (114/150 = 0.76). A second deviation, before the freeze, concerns how the generator seed was drawn. Of the stability subset, the five best circuits are identical in all 11 seeds for 28 of 60 spectra (preceding release 8; mean pairwise Jaccard 0.890 against 0.708).

On one core per spectrum, a single-seed full-mode run took a median of 80 s (S), 107 s (U) and 130 s (M), against 15 to 23 s for the preceding release; a multiseed report multiplies this by the number of seeds.

**Table S15. Validity states in the sealed test.**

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

**Table S16. Measured parts by dataset: spectra, answered by the engine and by the preceding release, the engine's median held-out relative RMSE and its `Resolved` count.**

| part | dataset | source | spectra | answered | preceding | RMSE | `Resolved` |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| M | `metsupercap-edlc` | [@zucca2025metsupercap] | 105 | 103 | 102 | $6.73 \times 10^{-3}$ | 0 |
| M | `soec-graz-stack` | [@subotic2023soec] | 45 | 43 | 43 | $4.31 \times 10^{-3}$ | 0 |
| U | `ammonia-gas-sensor` | [@selim2026ammonia] | 4 | 2 | 2 | $9.48 \times 10^{-3}$ | 0 |
| U | `bronze-conservation` | [@bera2026bronze] | 4 | 4 | 4 | $3.08 \times 10^{-2}$ | 0 |
| U | `buchicchio` | [@buchicchio2022] | 5 | 0 | 0 | — | 0 |
| U | `candida-aptasensor` | [@monrealtrigo2026candida] | 10 | 10 | 10 | $5.26 \times 10^{-3}$ | 0 |
| U | `cavallaro-pathogens` | [@mclamore2024cavallaro] | 4 | 4 | 3 | $2.94 \times 10^{-10}$ | 0 |
| U | `flexum-soec` | [@taubmann2026flexum] | 5 | 5 | 5 | $6.13 \times 10^{-3}$ | 0 |
| U | `graphene-epoxy-corrosion` | [@xu2020graphene] | 3 | 2 | 1 | $9.10 \times 10^{-4}$ | 0 |
| U | `jaric-mmp2` | [@jaric2024mmp2] | 4 | 4 | 4 | $5.68 \times 10^{-3}$ | 0 |
| U | `liion-100kcycles` | [@roy2026lic] | 11 | 10 | 10 | $3.04 \times 10^{-2}$ | 0 |
| U | `multistage-aging` | [@rashid2023aging] | 7 | 7 | 7 | $1.74 \times 10^{-2}$ | 0 |
| U | `nasa-pcoe` | [@saha2007nasa] | 14 | 0 | 0 | — | 0 |
| U | `neural-electrode-eis` | [@osullivan2024neural] | 11 | 11 | 11 | $2.58 \times 10^{-3}$ | 1 |
| U | `organ-on-chip` | [@marrero2025organ] | 4 | 4 | 4 | $1.17 \times 10^{-3}$ | 0 |
| U | `single-dispersion` | [@dellosa2025single] | 11 | 11 | 11 | $1.79 \times 10^{-3}$ | 0 |
| U | `skin-contact-impedance` | [@wang2025skin] | 3 | 0 | 0 | — | 0 |
| U | `tissue-bioimpedance` | [@falagario2026tissue] | 3 | 0 | 0 | — | 0 |
| U | `wisconsin-panasonic` | [@kollmeyer2018] | 4 | 4 | 4 | $9.61 \times 10^{-3}$ | 0 |
| U | `zenodo-21700-eis` | [@moertelmaier2025cells21700] | 3 | 3 | 3 | $9.03 \times 10^{-3}$ | 0 |
| U | `zhu-zenodo` | [@zhang2020zhu] | 40 | 33 | 25 | $5.72 \times 10^{-3}$ | 7 |

**Unanswered spectra of U.** Of the 36, 23 are `DataInvalid` (nine `nasa-pcoe`, seven `zhu-zenodo`, three skin-contact, two ammonia-sensor, one coating and one lithium-ion spectrum), 8 `TrainSubsetInsufficient` (sweeps too short to hold out a test subset) and 5 `LibraryInsufficient` (the other five `nasa-pcoe`). The `nasa-pcoe` files carry no frequency axis; the importer reconstructs an ascending logarithmic grid from 0.1 Hz to 5 kHz, the documented range, and the sweep direction cannot be verified, so their rejection is a rejection of the reconstructed axis (Lin-KK residual at least 2 % in every band). Without this dataset the coverage of U is 114/136 (83.8 %), still below the original criterion. The `cavallaro-pathogens` spectra are model-generated curves (held-out errors near $10^{-10}$).

**Undetermined parameters.** In the 132 measured spectra (77 of M, 55 of U) that stop at `ParametersNotIdentifiable`, the undetermined parameters include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103 and are only CPE exponents in 29; an inductance is undetermined in 3 and is never the only one. In 40 an undetermined parameter lies at its bound (in 20 a CPE exponent at the edge of [0.4, 1]); such a fit is admissible but not certified.

## The public dummy-cell test

**Protocol.** The protocol (`paper/protocols/test-5/PROTOCOL.md`) fixed the populations, the run configuration, the criteria P1–P4 and the analysis code before any engine run on these spectra; the source files, the imported banks and the released binary were bound in a separate commit, and the test was opened once (9 November 2026). Before the freeze the D1 files were opened only for format checks and summary values. Every spectrum was run with 11 seeds, full mode and no split; seed 42 is the primary run.

**Populations.** D1: eight potentiostat exports of one Randles dummy cell, `R0-p(R1,C1)`, nominal 100 Ω, 1 kΩ and 1 µF, 60 points from 100 kHz to 0.1 Hz [@miranda2026dummy]. The source does not document what distinguishes the eight exports (`r-1kohm`, `r-3kohm`, `r-10kohm`, `r-47kohm`, with or without `c-1microfarad`, and `sin-protoboard`), the instrument or the tolerances; the resistance in the name is not R1, since the fitted R1 is within 1.3 % of 1 kΩ in all eight. D2: the Beaunier coating model `p(C1,R1-p(R2,C2))` [@beaunier1976], measured by a square-pulse method (Cc = 314.6 pF, Rp = 9.935 GΩ, Cdl = 2.22 nF, Rct = 4.969 GΩ; 1 mHz to 992 Hz) [@lentka2020pulse] and by a high-impedance analyser with two- and three-wire probes (1 mHz to 100 kHz; no values published) [@lentka2021hiadac2; @lentka2021hiadac3]. D3: 1 kΩ in series with 999.1 nF shunted by a 1N4148 diode at 0 V, without criterion [@lentka2021diode]. **Deviations**, before the opening: D3 readings averaged as complex numbers, two out-of-range frequencies dropped, impedance from the modulus and phase columns; licences recorded with each dataset.

**Table S17. Public dummy-cell test, primary runs.** Built rank: the rank of the built topology in the stored ranking and its ΔAICc behind the selection (for D2 the Voigt form `R0-p(R1,C1)-p(R2,C2)`, never fitted on the analyser spectra). Built RMSE / Lin-KK: relative RMSE of the built network over the Lin-KK residual. Elements: the element of the selection closest to each nominal value and its relative error (post-hoc, not an endpoint). Stable: canonical Top-1 identical in 11 seeds.

| spectrum | Top-1 | state | Lin-KK | built rank | built RMSE / Lin-KK | residual > 1 kHz | elements | stable |
| --- | --- | --- | --- | --- | ---: | ---: | --- | --- |
| D1 `r-10kohm` | `R0-p(R1,CPE1)-p(R2,C2)` | not identifiable | $5.1 \times 10^{-4}$ | 22/25, +75.8 | 4.1 | $3.0 \times 10^{-3}$ | R0 −0.2 %, R1 −1.2 %, C1 −0.6 % | yes |
| D1 `r-10kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | not identifiable | $5.3 \times 10^{-4}$ | 22/25, +269.8 | 4.0 | $3.0 \times 10^{-3}$ | R0 −18.4 %, R1 −1.3 %, C1 −1.0 % | no |
| D1 `r-1kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | $2.6 \times 10^{-4}$ | 23/26, +193.7 | 6.9 | $2.3 \times 10^{-3}$ | R0 +0.5 %, R1 −1.4 %, C1 −1.0 % | no |
| D1 `r-1kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | $2.3 \times 10^{-4}$ | 19/22, +69.1 | 7.4 | $2.3 \times 10^{-3}$ | R0 +0.5 %, R1 −2.3 %, C1 −0.9 % | yes |
| D1 `r-3kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | $3.1 \times 10^{-4}$ | 22/25, +175.2 | 5.3 | $2.0 \times 10^{-3}$ | R0 +0.6 %, R1 −1.3 %, C1 −1.1 % | yes |
| D1 `r-3kohm---c-1microfarad` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | $2.5 \times 10^{-4}$ | 23/26, +203.0 | 6.6 | $2.0 \times 10^{-3}$ | R0 +0.6 %, R1 −1.3 %, C1 −1.0 % | no |
| D1 `r-47kohm` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable | $2.8 \times 10^{-3}$ | 21/26, +71.0 | 2.5 | $1.2 \times 10^{-2}$ | R0 −7.6 %, R1 −1.2 %, C1 +0.0 % | no |
| D1 `sin-protoboard` | `R0-L0-p(R1,CPE1)` | not identifiable | $9.9 \times 10^{-4}$ | 26/30, +48.5 | 2.0 | $1.8 \times 10^{-3}$ | R0 +0.7 %, R1 −1.1 %, C1 −0.9 % | yes |
| D2 `hiadac-2-wire` | `R0-p(R1,CPE1)-p(R2,CPE2)` | predictively equivalent | $5.8 \times 10^{-3}$ | not fitted | – | – | – | yes |
| D2 `hiadac-3-wire` | `R0-p(R1,CPE1)-p(R2,C2)` | not identifiable | $1.1 \times 10^{-3}$ | not fitted | – | – | – | yes |
| D2 `pulse-excitation` | none | `DataInvalid` | $1.3 \times 10^{-1}$ (conditional) | 3/29, +0.8 | 1.5 | – | – | yes |
| D3 `diode-0v` | `R0-L0-p(R1,C1)` | predictively equivalent | $6.6 \times 10^{-3}$ | 9/34, +9.7 | 2.9 | $3.0 \times 10^{-2}$ | R0 +0.3 %, C1 −0.7 % | yes |

Criteria (D1 and D2, 11 spectra): P1 {{R-T5-P1}}, fail; P2 {{R-T5-P2}}, fail; P3 {{R-T5-P3}} wrong `Resolved`, pass; P4 0/11 noise-free flags, pass. On D1 every check before the ranking passes and the built network is fitted in every run; it loses in the ranking, with a residual below 1 Hz of {{R-T5-D1-RESID-LF}} and above 1 kHz of {{R-T5-D1-RESID-HF}} on the seven spectra whose Lin-KK residual is below $10^{-3}$. In {{R-T5-D1-ELEMENTS}} D1 runs all three built elements are in the selection within 5 % (resistors) and 20 % (capacitors) of nominal. The additions are a series inductance of 0.24 to 5.6 µH and one or two small arcs of 0.4 to 19 Ω (7 of 8 runs each), some with a CPE exponent up to 1.005: the nesting refit widens the box of a shared parameter that sits on its edge, a defect of the released engine kept because the engine is frozen. The D2 analyser selections are two RC pairs (CPE exponents 0.986 to 1.005) whose resistances sum to 14.7–14.9 GΩ. The canonical match counts a parasitic element and a response-equivalent form as misses; the post-hoc reading shows that the misses are of these kinds and does not change the outcome.

## The instrument-accuracy mode (exploratory)

Equation (2) judges a model against the measurement noise only. An optional mode (`--instrument-accuracy`), off in the released engine and in every result of the manuscript, adds a **declared relative accuracy floor** $a$, by default 0.003 of $|Z|$: an assumed generic value of the order of the tightest contours instrument makers publish [@biologic2019an54], not the accuracy of any instrument used here. It combines two interventions. The **selection rule** applies to a measured spectrum whose Lin-KK residual is at most $a/4$: among the submodels of the AICc winner that keep its series resistance, the one with the fewest parameters whose relative RMSE is at most $a$ becomes the primary model. The **reserve candidate** keeps a slot for the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)`. The mode was specified with the D1 and D2 spectra in view, so its results there generate a hypothesis. It runs in a later build (commit `e7e6566`) whose default reports are byte-identical to the released build on the 202 spectra checked.

**Table S18. The two interventions on D1 and D2 (11 spectra), a synthetic bank of 40 instrument-like networks and 80 clean battery spectra.** "Equivalent" accepts a response-equivalent form and a lead inductance with ideal capacitors; "class" also reads a CPE as a capacitor.

| arm | equivalent | class | canonical (P1) | `Resolved` | synthetic bank, class | battery: rule applied | battery: arc removed |
| --- | --- | --- | --- | --- | --- | --- | --- |
| default engine | 0/11 | 3/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| selection rule only | 6/11 | 9/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |
| reserve candidate only | 2/11 | 2/11 | 0/11 | 0/11 | 14/40 | 0/80 | 0/80 |
| both (the mode) | 8/11 | 8/11 | 6/11 | 4/11 | 39/40 | 25/80 | 11/80 |

Under the frozen canonical criteria P1 and P2 would still fail ({{R-ACC-PHYS-TOP1}} and {{R-ACC-PHYS-TOP5}}), with {{R-ACC-PHYS-RESOLVED}} `Resolved` runs, {{R-ACC-PHYS-FALSE}} on a wrong network. On the synthetic bank, `Resolved` named a Top-1 other than the canonical built topology on {{R-ACC-PS-FALSE-DEFAULT}} spectra by default and {{R-ACC-PS-FALSE-MODE}} with the mode ({{R-ACC-PS-FALSE-CLASS-MODE}} reading a CPE as a capacitor). The sealed-test endpoints were not degraded when replayed with the mode. On real cells the mode has a cost: its precondition holds for {{R-ACC-CAMPAIGN}} stored runs, and on 80 clean battery spectra the rule removed an arc in {{R-ACC-BATT-FEWER-ARCS}} applications (held-out relative RMSE up to {{R-ACC-BATT-RMSE-MAX}}), because a process smaller than the floor cannot be told from the instrument. Its prospective test, below, did not support it.

## The laboratory dummy-cell test (previous test)

**What was tested.** The protocol (`paper/protocols/test-6/PROTOCOL.md`) names as the engine under test "the released engine of the paper, with the instrument-accuracy mode on by default" (commit `e2d595d`), and as comparator its preceding release, the binary `79d228d6…`. The test failed (Q1 and Q3), and the default was reverted after the opening (commit `4d6726b`), so the released engine of the paper is the comparator of this test. **Limitations.** The 18 spectra were measured on 5 May 2026 and the protocol was frozen on 11 November 2026, six months later; the protocol records that before the freeze the files were only listed and hashed and one header was read. The freeze (`4ad9d14`, 22:35:40) and the binding (`43d4029`, 22:35:53) are 13 s apart, and whether they were pushed separately cannot be verified. Nominal values exist only where a file name encodes them (Table S21); no tolerance and no measured component value was recorded, and the leads and the instrument were not characterised. One network, L6, has no recorded construction. Seven spectra of three networks (L4, L5) place an inductor in parallel with a capacitor, which the library cannot express. The spectra were imported from the frequency, |Z| and phase columns of the `.teq4Z` exports without re-gridding.

**Table S19. Laboratory dummy-cell test.** Q1 and Q2 count the ten in-library spectra (L1–L3); Q3 counts the 17 spectra of known construction (L1–L5); Q4 counts all 18.

| endpoint | engine under test (accuracy default) | released engine (comparator) | criterion |
| --- | --- | --- | --- |
| Q1 Top-1 is the effective network | {{R-T6-ACC-CLASS}} | {{R-T6-CLASS}} | ≥ 75 % (both fail) |
| Q2 effective network in the five best | {{R-T6-ACC-TOP5}} | {{R-T6-TOP5}} | ≥ 90 % (under test passes, released fails) |
| Q3 `Resolved` on a wrong network | {{R-T6-ACC-FALSE}} | {{R-T6-FALSE}} | none (under test fails, released passes) |
| Q4 noise-free flag | 0/18 | 0/18 | none (both pass) |
| Top-1 is the exact schematic (no criterion) | {{R-T6-ACC-CANON}} | {{R-T6-CANON}} | – |

Q1 is paired: each engine is right on one spectrum where the other is not (exact McNemar $p$ = 1). The accuracy rule applied to two spectra. Its wrong `Resolved` is `p(r1,c1)`, whose impedance is flat at about 23 Ω from 1 Hz to 100 kHz: the arc lies above the band, and the rule reduced the selection to `R0-L0`; the released engine selected `R0-L0-p(R1,CPE1)` there and did not certify it.

**Table S20. Laboratory dummy-cell test per spectrum, primary run of the released engine** (seed 42; match = effective-network match). The engine under test gave the same Top-1 except for `p_r1_c1` (`R0-L0`, `Resolved`, wrong), `p_r1_c2` (`R0-p(R1,C1)`, match, `Resolved`), `p_r3.3k…` (`R0-p(R1,C1)-p(R2,C2)`, match) and L6 (`L0-R0`).

| network | spectrum | constructed | Top-1 | state |
| --- | --- | --- | --- | --- |
| L1 | `r1-c1` | `R0-C1` | `R0-CPE1` (match) | not identifiable |
| L1 | `r1-c2` | `R0-C1` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-Wo1` | not identifiable |
| L1 | `r1-c3` | `R0-C1` | `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-W1` | not identifiable |
| L1 | `r1-c4` | `R0-C1` | `L0-R0-CPE1` (match) | topology dependent |
| L2 | `p_r1_c1` | `p(R1,C1)` | `R0-L0-p(R1,CPE1)` (match) | not identifiable |
| L2 | `p_r1_c2` | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | not identifiable |
| L2 | `p_r1_c3` | `p(R1,C1)` | `R0-L0-p(R1,C1)-p(R2,C2)` | topology dependent |
| L2 | `p_r1_c4` | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | not identifiable |
| L3 | `p_r3.3k_c0.1uF_-p_3.3k_c1uF_-r330` | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` (match) | not identifiable |
| L3 | `r3-p_r5_c4_-p_r2_c3` | `R0-p(R1,C1)-p(R2,C2)` | `R0-L0-p(R1,CPE1)` | not identifiable |
| L4 | `r1-p_c4_l1` | `R0-p(C1,L1)` | `R0-p(R1,C1)` | not identifiable |
| L4 | `r1-p_c4_l4` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-W1)` | not identifiable |
| L4 | `r1-p_c4_l4_1kHz_-_500KHz` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-p(R2,L1))` | not identifiable |
| L4 | `r1-p_c4_l4_5kHz_-_100KHz_100pts` | `R0-p(C1,L1)` | `R0-p(CPE1,R1-p(R2,L1))` | topology dependent |
| L5 | `r1-p_L3_C4_-p_c3_r5` | `R0-p(C1,L1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | not identifiable |
| L5 | `r1-p_L3_C4_-p_c3_r5_250KHza5000` | `R0-p(C1,L1)-p(R2,C2)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | not identifiable |
| L5 | `r1-p_L3_C4_-p_c3_r5_500KHz` | `R0-p(C1,L1)-p(R2,C2)` | `R0-L0-p(R1,C1)-p(R2,C2)-p(R3,C3)` | not identifiable |
| L6 | `r23-22+-10` | not recorded | `L0-R0-p(R1,CPE1)` | not identifiable |

**Table S21. Values encoded in the file names of the laboratory dummy cells.** Only one network carries component values in its name; the other names carry component labels (r1, c1, …) without values, and the name of L6 is not documented.

| network | file names | values in the name |
| --- | --- | --- |
| L1 | `r1-c1`, `r1-c2`, `r1-c3`, `r1-c4` | none (labels) |
| L2 | `p(r1,c1)` to `p(r1,c4)` | none (labels) |
| L3 | `p(r3.3k,c0.1uF)-p(3.3k,c1uF)-r330` | 3.3 kΩ parallel to 0.1 µF, 3.3 kΩ parallel to 1 µF, 330 Ω in series |
| L3 | `r3-p(r5,c4)-p(r2,c3)` | none (labels) |
| L4 | `r1-p(c4,l1)`, `r1-p(c4,l4)` (three sweeps) | none (labels); sweep bands in two names |
| L5 | `r1-p(L3,C4)-p(c3,r5)` (three sweeps) | none (labels); sweep bands in two names |
| L6 | `r23-22+-10` | undocumented |

[[REFERENCES]]
