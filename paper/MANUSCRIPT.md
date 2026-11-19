# Topological instability and parameter identifiability in an automated equivalent-circuit analysis engine

**José Iván González^1,2,z^, Romina Carballo^1,2^, María Celina Bonetto^1,2^, Santiago Sobral^2^, Eduardo Mayo Yanes**

*^1^ Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*^2^ Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina*

*^z^ Corresponding author: jigonzalez930209@gmail.com*


## Abstract

Equivalent-circuit analysis of impedance spectra usually reports one circuit, although automated selection depends on the random starting points (seeds), the library and the ranking rule. We present EIS-Infer, an open-source engine that reports the competing circuits with their stability across seeds, their disagreement at held-out frequencies and the identifiability of their parameters. In 100 battery spectra fitted from 20 seeds, the best-ranked circuit was the same in every seed for 79 spectra, the support set (circuits within ΔAICc 8 of the best) for 58 and the five best circuits for 53; a candidate pool shared by all seeds raised these counts to 94, 75 and 66, so most instability comes from the search. Stability did not imply identifiability: 56 of 80 stable selections had an undetermined parameter. Disagreement between circuits tracked held-out error only partly (rank correlation 0.52). In a sealed test passed at the fourth attempt, single-circuit verdicts named the generating circuit in 59 of 65 synthetic spectra but were issued for none of 150 and 8 of 150 measured spectra, whose reports covered 146 and 114 of 150, the second below the 90 % target; on 30 dummy-cell spectra none was issued, so none named a wrong network.

## Introduction

Most analyses of electrochemical impedance spectra fit an equivalent circuit, a network of resistors, capacitors and related elements [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique. Fletcher tabulated networks that have the same impedance at every frequency [@fletcher1994], and Berthier et al. showed that circuits containing constant-phase elements cannot be told apart when their exponents are equal [@berthier2001]. A circuit that fits better is therefore not, by itself, a better description of the mechanism.

In the established workflow, implemented both in instrument software and in open-source packages [@murbach2020; @yrjana2022pyimpspec], the analyst chooses the circuit, the measurement is checked for Kramers–Kronig consistency [@boukamp1995; @schonleber2014; @agarwal1992], and the parameters are fitted by complex non-linear least squares [@boukamp1986]. The reported uncertainty is that of the parameters given the chosen circuit; the choice itself carries none. Several approaches have automated the choice. Information criteria rank competing circuits [@ingdal2019], AutoEIS generated candidates by evolutionary search and evaluated them by Bayesian inference [@zhang2023autoeis; @sadeghi2025autoeis], and classifiers trained on labelled spectra propose a circuit class [@schaeffer2023; @eisgpt2026]. In each case the answer is one circuit or a ranked list.

Automation adds sources of variation that a single answer does not show. The search is non-convex and stochastic, so the selected circuit can depend on the random starting points of the optimiser. Several circuits can lie within a few units of the information criterion. And a circuit that is selected consistently can still have parameters that the data do not determine, a question of practical identifiability [@raue2009]. These three questions are rarely reported together, and an analysis always ends with a circuit, even when the data do not single one out.

We address them within four established frameworks. Information-theoretic multimodel inference [@akaike1974; @hurvich1989; @burnham2002] treats model selection as an inference whose result is the set of models the data support, conditional on the candidate set; here the candidate library acts as a declared prior. Measurement models and Kramers–Kronig tests [@agarwal1992; @boukamp1995] decide whether a spectrum can be interpreted at all, before any circuit is compared. The profile likelihood [@raue2009] separates the parameters the data determine from those they do not. Selective prediction with a reject option [@chow1970] treats declining to answer, with a stated reason, as a legitimate outcome whose rate is part of the method's performance.

The objective of this work is to develop and evaluate an automated equivalent-circuit analysis that reports, for each spectrum, the circuits the data support, together with their stability across optimiser seeds, their disagreement at frequencies not used in the fit and the identifiability of their parameters, and that states the reason whenever a single circuit cannot be justified. To this end we present EIS-Infer, an open-source engine, and use it to separate the instability caused by the search from that caused by the ranking rule, to test whether a stable selection is also identifiable, and to measure whether the disagreement between circuits predicts the error at held-out frequencies. We then assess the single-circuit verdict on synthetic spectra of known origin, on measured spectra and on dummy cells of known construction, in sealed tests whose protocols were committed before the tested engine was run on their spectra.

What is new is the form of the answer rather than the quality of the fit: the result is a model set with its stability, disagreement and identifiability, or an explicit abstention with its reason. We do not claim a ranking of software, the identification of a mechanism or structural identifiability: the library is a declared prior, dataset labels are labels, and the only physical checks are the dummy-cell tests.


## Methodology

EIS-Infer turns a spectrum into a report in six steps (Figure 1), described below after the data sets. Every result comes from the released build (commit `0393674`, binary SHA-256 `79d228d6…`).

*Datasets.*—The spectra are split into partitions that are kept apart (Table S3). Only the sealed tests are prospective; the development data (2 969 reports: 1 653 measured, 812 synthetic with noise and 504 BatteryDEV spectra without measurement noise), the internal held-out set and the stability samples were available during development, so their results are development estimates. Every spectrum is archived in a normalised public corpus [@gonzalez2026corpus]; the source datasets are cited with Table S4.

[[FIGURE figure1 wrap | **The six steps from a spectrum to a report.** The measurement is checked on the full spectrum before any split; candidates are generated, fitted and ranked on the training frequencies; the competing circuits are then tested across seeds, at held-out frequencies and for identifiability, and the report states which check, if any, prevents a single-circuit verdict.]]

*Measurement validation.*—A descriptive quality score and the Lin-KK test [@boukamp1995; @schonleber2014; @agarwal1992] are computed on the full spectrum before any split. Lin-KK also detects drift and curves without measurement noise. A failing spectrum is `DataInvalid` and still receives its model set.

*Candidate generation.*—A circuit combines resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the distributed elements W, Wo, Ws and G (supplementary material). Candidates come from a declared library of literature shapes and heuristic families, from the distribution of relaxation times (DRT) [@saccoccio2014; @wan2015; @ciucci2019], used only to propose candidates, and from a structural enumeration. Two spellings of one circuit count as one. No learned proposer is used, although the engine accepts one. Public labels are circuits that other authors chose and fitted, not ground truth: a classifier trained on them learns those choices, and its probability measures agreement with the labels rather than support from the data [@schaeffer2023]. A learned proposer would also add a source of variation that this study sets out to isolate, so every candidate comes from declared, deterministic rules.

*Fitting and certification.*—Each candidate is fitted by Levenberg–Marquardt from 1 024 log-uniform starting points with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is admissible, and can be ranked, when it converged with finite residuals and a relative RMSE of at most 0.1; it is certified when, in addition, no parameter sits at a bound. Certification is an internal check, not a physical validation.

*Model ranking.*—Candidates are ranked by an effective corrected Akaike criterion [@akaike1974; @hurvich1989; @burnham2002; @ingdal2019] with two real observations per frequency:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

The factor $f = (1-\rho)/(1+\rho)$, floored at 0.2, discounts residuals correlated across frequency; $\rho$ is estimated once per spectrum from the sign changes of the Lin-KK residuals [@sheppard1899], so every candidate receives the same factor. Hereafter, AICc denotes equation (2), which assumes Gaussian errors proportional to $|Z|$. The **support set** is the set of admissible candidates within ΔAICc 8 of the best, including the primary model; it assigns no probability. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse ($B \supset A \Rightarrow RSS_B \le RSS_A$), refitting B from A's optimum when it does.

*Assessment of the competing circuits.*—Each spectrum is analysed with several seeds, each a run of 1 024 starts from its own random stream: 11 in most samples and 20 in a 100-spectrum battery sample run with a reduced candidate budget (four base library candidates instead of sixteen, no structural enumeration). Each change of the selected circuit between two seeds is classified by whether the first seed's selection was not generated by the second, generated but not certified, or certified and ranked lower. The spread of the five best circuits at 20 % of the frequencies held out by a deterministic split measures their disagreement. A parameter is identifiable when the data determine it within a factor of two: fixing it at half and at twice its value, with the others refitted, must raise the RSS beyond the 95 % likelihood-ratio threshold.

*Validity states and reporting.*—The operational status (`Valid`, `Qualified` or `Rejected`) decides whether a report, a model set with a reason code, is issued; coverage is the share of spectra with a report. The **validity state** is the first of nine checks that gives a reason not to trust a single circuit; a run that passes all nine is **`Resolved`**: one circuit survives under the declared library and error model, which is not the identification of a mechanism (Table 1; all checks in Table S5 and Figure S1). A selection is stable across seeds when the same circuit and structural class are best in at least 80 % of the seeds and the five best circuits overlap by at least 0.80 on average.

**Table 1. Most frequent validity states. The checks run in order and the first that holds sets the state.**

| state | meaning for the reader |
| --- | --- |
| `DataInvalid` | the measurement fails quality control or Kramers–Kronig consistency, or drifts |
| `LibraryInsufficient` | no candidate fits acceptably |
| `ParametersNotIdentifiable` | a parameter of the primary model is not determined within a factor of two |
| `TopologyDependent` | the support set holds several circuits, some identifiable and some not |
| `Resolved` | one circuit survives all nine checks |

*Prospective validation.*—Each sealed test has three separate commits: a protocol fixing the sample, endpoints, pass criteria and analysis code; a binding of the engine binaries; and a single opening. The **sealed test** of the verdicts was frozen before the released engine was built. Its parts are S, 330 synthetic spectra from 20 library circuits and six out-of-library shapes in five noise strata; M, 150 unseen spectra of two measured datasets [@subotic2023soec; @zucca2025metsupercap]; and U, 150 unseen spectra of 19 further measured datasets (Table S16), whose other spectra were seen during development. All eight endpoints had to pass against the engine's preceding release; before the opening, and without access to the sealed spectra, a recorded deviation replaced the 90 % coverage criterion for U by superiority over the preceding release, and we report both.

*Dummy-cell tests.*—The **public dummy-cell test** ran the released engine on D1, eight exports of one Randles cell `R0-p(R1,C1)` (100 Ω, 1 kΩ, 1 µF; the source does not document what distinguishes the exports) [@miranda2026dummy]; D2, three measurements of the Beaunier coating model `p(C1,R1-p(R2,C2))` [@beaunier1976; @lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]; and D3, a diode network without criterion [@lentka2021diode]. It required the built topology to be best-ranked for at least 75 % of D1 and D2 (P1) and among the five best in every spectrum (P2), no `Resolved` verdict on a wrong network (P3) and no noise-free flag (P4). The **laboratory dummy-cell test** (supplementary material) compared a candidate engine with an instrument-accuracy mode switched on by default (commit `e2d595d`) against the released build; the candidate failed and the default was reverted after the opening (commit `4d6726b`), so the released engine used throughout this paper was that test's preceding release.

*Experimental.*—[RESERVED: laboratory dummy cells of sealed test 7 — component nominal, tolerance and measured values; potentiostat make, model and software; amplitude, frequency range, points per decade and integration; terminal configuration, cables and mounting; short- and open-circuit measurements; repetitions; measurement date and protocol freeze date. About 200 words, to be written from the files of test 7 after its protocol is frozen.] xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx


## Results and Discussion

### Stability of the selected circuit across optimiser seeds

The best-ranked circuit survives a change of seed more often than the set of circuits that compete with it (Figure 2A). In the 100 battery spectra fitted from 20 seeds, the best-ranked circuit is the same in every seed for {{R-STAB-20-TOP1}} spectra, the support set for {{R-STAB-20-SUPPORT}} and the five best circuits for {{R-STAB-20-RAW-TOP5}}. The contrast holds with 11 seeds and the full candidate budget: {{R-DESIGN-RAW-TOP1}}, {{R-DESIGN-SUPPORT}} and {{R-DESIGN-RAW-TOP5}} in a 300-spectrum sample from 15 datasets, and {{R-T4-E2-ENGINE}} and 28/60 for the best-ranked circuit and the five best circuits in the 60 unseen spectra of the sealed test (replication sample in Table S10).

[[FIGURE figure2 wrap | **The best-ranked circuit is more stable across seeds than its alternatives, and a shared candidate pool removes most of the change.** 100 battery spectra, 20 seeds. (A) Share of spectra whose best-ranked circuit, support set (ΔAICc ≤ 8) or five best circuits are identical in all seeds, in three samples (spectra × seeds). (B) The same counts when each seed searches its own candidates and when all seeds share one candidate pool. (C) Cause of each change of the selected circuit, over the 3 088 (100 × 20) and 3 600 (300 × 11) ordered seed pairs with a change: the selection of one seed was not generated, not certified, or certified and ranked lower in the other.]]

### Origin of the instability: search rather than ranking

The changes come from the search, not from the ranking rule (Figure 2C). Of the {{R-CAUSE-ORDERED}} ordered seed pairs whose selection differs, the first seed's selection was not generated by the second seed in {{R-CAUSE-NOT-GENERATED}}, generated but not certified in {{R-CAUSE-NOT-CERTIFIED}}, and certified but ranked lower in {{R-CAUSE-RANKED-LOWER}}; in the 300-spectrum sample the shares are {{R-DESIGN-CAUSE-NOT-GENERATED}}, {{R-DESIGN-CAUSE-NOT-CERTIFIED}} and {{R-DESIGN-CAUSE-RANKED-LOWER}}. The ranking rule is the same deterministic function of the fits in every seed, so even a lower rank reflects a difference of search: the second seed certified a candidate that the first did not (707 of the 819 pairs ranked lower) or fitted the same candidates to different optima (112). When the 100 spectra are re-run with every seed fitting the same pool, the union of the candidates generated by the 20 original seeds, the stable counts rise to {{R-FIXED-TOP1}}, {{R-FIXED-SUPPORT}} and {{R-FIXED-TOP5}} (Figure 2B). Of the {{R-FIXED-CAUSE-ORDERED}} ordered changes that remain, {{R-FIXED-CAUSE-NOT-CERTIFIED}} involve a circuit certified by one seed and not by the other.

The ranking rule is a separate sensitivity: on the same fits, the nominal AICc changes the winner of 426 of the 3 300 runs of the 300-spectrum sample (13 %; supplementary material). The instability left with a shared pool cannot separate an ambiguity of the data from incomplete optimisation.

### Identifiability of stable selections

[[FIGURE figure3 wrap | **Selections that are stable across seeds often carry parameters that the data do not determine.** (A) Validity state of the 100 battery spectra (20 seeds), by agreement between seeds; no spectrum is `Resolved`. (B) States of the 6 439 parameters of 750 models (five per spectrum, 150 spectra); the cross-circuit share compares parameters of the same name in different circuits.]]

Stability across seeds does not mean that the data determine the parameters (Figure 3A). Of the 100 battery spectra, {{R-CONSENSUS-STABLE}} have a stable selection, and in 56 of these 80 the primary model has a parameter that the data do not determine within a factor of two; the other 24 are `TopologyDependent` (22) or `NoiseCorrelated` (2), so none is `Resolved`. Across five models fitted to each of 150 spectra ({{R-IDENT-PARAMS}} parameters), {{R-IDENT-STABLE}} parameters (48 %) are determined within their circuit, {{R-IDENT-BOUND}} (7 %) are limited by a bound and {{R-IDENT-NONID}} (14 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) take values in competing circuits whose intervals do not overlap (Figure 3B). This share compares parameters by name, so it is an upper bound. A parameter value must therefore be read inside its circuit.

### Disagreement between circuits and prediction error

On 1 779 answered train-only splits of the 300-spectrum sample in six hold-out schemes, the largest spread of the five best circuits and the held-out relative RMSE have a Spearman correlation of 0.52, from 0.24 for the high-frequency tail to 0.62 for block hold-outs (Table S12, Figure S3). Some small spreads hide large errors and some large spreads predict well: the spread measures how much the hypotheses differ, not how wrong they are. The check `PredictionUnstable`, which flags supported circuits whose held-out spread exceeds 20 % of the impedance modulus, fired once in the 630 spectra of the sealed test.

### Single-circuit verdicts on synthetic and measured spectra

The single-circuit verdict is rare on measured spectra. `Resolved` is reached by 47.9 % of the noisy synthetic development runs and by 2.7 % of the measured ones (44 of 1 653); most measured runs stop at `ParametersNotIdentifiable` or `TopologyDependent` (Table S8). The rate of `Resolved` depends mainly on the support window (Table S9).

The sealed test confirmed this pattern prospectively. The engine passed seven of the eight frozen criteria; report coverage on part U failed the original criterion and passed the amended one (Table 2). On synthetic spectra, `Resolved` named the generating circuit in {{R-T4-E3}} of its verdicts. On measured spectra the engine issued a report for {{R-T4-E6-COVERAGE}} of M and {{R-T4-E7-COVERAGE}} of U, where 23 of the 36 spectra without a report are `DataInvalid`, including all 14 NASA battery spectra, whose Lin-KK residual is at least 2 % across the band (Table S16). It named one circuit for none of the 150 spectra of M and 8 of the 150 of U. Declining to name a single circuit is therefore part of the answer, not a failure of the analysis: every answered spectrum received its model set, its support set and the check that prevented a single-circuit verdict.

**Table 2. The sealed test. Pass criteria fixed before the engine was built; for E7 the original and the amended criteria are both shown. Coverage is the share of spectra that receive a report.**

| endpoint | population | engine | preceding release | criterion | result |
| --- | --- | --- | --- | --- | --- |
| E1 best-ranked circuit is the generating one | S in-library, KK-consistent (200) | {{R-T4-E1-ENGINE}} | {{R-T4-E1-COMPARATOR}} | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 best-ranked circuit stable in 11 seeds | stability subset (60) | {{R-T4-E2-ENGINE}} | {{R-T4-E2-COMPARATOR}} | superior, McNemar $p$ < 0.05 | pass ($p$ = {{R-T4-E2-P}}) |
| E3 `Resolved` names the generating circuit | `Resolved` runs of E1's population | {{R-T4-E3}} | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 `Resolved` out of the library | S out-of-library, KK-consistent (78) | {{R-T4-E4}} | 0/78 | ≤ 10 % | pass |
| E5 drift detected / false alarms | S drift (52) / KK-consistent (278) | {{R-T4-E5-DETECTED}} / {{R-T4-E5-FALSE}} | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 report coverage, held-out error | M (150) | {{R-T4-E6-COVERAGE}}, {{R-T4-E6-RMSE}} | 145/150 | ≥ 90 %; ≥ preceding release − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | pass |
| E7 report coverage, held-out error | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | original: ≥ 90 %; amended: superior, McNemar $p$ < 0.05; both: ≥ preceding release − 3 points, RMSE ≤ $8.9 \times 10^{-3}$ | original **fail** (76.0 % < 90 %); amended pass ($p$ = {{R-T4-E7-P}}) |
| E8 noise-free flag / false flags | S exact (52) / noisy (278) | {{R-T4-E8-FLAGGED}} / {{R-T4-E8-FALSE}} | no flag | ≥ 90 % / ≤ 5 % | pass |

### Dummy cells of known construction

[[FIGURE figure4 wrap | **On a measured Randles dummy cell, the built network misfits by about the published accuracy contour, several times the noise, and the ranking prefers a larger circuit.** D1, `r-1kohm`. (A) Measurement, best-ranked circuit and built network; the curves coincide at this scale; selected frequencies are marked. (B) Relative residual of the two fits; the built network leaves a systematic residual above 1 kHz, comparable to the 0.3 % accuracy contour (dashed) and several times the Lin-KK residual (dotted). Fitted values in Table 3.]]

On the public dummy cells the best-ranked circuit was never the built topology ({{R-T5-P1}}), which was among the five best in none of the 11 spectra of D1 and D2 ({{R-T5-P2}}); P1 and P2 failed. P3 and P4 passed: no run was `Resolved` and no measurement was flagged as a noise-free curve. On D1 the departure lies in the ranking (Figure 4, Table 3). Every D1 spectrum passes the measurement checks and the built network is fitted in every run, but on the seven spectra whose Lin-KK residual is below $10^{-3}$ its residual is {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual and largest above 1 kHz. The selection keeps the built elements within 5 % (resistors) and 20 % (capacitors) of their nominal values in {{R-T5-D1-ELEMENTS}} runs and adds a series inductance and a small arc. The root-mean-square residual of the built network ($1.8 \times 10^{-3}$ on `r-1kohm`) and its root-mean-square value above 1 kHz (up to $3.0 \times 10^{-3}$ across the seven spectra) are comparable to the 0.3 % accuracy contour that instrument makers publish [@biologic2019an54], with single points above it (Figure 4B), yet several times the noise; these measurements are more precise than they are accurate, and equation (2) has a noise term but no accuracy term. On the two high-impedance spectra of D2 the departure comes earlier: the DRT resolves no peak, and the ideal two-arc network enters the pool only in CPE forms.

**Table 3. Fits of the D1 spectrum `r-1kohm` (Figure 4). SI units; a CPE is $Z = 1/(Q(j\omega)^n)$.**

| fit | circuit | parameters | relative RMSE |
| --- | --- | --- | --- |
| nominal | `R0-p(R1,C1)` | R0 = 100; R1 = 1 000; C1 = $1 \times 10^{-6}$ | – |
| built network | `R0-p(R1,C1)` | R0 = 100.7; R1 = 986.9; C1 = $9.767 \times 10^{-7}$ | $1.763 \times 10^{-3}$ |
| best-ranked | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | L0 = $6.828 \times 10^{-7}$; R0 = 100.5; R1 = 1.24; CPE1.Q = $5.534 \times 10^{-4}$; CPE1.n = 0.8482; R2 = 986.3; CPE2.Q = $9.897 \times 10^{-7}$; CPE2.n = 0.9988 | $3.956 \times 10^{-4}$ |

On the 18 spectra of the laboratory dummy-cell test, the released engine's best-ranked circuit was the built network, read as an effective network, for {{R-T6-CLASS}} of the in-library networks, and it issued no `Resolved` verdict on any of the 18 spectra; the criterion against a wrong verdict counts the 17 spectra of known construction ({{R-T6-FALSE}}), and the criterion against a noise-free flag all 18. Seven of these 17 spectra, from three networks, place an inductor in parallel with a capacitor, which the library cannot express (Table S20). Across the 30 dummy-cell spectra of the two tests, the released engine issued no single-circuit verdict, so none named a wrong network.

[RESERVED: results of sealed test 7, one paragraph of about 120 words.] xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx xxxx

### Implications and limitations

A reproducible run is not a unique answer: the selected circuit changes with the seed, mostly because seeds generate and certify different candidates, and a stable selection often carries an undetermined parameter. The rarity of `Resolved` on measured spectra is informative rather than a loss: since the report keeps the competing circuits and the reason for each abstention, a reader can apply another criterion. Conversely, the dummy cells show that a correct abstention does not imply a correct ranking: the built topology was never best-ranked on the public dummy cells. The precision of `Resolved` is known only on synthetic spectra generated from the engine's own element equations.

The evidence has five limits. First, protocols, bindings and openings are separate commits of our own repository, not timestamped by a third party; commit identifiers were rewritten once with every tree unchanged, and separate pushes cannot be verified. The sealed test was the fourth sealed sample, after three that failed between 3 and 5 November 2026, so its pass is prospective for the released engine only. Second, in the laboratory dummy-cell test the freeze and the binding are 13 s apart (commits `4ad9d14` and `43d4029`), the engine under test was not the released one, and its spectra were measured on 5 May 2026, six months before the protocol was frozen on 11 November 2026, with nominal values only where file names encode them and no tolerances or measured values. Third, the physical checks are 12 public spectra of three dummy networks measured by others and 18 laboratory spectra, without distributed-element dummy cells or mechanism-controlled experiments. Fourth, the ranking assumes proportional, independent errors with a one-lag correlation, and was compared only with nominal AICc and BIC. Fifth, every partition but the sealed tests was available during development, the parameter states are uncalibrated screens, and the instability was measured with one engine.


## Conclusions

We presented EIS-Infer, an open-source engine that reports automated equivalent-circuit selection as a multimodel inference rather than as a single circuit. Across 20 seeds, the best-ranked circuit of 100 battery spectra was stable for 79 of them, the support set for 58 and the five best circuits for 53, and a shared candidate pool raised these counts to 94, 75 and 66, which places most of the instability in the search rather than in the ranking rule. Stability did not imply identifiability: 56 of 80 stable selections had an undetermined parameter. The disagreement between competing circuits tracked prediction error only partly (rank correlation 0.52). In a sealed test, the single-circuit verdict named the generating circuit in 59 of 65 synthetic spectra but was issued for none of 150 and 8 of 150 measured spectra, and report coverage fell below its 90 % target in one of the two measured parts. On 30 dummy-cell spectra no single-circuit verdict was issued, so none named a wrong network, although the built topology was never best-ranked on the public dummy cells. An automated analysis should therefore report the competing circuits, their stability, disagreement and identifiability, and a reason for every abstention.

## Data and code availability

Code, spectra, labels, protocols, manifests and results are at `https://github.com/jigonzalez930209/eis-infer`, archived at Zenodo (doi: [to be inserted on deposit]); the spectra also form one normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930).

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de Investigaciones Científicas y Técnicas (CONICET) for institutional support. Eduardo Mayo Yanes is listed without an affiliation at his request. **Author contributions (CRediT):** José Iván González: conceptualization, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing), visualization and project administration. Romina Carballo: [TBD: CRediT roles]. María Celina Bonetto: [TBD: CRediT roles]. Santiago Sobral: [TBD: CRediT roles]. Eduardo Mayo Yanes: [TBD: CRediT roles]. All authors approved the submitted version. **Funding:** this work received no specific funding. **Conflict of interest:** the authors declare no competing financial interest or personal relationship that could have influenced this work. **Use of generative AI:** Claude (Anthropic) was used to assist with software development, data-analysis scripts and language editing; the authors reviewed and verified all output and take full responsibility for the content.

[[REFERENCES]]
