# Topological instability, predictive disagreement and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra is usually reported as one fitted circuit. We show that, in one automated engine, this answer depends on the search, the candidate library, the ranking rule and the error model, and we propose an auditable multimodel report instead. For each spectrum the report gives the five best-ranked circuits (Top-5), their stability across random starts (seeds), their disagreement on held-out frequencies, a diagnostic identifiability state for every parameter and a reason code for every abstention.

Fitting agrees with independent implementations. In 100 battery spectra fitted with 20 seeds, the selected circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra but the five-model set only for {{R-STAB-20-RAW-TOP5}}, and stable selections often had parameters that the data do not determine. In a sealed test frozen before it was run, the single-circuit verdict was correct for {{R-T4-E3}} of the labelled synthetic spectra that received it; unseen measured spectra of banks used in development were answered at {{R-T4-E7-COVERAGE}}, below a 90 % target, and most of the rest received reasoned abstentions. A single circuit and parameter vector is therefore not an auditable inference.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit modelling; model selection; identifiability; reproducibility; multimodel reporting.

---

## 1. Introduction

### 1.1 One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and instrumental artefacts. The usual interpretation fits an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis]. The circuit is not unique [@boukamp1986]. Different circuits can describe the same band within the noise, and a better fit is not, by itself, evidence for a better mechanism.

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

### 1.4 Thesis and contributions

The thesis of this paper is that automated equivalent-circuit selection should be reported as a multimodel inference conditioned on the library, the optimisation, the error model and the measured band, not as the identification of one mechanism. The individual tools are established; the contribution is how they are combined and reported (Table 1), and the evidence that the combination is needed:

1. **Fitting and selection are tested separately.** Independent implementations agree on the fits (Section 3.1); the selection is then shown to depend on the seed, the library, the ranking rule and the error model (Sections 3.3 and 3.4).
2. **Instability is classified, not averaged.** Every change of answer between seeds is assigned a cause, so instability is reported as a mechanism (Section 3.3).
3. **Prediction is compared on held-out frequencies.** The Top-5 circuits are compared where they were not fitted; the result is a disagreement, not a calibrated interval (Section 3.5).
4. **Parameters are read inside their circuit.** Within-model identifiability and cross-model interpretation are reported apart (Sections 3.6 and 3.7).
5. **Verdicts carry reasons and are tested prospectively.** A sealed test checks the single-circuit verdict against known circuits and measures coverage on spectra that no step of the development saw (Section 3.8).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | AICc with an effective sample size estimated from the data; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism. The instability is measured with one engine; whether other automated tools show the same instability across seeds has not been tested.

### 1.5 Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions (Section 2.4); it is an internal check, not a physical validation. The **decision state** is the one-word verdict for a spectrum (Table 3), and `Resolved` is the state that names a single circuit. Figure 1A shows the data scopes of the pipeline and Figure 1B the decision states.

[[FIG01]]

---

## 2. Methods

**Software.** Every result comes from one build of the engine, the version released with the paper (repository commit `f848220`, binary SHA-256 `79d228d6…`; Data and code availability). The equation-equivalence and `pyimpspec` same-topology controls (Section 3.1) do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test (Section 2.8) also runs a comparator build named in its protocol.

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Every partition except the sealed test was available while the engine was developed, so its results are development estimates: the development banks, the internal held-out front, the external unlabelled banks, the stability samples and the re-evaluation sets. The internal held-out front is a leave-family-out bank that is not fitted during development, but its results were consulted. The critical stability sample served directly as development data for the search. `frozen500` is synthetic and carries the generating circuit. The sealed test (Section 2.8) is the only prospective evaluation.

Two further banks are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of the 499 answered development spectra and 53 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these banks are results on synthetic data. The engine recognises such spectra and ranks them on a separate basis (Section 2.4). Table 2 therefore separates measured, synthetic and noise-free spectra.

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out front, development-exposed | prediction and reference agreement |
| external unlabelled | 636 measured | no circuit truth, development-exposed | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds; development data | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| re-evaluation sets | 150 + 150 + 150 + 100 | frozen sets, development-exposed | identifiability campaign; coverage and prediction |
| sealed test | 330 synthetic + 150 + 150 measured; 60 for stability | frozen and pushed before it was run, opened once | prospective verdict precision, coverage, stability |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes and a structural enumeration. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element, both in series (`R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-G1`) and in the classical Randles arrangement with the diffusion element in the faradaic branch (`R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`), and the two-arc circuit with a finite-length Warburg tail, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`. When at least two of the lowest-frequency fifth of the points are inductive (above 1 % of the largest capacitive $|Z''|$), two adsorption-loop circuits are added. An optional machine-learning proposal can add candidates but never remove them. The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before the split, so that deliberately held-out frequencies are not mistaken for acquisition gaps (points, span, density, duplicates, acquisition gaps, outliers, noise, continuity, drift, saturation and sign mix) as a descriptive penalty score, not a probability. A spectrum below the usability threshold is `DataInvalid` before any fit.

The Lin-KK test [@boukamp1995; @schonleber2014] is also evaluated on the full ingested spectrum, and it carries four further judgements. (i) *Consistency.* A Wald–Wolfowitz runs test on the signs of the residuals separates structure from noise: when the signs are consistent with random noise ($z > -1.96$), a residual above the pass limit gives a conditional pass, because it reflects the noise level rather than a Kramers–Kronig violation. A spectrum that fails is `DataInvalid`. When the violation is confined to one edge, the engine searches the consistent band by removing points from that edge; a band that keeps at least two-thirds of the points and two decades is fitted, and the report keeps both the full-spectrum verdict and the cut. (ii) *Drift.* One extra regressor, $t_k \hat Z_k$, models an impedance that changes linearly over the sweep; drift is detected when its F statistic exceeds 15 and the relative change exceeds 2.5 %. A drifting spectrum is `DataInvalid`, but its model set is still reported. (iii) *Noise.* A spectrum whose Lin-KK residual is below $10^{-5}$, or keeps falling with the ladder size below $6 \times 10^{-4}$, is flagged as carrying no measurement noise. (iv) *Correlation.* The fraction $p$ of sign changes of the residuals estimates their lag-one correlation, $\rho = \cos(\pi \min(p, 1/2))$, and with it the effective fraction of independent observations, $f = (1-\rho)/(1+\rho)$, floored at 0.2 ($f = 1$ on a noise-free spectrum); a noisy spectrum whose residual signs fail the runs test ($z < -1.96$) has serially correlated residuals.

Training sufficiency is computed after the deterministic split, on the training indices only. A subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. Fewer than four training points per fitted parameter is only a warning, because parameter reliability is the job of the identifiability layer.

### 2.4 Fitting, certification and ranking

Each candidate is fitted by Levenberg–Marquardt multistart (1,024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. Each damped step is solved in column-scaled coordinates, and a step whose linear solve fails counts as a rejected step, so that a start on a deep circuit, whose Jacobian columns span many decades, is not abandoned after its first iteration. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is an internal acceptance check against these explicit conditions, not a physical validation; the 0.1 limit is a permissive absolute gate, and the results that depend on it are reported over a range of limits (Supporting Information, S7). A stalled run is uncertified, not failed.

Candidates are ranked by the corrected Akaike information criterion with two real observations per frequency [@akaike1974; @hurvich1989; @burnham2002], with the likelihood term scaled to the effective number of independent observations:

$$
AIC_c = f\,n \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N ,
\tag{2}
$$

where $f$ is the effective fraction of Section 2.3. This is the quasi-likelihood form of the criterion with a variance-inflation factor $1/f$ [@burnham2002]; the small-sample correction keeps the nominal $n$. On a spectrum without measurement noise a residual floor of $10^{-5}$ per observation is added to the RSS, so fits below that floor tie on likelihood and the parameter count decides.

The **raw Top-5** is the AICc order after certification and removal of duplicates. The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop: a model with fewer diffusion elements is promoted only when it reproduces the larger model within twice that model's relative RMSE at every frequency. Adequacy comes before parsimony: if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. The **production Top-5** applies this window and is reported beside the raw one.

The **support set** is the certified candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

Two steps refine the pool after the library is fitted (Supporting Information, S20). A **neighbourhood search** fits the circuits one edit away from the best models (swapping related elements, removing an element or an arc, or adding a series inductance or a Warburg tail) and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2; neighbours and nesting refits are warm-started, with 256 random starts beside the warm start instead of 1,024. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$: every model is refitted from the embedding of its best submodel, so a violation, which proves a missed optimum, is repaired or reported.

### 2.5 What the ranking assumes

With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model: at each frequency the real and imaginary residuals are zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Profiling out that scale gives the logarithmic term of equation (2). The ranking therefore assumes proportional noise and independence between the real and imaginary parts; it does not assume independence across frequencies, because the effective fraction $f$ discounts serially correlated residuals, but it estimates that correlation from one lag of the Lin-KK residual signs only. When the correlation is significant, the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). Spectra without noise violate the error model entirely, which is why they are ranked on a floor (Section 2.4) rather than on their residual. The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to the error model is measured directly: changing to unit weighting changes the Top-1 for 16 of 30 spectra (Supporting Information, S10), and ranking the same fits by minimum RMSE instead of AICc changes the truth rate from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}} (Section 3.4).

### 2.6 Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1,024 starts and its own random stream, aggregated by canonical topology. The critical 20-seed campaign runs in the engine's quick mode: 1,024 starts per candidate, but a library budget of four base candidates (plus the reserved and evidence-gated circuits) instead of sixteen, no structural enumeration and no uncertainty analysis; the neighbourhood search and nesting-consistent fitting stay on. Every change of answer between two seeds is classified as an **AICc-order change** (the same candidates, reordered), a **candidate-set change** or an alias. Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (Supporting Information, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. It is a spread, not a calibrated interval. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$, with $\Delta Z$ the spread of the real and imaginary parts combined, so a small absolute disagreement near a zero crossing of one component is not read as instability.

Parameters are diagnosed on two separate layers. Within one circuit, practical identifiability is screened by the weighted Jacobian rank, the relative covariance, the profile likelihood and the bootstrap [@raue2009; @efron1979], giving `within_model_stable`, `bound_limited` or `not_identifiable`. For the decision, every certified model within ΔAICc 8 of the best (at most five) also receives a profile-likelihood check: each parameter is fixed at half and at twice its value and the others are refitted; the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two. Across circuits, `topology_dependent` flags a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. That is an interpretational flag, not an identifiability state: the positional name is a label, so two such parameters may not describe the same electrochemical process, and the flag is conservative. Both layers are diagnostic screening states; they are not calibrated against a ground truth of identifiability (Supporting Information, S8). Parameters are never averaged across circuits.

### 2.7 External controls

Three controls separate fitting from selection: equation equivalence (the same element equations evaluated by an independent implementation), same-topology fitting (the same circuit and data fitted by each tool) and harmonised ranking (the same candidates and starting point ranked by one rule). A native-workflow comparison and an equal-CPU subset, in which each tool uses its own candidates and budget, test operational compatibility rather than performance and are reported in the Supporting Information (S12). A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

### 2.8 Re-evaluation sets and the sealed test

Four re-evaluation sets were frozen apart from the development banks: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their gates are fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design median, $5.93 \times 10^{-3}$), and a reason code on at least 99 % of the answers. They were opened while the engine was developed, and 23 of their spectra (1, 6, 9 and 7) belong to the spectra used to tune it, so their values are development estimates, not confirmations. They are reported with and without those spectra (Supporting Information, S17); sets B and C are the reported endpoints.

The **sealed test** is the only prospective evaluation. Its protocol fixed the sample, the endpoints, the gates and the analysis code before the engine was built, and was committed to the public repository; the engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It has three parts, frozen with a recorded seed: S, 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes, with no noise or with proportional, floor-type, serially correlated or drifting noise); M, 150 never-opened spectra of two measured banks (`soec-graz-stack`, `metsupercap-edlc`) of which other spectra were available during development; and U, 150 never-opened spectra of 19 further measured banks whose other spectra were available during development. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets. Spectra of S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent).

Every endpoint has a gate, and the protocol required all of them to pass (Table 5): Top-1 truth on the 200 in-library KK-consistent spectra of S, non-inferior to the comparator by a 5-point margin (E1); seed stability of the canonical Top-1, superior to the comparator by an exact one-sided McNemar test (E2); precision of `Resolved` on the same 200 spectra, at least 20 verdicts with a Wilson lower bound of at least 0.80 (E3); `Resolved` on at most 10 % of the 78 out-of-library KK-consistent spectra (E4); `DataInvalid` on at least 70 % of the 52 drifting spectra and at most 5 % of the KK-consistent ones (E5); coverage, non-inferiority and median held-out error on M (E6) and U (E7); and the noise-free flag on at least 90 % of the 52 exact spectra and at most 5 % of the noisy ones (E8). The comparator is a build named in the protocol, the engine's preceding release, run with the same configuration. For U, the coverage gate of the protocol was an absolute 90 %; before the opening it was replaced, in a recorded deviation, by superiority over the comparator, and both are reported.

### 2.9 Report status and decision states

Every report carries two verdicts. The graduated **status** is operational: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (the fit captures the spectrum but carries explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum is answered unless its status is `Rejected` or its training subset is structurally insufficient, and coverage counts answered spectra.

The **decision state** says why a single circuit can or cannot be trusted, on two independent axes (Figure 1B, Table 3). The validity axis applies to every run: nine checks run in a fixed order, the first that holds sets the state, and a spectrum that passes all nine is `Resolved`. The competition checks (5, 7 and 8) read the support set (Section 2.4): they apply only when the support set contains more than one topology. The consensus axis needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise.

**Table 3. Decision states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | the full spectrum fails quality control or the Lin-KK test, or drifts over the sweep |
| validity | 2 | `TrainSubsetInsufficient` | the training part of the split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, the best fit is above the absolute limit, or no candidate reproduces a noise-free spectrum exactly |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the support set holds several topologies whose spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model is not identifiable |
| validity | 7 | `TopologyDependent` | the support set holds several topologies, and some identify their parameters while others do not |
| validity | 8 | `PredictivelyEquivalent` | the support set holds several topologies whose held-out spread is within the limit |
| validity | 9 | `NoiseCorrelated` | the residuals are serially correlated, so the ranking's independence assumption fails |
| validity | – | `Resolved` | the spectrum passes all nine checks (the engine reports it under its consensus label) |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

The first nine validity states are reasons not to trust a single circuit. The engine has no separate `Resolved` label: a run that passes all nine checks is reported with the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which this paper calls `Resolved`. A single-seed run has no consensus state in the sense of the consensus axis.

---

## 3. Results

Table 4 gives the headline outcomes; the subsections follow the argument of the paper, from the fitting to the sealed test.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Seed pairs with a candidate-set change / an AICc-order change | {{R-CAUSE-CANDIDATE}} / {{R-CAUSE-AICC}} |
| Harmonised truth: minimum-RMSE rule / AICc rule, same fits | {{R-HARMONIZED-147-ENGINE}} / {{R-HARMONIZED-147-AICC}} |
| Parameter states (within-model stable / topology-dependent / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Re-evaluation sets B and C, coverage | {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} |
| Sealed test: precision of `Resolved` / coverage on M / coverage on U | {{R-T4-E3}} / {{R-T4-E6-COVERAGE}} / {{R-T4-E7-COVERAGE}} |

### 3.1 Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. With the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21 (Figure 4A–B; Supporting Information, S12). These controls support the fitting implementation; they say nothing about selection.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (Supporting Information, S14). The three best circuits, `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$); the first two are the same response, because R2 fits at about forty times the largest measured impedance, so its parallel branch reduces to CPE2. Beyond the band, the three circuits depart from each other by up to 2.4 % in |Z| one decade below the lowest measured frequency, an extrapolation that the in-band data cannot arbitrate. Of the primary model's parameters, four are within-model stable, two (R1 and CPE2.Q) take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable. The report is `Valid`: the selection passes its acceptance checks, while the parameter states tell the reader which of its values to read and which not.

[[FIGCASE]]

### 3.3 The selected circuit is mostly stable across seeds; the model set is not

The critical campaign fits 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) with 20 seeds of 1,024 starts per candidate, in quick mode (Section 2.6); it is a stress test on development data, not a population estimate. The production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the production Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats; Figure 3). On a design sample of 300 spectra from 15 banks with 11 seeds, the canonical Top-1 is stable for {{R-DESIGN-300-CANONICAL}} and the raw Top-5 for {{R-DESIGN-300-TOP5}}; a replication sample of 150 gives {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}. The samples are not pooled. On the 60 never-opened spectra of the sealed test, run in full mode with 11 seeds, the canonical Top-1 is stable for {{R-T4-E2-ENGINE}} (Section 3.8).

All 19,000 seed pairs of the critical campaign are classified by cause: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} change their candidate set and only {{R-CAUSE-AICC}} reorder an unchanged set, because nested circuits are fitted consistently (Section 2.4). What instability remains is therefore an instability of the search: with a fixed set of candidates the AICc order almost never changes, and almost every change comes from candidates, often neighbours, that one seed finds and another does not. One run of this engine does not see every competitive circuit, and the measurement cannot by itself separate an intrinsic ambiguity of the data from an incomplete search; the reduced library budget of quick mode may contribute. The start budget matters less: 512 starts reproduce the 1,024-start Top-1 on 93.5 % of 1,000 spectrum–seed pairs, and 32 starts on 77.0 % (Supporting Information, S19).

[[FIG02]]

### 3.4 The ranking rule changes the answer

On a harmonised set of 147 synthetic spectra and seven shared simple circuits, the selection rule matters more than the tool (Figure 4C; Supporting Information, S12). Ranked by minimum relative RMSE, the registered rule of this track, the seven candidates give the generating circuit for {{R-HARMONIZED-147-ENGINE}} spectra (AutoEIS {{R-HARMONIZED-147-AUTOEIS}}): an unpenalised error favours the larger circuit. Ranked by AICc, the same stored fits give {{R-HARMONIZED-147-AICC}}; opening the full candidate pool lowers this to 99 of 147, and the diffusion-protected parsimony window raises it to {{R-NATIVE-147-ENGINE-TRUTH}}. The minimum-RMSE row is the registered endpoint; the AICc rows are a post-hoc ablation on the same fits. Together with the weighting test (Section 2.5), it shows that a reported circuit is conditional on the ranking rule and the error model.

[[FIG06]]

### 3.5 Competing circuits can predict alike or differently

On 1,800 train-only splits of the design sample (300 spectra × 6 schemes, 1,024 starts), 1,779 runs answered and 21 abstained, and the Top-5 disagreement on held-out frequencies is defined for every answered run. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Supporting Information, Table S2). Disagreement is informative but not an error bar (Figure 5): some splits with a small spread have a large held-out error, and some with a large spread predict equally well. When the alternatives disagree, the model set is the honest output.

[[FIG04]]

### 3.6 Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-BOUND}} (7 %) are bound-limited and {{R-IDENT-NONID}} (14 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) carry the cross-model flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 6). These are screening states. On the 10 synthetic spectra of the campaign whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters lie within 10 % of their generating values; so do 11 of 13 parameters flagged as topology-dependent, which shows that the flag marks a dependence on the circuit, not an error of the estimate, and none of the one non-identifiable parameter. The check is small, and a 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (Supporting Information, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.7 How often a spectrum is Resolved

`Resolved` is reached by 47.9 % of the noisy synthetic development runs (245 of 512), 20.0 % of the held-out runs (16 of 80), 15.6 % of the external runs (99 of 636), 13.2 % of the design runs (437 of 3,300), 10.0 % of the re-evaluation runs (40 of 400) and 7.9 % of the measured development runs (193 of 2,457) (Supporting Information, S17). On the held-out front `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly. Most of the other runs stop at `ParametersNotIdentifiable` (1,329 of the 3,300 design runs: a parameter of the primary model is not determined within a factor of two by its profile likelihood) or at `TopologyDependent` (912). The state is seed-dependent: 231 of the 300 design spectra receive the same state in all 11 seeds.

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`. No spectrum passes every check of the validity axis; three fail only the last, because their residuals are correlated. Eighty-three spectra have a modal Top-1 frequency of at least 0.80, and three of them change their structural class or their Top-5 set across seeds. A stable selection is not an identifiable one: 56 stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent. The cascade is conservative by construction. Its precision was measured where the circuit is known, in the sealed test: of the 65 `Resolved` verdicts on in-library KK-consistent synthetic spectra, 59 name the generating circuit, and 2 of 78 out-of-library spectra receive a `Resolved` verdict (Section 3.8).

### 3.8 The sealed test

Every gate of the sealed test passed (Table 5). On the 200 in-library KK-consistent synthetic spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (difference +7.5 points, 95 % CI +1.7 to +13.3). Its single-circuit verdict is rare but precise: `Resolved` was issued 65 times, correctly in {{R-T4-E3}} (Wilson lower bound 0.81), and on only {{R-T4-E4}} out-of-library spectra. The Lin-KK judgements of Section 2.3 work as intended on known data: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} KK-consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The canonical Top-1 is stable in all 11 seeds for {{R-T4-E2-ENGINE}} spectra of the stability subset, against {{R-T4-E2-COMPARATOR}} (one-sided exact McNemar $p$ = {{R-T4-E2-P}}).

On measured spectra the engine answered {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum that the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % coverage target is reached on M and not on U. Of the 36 unanswered spectra of U, 23 are `DataInvalid`, 8 are `TrainSubsetInsufficient` (spectra too short or too sparse to hold out a test subset) and 5 are `LibraryInsufficient`; all 14 NASA battery spectra are among them, because their real part rises with frequency while the imaginary part stays negative. Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`; the rest stop at `ParametersNotIdentifiable` (55 and 77), `TopologyDependent` (26 and 41) and `NoiseCorrelated` (7 and 14). Per bank, coverage ranges from 0 (`buchicchio`, `nasa-pcoe`, skin and tissue sweeps) to 100 %, and the held-out error is lowest on organ-on-chip, single-dispersion and neural-electrode spectra and highest on bronze-conservation, lithium-ion cycling and multistage-ageing spectra (Supporting Information, S17).

**Table 5. The sealed test. The gates were fixed before the engine was built; the comparator is the build named in the protocol.**

| endpoint | population | engine | comparator | gate | result |
| --- | --- | --- | --- | --- | --- |
| E1 Top-1 truth | S in-library, KK-consistent (200) | {{R-T4-E1-ENGINE}} | {{R-T4-E1-COMPARATOR}} | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 canonical Top-1 stable in 11 seeds | stability subset (60) | {{R-T4-E2-ENGINE}} | {{R-T4-E2-COMPARATOR}} | superior, McNemar $p$ < 0.05 | pass ($p$ = {{R-T4-E2-P}}) |
| E3 precision of `Resolved` | `Resolved` runs of E1's population | {{R-T4-E3}} | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 false certainty | S out-of-library, KK-consistent (78) | {{R-T4-E4}} | 0/78 | ≤ 10 % | pass |
| E5 drift detection | S drift (52) / KK-consistent (278) | {{R-T4-E5-DETECTED}} / {{R-T4-E5-FALSE}} | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 coverage, error | M (150) | {{R-T4-E6-COVERAGE}}, {{R-T4-E6-RMSE}} | 145/150 | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass |
| E7 coverage, error | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | superior, McNemar $p$ < 0.05; ≥ comparator − 3 points; RMSE ≤ 8.9e-3 | pass ($p$ = {{R-T4-E7-P}}); absolute ≥ 90 %: not met |
| E8 noise-free flag | S exact (52) / noisy (278) | {{R-T4-E8-FLAGGED}} / {{R-T4-E8-FALSE}} | no flag | ≥ 90 % / ≤ 5 % | pass |

The sets used in development tell a consistent story (Figure 7). Re-evaluation set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}; Top-5 truth {{R-CORR2-TOP5}} on its labelled subset) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}; Top-5 truth {{R-FINAL-TOP5}}); without the spectra used for tuning, set B answers 136 of 141 and set C 90 of 93. In a descriptive pass over the 142,691 spectra of the public corpus, 8.38 % of the measured spectra and 0.02 % of the synthetic ones were not answered.

Three conclusions follow, and they are not equivalent. The single-circuit verdict is precise where it can be checked, on synthetic spectra of known circuit; how precise it is on measured spectra, where it is issued far less often, is not known. Coverage on unseen measured spectra of banks used in development stays below a 90 % target, and most of the shortfall is assigned a diagnostic category instead of a forced selection; whether those categories are correct on measured data, and whether they help an analyst, is not validated here. The held-out error of the answered spectra stays within its gate, but that gate is an in-band interpolation criterion that a flexible circuit passes easily, so it says little about the selected circuit.

[[FIG08]]

### 3.9 What the candidate sources contribute, and what the report does not offer

DRT is kept only as a source of candidates: removing it lowers the Top-1 truth on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2). The report offers no calibrated probabilistic interval, no universal abstention threshold and no calibrated probability of a topology: the prediction output is a disagreement, abstention is reasoned per spectrum, and the support set is descriptive (Supporting Information, S19).

---

## 4. Discussion

### 4.1 Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free (Section 2.1), so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter (Section 3.7). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

### 4.2 What the controls establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The sealed test establishes that the single-circuit verdict is precise on synthetic spectra of known circuit and that the abstention states fire on the defects they name; it does not establish that the verdict is correct on measured spectra. The work validates computational inference, not electrochemical mechanism.

### 4.3 Limitations

The framework does not search all possible circuits, and it does not identify a unique physical mechanism. The labelled denominators of the measured sets are small (10 and 6 spectra for the set-B and set-C Top-k endpoints), so Top-1, Top-3 and Top-5 are secondary. No expert panel, dummy-cell study or multi-institutional validation was performed, and no independent third-party reproduction has been done. The verdict precision of the sealed test was measured on synthetic spectra only; on measured spectra `Resolved` is rare (8 of 300 sealed spectra) and its correctness is unknown. Coverage on unseen spectra of the banks of part U did not reach 90 %. The parameter states are diagnostic screens that are not calibrated against a ground truth of identifiability. The ranking assumes proportional noise and estimates serial correlation from one lag of the Lin-KK residual signs; an error model that this does not capture can change the answer (Section 2.5). The harmonised ranking rule (minimum RMSE) is a protocol choice that favours larger circuits; its AICc reanalysis is post hoc and not a registered endpoint.

Four further limits bear on the main claims. The stability results come from one engine, and the critical 20-seed campaign ran in quick mode with a reduced library budget on development data; the prospective stability estimate comes from 60 spectra. Every partition but the sealed test was available during development, so none of them is an independent estimate. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out front, and the labelled results on them are results on synthetic data. Every bank of parts M and U had other spectra available during development, so the sealed test measures transfer to unseen spectra, not to new measurement domains.

### 4.4 A practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the Top-5 set; multiseed stability; prediction disagreement on held-out frequencies; a topology-conditioned identifiability state for each parameter; a reason code; and the library and configuration. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

With canonicalisation, an AICc ranking that discounts correlated residuals, DRT-derived candidates, a neighbourhood search and more than a thousand starts per candidate, the selection of an equivalent circuit by the engine studied here still depends on the search, the library, the ranking rule and the error model. The selected circuit is far more reproducible than the five-model set, and a stable selection can still have parameters that the data do not determine. In a sealed test, the engine's single-circuit verdict was precise on synthetic spectra of known circuit, but it was rarely issued on measured spectra, and coverage on unseen measured spectra stayed below its target. A single circuit with a single parameter vector is therefore not an auditable inference.

The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The limits are part of that report. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and the diagnostic states still need validation on measurements of known mechanism, such as dummy cells, and on an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The protocol of the sealed test, its recorded deviation, the binding and opening records, and every protocol of the project are in `paper/protocols/` and `paper/manifests/`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the re-evaluation sets with and without the tuning spectra, the sealed test per endpoint and per bank, the equations with their code anchors and the scope of the report.

[[REFERENCES]]
