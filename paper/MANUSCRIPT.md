# Separating topological, predictive and parametric uncertainty in automated equivalent-circuit analysis of electrochemical impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Fitting an equivalent circuit to an impedance spectrum is not unique. Several circuits can describe the same band, and the winner can change with the optimiser's starting point or the candidate list. We present EIS-Infer, a framework that replaces a single "best" circuit with an auditable multimodel report. For each spectrum the report gives five ranked candidate circuits (the Top-5), a certification status for every fit, the stability of the answer across random starts (seeds), the spread of the candidates' predictions on held-out frequencies, and a per-parameter identifiability state that depends on the circuit.

In a stress test of 100 battery spectra fitted with 20 seeds, the top-ranked circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra, but the full five-model set was the same for only {{R-STAB-20-RAW-TOP5}}. Exact reproducibility therefore does not imply a unique answer. On a frozen 150-spectrum confirmation set and a sealed 100-spectrum final test, the workflow gave an answer for {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} spectra respectively, and every answer carries a reason code.

Fitting agrees with independent implementations of the same equations and circuits. Candidate ranking depends on the method. Calibrated probabilistic intervals, a universal abstention threshold and universal superiority over other tools were not supported. The framework therefore reports the competing circuits and what each predicts, instead of presenting one fitted circuit as a unique physical mechanism.

**Keywords:** electrochemical impedance spectroscopy; equivalent-circuit modelling; model selection; uncertainty; reproducibility; multimodel reporting.

---

## 1. Introduction

### 1.1 One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and instrumental artefacts. The usual interpretation fits an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis]. The circuit is not unique [@boukamp1986]. Different circuits can describe the same band within the noise, and a better fit is not, by itself, evidence for a better mechanism.

The useful question is therefore not only "which circuit fits best?" but "what can this measurement support, and what can it not?" A single circuit hides the candidates that were considered, the rule used to rank them, the starting points, and the predictions of the alternatives.

### 1.2 Why a top-1 answer is not enough

Automated analysis must solve a non-convex fitting problem with many local minima. The answer can change with the starting point, with the candidate library (which determines what can be found at all), with the ranking rule, and with the quality-control decision that removes points before fitting. A top-1 output collapses all of these choices into one circuit. It does not tell the reader whether the answer is stable or lucky.

Three kinds of uncertainty are routinely mixed up. They are separated here:

- **Topological uncertainty:** which circuit structure the data support.
- **Predictive uncertainty:** whether the competing circuits predict different responses inside the measured band.
- **Parametric uncertainty:** whether the parameters of one circuit can be determined from the data.

A report that does not separate them cannot say whether a change of circuit matters.

### 1.3 What existing tools do, and what is missing

Existing tools fit circuits well and, in some cases, generate candidate circuits automatically. `impedance.py` implements the complex nonlinear least-squares (CNLS) fit [@murbach2020]. `pyimpspec` provides fitting, circuit utilities and an independent implementation of the standard elements [@yrjana2022pyimpspec]. AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. In this work these tools are controls, not a leaderboard.

What is missing is an integrated decision contract: the candidate space, the ranking rule, the abstention rule, the identifiability condition and the reference comparison should be reported as separate, recomputable objects. One pitfall deserves emphasis. A predictive split removes points on purpose, and a quality-control rule that does not know this can reject a valid measurement. This work keeps the two apart.

### 1.4 Contributions

1. **Quality control before the split.** Measurement quality is assessed on the full spectrum. Whether the training subset is sufficient is a separate report with its own decision state.
2. **A certified, canonical Top-5.** Candidates are fitted, certified and ranked. The raw Top-5 is reported independently of any selection policy.
3. **Multiseed stability.** Every change of answer between seeds is classified, so instability is reported as a mechanism (for example, two circuits swapping places) rather than as noise.
4. **Train-only predictive disagreement.** The circuits are compared on frequencies that were held out from fitting. The result is a descriptive spread, not a calibrated interval.
5. **Topology-conditioned identifiability.** Each parameter receives a reliability state within its own circuit. When the Top-5 circuits disagree about a parameter, the state says so.

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths.

### 1.5 How to read this paper

Figure 1A shows the three data scopes of the pipeline: the measurement, the training subset used for modelling, and the test subset used only for evaluation. Figure 1B shows how the report reaches its verdict. Four terms recur throughout:

- **Seed:** one run of the optimiser from a different random set of starting points. Two seeds on the same spectrum can disagree.
- **Top-1 and Top-5:** the best-ranked circuit, and the five best-ranked circuits, after certification and removal of duplicates.
- **Certified:** a fit that converged to a finite, well-behaved optimum and reproduces the data within the acceptance threshold.
- **Decision state:** the one-word verdict the report gives for a spectrum (Table 3 defines all eleven).

[[FIG01]]

---

## 2. Methods

**Software.** Every result in this paper comes from one build of the engine, the version released with the paper (Data and code availability).

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 1). Development banks were used to build and check the method. The internal held-out front was never used to select candidates or thresholds. External unlabelled banks have no circuit truth and are used only for coverage. `frozen500` is synthetic and carries the generating circuit. Four evaluation sets were frozen and kept out of method development (Section 2.12). The spectra of the first of them also serve the descriptive identifiability campaign (Section 3.5).

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 1. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 962 reports (2 450 real + 512 synthetic) | method development | fitting, ranking, QC, stability |
| internal held-out | 80 | leave-family-out front | prediction and CPR |
| external unlabelled | 629 | no circuit truth | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| first confirmation set | 150 | frozen | identifiability campaign; Supporting Information |
| confirmation set A | 150 | frozen, disjoint from the first set | Supporting Information |
| confirmation set B | 150 | frozen, disjoint from set A | coverage and prediction |
| sealed final test | 100 | frozen, disjoint from the other sets | final coverage and prediction |

Fourteen bank spectra (seven development, seven external) have no stored run configuration and are not analysed; the development and external counts exclude them.

Measurement quality is assessed before the split, on the full spectrum, and is kept separate from the sufficiency of the training subset. A quality rule applied after the split would see the deliberately removed frequencies as acquisition gaps and would reject valid measurements as `data_invalid`.

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Complex impedance and circuit representation

The measured impedance is a complex function of frequency:

$$
Z(\omega) = Z'(\omega) + j Z''(\omega), \qquad \omega = 2\pi f .
\tag{1}
$$

A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE), and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18). A capacitive arc has `Z'' < 0`. Parameters follow the depth-first order of the circuit's internal representation. The canonical signature removes differences in spelling and series-resistance aliases.

The engine does not search all possible circuits. It works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented with analytic gradients but are **opt-in**: the anomalous finite Warburg elements with reflective or transmissive boundaries (which include the blocking transmission line with a CPE interface), the fractal and finite-length Gerischer elements, and bounded spherical diffusion (S18). The default engine never proposes them, and every result in this paper uses the classical set unless stated otherwise.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum. It reports the number of points, the frequency span, the density, duplicates, real acquisition gaps, robust outliers, noise, phase and magnitude continuity, drift, saturation and sign mix. The score is a descriptive penalty sum, not a probability. A spectrum below the usability threshold is `DataInvalid` before any fit.

The Lin-KK test [@boukamp1995; @schonleber2014] is evaluated on the modelling subset and is reported separately. A Lin-KK failure is a modelling-consistency abstention, not a missing-frequency artefact.

Training sufficiency is computed after the deterministic split, on the training indices only. A subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, or keeps less than half of the ingested points. Overlapping training and test indices also fail. A subset with fewer than four training points per fitted parameter is reported as `marginal` with the reason `train_parameter_ratio_insufficient`. The fit and the selection continue in that case, because parameter reliability is the job of the identifiability layer (Section 2.8). Insufficiency is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. Every split report records `qc_scope = full_measurement` and `modeling_scope = train_only`.

### 2.4 Candidate circuits and DRT

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes and a structural enumeration. An optional machine-learning proposal can add candidates, but it can never remove physics-based evidence. The literature shapes always include the Randles circuit with a semi-infinite Warburg element and with a Gerischer element, in reserved budget slots.

The DRT is an auxiliary source of candidates, not evidence for a physical mechanism. It is based on the representation

$$
Z(\omega) = R_\infty + \int_{-\infty}^{\infty}
\frac{\gamma(\ln\tau)}{1 + j\omega\tau}\,d\ln\tau .
\tag{2}
$$

The production solver is TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019]. TR-RBF is an audit and sensitivity solver, and BHT, Loewner and m(RQ)fit are audit implementations. GCV, modified GCV and LOO-CV were rejected as production selectors on the current grid. Peaks in the DRT are not interpreted as mechanisms without independent evidence.

### 2.5 Fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart with an analytic Jacobian [@marquardt1963; @boukamp1986]. The normalised complex residual and the objective function are

$$
r_i(\theta) = \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}
{|Z_i^{\mathrm{obs}}|},
\tag{3}
$$

$$
RSS(\theta) = \sum_{i=1}^{N}
\left[\Re(r_i)^2 + \Im(r_i)^2\right],
\tag{4}
$$

and the relative RMSE is

$$
RMSE_{\mathrm{rel}} = \sqrt{\frac{1}{N}\sum_{i=1}^{N}|r_i|^2}.
\tag{5}
$$

A fit is **certified** only when the objective and every residual are finite, every parameter is finite and away from its bound, the optimiser converged, and the relative RMSE does not exceed the acceptance threshold of 0.1. A stalled optimiser run is uncertified, not failed. Certification is separate from the optimiser's termination flag: a numerical stop is not scientific acceptability.

The Top-5 membership flag is lighter (converged and not discarded), so it can admit fits above the RMSE threshold. The absolute-fit gate (`LibraryInsufficient`) prevents such a Top-5 from being presented as an answer. A comparison against a reference is certified only when both the selection and the reference are certified, the selected relative RMSE is inside the acceptance band and the selected AICc is at least eight units better than the reference. An abstention is reported as `unknown`, not `failed`.

### 2.6 Ranking and the canonical Top-5

The ranking uses the corrected Akaike information criterion (AICc) with the effective number of observations [@akaike1974; @hurvich1989; @burnham2002]:

$$
AIC = n_{\mathrm{eff}}\ln\left(\frac{RSS}{n_{\mathrm{eff}}}\right) + 2k,
\qquad n_{\mathrm{eff}} = 2N,
\tag{6}
$$

$$
AIC_c = AIC + \frac{2k(k+1)}{n_{\mathrm{eff}} - k - 1}.
\tag{7}
$$

The difference from the best model is

$$
\Delta_i = AIC_{c,i} - \min_j AIC_{c,j}.
\tag{8}
$$

The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters. It never does so across an evidenced diffusion drop: a simpler model with fewer diffusion elements is promoted only when it reproduces the more complex fitted model within twice that model's relative RMSE at every frequency, that is, when the data cannot tell the two apart.

The **raw Top-5** is the AICc order after certification and removal of duplicates, before any parsimony or decision policy. The **policy Top-5** moves the selected model to the first position and keeps the rest of the raw order; it never rewrites the raw list. The **production Top-5** applies the frozen window-8 parsimony policy and is reported separately. The confidence set is a descriptive set of certified candidates within the ΔAICc window. It is not a coverage statement and does not assign a probability of being the true model.

### 2.7 Multiseed stability

The deterministic multiseed consensus fit uses a frozen panel of 11 seeds for scientific analysis and 20 seeds for a critical audit. Every seed uses 1,024 starts. Each seed keeps its own deterministic random stream, and the panel is aggregated by canonical topology.

A primary model is reported only when four conditions hold: its modal frequency across seeds is at least 0.80, the Top-5 Jaccard overlap is at least 0.80, the modal model is certified in at least 90 % of its appearances, and the prediction spread (when evaluated) is at most 0.2. Otherwise the output is a model set. These thresholds are provisional, because no independent stability-confirmation set exists (Supporting Information, S16). Seed frequency is descriptive and is never read as a posterior probability.

The Jaccard overlap of two Top-5 sets *A* and *B* is

$$
J(A,B) = \frac{|A \cap B|}{|A \cup B|}.
\tag{9}
$$

The selection entropy over the observed modal frequencies is

$$
H = -\sum_m p_m \ln p_m,
\tag{10}
$$

and the modal margin is the difference between the first and second modal frequencies. Every change of answer between two seeds is classified as **stable** (no change), an **AICc-order change** (the same candidates, reordered) or a **candidate-set change** (different candidates enter or leave the Top-5). The classifier is descriptive. It does not promote a consensus selector.

### 2.8 Held-frequency predictive disagreement

A deterministic split removes a fraction of the frequencies before fitting. The pipeline fits only the training indices, selects on the training evidence and evaluates the selected model on the test indices. For the raw AICc Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega)
- \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{11}
$$

where $d_m$ is the response of model $m$. This envelope is a descriptive spread, not a calibrated predictive interval. Split-conformal, combined and parametric intervals were tested and are kept as negative evidence (Section 3.10).

### 2.9 Topology-conditioned identifiability

Every parameter of every model in the per-model Top-5 campaign receives one of four states:

- `within_model_stable`: the parameter is well determined inside its own circuit;
- `topology_dependent`: the same positional parameter has non-overlapping intervals in different Top-5 circuits;
- `bound_limited`: the estimate sits at a bound of its range;
- `not_identifiable`: the data do not constrain the parameter.

The assessment combines the weighted Jacobian rank, the relative covariance, and profile-likelihood and bootstrap diagnostics [@raue2009; @efron1979]. For parameter $j$, the profile is

$$
PL_j(\theta_j) = \min_{\theta_{-j}} RSS(\theta_j, \theta_{-j}).
\tag{12}
$$

Topology dependence compares parameters with the same positional name (for example, the first resistance of an arc, in depth-first order) across the Top-5 models. The name is a positional label, not a physical identity, so the state is a screening flag and not a mechanistic claim. Parameters are never averaged across circuits that do not share their structure. A mixed Top-5 that contains both identifiable and non-identifiable models emits `TopologyDependent`.

### 2.10 Reference circuit and the certified positive relation

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability.

### 2.11 External comparison tracks

Five tracks separate different questions:

- **A, equation equivalence.** The same element equations are evaluated by an independent implementation on a frequency grid.
- **B, same-topology fitting.** The same circuit and data are fitted by each tool. This isolates the CNLS implementation.
- **C, harmonised ranking.** All tools receive the same candidate set and starting point, and are ranked by the same rule: the minimum relative RMSE of the shared candidates. This is the rule of the harmonised script (Section 3.6).
- **D, native workflow.** Each tool uses its own candidate generation and its own ranking, within declared budgets.
- **E, budget curve.** The budget of the external tool is varied to show how much it needs before it converges.

Unsupported model families are reported separately from failed runs. No track is a leaderboard.

### 2.12 Confirmation and final-test protocol

Four sets were frozen and kept out of method development: a first confirmation set (150 spectra), confirmation set A (150), confirmation set B (150, disjoint from set A) and a sealed final test (100, disjoint from the other three). Their GO gates were fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most 1.5 times the design median ($8.9 \times 10^{-3}$), and a reason code on at least 99 % of the answers (`paper/evidence/confirmation-set-b/gates.json`). Every set was opened while the engine was still being developed, and earlier configurations failed the gates on the first set and on set A. All values reported here come from the final engine, so they are re-evaluations of opened sets, not prospective tests; 22 confirmation spectra were also inspected while the final engine was tuned. Set B and the final test are the reported endpoints. The first set and set A are reported in full in the Supporting Information (S17). Table 2 lists the frozen configuration.

**Table 2. Frozen configuration.**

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
| decision states | 11 (Table 3) |

### 2.13 Decision states

Each spectrum receives one decision state. The states are checked in a fixed order, so a spectrum takes the first state whose condition it meets. Figure 1B draws the cascade, and Table 3 gives the order and the meaning of each state.

**Table 3. The eleven decision states, in the order in which they are checked.**

| order | state | meaning for the reader |
| --- | --- | --- |
| 1 | `DataInvalid` | the measurement itself fails quality control; nothing is fitted |
| 2 | `TrainSubsetInsufficient` | the training part of the split is too small or too sparse to fit; the spectrum is unanswered |
| 3 | `LibraryInsufficient` | no candidate is certified, or the best fit is above the absolute limit; the library cannot explain the data |
| 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve; the answer is not reliable |
| 5 | `PredictionUnstable` | the candidates disagree strongly on the held-out frequencies |
| 6 | `ParametersNotIdentifiable` | the primary model has no identifiable parameter |
| 7 | `TopologyDependent` | some Top-5 circuits identify their parameters and others do not; the parameter story depends on the circuit |
| 8 | `PredictivelyEquivalent` | the candidates compete for the top place, but their predictions agree within the measured band |
| 9 | `NoConsensus` | across seeds, no model appears in at least half of the runs |
| 10 | `AmbiguousSelection` | a consensus exists, but it is weak or spans several structural classes |
| 11 | `StableSelection` | a single model is selected consistently across seeds, with its predictions and parameters in agreement |

The first seven states are reasons not to trust a single circuit. The last four describe how the candidates relate to each other. `StableSelection` is the only state that asserts a single answer, and it is only emitted when a spectrum passes every earlier check (Section 3.9).

### 2.14 Neighbourhood search and nesting-consistent fitting

Two steps refine the candidate pool after the library is fitted.

**Neighbourhood search.** After the library is fitted, a neighbourhood search fits the circuits one edit away from the three best distinct models and from the best model carrying a diffusion element. An edit replaces an element by its in-band limit or by a physically related element (`W`, `Wo`, `Ws` and `G` among themselves, `C` to `CPE`), removes an element, a branch or a whole arc, or adds a series inductance or a Warburg tail. Every neighbour is warm-started from its parent's optimum. A reduction is proposed only when, with the replaced element matched to the parent inside the band, it reproduces the parent within twice the parent's relative RMSE at every frequency. A neighbour must beat its parent by Akaike evidence (ΔAICc ≥ 2), and one that adds a diffusion element must beat it by more than the parsimony window. At the end of the search, a neighbour is kept only if it also beats the best library model by ΔAICc ≥ 2. The search therefore changes the answer only when it finds evidence beyond the library, never inside its tie.

**Nesting-consistent fitting.** A circuit B contains a circuit A when one edit (removing an element or a whole arc and merging the series resistances left behind) turns B into A. At the global optimum B then fits at least as well as A, and the weighted RSS (4) of two fits of the same points is directly comparable, so

$$
B \supset A \;\Rightarrow\; RSS_B \le RSS_A
$$

is a testable invariant. A violation proves that the multistart missed B's optimum. After the library pass, every model is refitted one nesting level at a time, starting from the **embedding** of its best submodel (A's optimum on the shared elements, and the removed element at its null) and from three branches of it (the removed element at three magnitudes of its range). The refit uses local refinement only, without random starts. Inverted models are repaired the same way until no fit improves, and a new fit is kept only if its RSS is lower. Because the data-derived parameter ranges depend on the circuit's structure, the embedding widens B's ranges to contain A's optimum and searches the removed element's null beyond its range. The library's own ranges and random starts are unchanged. Two fits equal within $10^{-6}$ relative (plus $10^{-16}$ per point) count as equal, and every surviving inversion is reported as a warning, so the invariant can be audited.

---

## 3. Results

Table 4 gives the headline outcomes. The subsections below give the evidence for each row.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Top-1 selected stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Production Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Median raw Top-5 Jaccard | {{R-STAB-20-JACCARD-RAW}} |
| Median production Top-5 Jaccard | {{R-STAB-20-JACCARD-PROD}} |
| Median seed entropy (nats) | {{R-STAB-20-ENTROPY}} |
| Seed pairs stable | {{R-CAUSE-STABLE}} |
| Seed pairs with an AICc-order change | {{R-CAUSE-AICC}} |
| Seed pairs with a candidate-set change | {{R-CAUSE-CANDIDATE}} |
| Confirmation set B coverage | {{R-CORR2-COVERAGE}} |
| Confirmation set B median RMSE | {{R-CORR2-RMSE}} |
| Sealed final-test coverage | {{R-FINAL-COVERAGE}} |
| Sealed final-test median RMSE | {{R-FINAL-RMSE}} |
| Identifiability states (stable / topology / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| DRT Top-5 truth, with / without | {{R-DRT-TOP5-DEFAULT}} / {{R-DRT-TOP5-NODRT}} |
| DRT Top-1 truth, with / without | {{R-DRT-TOP1-DEFAULT}} / {{R-DRT-TOP1-NODRT}} |

### 3.1 Controls: the fitting code agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation. Across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz), the maximum relative complex error is at most {{R-EQ-MAX}} for all eight elements, against a tolerance of $10^{-6}$ (Table 5).

The same-topology fitting control is also consistent. `pyimpspec` answers {{R-PYIMPSPEC-COVERAGE}} synthetic spectra, with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, a median relative RSS of {{R-PYIMPSPEC-RSS}} and a median parameter recovery of {{R-PYIMPSPEC-PARAM}}. `impedance.py` answers 48/48 spectra with a median relative RSS of {{R-IMP-RSS-OURS}}, the same value as the EIS-Infer engine. AutoEIS answers 21/21 same-topology spectra with a median relative RMSE of {{R-AUTOEIS-SAME-RMSE}}, against {{R-AUTOEIS-SAME-ORACLE}} for the EIS-Infer oracle (the generating circuit fitted by the engine).

These controls support the fitting implementation. They do not support any claim about ranking.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one real spectrum from the development bank `galeotti-lipo`, `LiPO_1-c045-s019` (a lithium-polymer cell; measured band 0.199–4 998 Hz; 45 points). It is the first spectrum, by identifier, of a measured development bank in the identifiability campaign whose primary model has both within-model-stable and topology-dependent parameters and whose Top-3 matches its stored report (`scripts/paper/case_study.py`). Panels A and B show the Nyquist and Bode plots, with the measured points and the fits of the three best circuits, `L0-R0-p(R1,CPE1)-p(R2,C1)-Wo1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`. Inside the measured band the three curves overlap within the noise (relative RMSE $8.64 \times 10^{-4}$, $8.64 \times 10^{-4}$ and $1.53 \times 10^{-3}$). The first two are the same response: the second circuit's CPE2 fits with an exponent of 1, where a CPE is a capacitor. Panel C shows the extrapolation one decade beyond each edge of the band. The Warburg variant diverges from the two finite-diffusion circuits below the band, by up to 2.9 % in |Z| (relative to the mean of the three curves) at 0.02 Hz. That divergence is the predictive envelope of equation (11) for this spectrum. Panel D lists the parameters of the primary model with their states from the identifiability campaign. Five are `within_model_stable` (L0, R0, R1, CPE1.n and C1). Two are `topology_dependent` (CPE1.Q and R2): their intervals change with the Top-5 circuit they are read from. Both parameters of the finite Warburg element are `not_identifiable`. The spectrum is reported as `Qualified`, with one warning: the AICc winner has non-identifiable parameters, so its topology is kept and its parameter values are flagged as unreliable.

[[FIGCASE]]

### 3.3 Stability across seeds

The critical campaign fits 100 spectra from two battery sources (`lg3500-cathode-eis`, 72 spectra, and `zenodo-21700-eis`, 28 spectra) with 20 seeds at 1,024 starts each. This is a two-source stress test, not a population estimate. The production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra. The raw Top-5 is the same for {{R-STAB-20-RAW-TOP5}} spectra, and the production Top-5 for {{R-STAB-20-PROD-TOP5}}. The median Jaccard overlap of the raw Top-5 sets is {{R-STAB-20-JACCARD-RAW}} (production {{R-STAB-20-JACCARD-PROD}}). The median seed entropy is {{R-STAB-20-ENTROPY}} nats, and the median modal frequency is {{R-STAB-20-MODAL}}. The top-ranked circuit is therefore far more reproducible than the five-model set.

Figure 3 summarises the multiseed stability of the 100 spectra.

A separate design sample of 300 spectra, 11 seeds and 15 banks gives {{R-DESIGN-300-CANONICAL}} canonical Top-1 stability and {{R-DESIGN-300-TOP5}} raw Top-5 stability, with median Jaccard {{R-DESIGN-300-JACCARD}}; a replication sample of 150 spectra gives {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}. The 11-seed `batterydev500` hard-case panel gives {{R-SEED-TOP1}} exact, {{R-SEED-CANONICAL}} canonical and {{R-SEED-CLASS}} class stability, with quadrants of {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} (Figure 4). The samples are reported separately and are not pooled.

The full-budget causal audit classifies all 19,000 seed pairs. {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} are candidate-set changes and {{R-CAUSE-AICC}} are AICc-order changes; the remaining 54 pairs differ only by an alias. AICc-order changes are rare because nested circuits are fitted consistently (Section 2.14): a supermodel never fits worse than its submodel, so near-equivalent candidates keep their order across seeds. The instability that remains is a change of candidate set, mostly neighbours that one seed finds and another does not. It is competition between circuits, not a numerical artefact.

Reducing the budget does not remove it. 512 starts reproduce the 1,024-start top-1 on 88.5 % of the 1,000 spectrum–seed pairs, below the 95 % gate. The best post-hoc adaptive policy reaches 93.0 %, but at 0.98× the cost of the fixed budget. The 1,024-start budget is therefore kept.

[[FIG02]]

[[FIG03]]

### 3.4 Which circuits stay in the Top-5, and how well do they predict?

The envelope campaign evaluates 1,800 train-only splits (300 design spectra × 6 splitting schemes) at 1,024 starts. For 1,759 of them (97.7 %) the Top-5 envelope is valid; the other 41 are abstentions and are excluded from the envelope statistics. The valid envelope is present on 97.0 % of interleaved splits, 96.7 % of random-log-frequency splits, 96.3 % of block splits, 99.0 % of leave-one-decade-out splits, and 98.7 % of both the high- and low-frequency tail splits. Median test relative RMSE is 6.61e-3 for interleaved, 4.34e-3 for random-log-frequency, 4.47e-3 for block, 6.14e-3 for leave-one-decade-out, 2.33e-2 for the high-frequency tail and 1.75e-2 for the low-frequency tail. The two extrapolation tails are the hardest cases, and they are reported separately.

Figure 5 relates the maximum spread of the Top-5 to the held-out error. Disagreement is informative, but it is not an error bar. Some splits with a small spread still have a large held-out error, and some with a large spread predict the measured band equally well. When the alternatives disagree, the honest output is the model set, because a forced top-1 would hide the disagreement.

[[FIG04]]

### 3.5 Parameter interpretation depends on the circuit

The per-model campaign covers the 150 spectra of the first confirmation set, each fitted with five models: {{R-IDENT-MODELS}} models in total, with {{R-IDENT-PARAMS}} parameters. Each fit used 128 starts, 20 bootstrap resamples and 11 profile points. Each parameter was classified independently: {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-TOPOLOGY}} (35 %) are topology-dependent, {{R-IDENT-BOUND}} (5 %) are bound-limited and {{R-IDENT-NONID}} (13 %) are not identifiable (Figure 6A). Bootstrap resamples converged in {{R-IDENT-BOOTSTRAP}} cases, and the profile likelihood is finite for {{R-IDENT-PROFILES}} parameters (Figure 6B). The Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one topology-dependent parameter.

A parameter that is stable inside one circuit can change sign or interval when a competing circuit is used. Reporting a single parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.6 External ranking and workflow comparison

Fitting agrees across tools (Section 3.1). Ranking does not, and the comparison must be read with care. Figure 7 and Table 5 give the results in three tracks.

On the **harmonised** candidate set (147 synthetic spectra, seven shared simple circuits), the two tools agree on the top-1 for {{R-HARMONIZED-147-TOP1}} spectra. EIS-Infer recovers the generating circuit on {{R-HARMONIZED-147-ENGINE}} spectra, and AutoEIS on {{R-HARMONIZED-147-AUTOEIS}}. On the **native** workflow, where each tool uses its own candidates and rule, EIS-Infer answers {{R-NATIVE-147-ENGINE}} spectra and AutoEIS {{R-NATIVE-147-AUTOEIS}}. The generating circuit is the top model for {{R-NATIVE-147-ENGINE-TRUTH}} and {{R-NATIVE-147-AUTOEIS-TRUTH}} respectively. On the 14-spectrum equal-CPU subset, at 60 CPU-seconds per process, EIS-Infer answers {{R-EQUALCPU-14-ENGINE}} spectra and cold-start AutoEIS {{R-EQUALCPU-14-AUTOEIS}}.

These are controls with declared budgets. They are not a leaderboard and do not establish universal superiority.

**Why the two tracks give different truth rates.** The two tracks differ in their ranking rule, not only in candidate generation. The harmonised script ranks the seven shared candidates by their minimum relative RMSE: for EIS-Infer, on the fits stored in the production report; for AutoEIS, on the posterior-mean fits. It applies neither AICc nor the parsimony window. A minimum-RMSE rule never penalises extra parameters, so it selects the two-arc circuit `R0-p(R1,CPE1)-p(R2,CPE2)` for 66 of the 147 spectra. This is the rule behind the harmonised result for EIS-Infer ({{R-HARMONIZED-147-ENGINE}}).

As a post-hoc reanalysis, we re-scored the same stored EIS-Infer fits with the engine's AICc rule (equation 7, with n_eff = 2N and no parsimony window). This gives 115 of 147 spectra correct, against {{R-HARMONIZED-147-ENGINE}} under the registered rule (`scripts/evaluation/harmonized_aicc.py`; `paper/evidence/harmonized_150/aicc_rescore.json`). The native track, which uses the engine's own rule and candidate generation, gives {{R-NATIVE-147-ENGINE-TRUTH}}. The difference from 115 of 147 has two parts of opposite sign. Ranking the full stored candidate pool by AICc, without the parsimony window, gives 100 of 147, so candidates outside the seven shared circuits cost 15 spectra. The parsimony window then recovers 26, which gives the 126 of 147 of the production answer.

The registered protocol keeps the RMSE rule, and its result is the one reported above. The AICc figure is a post-hoc analysis. A change of ranking rule would be a new registered endpoint, not a correction of the old one.

[[FIG06]]

### 3.7 DRT improves candidate coverage but is not mechanistic evidence

We compared the default candidate source with the same pipeline without DRT, on 304 synthetic `frozen500` spectra at 128 starts. With DRT, the correct circuit is the top model for {{R-DRT-TOP1-DEFAULT}} spectra and is in the Top-5 for {{R-DRT-TOP5-DEFAULT}}. Without DRT, the corresponding figures are {{R-DRT-TOP1-NODRT}} and {{R-DRT-TOP5-NODRT}}. The median run time is 375 ms with DRT and 348 ms without, a 7.8 % increase. DRT is therefore useful for generating candidates. The peaks it produces are not interpreted as physical mechanisms, and no alternative DRT solver was promoted.

[[FIG07]]

### 3.8 Certified-reference analysis

The certified positive relation (CPR) is a secondary reference diagnostic. On development material it is {{R-DEV-CPR}}. On the held-out front it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified. The historical rule would report {{R-HELD-HISTORICAL}}. The two numbers differ because the historical rule counts identity, indistinguishability and dominance without a certification filter. The certified rate counts identity, indistinguishability and certified dominance. Only the dominance clause requires both fits to be certified. The held-out result therefore says that most reference fits cannot support a dominance claim. It does not say that the framework fails to fit.

Some `batterydev-all` labels are themselves degenerate. 68 % of the three-arc `RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra carry a second time block below 10 % of the largest resistance. The strict exact and canonical rates are therefore conservative lower bounds on topological agreement, not evidence of complete failure.

### 3.9 Confirmation and final test

Confirmation set B answered {{R-CORR2-COVERAGE}} of its spectra, with a median held-out relative RMSE of {{R-CORR2-RMSE}}, {{R-CORR2-TOP5}} Top-5 truth, {{R-CORR2-TOP1}} Top-1 truth and an MRR of {{R-CORR2-MRR}}. {{R-CORR2-TRAIN}} spectra were structurally insufficient. The sealed final test answered {{R-FINAL-COVERAGE}} of its spectra, with a median RMSE of {{R-FINAL-RMSE}}, {{R-FINAL-TOP5}} Top-5 truth and {{R-FINAL-TRAIN}} structural insufficiencies. No spectrum in either set is `data_invalid`.

Coverage counts answered spectra, not stable selections. A spectrum is unanswered when its training subset is structurally insufficient or its graduated decision is `Rejected`. The six unanswered spectra in set B are five `TrainSubsetInsufficient` spectra and one `LibraryInsufficient` spectrum that was rejected. The other `LibraryInsufficient` spectrum was answered, with a non-rejected decision, and carries the `LibraryInsufficient` model-set state. In the final test, the four unanswered spectra are all `TrainSubsetInsufficient`.

In set B the states were `PredictionUnstable` (55 of 150), `TopologyDependent` (51), `ParametersNotIdentifiable` (31), `PredictivelyEquivalent` (6), `TrainSubsetInsufficient` (5) and `LibraryInsufficient` (2). The sealed final test shows the same pattern: `TopologyDependent` 42, `PredictionUnstable` 34, `ParametersNotIdentifiable` 14, `PredictivelyEquivalent` 4, `TrainSubsetInsufficient` 4 and `LibraryInsufficient` 2 of 100 (Supporting Information, S17).

**Why `StableSelection` is rare.** `StableSelection` was not emitted in set B or the final test, and once in the 600 spectra of the four sets (one spectrum of set A). This follows from the decision order (Table 3), not from an inability to select a stable circuit. `StableSelection` is the last check. A confirmation spectrum is fitted with one seed, so its modal top-1 frequency is 1 by construction, and it reaches the last check only if it passes every earlier one. The cross-seed consensus is a different rule. It requires a modal frequency of at least 0.80, a Top-5 Jaccard overlap of at least 0.80, certification in at least 90 % of appearances and a prediction spread of at most 0.2 across seeds. It was not evaluated on the closed sets, which used one seed. In the 20-seed critical sample the rule was applied to the aggregate of the 20 seeds of each spectrum (`eis aggregate-top5`; `scripts/evaluation/aggregate_decisions.py`). No spectrum reached the last check: 61 of 100 stopped at `ParametersNotIdentifiable` and 39 at `TopologyDependent`, although 73 had a modal top-1 frequency of at least 0.8. The class check also counts the structural classes of every model in the aggregated Top-5 (3 to 18 per spectrum here), so, as implemented, `StableSelection` requires a Top-5 with a single structural class.

Figure 9 shows the coverage and the held-out error of the four sets against their gates.

[[FIG08]]

### 3.10 Negative decisions

Table 6 records what was tested and not adopted. Calibrated probabilistic intervals were not adopted, because no level stayed within the ±5-point band on both split schemes. A universal abstention threshold was not adopted, because cross-bank transfer failed. A calibrated topology probability was not adopted, because the 192-spectrum audit gave an expected calibration error of 0.055–0.078, above the 0.05 gate. Adaptive start budgets, alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not promoted. Universal superiority over external tools is not supported by the evidence. The calibration, abstention, risk–coverage, DRT-selector and adaptive-budget summaries are in `paper/evidence/negative/`.

**Table 5. External comparison by track.**

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonised ranking (minimum-RMSE rule) | AutoEIS 0.0.44 | 147 | top-1 agreement {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |

**Table 6. Negative decisions.**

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

---

## 4. Discussion

### 4.1 Reproducibility is not uniqueness

The same binary and seed reproduce a decision trace, but the selected circuit changes across seeds. Exact reproducibility is therefore not the same as inferential robustness. The dominant uncertainty is competition between circuits. A different starting point lands in a different basin, the AICc order changes among near-equivalent candidates, or the candidate set itself changes. More starts reduce this competition but do not remove it. In the 100 × 20 stress test, the production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, and the raw Top-5 for {{R-STAB-20-RAW-TOP5}}. A report that shows only the production seed hides the instability that the campaign makes measurable.

### 4.2 Topological and predictive uncertainty are different axes

Changing the circuit does not always change the response inside the measured band. In the 11-seed `batterydev500` panel, the largest group is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100). The data often support several circuits whose parameters are each well determined. The predictive envelope adds a complementary question: when the Top-5 members disagree on held-out frequencies, the disagreement is reported; when they agree, the candidates are predictively equivalent over that band. Neither axis is a probability.

### 4.3 Parameter interpretation must be conditioned on the circuit

Identifiability depends on the circuit. A parameter can be stable inside one circuit and topology-dependent across the Top-5. The engine therefore reports per-model states and never averages parameters across circuits with different structures. The local covariance warning is a screen, not a structural-identifiability test. It is sensitive to bootstrap instability and over-flags relative to profile likelihood.

### 4.4 What the external controls establish, and what they do not

The equation and same-topology controls establish that the fitting implementation agrees with independent tools. They do not establish that the ranking is better. Under the harmonised minimum-RMSE rule, the tools rank the same candidates differently, and the rule itself favours larger circuits. Under the native workflows, candidate generation and ranking differ, and the equal-CPU subset shows that cold-start workflows have a different cost profile. The correct conclusion is narrower than a leaderboard: fitting can agree while selection differs.

### 4.5 Limitations

The framework does not search all possible circuits, and it does not identify a unique physical mechanism. The labelled denominators are small (10 and 6 spectra for the set-B and final-test Top-k endpoints), so Top-1, Top-3 and Top-5 are secondary. No expert panel, dummy-cell study or multi-institutional validation was performed, and no independent third-party reproduction has been done. Calibrated probabilistic intervals, a universal abstention threshold and a calibrated topology probability were not supported. AutoEIS cannot express the W, Wo, Ws and Gerischer families, so those families are unsupported by it, not failed. The full-sample equal-CPU extension was not run. The confirmation sets and the final test were opened while the engine was developed, so the reported values are re-evaluations, not prospective tests. The equal-CPU comparison depends on the speed of the machine, because the cap is in CPU seconds. The harmonised ranking rule (minimum RMSE) is a protocol choice that favours larger circuits. Its AICc reanalysis is post hoc and not a registered endpoint.

### 4.6 A practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the Top-5 set; multiseed stability; prediction disagreement on held-out frequencies; a topology-conditioned identifiability state for each parameter; a reason code; and the library and configuration. The report should also say which parts of the evidence are labels, which are response comparisons and which are certified reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

Automated equivalent-circuit analysis should not present a single circuit as if it were a unique physical mechanism. The evidence here shows that topological stability, predictive disagreement and parameter identifiability are separate axes. When the data support several circuits, a multimodel report is the defensible output. The pipeline reaches high coverage on a frozen confirmation set and a sealed final test, and the negative decisions stay visible. The contribution is a contract, not a leaderboard: a declared library, certified fits, a canonical Top-5, a train-only predictive envelope and topology-conditioned parameter diagnostics.

The limits are part of the result. A universal selector, calibrated probabilistic intervals, a universal abstention rule and a calibrated topology probability were not supported. Future work should test the report on an independent multi-institutional corpus and with an expert panel. Until then, the framework should be read as an auditable uncertainty report, not as a replacement for physical interpretation.

---

## Data and code availability

The engine, schemas, paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, registry and reproduction capsule are in the repository:

`https://github.com/jigonzalez930209/eis-infer`

The repository is private during review and becomes public with the library release. Reviewers can request access. The per-spectrum campaign reports are not committed: they are large, and they are regenerated from the exact inputs in `datasets/` with the frozen engine. The smoke capsule runs the engine on three small spectra and verifies the twelve report artefacts and `report.json`. The dataset sources and licences are listed in `datasets/README.md` and in the reference list. The full source catalogue (45 adapters, 48 banks, 142 691 spectra) is described in `docs/DATA.md`. Not every catalogued source enters every campaign.

The complete corpus is published as a single normalised Zenodo dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The record contains one checksum file, the format guide, the provenance table and the licence notes. The raw source archives are not redistributed. The manuscript's exact evaluated subset remains the `datasets/` tree.

---

## Supporting information

The Supporting Information contains the detailed confirmation history, per-bank tables, the full identifiability counts, the DRT methods and selectors, the external-tool logs, the optimiser grid, the equations with their code anchors, and the twelve long-form tables. The main text keeps six tables and nine figures. The supplement keeps the audit detail.

[[REFERENCES]]
