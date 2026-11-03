# Topological instability, predictive disagreement and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra is usually reported as one fitted circuit. We show that, even with intensive fitting, this answer often depends on the search, the candidate library and the topology, and we propose an auditable multimodel report instead. For each spectrum the report gives the five best-ranked circuits (Top-5), their stability across random starts (seeds), their disagreement on held-out frequencies and a diagnostic identifiability state for every parameter, with a reason code for every abstention.

Fitting agrees with independent implementations of the same circuits; selection does not stabilise. In 100 battery spectra fitted with 20 seeds, the top-ranked circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra and the five-model set for only {{R-STAB-20-RAW-TOP5}}, and stable selections often had non-identifiable parameters. On two frozen re-evaluation sets the workflow answered {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} spectra. A prospective sealed test on 23 banks never used in development answered {{R-PROSP-COVERAGE}}, falsifying the transfer of the coverage threshold; most failures were classified as inconsistent data or circuits outside the library rather than forced selections. A single circuit and parameter vector is therefore not an auditable inference.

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

### 1.3 What existing tools do, and what is missing

Existing tools fit circuits well and, in some cases, generate candidate circuits automatically. `impedance.py` implements the complex nonlinear least-squares (CNLS) fit [@murbach2020]. `pyimpspec` provides fitting, circuit utilities and an independent implementation of the standard elements [@yrjana2022pyimpspec]. AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. In this work these tools are controls, not a leaderboard.

What is missing is an integrated decision contract: the candidate space, the ranking rule, the abstention rule, the identifiability condition and the reference comparison should be reported as separate, recomputable objects. One pitfall deserves emphasis. A predictive split removes points on purpose, and a quality-control rule that does not know this can reject a valid measurement. This work keeps the two apart.

### 1.4 Thesis and contributions

The thesis of this paper is that automated equivalent-circuit selection should be reported as a multimodel inference conditioned on the library, the optimisation and the measured band, not as the identification of one mechanism. The individual tools are established; the contribution is how they are combined and reported (Table 1), and the evidence that the combination is needed:

1. **Fitting and selection are tested separately.** Independent implementations agree on the fits (Section 3.1); the selection is then shown to depend on the seed, the library and the ranking rule (Sections 3.3 and 3.6).
2. **Instability is classified, not averaged.** Every change of answer between seeds is assigned a cause, so instability is reported as a mechanism (Section 3.3).
3. **Prediction is compared on held-out frequencies.** The Top-5 circuits are compared where they were not fitted; the result is a disagreement, not a calibrated interval (Section 3.4).
4. **Parameters are read inside their circuit.** Within-model identifiability and cross-model interpretation are reported apart (Section 3.5).
5. **Abstentions carry reasons, and transfer is tested prospectively.** A sealed test on unused banks measures where the coverage claim stops (Section 3.9).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per seed and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | AICc under a stated error model; the AICc support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a prospective test of coverage |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism.

### 1.5 How to read this paper

Figure 1A shows the three data scopes of the pipeline: the measurement, the training subset used for modelling, and the test subset used only for evaluation. Figure 1B shows how the report reaches its verdict. Four terms recur throughout:

- **Seed:** one run of the optimiser from a different random set of starting points. Two seeds on the same spectrum can disagree.
- **Top-1 and Top-5:** the best-ranked circuit, and the five best-ranked circuits, after certification and removal of duplicates.
- **Certified:** a fit that passes explicit numerical acceptance conditions (Section 2.4); an internal check, not a physical validation.
- **Decision state:** the one-word verdict the report gives for a spectrum (Table 3 lists them: nine validity states and three consensus states).

[[FIG01]]

---

## 2. Methods

**Software.** Every result in this paper comes from one build of the engine, the version released with the paper (Data and code availability).

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Development banks were used to build and check the method. The internal held-out front was never used to select candidates or thresholds. External unlabelled banks have no circuit truth and are used only for coverage. `frozen500` is synthetic and carries the generating circuit. Four frozen re-evaluation sets were kept apart from method development but opened during it, and a prospective set was drawn from banks that no partition used (Section 2.9). The spectra of the first of them also serve the descriptive identifiability campaign (Section 3.5).

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 962 reports (2 450 real + 512 synthetic) | method development | fitting, ranking, QC, stability |
| internal held-out | 80 | leave-family-out front | prediction and CPR |
| external unlabelled | 629 | no circuit truth | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| first re-evaluation set | 150 | frozen, opened in development | identifiability campaign; Supporting Information |
| re-evaluation set A | 150 | frozen, opened in development | Supporting Information |
| re-evaluation set B | 150 | frozen, opened in development | coverage and prediction |
| re-evaluation set C | 100 | frozen, opened in development | coverage and prediction |
| prospective sealed test | 100 | 23 banks never used; committed before the run | prospective coverage and prediction |

Fourteen bank spectra (seven development, seven external) have no stored run configuration and are not analysed; the development and external counts exclude them.

Measurement quality is assessed before the split, on the full spectrum, and is kept separate from the sufficiency of the training subset. A quality rule applied after the split would see the deliberately removed frequencies as acquisition gaps and would reject valid measurements as `data_invalid`.

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes (always including the Randles circuit with a Warburg and with a Gerischer element) and a structural enumeration. An optional machine-learning proposal can add candidates but never remove them. The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum (points, span, density, duplicates, acquisition gaps, outliers, noise, continuity, drift, saturation and sign mix) as a descriptive penalty score, not a probability. A spectrum below the usability threshold is `DataInvalid` before any fit. The Lin-KK test [@boukamp1995; @schonleber2014] is evaluated on the modelling subset (the training indices of the split), and its failure also yields `DataInvalid`; the state therefore covers a full-spectrum and a modelling-subset criterion. Repeating Lin-KK on the full spectra changes no state in the re-evaluation sets and adds four `DataInvalid` spectra to the prospective test (Supporting Information, S17).

Training sufficiency is computed after the deterministic split, on the training indices only. A subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. Fewer than four training points per fitted parameter is only a warning, because parameter reliability is the job of the identifiability layer.

### 2.4 Fitting, certification and ranking

Each candidate is fitted by Levenberg–Marquardt multistart (1,024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is an internal acceptance check against these explicit conditions, not a physical validation; the 0.1 limit is a permissive absolute gate, and the results that depend on it are reported over a range of limits (Supporting Information, S7). A stalled run is uncertified, not failed.

Candidates are ranked by the corrected Akaike information criterion with two real observations per frequency [@akaike1974; @hurvich1989; @burnham2002]:

$$
AIC_c = n \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N .
\tag{2}
$$

The **raw Top-5** is the AICc order after certification and removal of duplicates. The production parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop: a model with fewer diffusion elements is promoted only when it reproduces the larger model within twice that model's relative RMSE at every frequency. The **production Top-5** applies this window and is reported beside the raw one. The AICc support set (certified candidates within ΔAICc 8 of the best) is descriptive and assigns no probability.

Two steps refine the pool after the library is fitted (Supporting Information, S20). A **neighbourhood search** fits the circuits one edit away from the best models (swapping related elements, removing an element or an arc, or adding a series inductance or a Warburg tail) and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$: every model is refitted from the embedding of its best submodel, so a violation, which proves a missed optimum, is repaired or reported.

### 2.5 What the ranking assumes

With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model: at each frequency the real and imaginary residuals are independent, zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Profiling out that scale gives the $n \ln(RSS/n)$ term of equation (2), with $n = 2N$ real observations. Three assumptions are therefore built into every ΔAICc: proportional noise, independence between the real and imaginary parts, and independence across frequencies. Measured spectra violate the last one when drift or correlated noise is present, which inflates the effective sample size and makes AICc favour larger circuits. The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to the error model is measured directly: changing to unit weighting changes the Top-1 for 17 of 30 spectra (Supporting Information, S10), and ranking the same fits by minimum RMSE instead of AICc changes the truth rate from 34 to 115 of 147 (Section 3.6).

### 2.6 Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1,024 starts and its own random stream, aggregated by canonical topology. Every change of answer between two seeds is classified as an **AICc-order change** (the same candidates, reordered), a **candidate-set change** or an alias. Top-5 agreement is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (Supporting Information, S18). These are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band; prediction on the band tails and extrapolation beyond the band are reported separately. The pipeline fits and selects on the training indices and evaluates on the held-out ones. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. It is a spread, not a calibrated interval.

Parameters are diagnosed on two separate layers. Within one circuit, practical identifiability is screened by the weighted Jacobian rank, the relative covariance, the profile likelihood and the bootstrap [@raue2009; @efron1979], giving `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, `topology_dependent` flags a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. That is an interpretational flag, not an identifiability state: the positional name is a label, so two such parameters may not describe the same electrochemical process, and the flag is conservative. Both layers are diagnostic screening states; they are not calibrated against a ground truth of identifiability (Supporting Information, S8). Parameters are never averaged across circuits.

### 2.7 Reference circuit and the certified positive relation

The reference circuit is fitted with the same protocol but outside the ranking, so it audits the answer without changing it. A reference is certified when its fit converged, carries a finite ΔAICc and relative RMSE, and has a positive parameter count. A dominance claim is certified only when both sides are certified, the selected relative RMSE is inside the acceptance band, and the selected AICc is at least eight units better than the reference.

The **certified positive relation (CPR)** is the number of answered spectra whose reference is the selection (identical, canonically equivalent, indistinguishable, or certified-dominated by the selection), divided by the answered spectra that have a reference. The historical rule, which omits the certification filter, is reported only as a sensitivity analysis. An abstention never enters the numerator. In this paper the CPR is a secondary reference diagnostic; the main evidence is stability, prediction and identifiability.

### 2.8 External comparison tracks

Five tracks separate different questions: equation equivalence (the same element equations evaluated by an independent implementation), same-topology fitting (the same circuit and data), harmonised ranking (the same candidates and starting point, ranked by the minimum relative RMSE), native workflow (each tool's own candidates and rule within declared budgets) and the budget curve of the external tool. Unsupported model families are reported apart from failed runs, and no track is a leaderboard.

### 2.9 Re-evaluation sets and the prospective test

Four sets were frozen before the final engine existed: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their GO gates are fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most 1.5 times the design median ($8.9 \times 10^{-3}$), and a reason code on at least 99 % of the answers. All four were opened while the engine was developed, earlier configurations failed the gates on the first set and on set A, and 23 of their spectra (1, 6, 9 and 7 in the first set and in sets A, B and C) belong to the 172 real spectra used to tune the final engine. They are therefore called re-evaluation sets: their values describe the final engine on development-exposed data and are reported with and without those 23 spectra (Supporting Information, S17). Sets B and C are the reported endpoints.

The prospective sealed test is the only prospective evaluation. Its 100 spectra were drawn with a fixed pseudorandom seed (the integer 20261104, not a date) from the 23 measured banks of the public corpus [@gonzalez2026corpus] that no partition of this work used, in proportion to the square root of the bank size and with at least two spectra per bank; banks that share a source with a used bank were excluded. The sample, the SHA-256 of every spectrum and of the engine binary, and the gates were committed to the public repository on 3 November 2026, before the engine was run on them, and the set was opened once with the configuration of the re-evaluation sets. These banks carry no circuit labels, so only coverage, held-out error and reason codes are evaluated.

### 2.10 Report status and decision states

Every report carries two verdicts. The graduated **status** is operational: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (the fit captures the spectrum but carries explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum is answered unless its status is `Rejected` or its training subset is structurally insufficient, and coverage counts answered spectra.

The **decision state** says why a single circuit can or cannot be trusted, on two independent axes (Figure 1B, Table 3). The validity axis applies to every run: eight checks run in a fixed order, the first that holds sets the state, and a spectrum that passes all eight is `Resolved`. The consensus axis needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. The engine's own aggregate rule also requires every model of the aggregated Top-5 to share one structural class, which no spectrum meets because competing circuits differ in structure by construction; the consensus axis uses the class of the modal circuit instead.

**Table 3. Decision states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | the full spectrum fails quality control, or the modelling subset fails the Lin-KK test |
| validity | 2 | `TrainSubsetInsufficient` | the training part of the split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, or the best fit is above the absolute limit |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the candidates disagree strongly on the held-out frequencies |
| validity | 6 | `ParametersNotIdentifiable` | the primary model has no identifiable parameter |
| validity | 7 | `TopologyDependent` | some Top-5 circuits identify their parameters and others do not |
| validity | 8 | `PredictivelyEquivalent` | the candidates compete for the top place but predict alike in the band |
| validity | – | `Resolved` | the spectrum passes all eight checks |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

The first seven validity states are reasons not to trust a single circuit. A single-seed run has no consensus state.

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
| Re-evaluation set B coverage | {{R-CORR2-COVERAGE}} |
| Re-evaluation set B median RMSE | {{R-CORR2-RMSE}} |
| Re-evaluation set C coverage | {{R-FINAL-COVERAGE}} |
| Re-evaluation set C median RMSE | {{R-FINAL-RMSE}} |
| Prospective sealed test coverage | {{R-PROSP-COVERAGE}} |
| Prospective sealed test median RMSE | {{R-PROSP-RMSE}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Parameter states (within-model stable / topology-dependent / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| DRT Top-5 truth, with / without | {{R-DRT-TOP5-DEFAULT}} / {{R-DRT-TOP5-NODRT}} |
| DRT Top-1 truth, with / without | {{R-DRT-TOP1-DEFAULT}} / {{R-DRT-TOP1-NODRT}} |

### 3.1 Controls: the fitting code agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation. Across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz), the maximum relative complex error is at most {{R-EQ-MAX}} for all eight elements, against a tolerance of $10^{-6}$ (Table 5).

The same-topology fitting control is also consistent. `pyimpspec` answers {{R-PYIMPSPEC-COVERAGE}} synthetic spectra, with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, a median relative RSS of {{R-PYIMPSPEC-RSS}} and a median parameter recovery of {{R-PYIMPSPEC-PARAM}}. `impedance.py` answers 48/48 spectra with a median relative RSS of {{R-IMP-RSS-OURS}}, the same value as the EIS-Infer engine. AutoEIS answers 21/21 same-topology spectra with a median relative RMSE of {{R-AUTOEIS-SAME-RMSE}}, against {{R-AUTOEIS-SAME-ORACLE}} for the EIS-Infer oracle (the generating circuit fitted by the engine).

These controls support the fitting implementation. They do not support any claim about ranking.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one real spectrum from the development bank `galeotti-lipo`, `LiPO_1-c045-s019` (a lithium-polymer cell; measured band 0.199–4 998 Hz; 45 points). It is the first spectrum, by identifier, of a measured development bank in the identifiability campaign whose primary model has both within-model-stable and topology-dependent parameters and whose Top-3 matches its stored report (Supporting Information, S14). Panels A and B show the Nyquist and Bode plots, with the measured points and the fits of the three best circuits, `L0-R0-p(R1,CPE1)-p(R2,C1)-Wo1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`. Inside the measured band the three curves overlap within the noise (relative RMSE $8.64 \times 10^{-4}$, $8.64 \times 10^{-4}$ and $1.53 \times 10^{-3}$). The first two are the same response: the second circuit's CPE2 fits with an exponent of 1, where a CPE is a capacitor. Panel C shows the extrapolation one decade beyond each edge of the band. The Warburg variant diverges from the two finite-diffusion circuits below the band, by up to 2.9 % in |Z| (relative to the mean of the three curves) at 0.02 Hz. That out-of-band divergence is an extrapolation, distinct from the held-out prediction of equation (3), which is evaluated inside the band. Panel D lists the parameters of the primary model with their states from the identifiability campaign. Five are `within_model_stable` (L0, R0, R1, CPE1.n and C1). Two are `topology_dependent` (CPE1.Q and R2): their intervals change with the Top-5 circuit they are read from. Both parameters of the finite Warburg element are `not_identifiable`. The spectrum is reported as `Qualified`, with one warning: the AICc winner has non-identifiable parameters, so its topology is kept and its parameter values are flagged as unreliable.

[[FIGCASE]]

### 3.3 Stability across seeds

The critical campaign fits 100 spectra from two battery sources (`lg3500-cathode-eis`, 72 spectra, and `zenodo-21700-eis`, 28 spectra) with 20 seeds at 1,024 starts each. This is a two-source stress test, not a population estimate. The production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra. The raw Top-5 is the same for {{R-STAB-20-RAW-TOP5}} spectra, and the production Top-5 for {{R-STAB-20-PROD-TOP5}}. The median Jaccard overlap of the raw Top-5 sets is {{R-STAB-20-JACCARD-RAW}} (production {{R-STAB-20-JACCARD-PROD}}). The median seed entropy is {{R-STAB-20-ENTROPY}} nats, and the median modal frequency is {{R-STAB-20-MODAL}}. The top-ranked circuit is therefore far more reproducible than the five-model set.

Figure 3 summarises the multiseed stability of the 100 spectra.

A separate design sample of 300 spectra, 11 seeds and 15 banks gives {{R-DESIGN-300-CANONICAL}} canonical Top-1 stability and {{R-DESIGN-300-TOP5}} raw Top-5 stability, with median Jaccard {{R-DESIGN-300-JACCARD}}; a replication sample of 150 spectra gives {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}. The 11-seed `batterydev500` hard-case panel gives {{R-SEED-TOP1}} exact, {{R-SEED-CANONICAL}} canonical and {{R-SEED-CLASS}} class stability, with quadrants of {{R-QUADRANT-SS}}/{{R-QUADRANT-SU}}/{{R-QUADRANT-US}}/{{R-QUADRANT-UU}} (Supporting Information, Figure S1). The samples are reported separately and are not pooled.

The full-budget causal audit classifies all 19,000 seed pairs. {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} are candidate-set changes and {{R-CAUSE-AICC}} are AICc-order changes; the remaining 54 pairs differ only by an alias. AICc-order changes are rare because nested circuits are fitted consistently (Section 2.4): a supermodel never fits worse than its submodel, so near-equivalent candidates keep their order across seeds. The remaining instability is expressed mainly through seed-dependent candidate discovery, neighbours that one seed finds and another does not, rather than through the reordering of an unchanged candidate pool. It reflects both competition between circuits and the search that exposes them.

Reducing the budget does not remove it. 512 starts reproduce the 1,024-start top-1 on 88.5 % of the 1,000 spectrum–seed pairs, below the 95 % gate. The best post-hoc adaptive policy reaches 93.0 %, but at 0.98× the cost of the fixed budget. The 1,024-start budget is therefore kept.

[[FIG02]]

### 3.4 Which circuits stay in the Top-5, and how well do they predict?

The envelope campaign evaluates 1,800 train-only splits (300 design spectra × 6 splitting schemes) at 1,024 starts. For 1,759 of them (97.7 %) the Top-5 envelope is valid; the other 41 are abstentions and are excluded from the envelope statistics. The valid envelope is present on 97.0 % of interleaved splits, 96.7 % of random-log-frequency splits, 96.3 % of block splits, 99.0 % of leave-one-decade-out splits, and 98.7 % of both the high- and low-frequency tail splits. Median test relative RMSE is 6.61e-3 for interleaved, 4.34e-3 for random-log-frequency, 4.47e-3 for block, 6.14e-3 for leave-one-decade-out, 2.33e-2 for the high-frequency tail and 1.75e-2 for the low-frequency tail. The two extrapolation tails are the hardest cases, and they are reported separately.

Figure 4 relates the maximum spread of the Top-5 to the held-out error. Disagreement is informative, but it is not an error bar. Some splits with a small spread still have a large held-out error, and some with a large spread predict the measured band equally well. When the alternatives disagree, the honest output is the model set, because a forced top-1 would hide the disagreement.

[[FIG04]]

### 3.5 Parameter interpretation depends on the circuit

The per-model campaign covers the 150 spectra of the first re-evaluation set, each fitted with five models: {{R-IDENT-MODELS}} models in total, with {{R-IDENT-PARAMS}} parameters. Each fit used 128 starts, 20 bootstrap resamples and 11 profile points. Each parameter received one diagnostic state: {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-TOPOLOGY}} (35 %) carry the cross-model topology-dependent flag, {{R-IDENT-BOUND}} (5 %) are bound-limited and {{R-IDENT-NONID}} (13 %) are not identifiable (Figure 5A). These are screening states: in a separate 100-spectrum pilot the local warning agreed with profile likelihood and bootstrap only weakly, on two and five positive cases (Supporting Information, S8). Bootstrap resamples converged in {{R-IDENT-BOOTSTRAP}} cases, and the profile likelihood is finite for {{R-IDENT-PROFILES}} parameters (Figure 5B). The Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one topology-dependent parameter.

A parameter that is stable inside one circuit can change sign or interval when a competing circuit is used. Reporting a single parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.6 External ranking and workflow comparison

Fitting agrees across tools (Section 3.1). Ranking does not, and the comparison must be read with care. Figure 6 and Table 5 give the results in three tracks.

On the **harmonised** candidate set (147 synthetic spectra, seven shared simple circuits), the two tools agree on the top-1 for {{R-HARMONIZED-147-TOP1}} spectra. The truth rate on this set depends on the selection rule more than on the tool, which the same stored fits show as a controlled ablation of the criterion (Figure 6C, Table 5). Ranked by the minimum relative RMSE, the registered rule of this track, the seven candidates give the generating circuit for {{R-HARMONIZED-147-ENGINE}} spectra, against {{R-HARMONIZED-147-AUTOEIS}} for AutoEIS: an unpenalised error always favours the larger circuit, and the two-arc `R0-p(R1,CPE1)-p(R2,CPE2)` wins on 66 spectra. Ranked by AICc (equation 2), the same fits give {{R-HARMONIZED-147-AICC}}. Opening the full candidate pool lowers this to 100 of 147, because candidates outside the shared seven win near-ties, and the diffusion-protected parsimony window raises it to {{R-NATIVE-147-ENGINE-TRUTH}}, the native-workflow result. On its native workflow AutoEIS recovers {{R-NATIVE-147-AUTOEIS-TRUTH}}. The minimum-RMSE row remains the registered endpoint of the track; the AICc rows are a post-hoc ablation on the same fits (Supporting Information, S12).

[[FIG06]]

### 3.7 DRT improves candidate coverage but is not mechanistic evidence

Removing the DRT candidates from the pipeline (304 synthetic `frozen500` spectra, 128 starts) lowers the share of spectra whose generating circuit is the top model from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}}, and the Top-5 truth from {{R-DRT-TOP5-DEFAULT}} to {{R-DRT-TOP5-NODRT}}, for a 7.8 % increase in median run time (Supporting Information, Figure S2). DRT is therefore useful for generating candidates; its peaks are not interpreted as physical mechanisms, and no alternative DRT solver was promoted.

### 3.8 Certified-reference analysis

The certified positive relation (CPR) is a secondary reference diagnostic. On development material it is {{R-DEV-CPR}}. On the held-out front it is {{R-HELD-CPR}}, with {{R-HELD-INCONCLUSIVE}} comparisons inconclusive because the reference fit is not certified. The historical rule would report {{R-HELD-HISTORICAL}}. The two numbers differ because the historical rule counts identity, indistinguishability and dominance without a certification filter. The certified rate counts identity, indistinguishability and certified dominance. Only the dominance clause requires both fits to be certified. The held-out result therefore says that most reference fits cannot support a dominance claim. It does not say that the framework fails to fit.

Some `batterydev-all` labels are themselves degenerate. 68 % of the three-arc `RCPE-RCPE-RCPE` spectra and 61 % of the four-arc `RCPE-RCPE-RCPE-RCPE` spectra carry a second time block below 10 % of the largest resistance. The strict exact and canonical rates are therefore conservative lower bounds on topological agreement, not evidence of complete failure.

### 3.9 Re-evaluation sets and the prospective test

Re-evaluation set B answered {{R-CORR2-COVERAGE}} of its spectra, with a median held-out relative RMSE of {{R-CORR2-RMSE}}, {{R-CORR2-TOP5}} Top-5 truth, {{R-CORR2-TOP1}} Top-1 truth and an MRR of {{R-CORR2-MRR}}; {{R-CORR2-TRAIN}} spectra were structurally insufficient. Set C answered {{R-FINAL-COVERAGE}}, with a median RMSE of {{R-FINAL-RMSE}}, {{R-FINAL-TOP5}} Top-5 truth and {{R-FINAL-TRAIN}} structural insufficiencies. Without the spectra used for tuning, set B answers 135 of 141 (95.7 %, median RMSE $5.32 \times 10^{-3}$) and set C 90 of 93 (96.8 %, $6.05 \times 10^{-3}$), so both still pass their gates. No spectrum in either set is `DataInvalid`.

The prospective sealed test answered {{R-PROSP-COVERAGE}} of its spectra, with a median held-out relative RMSE of {{R-PROSP-RMSE}} and a reason code on every answer. It fails the coverage gate and, narrowly, the error gate. With Lin-KK evaluated on the full spectra instead of the modelling subsets, one more answered spectrum becomes `DataInvalid` and coverage is 69 of 100. Of the 30 abstentions, 14 are `DataInvalid` (13 spectra fail the Lin-KK test), 13 are `LibraryInsufficient` (no library circuit fits within the absolute limit, including 7 of the 8 NASA battery spectra) and 3 are `TrainSubsetInsufficient` (tissue sweeps of nine frequencies). Where it answered, the held-out error was low on battery and neural-electrode banks and high on coatings and sensors. Three conclusions follow, and they are not equivalent. The test falsifies the transfer of the coverage and error thresholds, which were set on battery, corrosion and synthetic data, to new measurement domains. Most of the failures were assigned a diagnostic category instead of a forced selection. Whether those categories are useful to an analyst is not validated here.

Coverage counts answered spectra, not stable selections. In set B the six unanswered spectra are five `TrainSubsetInsufficient` spectra and one `LibraryInsufficient` spectrum whose status is `Rejected`; the other `LibraryInsufficient` spectrum was answered as `Qualified`. In set C the four unanswered spectra are all `TrainSubsetInsufficient`. The most frequent validity states in both sets are `PredictionUnstable`, `TopologyDependent` and `ParametersNotIdentifiable`; the full distributions are in the Supporting Information (S17).

**Consensus across seeds.** In the 20-seed critical sample the two axes answer different questions. On the validity axis no spectrum is `Resolved`, a result in its own right: on this battery sample every primary model either lacks an identifiable parameter or disagrees with a competitor on its parameters: 61 of 100 stop at `ParametersNotIdentifiable` and 39 at `TopologyDependent`. On the consensus axis {{R-CONSENSUS-STABLE}} spectra are `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`; 73 have a modal Top-1 frequency of at least 0.80, but 30 of them change their Top-5 set across seeds. A stable selection is therefore not an identifiable one: 31 of the stable selections have a primary model without identifiable parameters, and 12 are topology-dependent (Supporting Information, S17 and Figure S1).

Figure 7 shows the coverage and the held-out error of the four re-evaluation sets and the prospective test against their gates.

[[FIG08]]

### 3.10 Negative decisions

The Supporting Information (S19) lists what was tested and not adopted. Calibrated probabilistic intervals were not adopted, because no level stayed within the ±5-point band on both split schemes. A universal abstention threshold was not adopted, because cross-bank transfer failed. A calibrated topology probability was not adopted, because the 192-spectrum audit gave an expected calibration error of 0.055–0.078, above the 0.05 gate. Adaptive start budgets, alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not promoted. Universal superiority over external tools is not supported by the evidence. The summaries of each are in the Supporting Information (S19).

**Table 5. External comparison by track.**

| track | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonised ranking (minimum-RMSE rule) | AutoEIS 0.0.44 | 147 | top-1 agreement {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| harmonised ranking (AICc rule, same fits) | EIS-Infer only | 147 | truth {{R-HARMONIZED-147-AICC}} |
| native workflow | AutoEIS 0.0.44 | 147 | answered {{R-NATIVE-147-ENGINE}} vs {{R-NATIVE-147-AUTOEIS}}; truth {{R-NATIVE-147-ENGINE-TRUTH}} vs {{R-NATIVE-147-AUTOEIS-TRUTH}} |
| equal-CPU subset | AutoEIS 0.0.44 | 14 | answered {{R-EQUALCPU-14-ENGINE}} vs {{R-EQUALCPU-14-AUTOEIS}} at 60 CPU-s |


---

## 4. Discussion

### 4.1 Reproducibility is not uniqueness

The same binary and seed reproduce a decision trace, but the selected circuit changes across seeds. Exact reproducibility is therefore not the same as inferential robustness. The dominant source of instability is competition between circuits. A different starting point lands in a different basin, the AICc order changes among near-equivalent candidates, or the candidate set itself changes. More starts reduce this competition but do not remove it. In the 100 × 20 stress test, the production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, and the raw Top-5 for {{R-STAB-20-RAW-TOP5}}. A report that shows only the production seed hides the instability that the campaign makes measurable.

### 4.2 Topological instability and predictive disagreement are different axes

Changing the circuit does not always change the response inside the measured band. In the 11-seed `batterydev500` panel, the largest group is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100). The data often support several circuits whose parameters are each well determined. The predictive envelope adds a complementary question: when the Top-5 members disagree on held-out frequencies, the disagreement is reported; when they agree, the candidates are predictively equivalent over that band. Neither axis is a probability.

### 4.3 Parameter interpretation must be conditioned on the circuit

Identifiability depends on the circuit. A parameter can be well determined inside one circuit while its counterpart in a competing circuit takes a different value, and the positional match itself may not correspond to the same process. The engine therefore reports per-model states and never averages parameters across circuits with different structures. The local covariance warning is a screen, not a structural-identifiability test. It is sensitive to bootstrap instability and over-flags relative to profile likelihood.

### 4.4 What the external controls establish, and what they do not

The equation and same-topology controls establish that the fitting implementation agrees with independent tools. They do not establish that the ranking is better. Under the harmonised minimum-RMSE rule, the tools rank the same candidates differently, and the rule itself favours larger circuits. Under the native workflows, candidate generation and ranking differ, and the equal-CPU subset shows that cold-start workflows have a different cost profile. The correct conclusion is narrower than a leaderboard: fitting can agree while selection differs.

### 4.5 Limitations

The framework does not search all possible circuits, and it does not identify a unique physical mechanism. The labelled denominators are small (10 and 6 spectra for the set-B and set-C Top-k endpoints), so Top-1, Top-3 and Top-5 are secondary. No expert panel, dummy-cell study or multi-institutional validation was performed, and no independent third-party reproduction has been done. Calibrated probabilistic intervals, a universal abstention threshold and a calibrated topology probability were not supported. AutoEIS cannot express the W, Wo, Ws and Gerischer families, so those families are unsupported by it, not failed. The full-sample equal-CPU extension was not run. The re-evaluation sets were opened while the engine was developed, and the prospective test on unused banks did not meet its coverage and error gates (Section 3.9): the coverage of sets B and C does not transfer to new measurement domains. The parameter states are diagnostic screens that are not calibrated against a ground truth of identifiability. The ranking assumes a proportional, independent error model (Section 2.5) that drift and correlated noise violate. The work validates computational inference, not electrochemical mechanism; no dummy cell of known topology was measured. The equal-CPU comparison depends on the speed of the machine, because the cap is in CPU seconds. The harmonised ranking rule (minimum RMSE) is a protocol choice that favours larger circuits. Its AICc reanalysis is post hoc and not a registered endpoint.

### 4.6 A practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the Top-5 set; multiseed stability; prediction disagreement on held-out frequencies; a topology-conditioned identifiability state for each parameter; a reason code; and the library and configuration. The report should also say which parts of the evidence are labels, which are response comparisons and which are reference comparisons that pass the acceptance checks. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

Even with intensive fitting, canonicalisation, AICc ranking, DRT-derived candidates, a neighbourhood search and more than a thousand starts per seed, the selection of an equivalent circuit often depends on the search, the library and the topology. The selected circuit is far more reproducible than the five-model set, a stable selection can still have parameters that the data do not determine, and the coverage reached on development-exposed data did not transfer to a prospective test on new measurement domains. A single circuit with a single parameter vector is therefore not an auditable inference.

The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The limits are part of that report. Calibrated intervals, a universal abstention rule and a calibrated topology probability were not supported, and the diagnostic states still need validation against measurements of known mechanism, such as dummy cells, and an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the confirmation sets with and without the tuning spectra, the prospective test, the equations with their code anchors and the negative decisions.

[[REFERENCES]]
