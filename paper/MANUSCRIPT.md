# Topological instability, predictive disagreement and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra is usually reported as one fitted circuit. Using one automated engine, we show that this answer is conditional and propose an auditable multimodel report: the five best-ranked circuits (Top-5), their stability across random starts (seeds), their disagreement on held-out frequencies, a parameter identifiability state and a reason for every abstention.

Fitting agrees with independent implementations; the selected topology stays conditional on the search, ranking rule and error model. In 100 battery spectra fitted with 20 seeds, the selected circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra but the five-model set only for {{R-STAB-20-RAW-TOP5}}, a contrast that recurs in every sample; almost every change came from candidates found by one seed only. Stable selections often had undetermined parameters. In a sealed test, a single computationally supported circuit, when issued, matched the generating circuit in {{R-T4-E3}} synthetic spectra but was rarely issued on measured ones. On measured dummy cells, the engine never selected the built network alone, adding lead and instrument structure, and certified none. Reports were issued for {{R-T4-E7-COVERAGE}} of unseen spectra of 19 known banks, below a 90 % target. A single circuit is therefore not an auditable inference.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit modelling; model selection; identifiability; reproducibility; multimodel reporting.

---

## 1. Introduction

### 1.1 One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and instrumental artefacts. The usual interpretation fits an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique [@boukamp1986]. Different circuits can describe the same band within the noise, and a better fit is not, by itself, evidence for a better mechanism.

The useful question is therefore not only "which circuit fits best?" but "what can this measurement support, and what can it not?" A single circuit hides the candidates that were considered, the rule used to rank them, the starting points, and the predictions of the alternatives.

### 1.2 Why a top-1 answer is not enough

Automated analysis must solve a non-convex fitting problem with many local minima. The answer can change with the starting point, with the candidate library (which determines what can be found at all), with the ranking rule, and with the quality-control decision that removes points before fitting. A top-1 output collapses all of these choices into one circuit. It does not tell the reader whether the answer is stable or lucky.

Three questions are routinely mixed up. They are separated here:

- **Topological instability:** whether the selected circuit structure survives a change of starting points or of candidates.
- **Predictive disagreement:** whether the competing circuits predict different responses on frequencies they were not fitted to.
- **Parameter identifiability:** whether the parameters of one circuit can be determined from the data, and whether their interpretation survives a change of circuit.

A report that does not separate them cannot say whether a change of circuit matters.

### 1.3 What existing tools do

Existing tools fit circuits well and, in some cases, generate candidates automatically: `impedance.py` implements the complex nonlinear least-squares (CNLS) fit [@murbach2020], `pyimpspec` provides an independent implementation of the standard elements [@yrjana2022pyimpspec], and AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. Here they serve as controls of the fitting, not as competitors in a ranking.

### 1.4 Thesis and findings

The thesis of this paper is that automated equivalent-circuit selection is a multimodel inference conditioned on the library, the search, the error model and the measured band, and that it should be reported as one, not as the identification of a mechanism. The contribution is methodological, not a better selector. The individual tools are established (Table 1); what is new is the evidence, measured with one engine, for five propositions that a single-circuit report hides:

1. **The winner is more stable than the competition.** Across every sample, the selected circuit survives a change of seed far more often than the five-model set does (Section 3.3).
2. **Candidate discovery dominates the observed instability.** When two seeds had the same candidate set, the ranking almost never changed; nearly every change between seeds is a candidate that one seed finds and another does not (Section 3.3).
3. **A stable topology is not an identifiable one.** Stable selections often contain parameters that the data do not determine (Sections 3.6 and 3.7).
4. **Predictive disagreement is not predictive error.** Competing circuits can disagree where none of them is wrong, and agree where all of them are (Section 3.5).
5. **Abstention is part of the inference.** A single computationally supported circuit is precise where it can be checked, but measured spectra rarely support one (Sections 3.7 and 3.8).

Two technical elements make these propositions auditable. Nesting-consistent fitting turns a mathematical property, a circuit never fits worse than a circuit it contains, into a check of the optimiser (Section 2.6). A sealed test, whose protocol, sample, gates and analysis code were committed before the engine was built, measures the verdicts prospectively, and a second sealed test runs the released engine on dummy cells of known construction (Section 2.9).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc, a quasi-likelihood form adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism: its only physical check is a small sealed test on public measurements of dummy cells built from resistors and capacitors (Section 3.9), and no mechanism-controlled electrochemical measurement was made. The instability is measured with one engine; whether other automated tools show the same instability across seeds has not been tested.

### 1.5 Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions (Section 2.4); it is an internal check, not a physical validation. On synthetic spectra, **generating-topology recovery** (Top-1 or Top-5 recovery) means that the selected circuit, or one of the Top-5, has the canonical topology of the generating circuit, that is, the syntax that produced the data; it is not the identification of a mechanism, and a circuit with the same response but another topology counts as a miss. On measured spectra with a published circuit, the same comparison is called **label agreement**.

A report carries three separate objects, which this paper never mixes (Section 2.10, Table 3, Figure 1B):

- the **operational status** (`Valid`, `Qualified` or `Rejected`), which decides whether a report is issued;
- the **validity state**, the first of nine checks that gives a reason not to trust a single circuit. A run that passes all nine is called **`Resolved`**. `Resolved` means that one topology survives the computational validity cascade under the declared library and error model; it does not mean that the physical mechanism has been identified;
- the **consensus state** across several seeds (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which describes agreement between seeds and says nothing about validity.

[[FIG01]]

---

## 2. Methods

**Software.** Every result comes from one build of the engine, the version released with the paper (repository commit `f848220`, binary SHA-256 `79d228d6…`; Data and code availability). The equation-equivalence and `pyimpspec` same-topology controls (Section 3.1) do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test (Section 2.9) also runs a comparator build named in its protocol.

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Every partition except the sealed test was available while the engine was developed, so its results are development estimates: the development banks, the internal held-out front, the additional measured banks (unlabelled), the stability samples and the re-evaluation sets. The internal held-out front is a leave-family-out bank that is not fitted during development, but its results were consulted. The critical stability sample served directly as development data for the search. `frozen500` is synthetic and carries the generating circuit. The sealed test (Section 2.9) is the only prospective evaluation.

Two further banks are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of the 499 answered development spectra and 53 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these banks are results on synthetic data. The engine recognises such spectra and ranks them on a separate basis (Section 2.5). Table 2 therefore separates measured, synthetic and noise-free spectra.

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out front, development-exposed | prediction and reference agreement |
| additional measured banks | 636 measured | unlabelled, development-exposed | report coverage and workflow |
| synthetic, known generator | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds, quick mode; development data | stress test (not a multi-bank estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds, full mode | multi-bank stability estimate |
| re-evaluation sets | 150 + 150 + 150 + 100 | frozen sets, development-exposed | identifiability campaign; coverage and prediction |
| sealed test | 330 synthetic + 150 + 150 measured; 60 for stability | frozen and pushed before it was run, opened once; measured parts from known banks | prospective verdict precision, report coverage, stability |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes and a structural enumeration. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element, both in series and in the classical Randles arrangement, and a two-arc circuit with a finite-length Warburg tail; inductive low-frequency points add two adsorption-loop circuits (Supporting Information, S20). The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms. Several of these sources and the policies of Sections 2.5 and 2.6 are domain rules; how much each contributes is measured for DRT, the parsimony window and the start budget (Supporting Information, Table S4), and a stage-by-stage ablation of the whole pipeline was not run.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before any split, so that deliberately held-out frequencies are not mistaken for acquisition gaps, as a descriptive penalty score (points, span, density, duplicates, gaps, outliers, noise, continuity, drift, saturation and sign mix), not a probability. The Lin-KK test [@boukamp1995; @schonleber2014] is also evaluated on the full spectrum. It decides consistency: a Wald–Wolfowitz runs test on the signs of its residuals separates structure from noise, and a residual above the pass limit whose signs look random ($z > -1.96$) is a conditional pass. When the violation is confined to one edge, the band that remains consistent (at least two-thirds of the points and two decades) is fitted. One extra regressor, $t_k \hat Z_k$, detects an impedance that changes linearly over the sweep (F > 15 and a change above 2.5 %). A Lin-KK residual below $10^{-5}$, or one that still falls with the ladder size below $6 \times 10^{-4}$, flags a spectrum without measurement noise. The thresholds are in the Supporting Information (S18).

`DataInvalid` therefore records a **measurement-validity concern**: failed quality control, a Kramers–Kronig inconsistency that is not confined to one edge, or drift. It does not prove the measurement wrong, and a drifting spectrum still receives its model set.

Training sufficiency applies only when a held-out split is requested. It is computed on the training indices: a subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. A spectrum analysed without a split is fitted on all its points and cannot receive this state.

### 2.4 Fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart (1,024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. Each damped step is solved in column-scaled coordinates, and a failed linear solve counts as a rejected step, so that a start on a deep circuit is not abandoned after its first iteration. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is an internal acceptance check, not a physical validation; the results that depend on the 0.1 limit are reported over a range of limits (Supporting Information, S7).

### 2.5 Ranking and its assumptions

**The ranking statistic.** Candidates are ranked by an effective AICc, a quasi-likelihood form of the corrected Akaike information criterion [@akaike1974; @hurvich1989; @burnham2002] adjusted for serially correlated residuals, with two real observations per frequency:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

Equation (2) follows the QAICc form described by Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by a variance-inflation factor $\hat c$, and the small-sample term keeps the nominal $n$. In the classical QAICc, $\hat c$ measures overdispersion with respect to a base likelihood; here it is used as an approximate correction for serial correlation of the errors across frequency, so equation (2) is an adaptation of that form, not the classical criterion. If the residuals follow a stationary Gaussian AR(1) process with lag-one correlation $\rho$, the probability that two consecutive residuals change sign is $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$; the effective fraction of independent observations of such a process is $f = (1-\rho)/(1+\rho)$. The engine measures $p$ on the residuals of the Lin-KK fit, not of each candidate. The Lin-KK model is a flexible Kramers–Kronig-consistent description of the same spectrum and does not depend on the candidate, so one factor $\hat c$ serves every candidate, as quasi-likelihood selection requires [@burnham2002]; a factor estimated from each candidate's own residuals would reward the circuits that fit worst. Negative correlation is not credited ($p$ is capped at 1/2), and $f$ is floored at 0.2, that is $\hat c \le 5$, because a variance-inflation factor much above about 4 points to a structural lack of fit rather than to correlated noise [@burnham2002]; on a synthetic development draw, floors between 0.15 and 0.25 gave the same selections. A spectrum without measurement noise keeps $f = 1$, and a residual floor of $10^{-5}$ per observation is added to its RSS, so fits below that floor tie on likelihood and the parameter count decides. The conventional thresholds 2 and 8 are adopted as declared policy thresholds on this adjusted scale; they are not re-calibrated for the correlation correction. Throughout the paper, AICc and ΔAICc denote the effective values of equation (2). Equation (2) is a declared, approximate correction, not a full error model: a comparison with generalised least squares under an explicit AR(1) covariance was not run.

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model in which the real and imaginary residuals at each frequency are zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Three assumptions follow. Proportional noise is assumed, not measured. The errors of the real and the imaginary part at one frequency are taken as independent, so each frequency contributes two observations; the Kramers–Kronig relations couple the expected values of the two parts, not their measurement errors, and independent errors of equal variance are the usual description of potentiostat noise [@orazem2008]. Errors across frequencies may be correlated, and equation (2) discounts that correlation through one lag of the Lin-KK residual signs only; when the correlation is significant (runs test $z < -1.96$ on a noisy spectrum), the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to these choices is measured directly: changing to unit weighting changes the Top-1 for 16 of 30 spectra (Supporting Information, S10), and ranking the same fits by minimum RMSE instead of AICc changes the generating-topology recovery from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}} (Section 3.4).

The **raw Top-5** is the order of equation (2) after certification and removal of duplicates. The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop. Adequacy comes before parsimony: if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. The **production Top-5** applies this window and is reported beside the raw one.

The **support set** is the certified candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

### 2.6 Refining the pool

The pool is refined in two steps (Supporting Information, S20). A neighbourhood search fits the circuits one edit away from the best models and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$. A violation proves a missed optimum, so every model is refitted from the embedding of its best submodel, and an inversion that survives is reported. This turns a property of the global optimum into an auditable check of the multistart.

### 2.7 Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1,024 starts and its own random stream, aggregated by canonical topology. The design and replication samples and the sealed stability subset run in full mode. The critical 20-seed campaign runs in the engine's quick mode: 1,024 starts per candidate, but a library budget of four base candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. Every change of answer between two seeds is classified as an **AICc-order change** (the same candidates, reordered), a **candidate-set change** or an alias. Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (Supporting Information, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$, with $\Delta Z$ the spread of the real and imaginary parts combined. The held-out layer has a limited role, stated here once. It does not validate a topology: an in-band held-out point is an interpolation that a flexible circuit passes easily. It does not calibrate uncertainty: the spread is not an interval. It answers one question, whether the competing hypotheses have observable consequences inside the measured band, and so separates an ambiguity that changes predictions from one that does not. The 20 % limit on the spread is a declared value, not one calibrated against error. The split is an evaluation device; a report without a split is fitted on every point.

**Parameters** are diagnosed on two separate layers. For the decision, profile likelihood is the criterion: every certified model within ΔAICc 8 of the best (at most five) receives a check in which each parameter is fixed at half and at twice its value and the others are refitted; the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two. A side that would leave the parameter's box is evaluated at the box edge: a CPE exponent, whose box is [0.4, 1], fitted at 0.62 is tested at 0.40 and at 1. A side that the box clamps onto the fitted value, as for a parameter fitted at its bound, and a failed refit count as not determined. A model is identifiable only when all its parameters are, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. Parasitic and electrochemical elements thus have the same veto; on the measured spectra of the sealed test, the inductance is never the only undetermined parameter (Section 3.8). For the descriptive identifiability campaign, the weighted Jacobian rank, the relative covariance and the bootstrap [@raue2009; @efron1979] add auxiliary evidence and assign `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, a **cross-topology flag** (`topology_dependent` in the report) marks a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. It is an interpretational flag, not an identifiability state, and it does not enter the validity cascade (the `TopologyDependent` validity state is a different check, Table 3). Because the positional name is a label, two such parameters may describe different processes, and the flag can overstate the disagreement; matching parameters by time constant was not attempted. Both layers are screening states, not calibrated against a ground truth of identifiability (Supporting Information, S8). Parameters are never averaged across circuits.

### 2.8 External controls

The external tools answer three separate questions, and no row is a performance ranking. **Are the equations right?** The element equations are evaluated by an independent implementation (`pyimpspec`). **Is the fit right?** The same circuit and data are fitted by each tool (`pyimpspec`, `impedance.py`, AutoEIS). **Does the rule matter?** The same candidates and starting points are ranked by one rule (harmonised ranking). A native-workflow comparison and an equal-CPU subset, in which each tool uses its own candidates and budget, test operational compatibility only and are reported in the Supporting Information (S12): AutoEIS cannot express the W, Wo, Ws and Gerischer families, so that comparison is not on equal terms. A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

### 2.9 Re-evaluation sets and the sealed tests

Four re-evaluation sets were frozen apart from the development banks: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their gates are fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design median, $5.93 \times 10^{-3}$), and a reason code on at least 99 % of the answers. They were opened while the engine was developed, and 23 of their spectra (1, 6, 9 and 7) belong to the spectra used to tune it, so their values are development estimates, not confirmations. They are reported with and without those spectra (Supporting Information, S17); sets B and C are the reported endpoints.

The **sealed test** is the only prospective evaluation, and it is a within-domain test. Its protocol fixed the sample, the endpoints, the gates and the analysis code before the engine was built, and was committed to the public repository; the engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It has three parts, frozen with a recorded seed: S, 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes, with no noise or with proportional, floor-type, serially correlated or drifting noise); M, 150 never-opened spectra of two measured banks (`soec-graz-stack`, `metsupercap-edlc`); and U, 150 never-opened spectra of 19 further measured banks. Every bank of M and U had other spectra available during development, so the test measures transfer to unseen spectra of known measurement domains, not to a new laboratory, instrument or chemistry. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets. Spectra of S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent).

Each endpoint has a gate, and the protocol required all of them to pass (Table 5): Top-1 generating-topology recovery on the 200 in-library KK-consistent spectra of S, non-inferior to the comparator by a 5-point margin (E1); seed stability of the canonical Top-1, superior to the comparator by an exact one-sided McNemar test (E2); precision of `Resolved` on the same 200 spectra, at least 20 verdicts with a Wilson lower bound of at least 0.80 (E3); `Resolved` on at most 10 % of the 78 out-of-library KK-consistent spectra (E4); `DataInvalid` on at least 70 % of the 52 drifting spectra and at most 5 % of the KK-consistent ones (E5); coverage, non-inferiority and median held-out error on M (E6) and U (E7); and the noise-free flag on at least 90 % of the 52 exact spectra and at most 5 % of the noisy ones (E8). The comparator is a build named in the protocol, the engine's preceding release, run with the same configuration. **One gate was amended.** The protocol's coverage gate for U was an absolute 90 %; before the opening, and without access to the sealed spectra, it was replaced in a recorded deviation by superiority over the comparator. Both gates are reported, and under the original one E7 fails.

**The physical-circuit test.** A second sealed test runs the released engine on public measurements of electrical networks built from discrete components, whose topology is known by construction and whose noise and parasitics are those of a real instrument. Its protocol, analysis code and populations were committed before any run; the source files, the imported spectra and the engine binary were bound in a separate pushed commit; and it was opened once. D1 is a Randles dummy cell, `R0-p(R1,C1)` with nominal 100 Ω, 1 kΩ and 1 µF, measured eight times with a potentiostat from 100 kHz to 0.1 Hz [@miranda2026dummy]. D2 is the Beaunier model of a coating, `p(C1,R1-p(R2,C2))` with resistances of gigaohms, measured by a pulse method and by a high-impedance analyser with two- and three-wire probes [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]. D3, a secondary population with no gate, is a 1 kΩ resistor in series with a 1 µF capacitor shunted by a silicon diode at 0 V [@lentka2021diode]. Every spectrum is run with 11 seeds, full mode and no split. The test passes when, on the 11 spectra of D1 and D2, the Top-1 has the constructed canonical topology for at least 75 % (P1), the constructed topology is in the raw Top-5 of every spectrum (P2), no `Resolved` verdict names a wrong network (P3), and no spectrum is flagged as noise-free (P4). Two deviations, on the import of D3 and on the licences, were recorded before the opening (Supporting Information, S21).

### 2.10 Report status and decision states

The **operational status** decides whether a report is issued: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (the fit captures the spectrum but carries explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A report is issued, and the spectrum counts as answered, unless its status is `Rejected` or its training subset is structurally insufficient. **Coverage** in this paper is report coverage, the share of spectra that receive a model set and a reason code; it is not single-topology coverage, the share that is `Resolved`, which is reported separately (Section 3.7). A spectrum can therefore be answered and still carry a validity state such as `DataInvalid` or `LibraryInsufficient`: the status says whether a model set is returned, the validity state says whether one circuit of it can be trusted.

The **validity state** applies to every run: nine checks run in a fixed order, the first that holds sets the state, and a run that passes all nine is `Resolved` (Figure 1B, Table 3). The competition checks (5, 7 and 8) read the support set (Section 2.5) and apply only when it contains more than one topology. State counts describe the first check that holds and are therefore order-dependent: only that check is recorded as the state, so a run counted as `ParametersNotIdentifiable` may also meet the conditions of later checks. A table of co-occurring conditions was not computed. The **consensus state** needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. A stable consensus is agreement between seeds, not a validity verdict.

**Table 3. Validity states and consensus states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | a measurement-validity concern: quality control, a Kramers–Kronig inconsistency or drift |
| validity | 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, the best fit is above the absolute limit, or no candidate reproduces a noise-free spectrum exactly |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the support set holds several topologies whose spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model, parasitic elements included, is not determined within a factor of two or lies at its bound |
| validity | 7 | `TopologyDependent` | the support set holds several topologies, and some identify their parameters while others do not (spectrum level; distinct from the parameter-level cross-topology flag of Figure 6) |
| validity | 8 | `PredictivelyEquivalent` | the support set holds several topologies whose held-out spread is within the limit |
| validity | 9 | `NoiseCorrelated` | the residuals are serially correlated, so the ranking's independence assumption fails |
| validity | – | `Resolved` | one topology survives all nine checks under the declared library and error model |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

For compatibility with the released report schema, a single-seed run that passes all nine checks keeps the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which for one seed is not a consensus. In this paper, consensus states are assigned only to multiseed analyses, and a run that passes all validity checks is reported as `Resolved`.

---

## 3. Results

Table 4 gives the headline outcomes. The subsections follow the argument of the paper, from the fitting to the sealed test.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Seed pairs with a candidate-set change / an AICc-order change | {{R-CAUSE-CANDIDATE}} / {{R-CAUSE-AICC}} |
| Harmonised generating-topology recovery: minimum-RMSE rule / AICc rule, same fits | {{R-HARMONIZED-147-ENGINE}} / {{R-HARMONIZED-147-AICC}} |
| Parameter states (within-model stable / cross-topology flag / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Re-evaluation sets B and C, report coverage | {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} |
| Sealed test: synthetic-topology precision of `Resolved` / report coverage on M / on U | {{R-T4-E3}} / {{R-T4-E6-COVERAGE}} / {{R-T4-E7-COVERAGE}} |
| Physical-circuit test: Top-1 equals the built topology / built topology in the Top-5 / wrong `Resolved` | {{R-T5-P1}} / {{R-T5-P2}} / {{R-T5-P3}} |

### 3.1 Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. With the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21 (Figure 4A–B; Supporting Information, S12). These controls support the fitting implementation; they say nothing about selection.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (Supporting Information, S14). The three best circuits, `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$); the first two are the same response, because R2 fits at about forty times the largest measured impedance, so its parallel branch reduces to CPE2. Beyond the band, the three circuits depart from each other by up to 2.4 % in |Z| one decade below the lowest measured frequency, an extrapolation that the in-band data cannot arbitrate. The primary model's parameters fall into all three cases a reader must tell apart: four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable. The report is `Valid`: the selection passes its acceptance checks, while the parameter states tell the reader which of its values to read and which not.

[[FIGCASE]]

### 3.3 The selected circuit is more stable than the model set

The contrast between the winner and the competing set holds in every sample (Table 4, Figure 3). In the critical campaign, 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) fitted with 20 seeds in quick mode, the production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the production Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats). In full mode with 11 seeds, the canonical Top-1 and the raw Top-5 are stable for {{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}} of a 300-spectrum design sample from 15 banks, for {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}} of a 150-spectrum replication sample, and for {{R-T4-E2-ENGINE}} and 28/60 of the never-opened stability subset of the sealed test. The samples are not pooled. The critical campaign is a stress test on development data; the design, replication and sealed samples, all in full mode, show that the contrast is not an artefact of the quick mode.

All 19,000 seed pairs of the critical campaign are classified by cause: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} change their candidate set and only {{R-CAUSE-AICC}} reorder an unchanged set. Within the critical campaign, an unchanged candidate set made the ranking effectively reproducible: only {{R-CAUSE-AICC}} of the seed pairs reordered the same set. This does not establish convergence to the global optimum, and a smaller start budget changes the Top-1 more often (below), but it shows that candidate discovery dominated the observed seed dependence under the tested budget: the DRT-derived, enumerated and neighbouring candidates that one seed generates and another does not. It would disappear if every seed fitted the union of all candidates, but a single run, which is what a report contains, fits only its own. This is a property of this engine's search; whether other search algorithms show it was not tested, and the measurement cannot by itself separate an intrinsic ambiguity of the data from an incomplete search. The start budget matters less than discovery: 512 starts reproduce the 1,024-start Top-1 on 93.5 % of 1,000 spectrum–seed pairs, and 32 starts on 77.0 % (Supporting Information, Table S4).

[[FIG02]]

### 3.4 The ranking rule changes the answer

The harmonised track asks one question: with the same seven simple candidate circuits, the same 147 synthetic spectra and the same starting points, how much does the rule change the answer? Its registered rule is the minimum relative RMSE, a rule that can be applied identically to the fits of both tools. An unpenalised error favours the larger of nested circuits, and the result shows how strongly: the generating circuit is selected for {{R-HARMONIZED-147-ENGINE}} spectra by the engine and {{R-HARMONIZED-147-AUTOEIS}} by AutoEIS (Figure 4C). This difference should not be read as evidence of a better fit: AutoEIS has the higher median selected relative RMSE ($5.73 \times 10^{-3}$ against $5.40 \times 10^{-3}$), and an unpenalised rule is sensitive to how closely each nested model reaches its minimum. One plausible contributor is that AutoEIS's Bayesian fits, started from the engine's optima, stop above the corresponding least-squares minima, so that a smaller circuit can win; this was not tested spectrum by spectrum. Ranked by AICc, the same stored fits of the engine give {{R-HARMONIZED-147-AICC}}; opening the full candidate pool lowers this to 99 of 147, and the diffusion-protected parsimony window raises it to {{R-NATIVE-147-ENGINE-TRUTH}}. The AICc rows are a post-hoc analysis of the same fits. Together with the weighting test (Section 2.5), the track shows that a reported circuit is conditional on the ranking rule and the error model; it is not a comparison of tools.

[[FIG06]]

### 3.5 Competing circuits can predict alike or differently

On 1,800 train-only splits of the design sample (300 spectra × 6 schemes, 1,024 starts), 1,779 runs answered and 21 abstained, and the Top-5 disagreement on held-out frequencies is defined for every answered run. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Supporting Information, Table S2). Disagreement tracks error but does not bound it (Figure 5): the Spearman rank correlation between the largest spread and the held-out error is 0.52 over all splits (0.24 for the high-frequency tail to 0.62 for block holds), and some splits with a small spread have a large error while some with a large spread predict equally well. The spread is therefore a divergence between hypotheses, not an error estimate. When the alternatives disagree, the model set is the honest output.

[[FIG04]]

### 3.6 Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-BOUND}} (7 %) are bound-limited and {{R-IDENT-NONID}} (14 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) carry the cross-topology flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 6). Because the flag compares parameters by positional name, part of this 32 % may compare different processes; it is an upper bound on cross-model disagreement, not a count of errors. These are screening states. On the 10 synthetic spectra of the campaign whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters lie within 10 % of their generating values; so do 11 of 13 flagged parameters, which shows that the flag marks a dependence on the circuit, not an error of the estimate, and none of the one non-identifiable parameter. The check is small, and a 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (Supporting Information, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.7 How often a spectrum is Resolved

`Resolved` is reached by 47.9 % of the noisy synthetic development runs (245 of 512), 20.0 % of the held-out runs (16 of 80), 15.6 % of the runs on the additional measured banks (99 of 636), 13.2 % of the design runs (437 of 3,300), 10.0 % of the re-evaluation runs (40 of 400) and 7.9 % of the measured development runs (193 of 2,457) (Supporting Information, S17). On the held-out front `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly. Most of the other runs stop at `ParametersNotIdentifiable` (1,329 of the 3,300 design runs: a parameter of the primary model is not determined within a factor of two by its profile likelihood) or at `TopologyDependent` (912). The state is seed-dependent: 231 of the 300 design spectra receive the same state in all 11 seeds.

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, but no spectrum passes every check of the validity axis; three fail only the last, because their residuals are correlated. Eighty-three spectra have a modal Top-1 frequency of at least 0.80, and three of them change their structural class or their Top-5 set across seeds. Agreement between seeds is not validity: 56 stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent. Where the circuit is known, in the sealed test, 59 of the 65 `Resolved` verdicts on in-library KK-consistent synthetic spectra name the generating circuit, and 2 of 78 out-of-library spectra receive one (Section 3.8).

### 3.8 The sealed test

All decision gates of the protocol passed, with one gate amended before the opening; under the original absolute coverage gate for U, E7 fails (Table 5). On the 200 in-library KK-consistent synthetic spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (difference +7.5 points, 95 % CI +1.7 to +13.3). Its single-circuit verdict is rare but precise on these spectra: `Resolved` was issued 65 times and named the generating topology in {{R-T4-E3}} (Wilson lower bound 0.81), and was issued for only {{R-T4-E4}} out-of-library spectra. This is a synthetic-topology precision: it measures recovery of the generating syntax under the declared library, not the identification of a mechanism. The Lin-KK judgements of Section 2.3 work as intended on known data: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} KK-consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The canonical Top-1 is stable in all 11 seeds for {{R-T4-E2-ENGINE}} spectra of the stability subset, against {{R-T4-E2-COMPARATOR}} (one-sided exact McNemar $p$ = {{R-T4-E2-P}}).

On measured spectra the engine issued a report for {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum that the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % report-coverage target is reached on M and not on U. Of the 36 unanswered spectra of U, 23 are `DataInvalid`, 8 are `TrainSubsetInsufficient` and 5 are `LibraryInsufficient`. The eight `TrainSubsetInsufficient` spectra (short or sparse `buchicchio` and tissue sweeps) fail only because the test holds out a fifth of their points; without a split they would be fitted. All 14 NASA battery spectra are among the unanswered ones. Their real part rises with frequency while the imaginary part stays negative, and the Lin-KK residual is at least 2 % in each of the low, middle and high bands of every one of them: the inconsistency is not confined to one edge, so the band trim of Section 2.3 cannot isolate a consistent band. Nine are `DataInvalid` (six with a significant sweep drift, two failing Lin-KK outright and one rejected by quality control); the other five pass Lin-KK conditionally, but no identifiable library circuit fits them within the absolute limit (`LibraryInsufficient`). The engine reports these as measurement-validity and library concerns, not as proof that the data are wrong. Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`; the rest stop at `ParametersNotIdentifiable` (55 and 77), `TopologyDependent` (26 and 41) and `NoiseCorrelated` (7 and 14). In the 132 measured spectra that stop at `ParametersNotIdentifiable`, the undetermined parameters of the primary model include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103, and only CPE exponents in 29; the parasitic inductance is undetermined in 3 and is never the only cause (Supporting Information, S17). Per bank, coverage ranges from 0 (`buchicchio`, `nasa-pcoe`, skin and tissue sweeps) to 100 % (Supporting Information, S17).

**Table 5. The sealed test. Gates fixed in the protocol before the engine was built; the comparator is the build named there. For E7 both the original and the amended gate are shown. Coverage is report coverage (a model set and a reason code issued), not single-topology coverage.**

| endpoint | population | engine | comparator | gate | result |
| --- | --- | --- | --- | --- | --- |
| E1 Top-1 generating-topology recovery | S in-library, KK-consistent (200) | {{R-T4-E1-ENGINE}} | {{R-T4-E1-COMPARATOR}} | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 canonical Top-1 stable in 11 seeds | stability subset (60) | {{R-T4-E2-ENGINE}} | {{R-T4-E2-COMPARATOR}} | superior, McNemar $p$ < 0.05 | pass ($p$ = {{R-T4-E2-P}}) |
| E3 synthetic-topology precision of `Resolved` | `Resolved` runs of E1's population | {{R-T4-E3}} | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 false certainty | S out-of-library, KK-consistent (78) | {{R-T4-E4}} | 0/78 | ≤ 10 % | pass |
| E5 drift detection | S drift (52) / KK-consistent (278) | {{R-T4-E5-DETECTED}} / {{R-T4-E5-FALSE}} | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 report coverage, error | M (150) | {{R-T4-E6-COVERAGE}}, {{R-T4-E6-RMSE}} | 145/150 | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass |
| E7 report coverage, error, original gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | **fail** (76.0 % < 90 %) |
| E7 report coverage, error, amended gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | superior, McNemar $p$ < 0.05; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass ($p$ = {{R-T4-E7-P}}) |
| E8 noise-free flag | S exact (52) / noisy (278) | {{R-T4-E8-FLAGGED}} / {{R-T4-E8-FALSE}} | no flag | ≥ 90 % / ≤ 5 % | pass |

The sets used in development tell a consistent story (Figure 7). Re-evaluation set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}; Top-5 label agreement {{R-CORR2-TOP5}} on its labelled subset) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}; Top-5 label agreement {{R-FINAL-TOP5}}); without the spectra used for tuning, set B answers 136 of 141 and set C 90 of 93. In a descriptive pass over the 142,691 spectra of the public corpus, 8.38 % of the measured spectra and 0.02 % of the synthetic ones were not answered.

**Computational cost.** On a 28-thread workstation running 28 spectra in parallel, about one core each, a single-seed full-mode run took a median of 80 s per spectrum on S, 107 s on U and 130 s on M (90th percentiles 121, 235 and 485 s), about six times the comparator (15 to 23 s); a seed of the stability subset took 251 s on average. A multiseed report multiplies this by the number of seeds, and the profile-likelihood and bootstrap analyses of the identifiability campaign add to it. The full report is therefore an offline analysis, not an interactive one.

[[FIG08]]

### 3.9 Physical circuits of known topology

The physical-circuit test fails (Supporting Information, S21). On the 11 spectra of D1 and D2 the Top-1 never has the constructed topology ({{R-T5-P1}}), and the constructed topology is in no raw Top-5 ({{R-T5-P2}}). P3 and P4 pass: no run is `Resolved`, so no single-circuit verdict names a wrong network, and no measurement is taken for a model-generated curve. The eight D1 runs stop at `ParametersNotIdentifiable`; the three D2 runs at `PredictivelyEquivalent`, `ParametersNotIdentifiable` and, for the pulse measurement, `DataInvalid`.

**Where the analysis departs from the built network.** A post-hoc reading of what each stage reported in the primary runs, outside the protocol (Supporting Information, S21), places the departure in the ranking, not in the data checks. Every D1 spectrum passes quality control and Lin-KK and none is flagged noise-free; the DRT places the main relaxation at 159 to 163 Hz, where $1/(2\pi R_1 C_1)$ is 159 Hz, with a series resistance of 89 to 100 Ω and a polarisation resistance of 988 to 999 Ω; and the built network is fitted in every run. On the seven D1 spectra whose Lin-KK residual is below $10^{-3}$ ({{R-T5-D1-KK}}), the built network fits with a relative RMSE of {{R-T5-D1-BUILT-RMSE}}, {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, and its residual is systematic: largest above 1 kHz ({{R-T5-D1-RESID-HF}}) and smallest below 1 Hz ({{R-T5-D1-RESID-LF}}), the bands where the leads, the dielectric loss of the capacitor and the phase response of the instrument act. The information criterion counts that structure. The selection holds the built 100 Ω, 1 kΩ and 1 µF within the tolerance of discrete parts (5 % for resistors, 20 % for capacitors, a CPE with $n \ge 0.98$ read as a capacitor) in {{R-T5-D1-ELEMENTS}} runs, and adds a series inductance of 0.24 to 5.6 µH and a small arc of 0.4 to 19 Ω in seven of eight; the built network alone ranks 19th to 26th, 48 to 270 AICc units behind, with a relative RMSE 1.4 to 5.1 times larger than the selection's.

On the high-impedance analyser the departure comes earlier, in candidate generation. The DRT resolves no peak on either spectrum: a capacitance across the whole network leaves no series resistance from which the distribution can start. Neither the ideal two-arc network nor its coating-ladder form, which has the same impedance for every parameter set, enters the pool; only their CPE versions do. D2 is therefore selected in the response-equivalent Voigt form with CPE exponents of 0.986 to 1.005, two series RC pairs whose resistances add up to 14.7 to 14.9 GΩ, behind a series resistance below $10^{-7}$ of the impedance. The pulse measurement fails quality control (15 frequency gaps, two outliers, an estimated noise of 3.4 %) and reaches a Lin-KK residual of 0.13; it is correctly `DataInvalid`. The D3 selection is the built network with a series inductance.

This misfit, about 0.2 % of |Z|, lies below the accuracy at which instrument makers specify impedance measurements, whose tightest published contours are 0.3 % in magnitude and 0.3° in phase [@biologic2019an54], yet it is several times the noise that the Lin-KK residual measures. The engine's error model has a noise term and no accuracy term: when a measurement is far more precise than it is accurate, the information criterion attributes the leads and the instrument to the cell. The test therefore does not show that the engine recovers physical topologies. It shows that the topology of a dummy cell as built is not that of the object measured, that canonical equality counts a parasitic element and a response-equivalent form alike as misses, and that the validity cascade certified none of these selections.

### 3.10 What the candidate sources contribute, and what the report does not offer

DRT is kept only as a source of candidates: removing it lowers the Top-1 generating-topology recovery on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2). The start budget, the error weighting, the ranking rule and the parsimony window change the answer by the amounts in Table S4 (Supporting Information, S19). The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology: the prediction output is a disagreement, abstention is reasoned per spectrum, and the support set is descriptive (Supporting Information, S19).

---

## 4. Discussion

### 4.1 Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free (Section 2.1), so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter (Section 3.7). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

### 4.2 Why a single circuit is rarely supported on measured spectra

On measured spectra `Resolved` is rare: none of 150 in part M, 8 of 150 in part U, 7.9 % of the measured development runs and no spectrum of the 20-seed critical sample. This is not a failure to answer. Every one of these spectra that was answered received its model set, its support set and the reason why no single circuit is singled out; most stop because a parameter of the best circuit is not determined within a factor of two, or because the competing circuits of the support set disagree on what they can determine. The stop is not an artefact of parasitic elements: on the measured spectra of the sealed test, the undetermined parameters include a resistance, capacitance, CPE coefficient or diffusion parameter in 103 of 132 cases, only CPE exponents in the other 29, and the inductance never alone (Section 3.8). The checks are strict by design, and the factor-of-two criterion and the ΔAICc 8 window are declared choices: a looser criterion would name more circuits, and the report states which criterion stopped each spectrum so that a reader can apply another. Under the declared, conservative cascade, `Resolved` is rare on measured spectra, which supports the practical value of a multimodel report: with a finite band and real noise, a measurement seldom supports one circuit with every parameter determined. How the rate of `Resolved` moves with the profile factor, the support window, the spread limit and the order of the checks was not measured (Section 4.4). It also limits what the sealed tests show: the precision of `Resolved` is known on synthetic spectra; on the measured dummy cells no `Resolved` verdict was issued, so its precision on physical measurements remains unmeasured.

### 4.3 What the controls and the sealed tests establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The sealed test establishes three things on unseen data: the single-circuit verdict recovers the generating topology of synthetic spectra with high precision, the abstention states fire on the defects they name (drift, correlated noise, noise-free curves), and the engine answers more unseen measured spectra than its comparator. It does not establish that the verdict is correct on measured spectra, and it does not test a new measurement domain. The physical-circuit test establishes the opposite of a recovery claim: on dummy cells measured with real instruments, the engine did not select the built topology, it selected the built elements with the structure of the leads and the instrument, and it withheld a single-circuit verdict. The work validates computational inference, not electrochemical mechanism.

### 4.4 Limitations

**Physical validation.** The physical check is small: 12 public spectra of three dummy networks built from resistors, capacitors and a diode, measured by others, and the engine failed its gates on them. No dummy cell with distributed elements (a transmission line or a CPE), no mechanism-controlled experiment, no expert panel and no multi-institutional or third-party reproduction was performed. The precision of `Resolved` was measured on synthetic spectra generated from the same element equations that the engine fits; on measured spectra `Resolved` is rare (8 of 300 sealed spectra, none of the dummy cells) and its correctness is unknown. Two steps are required next: a dummy-cell protocol that measures the leads and the instrument separately, so that their structure can be declared, and a ranking that judges a model against the instrument's accuracy as well as its noise, so that structure below the accuracy is not attributed to the cell; the latter must itself be tested prospectively.

**Statistics of the ranking.** The ranking assumes proportional noise, independent real and imaginary errors, and an AR(1)-like correlation across frequency estimated from one lag of the Lin-KK residual signs (Section 2.5); the thresholds 2 and 8 are applied on the adjusted scale without re-calibration. A comparison of equation (2) with the nominal AICc, BIC or generalised least squares under an explicit covariance was not run on the full partitions. The harmonised ranking rule (minimum RMSE) favours larger circuits by construction, and its AICc reanalysis is post hoc.

**Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known measurement domains only. Coverage on part U did not reach the original 90 % gate. The stability results come from one engine; the critical 20-seed campaign ran in quick mode on development data, although the full-mode samples show the same contrast. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out front. The labelled denominators of the measured re-evaluation sets are small (10 and 6 spectra for the set-B and set-C Top-k endpoints).

**Diagnostics and design.** The parameter states are screens, not calibrated against a ground truth of identifiability, and the cross-topology flag compares parameters by positional name. Every parameter, parasitic inductances and CPE exponents included, has the same veto in the identifiability check; treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The rate of `Resolved` was not measured as a function of the profile factor, the ΔAICc window, the 20 % spread limit or the order of the checks, and the state counts are order-dependent (Section 2.10). The library and several policies are domain rules. A stage-by-stage ablation of the pipeline (neighbourhood search, nesting-consistent fitting, structural enumeration, warm starts) was not run; the ablations reported cover the factors that bear directly on the five propositions: the candidate source, the start budget, the weighting, the ranking rule and the parsimony window. A full multiseed report costs minutes per spectrum and seed (Section 3.8).

### 4.5 A practical recommendation for EIS reporting

An automated EIS report can be issued at three levels of cost. A **minimum per-spectrum report**, from one seed, gives the selected circuit, the Top-5 set, the validity state with its reason code, an identifiability state for each parameter read inside its circuit, and the library and configuration. An **audit-grade report** adds multiseed stability and prediction disagreement on held-out frequencies, at several times the cost (Section 3.8). A **campaign-level audit** runs the audit-grade report on a stratified sample of a large campaign, so that the stability of the whole campaign is measured without multiplying the cost of every spectrum. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

Five propositions are supported by the evidence of this engine. The selected circuit is far more stable across seeds than the five-model set, in every sample. Candidate discovery dominates the observed instability: when two seeds had the same candidate set, the ranking almost never changed. A stable topology can carry parameters that the data do not determine. Predictive disagreement is a divergence between hypotheses, related to but not a measure of predictive error. And abstention is part of the inference: a single computationally supported circuit is precise on synthetic spectra of known circuit, but measured spectra rarely support one, coverage on unseen measured spectra of known banks stayed below its original target, and on measured dummy cells the engine selected the built elements inside larger circuits and certified none of them.

A single circuit with a single parameter vector is therefore not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and its verdicts still need validation on measurements of known mechanism, with the measurement chain characterised, and on an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The protocol of the sealed test, its recorded deviation, the binding and opening records, and every protocol of the project are in `paper/protocols/` and `paper/manifests/`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the re-evaluation sets with and without the tuning spectra, the sealed test per endpoint and per bank, the equations with their code anchors, the scope of the report and the physical-circuit test per spectrum (S21).

[[REFERENCES]]
