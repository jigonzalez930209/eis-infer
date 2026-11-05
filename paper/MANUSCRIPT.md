# Topological instability, predictive disagreement and parameter identifiability in automated equivalent-circuit analysis of impedance spectra

**José Iván González**

*Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra is usually reported as one fitted circuit. We show that, in one automated engine, this answer often depends on the search, the candidate library and the ranking rule, and we propose an auditable multimodel report instead. For each spectrum the report gives the five best-ranked circuits (Top-5), their stability across random starts (seeds), their disagreement on held-out frequencies and a diagnostic identifiability state for every parameter, with a reason code for every abstention.

Fitting agrees with independent implementations; selection does not stabilise. In 100 battery spectra fitted with 20 seeds, the top-ranked circuit was the same in every seed for {{R-STAB-20-TOP1}} spectra and the five-model set for {{R-STAB-20-RAW-TOP5}}; almost every change came from candidate discovery, so the instability belongs to the search as much as to the data. Stable selections often had non-identifiable parameters. Two re-evaluation sets, used to choose the final configuration, were answered at {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}}. A prospective sealed test of 100 spectra from 19 unpartitioned banks answered {{R-PROSP2-COVERAGE}}, falsifying the transfer of the coverage threshold; most failures were reasoned abstentions, not forced selections. A single circuit and parameter vector is therefore not an auditable inference.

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

The thesis of this paper is that automated equivalent-circuit selection should be reported as a multimodel inference conditioned on the library, the optimisation and the measured band, not as the identification of one mechanism. The individual tools are established; the contribution is how they are combined and reported (Table 1), and the evidence that the combination is needed:

1. **Fitting and selection are tested separately.** Independent implementations agree on the fits (Section 3.1); the selection is then shown to depend on the seed, the library and the ranking rule (Sections 3.3 and 3.4).
2. **Instability is classified, not averaged.** Every change of answer between seeds is assigned a cause, so instability is reported as a mechanism (Section 3.3).
3. **Prediction is compared on held-out frequencies.** The Top-5 circuits are compared where they were not fitted; the result is a disagreement, not a calibrated interval (Section 3.5).
4. **Parameters are read inside their circuit.** Within-model identifiability and cross-model interpretation are reported apart (Sections 3.6 and 3.7).
5. **Abstentions carry reasons, and transfer is tested prospectively.** A sealed test on banks outside every partition measures where the coverage claim stops (Section 3.8).

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1,024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | AICc under a stated error model; the AICc support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a prospective test of coverage |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior. The reference circuit is fitted outside the ranking. The labels in the public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism. The instability is measured with one engine; whether other automated tools show the same instability across seeds has not been tested.

### 1.5 Terms used throughout

A **seed** is one run of the optimiser from a different random set of starting points. The **Top-1** and **Top-5** are the best-ranked circuit and the five best-ranked circuits after duplicates are removed. A **certified** fit passes explicit numerical acceptance conditions (Section 2.4); it is an internal check, not a physical validation. The **decision state** is the one-word verdict for a spectrum (Table 3). Figure 1A shows the data scopes of the pipeline and Figure 1B the decision states.

[[FIG01]]

---

## 2. Methods

**Software.** The results come from the final build of the engine, the version released with the paper (repository commit `64f47e0`, binary SHA-256 `24fb7709…`; Data and code availability), with four stated exceptions: Figure 2 and the harmonised ranking track (Section 3.4) come from the stored reports of the preceding build (3 November 2026); the equation-equivalence and same-topology controls with `pyimpspec` and `impedance.py` come from the first release, because they evaluate fixed circuits; the negative decisions (Supporting Information, S19) and the first prospective sample (Section 2.8) were run on earlier builds. The binary hash identifies the build; two evidence files also carry the engine commit of the earlier evaluation harness (`528d583`), which is not the commit of the final build. Later commits only expose settings as command-line options with unchanged defaults.

### 2.1 Data partitions and governance

The evaluation uses several partitions and never pools them into one headline number (Table 2). Development banks were used to build and check the method. The internal held-out front is a leave-family-out bank that is not fitted during development, but its results were consulted while candidate generation and the decision cascade were developed (Section 2.8), so it is development-exposed. External unlabelled banks have no circuit truth; 32 of their spectra belong to the spectra used to tune the final engine. `frozen500` is synthetic and carries the generating circuit.

Two further banks are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 311 of the 499 answered development spectra and 60 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. Results on these banks are results on synthetic data, and on a spectrum without noise the AICc ranking is set by the numerical precision of the fit rather than by its error model (Section 2.5). Table 2 therefore separates measured, synthetic and noise-free spectra.

Four frozen re-evaluation sets were kept apart from method development but opened during it, and a prospective set was drawn from banks that no partition used (Section 2.8). The spectra of the first of them also serve the descriptive identifiability campaign (Section 3.6).

Binomial proportions are reported with their counts. The registry stores a Wilson 95 % score interval for every rate [@wilson1927].

**Table 2. Data partitions and roles.**

| partition | spectra | role | used for |
| --- | ---: | --- | --- |
| development | 2 969 reports: 1 653 measured, 812 synthetic with noise (512 `frozen500`, 300 corrosion), 504 BatteryDEV without measurement noise | method development | fitting, ranking, QC, stability |
| internal held-out | 80 (BatteryDEV, without measurement noise) | leave-family-out front, development-exposed | prediction and reference agreement |
| external unlabelled | 636 measured | no circuit truth; 32 spectra in the tuning set | coverage and workflow |
| synthetic truth | 512 | exact generating circuit, subset of development | fitting and candidate controls |
| critical stability sample | 100 | two battery sources, 20 seeds | stress test (not a population estimate) |
| design / replication | 300 + 150 | 15 banks, 11 seeds | population stability |
| first re-evaluation set | 150 | frozen, opened in development | identifiability campaign; Supporting Information |
| re-evaluation set A | 150 | frozen, opened in development | Supporting Information |
| re-evaluation set B | 150 | frozen, opened in development | coverage and prediction |
| re-evaluation set C | 100 | frozen, opened in development | coverage and prediction |
| prospective sealed test | 100 | 19 banks outside every partition (an earlier sample informed the Lin-KK rule); pushed before the run | prospective coverage and prediction |

Every spectrum evaluated in this work, with its source, adapter and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The original datasets are cited in the reference list: BatteryDEV/AutoECM [@schaeffer2023], the corrosion bank [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt] and Wisconsin/Panasonic [@kollmeyer2018]. The EIS-GPT synthetic corpus is [@eisgpt2026]. The stability stress-test records are [@kuhn2025lg3500; @moertelmaier2025cells21700].

### 2.2 Impedance, circuits and candidates

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (Supporting Information, S18); a capacitive arc has $Z'' < 0$. The canonical signature removes differences in spelling and series-resistance aliases. The engine works from a declared library, which is a prior and not an exhaustive search. Five generalised distributed elements are implemented but opt-in, and every result here uses the classical set.

Candidates come from four sources: the distribution of relaxation times (DRT), heuristic families, literature shapes (always including a charge-transfer arc in series with a Warburg or a Gerischer element, `R0-p(R1,CPE1)-W1` and `R0-p(R1,CPE1)-G1`, and the two-arc circuit with a finite-length Warburg tail, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`) and a structural enumeration. When at least two of the lowest-frequency fifth of the points are inductive (above 1 % of the largest capacitive $|Z''|$), two adsorption-loop circuits are added. An optional machine-learning proposal can add candidates but never remove them. The DRT is computed by TR-NNLS with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019] and serves only as a source of candidates; its peaks are not read as mechanisms.

### 2.3 Measurement quality and training sufficiency

Measurement quality is computed on the full ingested spectrum before the split, so that deliberately held-out frequencies are not mistaken for acquisition gaps (points, span, density, duplicates, acquisition gaps, outliers, noise, continuity, drift, saturation and sign mix) as a descriptive penalty score, not a probability. A spectrum below the usability threshold is `DataInvalid` before any fit. The Lin-KK test [@boukamp1995; @schonleber2014] is also evaluated on the full ingested spectrum, and its failure yields `DataInvalid`. A Wald–Wolfowitz runs test on the signs of the Lin-KK residuals separates structure from noise: when the signs are consistent with random noise ($z > -1.96$), a residual above the pass limit gives a conditional pass instead of a failure, because it reflects the noise level rather than a Kramers–Kronig violation.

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

Two steps refine the pool after the library is fitted (Supporting Information, S20). A **neighbourhood search** fits the circuits one edit away from the best models (swapping related elements, removing an element or an arc, or adding a series inductance or a Warburg tail) and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2; neighbours and nesting refits are warm-started, with 256 random starts beside the warm start instead of 1,024. **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$: every model is refitted from the embedding of its best submodel, so a violation, which proves a missed optimum, is repaired or reported.

### 2.5 What the ranking assumes

With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model: at each frequency the real and imaginary residuals are independent, zero-mean Gaussian errors with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale. Profiling out that scale gives the $n \ln(RSS/n)$ term of equation (2), with $n = 2N$ real observations. Three assumptions are therefore built into every ΔAICc: proportional noise, independence between the real and imaginary parts, and independence across frequencies. Measured spectra violate the last one when drift or correlated noise is present, which inflates the effective sample size and makes AICc favour larger circuits. Spectra without noise violate the error model entirely: when the residual approaches the numerical precision of the fit, $\ln(RSS/n)$, and with it every ΔAICc, is set by how far the optimiser converged, not by the data, so rankings on the BatteryDEV banks are not evidence for the error model. The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to the error model is measured directly: changing to unit weighting changes the Top-1 for 17 of 30 spectra (Supporting Information, S10), and ranking the same fits by minimum RMSE instead of AICc changes the truth rate from 34 to 115 of 147 (Section 3.4).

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

### 2.8 Re-evaluation sets and the prospective test

Four sets were frozen before the final engine existed: a first set (150 spectra), set A (150), set B (150, disjoint from set A) and set C (100, disjoint from the other three). Their GO gates are fixed in the evaluation code: coverage of at least 90 %, a median held-out relative RMSE of at most $8.9 \times 10^{-3}$ (1.5 times the design median, $5.93 \times 10^{-3}$), and a reason code on at least 99 % of the answers. All four were opened while the engine was developed, earlier configurations failed the gates on the first set and on set A, and 23 of their spectra (1, 6, 9 and 7 in the first set and in sets A, B and C) belong to the 172 development spectra used to tune the final engine (108 of them synthetic or noise-free). Their exposure goes beyond those spectra. Two rules of the decision cascade were changed after their effect on these sets was seen: the prediction spread was normalised by $|Z|$ after it was found that the per-component ratio, which diverges where the imaginary part crosses zero, produced most of the `PredictionUnstable` states of the re-evaluation runs (137 of 141), and the topology-dependence check was restricted to the AICc support set. The final configuration was then chosen among four variants of the engine by comparing their states, coverage and stability on sets B and C, the internal held-out front, the critical stability sample and the synthetic banks (`paper/evidence/engine_comparison.json`). The chosen variant had the highest coverage on set B (145 of 150, against 141 and 144) and the most stable Top-1 on the critical sample (47 of 100, against 42 and 46), and it raised `Resolved` on the held-out front from 24 to 50 of 80. They are therefore called re-evaluation sets: their values are development estimates of the final engine, not confirmations. They are reported with and without the 23 tuning spectra (Supporting Information, S17), which removes the direct tuning exposure but not the selection of the configuration. Sets B and C are the reported endpoints.

The prospective sealed test is the only prospective evaluation. Its pool is the 23 banks of the public corpus [@gonzalez2026corpus] that no partition of this work used, all described as measurements by their sources (one of them, `cavallaro-pathogens`, turned out to contain model-generated curves; Section 3.8); banks that share a source with a used bank were excluded. A first sample of 100 spectra from this pool was frozen and opened once with an earlier build of the engine, so with the final engine it is a replay, not a prospective result (Supporting Information, S17). The prospective test proper draws 100 further spectra from the same pool without the spectra of the first sample, with a fixed pseudorandom seed (the integer 73421905, not a date), in proportion to the square root of the bank size and with at least two spectra per bank; four banks with fewer than two remaining spectra drop out, leaving 19. The sample, the SHA-256 of every spectrum and of the engine binary, and the gates of the re-evaluation sets were committed and pushed to the public repository on 5 November 2026 at 00:06 UTC (commit `76a954c`; the push is recorded in the repository's activity log), and the set was opened once, at 00:11 UTC, with the configuration of the re-evaluation sets. These banks carry no circuit labels, so only coverage, held-out error and reason codes are evaluated.

The pool is not untouched. After the first sample was opened, its Lin-KK failures were analysed on the full spectra, and the engine's Lin-KK was then changed to judge the full spectrum with a runs test (Section 2.3). That change produces 16 of the 28 abstentions of the prospective test. The second sample shares no spectrum with the first, but it shares its banks, so it tests transfer to spectra the engine has not seen, from banks that informed one of its rules.

### 2.9 Report status and decision states

Every report carries two verdicts. The graduated **status** is operational: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (the fit captures the spectrum but carries explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum is answered unless its status is `Rejected` or its training subset is structurally insufficient, and coverage counts answered spectra.

The **decision state** says why a single circuit can or cannot be trusted, on two independent axes (Figure 1B, Table 3). The validity axis applies to every run: eight checks run in a fixed order, the first that holds sets the state, and a spectrum that passes all eight is `Resolved`. The consensus axis needs several seeds and is evaluated separately. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. The engine's own aggregate rule also requires every model of the aggregated Top-5 to share one structural class, which no spectrum of the critical sample meets because competing circuits differ in structure by construction; the consensus axis uses the class of the modal circuit instead.

**Table 3. Decision states. The validity axis is checked in order; the consensus axis is evaluated separately across seeds.**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | the full spectrum fails quality control or the Lin-KK test |
| validity | 2 | `TrainSubsetInsufficient` | the training part of the split is too small or too sparse to fit |
| validity | 3 | `LibraryInsufficient` | no candidate is certified, or the best fit is above the absolute limit |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed or did not resolve (several seeds only) |
| validity | 5 | `PredictionUnstable` | the Top-5 spread on the held-out frequencies exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model is not identifiable |
| validity | 7 | `TopologyDependent` | among the circuits within ΔAICc 8 of the best, some identify their parameters and others do not |
| validity | 8 | `PredictivelyEquivalent` | the Top-5 spans several structural classes (or the modal Top-1 is below 80 %) and its held-out spread is within the limit |
| validity | – | `Resolved` | the spectrum passes all eight checks (the engine reports it under its consensus label) |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across the seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but the class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

The first seven validity states are reasons not to trust a single circuit. Because competing circuits nearly always differ in structural class, a split run that reaches the eighth check usually stops at `PredictivelyEquivalent`. The engine has no separate `Resolved` label: a run that passes all eight checks is reported with the engine's aggregate label (`StableSelection`, `AmbiguousSelection` or `NoConsensus`), which this paper calls `Resolved`. A single-seed run has no consensus state in the sense of the consensus axis.

---

## 3. Results

Table 4 gives the headline outcomes; the subsections follow the argument of the paper, from the fitting to the transfer of the coverage claim.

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
| Prospective sealed test, coverage / median held-out RMSE | {{R-PROSP2-COVERAGE}} / {{R-PROSP2-RMSE}} |

### 3.1 Fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the maximum relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$ (Table 5). With the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21. These controls support the fitting implementation; they say nothing about selection.

### 3.2 A real spectrum, read through the report

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_1-c045-s019`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (Supporting Information, S14); the report comes from the build that preceded the final one (Section 2). The three best circuits, `L0-R0-p(R1,CPE1)-p(R2,C1)-Wo1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $8.64 \times 10^{-4}$, $8.64 \times 10^{-4}$ and $1.53 \times 10^{-3}$); the first two are the same response, because CPE2 fits with an exponent of 1. Beyond the band, the Warburg variant departs from the finite-diffusion circuits by up to 2.9 % in |Z| at 0.02 Hz, an extrapolation that the in-band data cannot arbitrate. Of the primary model's parameters, five are within-model stable, two (CPE1.Q and R2) take different values in competing circuits, and both finite-Warburg parameters are not identifiable. The report is `Qualified`: the topology is kept and its parameter values are flagged.

[[FIGCASE]]

### 3.3 The selected circuit is not stable across seeds

The critical campaign fits 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) with 20 seeds of 1,024 starts per candidate, in quick mode (Section 2.6); it is a stress test, not a population estimate. The production Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the production Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats; Figure 3). On a design sample of 300 spectra from 15 banks with 11 seeds, the canonical Top-1 is stable for {{R-DESIGN-300-CANONICAL}} and the raw Top-5 for {{R-DESIGN-300-TOP5}}; a replication sample of 150 gives {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}. The samples are not pooled.

All 19,000 seed pairs of the critical campaign are classified by cause: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} change their candidate set and only {{R-CAUSE-AICC}} reorder an unchanged set, because nested circuits are fitted consistently (Section 2.4). The instability measured here is therefore mainly an instability of the search: with a fixed set of candidates, the AICc order changes in 0.4 % of the pairs, and almost every change comes from candidates, often neighbours, that one seed finds and another does not. It shows that one run of this engine does not see every competitive circuit, and it cannot by itself separate an intrinsic ambiguity of the data from an incomplete search; the reduced library budget of quick mode may contribute, and the campaign was not repeated in full mode. A smaller budget does not remove it: 512 starts reproduce the 1,024-start Top-1 on 87.7 % of 1,000 spectrum–seed pairs, and no adaptive policy saved cost at the 95 % agreement gate.

[[FIG02]]

### 3.4 The ranking rule changes the answer

On a harmonised set of 147 synthetic spectra and seven shared simple circuits, the selection rule matters more than the tool (Figure 4C, Table 5); these fits come from the build that preceded the final one. Under the registered rule, AutoEIS recovers the generating circuit more often than EIS-Infer. Ranked by minimum relative RMSE, the registered rule of this track, the seven candidates give the generating circuit for {{R-HARMONIZED-147-ENGINE}} spectra (AutoEIS {{R-HARMONIZED-147-AUTOEIS}}): an unpenalised error favours the larger circuit, and the two-arc `R0-p(R1,CPE1)-p(R2,CPE2)` wins on 66 spectra. Ranked by AICc, the same stored fits give {{R-HARMONIZED-147-AICC}}; opening the full candidate pool lowers this to 100 of 147, and the diffusion-protected parsimony window raises it to {{R-NATIVE-147-ENGINE-TRUTH}}. The minimum-RMSE row is the registered endpoint; the AICc rows are a post-hoc ablation on the same fits. Together with the weighting test (Section 2.5), it shows that a reported circuit is conditional on the ranking rule and the error model.

[[FIG06]]

### 3.5 Competing circuits can predict alike or differently

On 1,800 train-only splits of the design sample (300 spectra × 6 schemes, 1,024 starts), 1,779 runs answered and 21 abstained; the Top-5 disagreement on held-out frequencies is defined for 1,763 of the answered runs (97.9 % of the splits). The median held-out relative RMSE is $4.4 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes and $1.75 \times 10^{-2}$ and $2.33 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Supporting Information, Table S2). Disagreement is informative but not an error bar (Figure 5): some splits with a small spread have a large held-out error, and some with a large spread predict equally well. When the alternatives disagree, the model set is the honest output.

[[FIG04]]

### 3.6 Parameter interpretation depends on the circuit

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (45 %) are within-model stable, {{R-IDENT-BOUND}} (5 %) are bound-limited and {{R-IDENT-NONID}} (17 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (33 %) carry the cross-model flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 6). These are screening states. On the synthetic spectra of the campaign whose Top-5 contains the generating circuit, 20 of 21 within-model-stable parameters lie within 10 % of their generating values; so do 10 of 12 parameters flagged as topology-dependent, which shows that the flag marks a dependence on the circuit, not an error of the estimate. The check covers only 9 spectra, and an earlier 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (Supporting Information, S8). Reporting a parameter vector without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### 3.7 How often a spectrum is Resolved

Re-running the validity cascade offline on 7,585 stored single-seed reports reproduces the engine's state in every run (Supporting Information, S17). `Resolved` is reached by 62.5 % of the held-out runs (BatteryDEV spectra without measurement noise, on which the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 24 of 80, so `Resolved` does not mean that the selected circuit is the labelled one), 27.4 % of the external runs, 22.9 % of the development runs, 21.2 % of the design runs and one of 400 runs of re-evaluation sets A–C and none of the prospective test. Most of the other runs stop at `ParametersNotIdentifiable` (1,783 of the 3,300 design runs): a parameter of the primary model is not determined within a factor of two by its profile likelihood. The topology-dependence check compares only the circuits inside the AICc support set (ΔAICc ≤ 8); applied to the whole Top-5 it would lower `Resolved` to 26 % of the held-out and 3.0 % of the design runs, because a weak fifth model would veto a well-supported answer. In the split runs of the re-evaluation sets a spectrum also has to pass the prediction check, and most stop at `ParametersNotIdentifiable`, `TopologyDependent` or `PredictivelyEquivalent`. The state is seed-dependent: 164 of the 300 design spectra receive the same state in all 11 seeds.

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, and 7 spectra pass every check of the validity axis. Seventy-four spectra have a modal Top-1 frequency of at least 0.80, but 32 of them change their structural class or their Top-5 set across seeds. A stable selection is not an identifiable one: 39 stable selections have a primary model with a parameter that the data do not determine, and 2 are topology-dependent. The cascade is conservative by construction, but it was not frozen before the evaluation: two of its rules were changed after their effect on the re-evaluation sets and the held-out front had been seen (Section 2.8). No state has been checked against a known circuit; the synthetic banks would allow that check, and it was not done.

### 3.8 Coverage does not transfer to new measurement domains

Re-evaluation set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}; Top-5 truth {{R-CORR2-TOP5}} on its labelled subset) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}; Top-5 truth {{R-FINAL-TOP5}}). Without the spectra used for tuning, set B answers 136 of 141 (96.5 %) and set C 90 of 93 (96.8 %), so both still pass their gates; every unanswered spectrum of both sets has a structurally insufficient training subset (Supporting Information, S17). Coverage follows the report status, not the decision state: three answered spectra of sets B and C carry `LibraryInsufficient` with a `Qualified` status, whereas the nine `LibraryInsufficient` spectra of the prospective test below are `Rejected`. The medians include spectra without measurement noise, whose held-out error is below $10^{-6}$ (15 BatteryDEV spectra of set B, 10 of set C and three `cavallaro-pathogens` spectra of the prospective test); without them the medians are $5.90 \times 10^{-3}$ for set B, $7.02 \times 10^{-3}$ for set C and $6.88 \times 10^{-3}$ for the prospective test, all still within the gate.

The prospective sealed test answered {{R-PROSP2-COVERAGE}} of its spectra, with a median held-out relative RMSE of {{R-PROSP2-RMSE}} and a reason code on every answer: it passes the error gate and fails the coverage gate. Of the 28 abstentions, 16 are `DataInvalid` (all fail the Lin-KK test on the full spectrum), 9 are `LibraryInsufficient` (including 7 of the 9 NASA battery spectra) and 3 are `TrainSubsetInsufficient` (nine-frequency tissue sweeps, which the sampling rule could have excluded in advance). In every `LibraryInsufficient` spectrum no candidate of the library reaches an acceptable fit, and in 8 of the 9 the candidates are also non-identifiable; the state does not say whether the library or the measurement is at fault. Where it answered, the error was low on neural-electrode, tissue-barrier, coating and aging-battery spectra and high on lithium-ion capacitors, multistage-aging cells and porous microelectrodes (Figure 7). The replay of the first prospective sample with the final engine gives the same picture: {{R-PROSP-REPLAY-COVERAGE}} answered, median held-out relative RMSE {{R-PROSP-REPLAY-RMSE}}.

Three conclusions follow, and they are not equivalent. The test falsifies the transfer of the coverage threshold, set on battery, corrosion and synthetic data, to new measurement domains. The held-out error of the answered spectra stays within its gate, but that gate is an in-band interpolation criterion that a flexible circuit passes easily, so it says little about the selected circuit. Most failures were assigned a diagnostic category instead of a forced selection; whether those categories are correct, and whether they help an analyst, is not validated here.

[[FIG08]]

### 3.9 What was tested and not adopted

Calibrated probabilistic intervals (no level stayed within ±5 points on both split schemes), a universal abstention threshold (cross-bank transfer failed), a calibrated topology probability (expected calibration error 0.055–0.078, above the 0.05 gate), adaptive start budgets, alternative optimisers, alternative DRT solvers and a predictive tie-break were tested and not adopted (Supporting Information, S19). DRT itself is kept only as a source of candidates: removing it lowers the Top-1 truth on 304 synthetic spectra from {{R-DRT-TOP1-DEFAULT}} to {{R-DRT-TOP1-NODRT}} (Figure S2).

**Table 5. External controls.**

| control | tool | sample | result |
| --- | --- | ---: | --- |
| equation equivalence | pyimpspec 5.2.0 | {{R-EQ-SUCCESS}} | max relative complex error {{R-EQ-MAX}} |
| same-topology fitting | pyimpspec 5.2.0 | {{R-PYIMPSPEC-COVERAGE}} | median relative RMSE {{R-PYIMPSPEC-RMSE}}; RSS {{R-PYIMPSPEC-RSS}} |
| same-topology fitting | impedance.py 1.7.1 | 48/48 | median relative RSS {{R-IMP-RSS-OURS}} |
| same-topology fitting | AutoEIS 0.0.44 | 21/21 | median relative RMSE {{R-AUTOEIS-SAME-RMSE}} vs {{R-AUTOEIS-SAME-ORACLE}} |
| harmonised ranking (minimum-RMSE rule) | AutoEIS 0.0.44 | 147 | top-1 agreement {{R-HARMONIZED-147-TOP1}}; truth {{R-HARMONIZED-147-ENGINE}} vs {{R-HARMONIZED-147-AUTOEIS}} |
| harmonised ranking (AICc rule, same fits) | EIS-Infer only | 147 | truth {{R-HARMONIZED-147-AICC}} |

---

## 4. Discussion

### 4.1 Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit changes across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: in the 11-seed `batterydev500` panel the largest group is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free (Section 2.1), so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 39 stable selections have a non-identifiable parameter (Section 3.7). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

### 4.2 What the controls establish

The equation and same-topology controls establish that the fitting agrees with independent tools; they do not establish that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit, and positional names do not guarantee the same process. The diagnostic states are screens, and the work validates computational inference, not electrochemical mechanism.

### 4.3 Limitations

The framework does not search all possible circuits, and it does not identify a unique physical mechanism. The labelled denominators are small (10 and 6 spectra for the set-B and set-C Top-k endpoints), so Top-1, Top-3 and Top-5 are secondary. No expert panel, dummy-cell study or multi-institutional validation was performed, and no independent third-party reproduction has been done. Calibrated probabilistic intervals, a universal abstention threshold and a calibrated topology probability were not supported. The re-evaluation sets were opened while the engine was developed, and the prospective test on banks outside every partition did not meet its coverage gate (Section 3.8): the coverage of sets B and C does not transfer to new measurement domains. The parameter states are diagnostic screens that are not calibrated against a ground truth of identifiability. The ranking assumes a proportional, independent error model (Section 2.5) that drift and correlated noise violate. The work validates computational inference, not electrochemical mechanism; no dummy cell of known topology was measured. The harmonised ranking rule (minimum RMSE) is a protocol choice that favours larger circuits. Its AICc reanalysis is post hoc and not a registered endpoint.

Five further limits bear on the main claims. The stability results come from one engine, and the critical 20-seed campaign ran in quick mode with a reduced library budget; the instability they show is mainly an instability of the search, and no other engine was run with several seeds. The final configuration was chosen with sets B and C, the held-out front and the critical sample in view, so none of them is an independent estimate. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out front, and the labelled results on them are results on synthetic data. The decision states were never checked against spectra of known circuit, although the synthetic banks would allow it. The banks of the prospective test had informed the Lin-KK rule through an earlier sample.

### 4.4 A practical recommendation for EIS reporting

An automated EIS report should include, at minimum: the selected circuit; the Top-5 set; multiseed stability; prediction disagreement on held-out frequencies; a topology-conditioned identifiability state for each parameter; a reason code; and the library and configuration. The report should also say which parts of the evidence are labels, and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## 5. Conclusion

With canonicalisation, AICc ranking, DRT-derived candidates, a neighbourhood search and more than a thousand starts per candidate, the selection of an equivalent circuit by the engine studied here often depends on the search, the library and the ranking rule. The selected circuit is far more reproducible than the five-model set, a stable selection can still have parameters that the data do not determine, and the coverage reached on development-exposed data did not transfer to a prospective test on new measurement domains. A single circuit with a single parameter vector is therefore not an auditable inference.

The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The limits are part of that report. Calibrated intervals, a universal abstention rule and a calibrated topology probability were not supported, and the diagnostic states still need validation, first against the synthetic spectra of known circuit, then against measurements of known mechanism, such as dummy cells, and an independent corpus.

---

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the Supporting Information (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra in 48 banks and seven sectors, with the source reference, adapter and transformation recorded for every bank. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Supporting information

The Supporting Information contains the frozen configuration, per-bank tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the confirmation sets with and without the tuning spectra, the prospective test, the equations with their code anchors and the negative decisions.

[[REFERENCES]]
