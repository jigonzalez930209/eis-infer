# Topological instability and parameter identifiability in an automated equivalent-circuit analysis engine

**José Iván González^1,2,z^, Romina Carballo^1,2^, María Celina Bonetto^1,2^, Santiago Sobral^2^, Eduardo Mayo Yanes**

*^1^ Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*^2^ Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina*

*^z^ Corresponding author: jigonzalez930209@gmail.com*

---

## Abstract

Equivalent-circuit analysis of impedance spectra usually reports one circuit. With one automated program we show that this answer depends on the search, and propose a report that keeps the alternatives: the best-ranked circuits, how often each survives a change of starting points, how far their predictions differ at left-out frequencies, whether the data determine each parameter, and a reason whenever no single circuit is named.

In 100 battery spectra analysed with 20 sets of starting points, the best-ranked circuit was the same in every run for {{R-STAB-20-TOP1}} spectra, but the supported set only for 58. Giving every run the same candidate circuits raised these counts to 94 and 75: most change comes from the search. Stable selections often had undetermined parameters. In a sealed test fixed before the program was built, passed at the fourth attempt, a named circuit matched the generating circuit in 59 of 65 synthetic spectra but was rarely named on measured ones, and reports were issued for 114 of 150 unseen measured spectra, below the 90 % target. On 29 measured resistor–capacitor networks it preferred larger circuits containing the built elements, and certified none wrongly. A single circuit without its competitors is not an auditable inference.

---

## Introduction

### One spectrum, several plausible circuits

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and artefacts of the instrument. Most analyses interpret a spectrum by fitting an equivalent circuit, a network of resistors, capacitors and other elements, to the measured complex impedance [@barsoukov2005; @wang2021eis; @orazem2008].

The circuit is not unique [@boukamp1986; @fletcher1994]. Different circuits can describe the same frequency band within the noise, and a better fit is not, by itself, evidence for a better mechanism. The useful question is therefore not only "which circuit fits best?" but also "what can this measurement support, and what can it not?"

### Why one best circuit is not enough

Automated analysis makes the problem sharper. Fitting a circuit is a non-convex problem with many local minima, so the answer can change with:

- the starting points of the optimiser;
- the candidate library, which decides what can be found at all;
- the rule used to rank the candidates;
- the quality control that removes points before fitting.

A single best circuit collapses all of these choices into one answer. It does not tell the reader whether the answer is stable or lucky.

Three different questions are often mixed up. This paper keeps them apart:

- **Topological instability:** does the selected circuit structure survive a change of starting points or of candidates?
- **Predictive disagreement:** do the competing circuits predict different responses at frequencies they were not fitted to?
- **Parameter identifiability:** can the data determine the parameters of a circuit, and does their meaning survive a change of circuit?

A report that does not separate them cannot say whether a change of circuit matters.

### What existing tools do

Existing tools fit circuits well and, in some cases, generate candidates automatically: `impedance.py` implements the complex nonlinear least-squares (CNLS) fit [@murbach2020], `pyimpspec` provides an independent implementation of the standard elements [@yrjana2022pyimpspec], and AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. Here they serve as controls of the fitting, not as competitors in a ranking.

### What we did and what we found

We studied these questions with one automated engine, EIS-Infer, released as open-source software with this paper. Our thesis is that automated circuit selection is a multimodel inference. Its answer is conditioned on the library, the search, the error model and the measured band, and it should be reported as such, not as the identification of a mechanism. The contribution is methodological; we do not propose a better selector. The individual tools are established (Table 1). What is new is the evidence for five findings that a single-circuit report hides:

1. **The winner is more stable than the competition.** In every sample we evaluated, the selected circuit survives a change of starting points far more often than the set of five best circuits, and more often than the set of circuits the data support.
2. **Most of the instability comes from the search.** When every run fits the same candidate circuits, the spectra whose best circuit changes between runs fall from 21 to 6 of 100. The ranking rule is deterministic; replacing it is a separate sensitivity, reported apart.
3. **A stable circuit is not necessarily an identifiable one.** Stable selections often contain parameters that the data do not determine.
4. **Disagreement between circuits is not prediction error.** Competing circuits can disagree where none of them is wrong, and agree where all of them are.
5. **Declining to name one circuit is part of the answer.** When the engine names a single circuit, it is precise where this can be checked, but measured spectra rarely support one.

Two design elements make these findings checkable. The first is **nesting-consistent fitting**: a circuit can never fit worse than a smaller circuit it contains, so any violation exposes a missed optimum. The second is the **sealed test**: its protocol, sample, pass criteria and analysis code were committed before the engine was built, so the verdicts were measured prospectively. Two further sealed tests, on dummy cells built from discrete components, public and from our laboratory, failed their topology gates. On measurements far more precise than they are accurate, the ranking preferred a larger circuit, describing the measured assembly, to the nominal schematic, and it never certified a wrong network.

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1 024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc, a quasi-likelihood form adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

**What this paper does not claim.** It is not a leaderboard against other software, and it does not identify a unique physical mechanism or prove structural identifiability. The circuit library is a declared prior, the reference circuit is fitted outside the ranking, and the labels of public datasets are labels, not adjudicated truths. We validate computational inference, not electrochemical mechanism: the only physical check is the small dummy-cell test, and no mechanism-controlled electrochemical measurement was made. The instability is measured with one engine; the external controls compare fits, not searches.

### Key terms

**Box 1. Key terms used in this paper.**

| term | meaning in this paper |
| --- | --- |
| seed | one run of the optimiser from a different random set of starting points |
| Top-1, Top-5 | the best-ranked circuit and the five best-ranked circuits, duplicates removed |
| certified fit | a fit that passes explicit numerical acceptance checks; an internal check, not a physical validation |
| support set | the circuits whose score lies within ΔAICc 8 of the best (Methods, step 4) |
| generating-topology recovery | on synthetic spectra, the selected circuit (or one of the Top-5) has the topology that generated the data; this is not the identification of a mechanism, and an equivalent circuit written with another topology counts as a miss |
| label agreement | the same comparison on measured spectra with a published circuit |
| operational status | `Valid`, `Qualified` or `Rejected`: whether a report is issued |
| validity state | the first of nine checks that gives a reason not to trust a single circuit |
| `Resolved` | the run passes all nine checks: one topology survives under the declared library and error model; a mechanism has not been identified |
| consensus state | `StableSelection`, `AmbiguousSelection` or `NoConsensus`: agreement between seeds, not validity |

The three report objects, status, validity state and consensus state, are never mixed (Table 3, Figure 1B).

[[FIG01]]

---

## Methods

### Overview

The engine turns a spectrum into a report in six steps (Figure 1A):

1. **Check the measurement** for quality, Kramers–Kronig consistency and drift, on the full spectrum.
2. **Generate candidate circuits** from a declared library and from the spectrum itself.
3. **Fit every candidate** from many starting points, and certify the fits that pass numerical checks.
4. **Rank the candidates** with an information criterion that accounts for correlated residuals.
5. **Test the competitors**: their stability across seeds, their predictions at held-out frequencies and the identifiability of their parameters.
6. **Report** the model set, a status and a validity state that names the reason whenever no single circuit can be trusted.

The subsections below follow these steps, after the data, and end with the tests used to evaluate the engine.

**Software.** Every result of the default engine comes from one build, the version released with the paper (repository commit `0393674`, binary SHA-256 `79d228d6…`; Data and code availability). The exploratory accuracy-aware re-evaluation uses a later build of the same engine (commit `e7e6566`; its binary hash is recorded with the evidence), whose default reports are byte-identical to the released build on the 202 spectra checked (supplementary material, S21). The equation-equivalence and `pyimpspec` same-topology controls do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test also runs a comparator build named in its protocol.

### Data

We never pool partitions into one headline number (Table 2). Only the sealed test is a prospective evaluation. Every other partition was available while the engine was developed, so its results are development estimates: the development datasets, the internal held-out set (a leave-family-out set that was not fitted during development, although its results were consulted), the additional measured datasets, the stability samples and the re-evaluation sets.

Two datasets are not measurements. `corrosion-bayesian-sets` is a published set of spectra generated from three corrosion circuits with 2 % noise. The BatteryDEV spectra (`batterydev500` and the held-out `batterydev-all`) behave as model-generated curves without measurement noise: the selected circuit reproduces 307 of the 499 answered development spectra and 53 of the 80 held-out spectra with a relative RMSE below $10^{-6}$, a level that no measured spectrum of this work reaches. The engine recognises such spectra and ranks them on a separate basis, and Table 2 keeps measured, synthetic and noise-free spectra apart. Proportions are reported with their counts; the registry stores a Wilson 95 % score interval for every rate [@wilson1927].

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

### Step 1: checking the measurement

Before any fitting, the engine checks the full spectrum, so that frequencies held out later are not mistaken for gaps in the acquisition. A quality score penalises defects such as too few points, gaps, outliers, noise and drift; it is descriptive, not a probability. The Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model of Agarwal et al. [@agarwal1992], checks Kramers–Kronig consistency, and a runs test on the signs of its residuals separates structure from noise. The same test detects an impedance that drifts during the sweep and flags curves without measurement noise (thresholds in the supplementary material, S18).

A spectrum that fails these checks is marked `DataInvalid`: a Kramers–Kronig inconsistency that is not confined to one edge, failed quality control, or drift. This records a **measurement-validity concern**, not proof that the measurement is wrong, and a drifting spectrum still receives its model set. A separate state, `TrainSubsetInsufficient`, applies only when a held-out split is requested and the training part is too short, too narrow or too sparse to fit (S18).

### Step 2: candidate circuits

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$; a capacitive arc has $Z'' < 0$. A circuit is a series–parallel combination of resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the classical distributed elements W, Wo, Ws and G (supplementary material, S18). A canonical signature removes differences in spelling and series-resistance aliases, so that two ways of writing the same circuit count as one. The engine searches a declared library: a prior, not an exhaustive search. Five generalised distributed elements are implemented but off by default, and every result here uses the classical set.

Candidates come from four sources:

- the distribution of relaxation times (DRT), computed by Tikhonov-regularised non-negative least squares (TR-NNLS) with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019]; it only proposes candidates, and its peaks are not read as mechanisms;
- heuristic families;
- literature shapes, which always include a charge-transfer arc with a Warburg or a Gerischer element (in series and in the Randles arrangement) and a two-arc circuit with a finite-length Warburg tail, plus two adsorption-loop circuits when inductive low-frequency points are present (S20);
- a structural enumeration.

Several of these sources, and the ranking and refinement policies below, are domain rules. How much each contributes is measured for the DRT, the parsimony window and the start budget (supplementary material, Table S4).

### Step 3: fitting and certification

Each candidate is fitted by Levenberg–Marquardt from 1 024 starting points, drawn log-uniformly within the parameter bounds (root seed 42), with an analytic Jacobian [@marquardt1963; @boukamp1986]. The fit minimises the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

and its quality is summarised by the relative RMSE $\sqrt{RSS/N}$.

Two acceptance levels are used:

- a fit is **admissible**, and may be ranked and enter the support set, when it converged, its residuals are finite, it was not discarded and its relative RMSE is at most 0.1;
- a fit is **certified** when its objective, residuals and parameters are finite, the optimiser converged, its relative RMSE is at most 0.1 and no parameter sits at a bound.

A parameter at a bound therefore keeps a fit in the ranking but counts as not determined, so a primary model that carries one stops at `ParametersNotIdentifiable`. Certification is an internal check, not a physical validation; the results that depend on the 0.1 limit are reported over a range of limits (S7).

### Step 4: ranking the candidates

The candidates are ranked by how well they fit, penalised by how many parameters they use. We use an effective AICc, a quasi-likelihood form of the corrected Akaike information criterion [@akaike1974; @hurvich1989; @burnham2002], with two real observations per frequency and an adjustment for residuals that are correlated from one frequency to the next. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019]; equation (2) adds an approximate correction for serial correlation:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

In plain terms, correlated residuals carry less independent information than their number suggests, so their likelihood term is discounted. The factor $\hat c$ is the variance-inflation factor of the QAICc form of Burnham and Anderson [@burnham2002], used here as an approximate correction for serial correlation rather than for overdispersion; the small-sample term keeps the nominal $n$. The discount $f = (1-\rho)/(1+\rho)$, floored at 0.2, comes from the lag-one correlation $\rho$ implied by the sign changes of the Lin-KK residuals [@sheppard1899]. Because the Lin-KK model does not depend on the candidate, the same factor applies to every candidate, and their scores stay comparable. A spectrum without measurement noise keeps $f = 1$ with a residual floor, so that among exact fits the parameter count decides. The thresholds 2 and 8 are declared policy values on this adjusted scale, not re-calibrated. Below, AICc and ΔAICc always denote the effective values of equation (2), and $k$ counts the circuit parameters only. Equation (2) is a declared, approximate correction, not a full error model (derivation and approximations in S18).

**What the ranking assumes.** Minimising equation (1) is maximum likelihood if the errors of the real and imaginary parts are independent, Gaussian and proportional to $|Z_i^{\mathrm{obs}}|$, with a common, unknown scale [@orazem2008; @agarwal1992]. Proportional noise is assumed, not measured, and the correlation across frequency is discounted through one lag only. When the correlation is significant (runs test $z < -1.96$ on a noisy spectrum), the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). ΔAICc values are therefore conditional on the library and on this error model; they are not probabilities of a circuit. These choices matter: unit weighting changes the Top-1 for 16 of 30 spectra (S10), and ranking the same fits by AICc instead of the minimum RMSE changes the generating-topology recovery from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}}.

**From ranking to selection.** Three lists come out of the ranking:

- the **raw Top-5**: the five best admissible circuits in the order of equation (2), duplicates removed;
- the **policy Top-5**: the same list after a parsimony window, which promotes the candidate with fewer parameters within ΔAICc 8 of the best, but never across an evidenced diffusion drop; if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it;
- the **support set**: the admissible candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Refining the pool.** A neighbourhood search fits the circuits one edit away from the best models and keeps a neighbour only if it beats both its parent and the best library model by ΔAICc ≥ 2 (S20). **Nesting-consistent fitting** enforces that a circuit B containing a circuit A never fits worse, $B \supset A \Rightarrow RSS_B \le RSS_A$. A violation proves a missed optimum, so every model is refitted from the embedding of its best submodel, and an inversion that survives is reported. A property of the global optimum thus becomes an auditable check of the optimiser.

**Instrument-accuracy mode.** An optional, exploratory mode (`--instrument-accuracy`), off by default, also judges the models against a declared relative accuracy floor of the measurement, 0.003 of $|Z|$ [@biologic2019an54]. On precise measured spectra it prefers the smallest submodel of the AICc winner that fits within that floor, and it reserves a candidate slot for the ideal two-arc network. Every result outside the dummy-cell analysis comes from the default engine, whose reports the mode leaves byte-identical (supplementary material, S21).

### Step 5: testing the competitors

**Stability across seeds.** Each spectrum is analysed with a frozen panel of 11 seeds (20 for the critical audit), each with 1 024 starts and its own random stream, and the results are aggregated by canonical topology. The design and replication samples and the sealed stability subset run in full mode; the critical 20-seed campaign runs in the engine's quick mode, with a smaller library budget and no structural enumeration (S18). When two seeds select different circuits, the engine classifies the change as an **AICc-order change** (each seed's selection is in the other's raw Top-5, in a different order), a **candidate-set change** (one seed's selection is absent from the other's raw Top-5) or an alias. A finer decomposition over the whole fitted pool asks why a selection is missing: not generated, not certified or ranked lower (S10). Agreement of Top-5 sets is the Jaccard overlap, and the spread of the selection is the entropy of the seed vote (S18). Both are descriptive; seed frequency is never read as a probability.

**Predictions at held-out frequencies.** A deterministic split holds out 20 % of the frequencies inside the measured band; band tails and extrapolation are reported separately. The engine fits and selects on the training points only. The disagreement of the raw Top-5 set $\mathcal{T}_5$ at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$; the decision uses $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$. This layer has a limited role. A held-out point inside the band is an interpolation that a flexible circuit passes easily, so it does not validate a topology, and the spread is not an interval, so it does not calibrate uncertainty. It answers one question: do the competing circuits have observable consequences inside the measured band? The 20 % limit on the spread is a declared value, not calibrated against error.

**Parameter identifiability.** Parameters are diagnosed on two separate layers. For the decision we use profile likelihood: each parameter of every admissible model within ΔAICc 8 of the best (at most five) is fixed at half and at twice its value while the others are refitted. The parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two (S18). A parameter at its bound, or with a failed refit, counts as not determined. A model is identifiable only when all its parameters are, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. For a descriptive campaign, the weighted Jacobian rank, the relative covariance and the bootstrap [@raue2009; @efron1979] add auxiliary evidence and assign `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, a **cross-topology flag** (`topology_dependent` in the report) marks a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit. It is an interpretational flag, distinct from the `TopologyDependent` validity state (Table 3). Both layers are screening states, not calibrated against a ground truth of identifiability (S8), and parameters are never averaged across circuits.

### Step 6: the report and its verdicts

Every report carries three separate verdicts.

- The **operational status** says whether a report is issued: `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum counts as answered unless it is `Rejected` or its training subset is structurally insufficient. **Coverage** in this paper is report coverage, the share of spectra that receive a model set and a reason code; it is not the share that is `Resolved`, which is reported separately.
- The **validity state** says whether one circuit of the set can be trusted. Nine checks run in a fixed order and the first that holds sets the state (Figure 1B, Table 3); a run that passes all nine is `Resolved`. The competition checks (5, 7 and 8) read the support set and apply only when it holds more than one topology. Because only the first check is recorded, state counts are order-dependent; every condition is also evaluated on its own, and their co-occurrence is given in the supplementary material (S10).
- The **consensus state** needs several seeds. A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. Agreement between seeds is not a validity verdict.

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

### Evaluating the engine: controls and sealed tests

**External controls.** The external tools answer three separate questions, and no comparison is a performance ranking. *Are the equations right?* The element equations are evaluated by an independent implementation (`pyimpspec`). *Is the fit right?* The same circuit and data are fitted by each tool (`pyimpspec`, `impedance.py`, AutoEIS). *Does the rule matter?* The same candidates and starting points are ranked by one rule (harmonised ranking). AutoEIS is used only for the same-topology and harmonised-ranking controls. We report no comparison of each tool's own workflow, budget or speed, because the tools search different libraries and AutoEIS cannot express the W, Wo, Ws and Gerischer families. A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6).

**Re-evaluation sets.** Four sets of 100 to 150 spectra were frozen apart from the development data but opened while the engine was developed; their values are development estimates, reported in the supplementary material (S17).

**The sealed test.** This is the only prospective evaluation, and it stays within known measurement domains. Its protocol fixed the sample, the endpoints, the pass criteria (gates) and the analysis code before the engine was built, and was committed to the public repository. The engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It was the fourth sealed sample of the project: three earlier samples, each opened once on an earlier version of the engine, failed their gates (supplementary material), and the released engine is the first that passed. It has three parts, frozen with a recorded seed:

- **S**: 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes), with no noise or with proportional, floor-type, serially correlated or drifting noise; those with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent);
- **M**: 150 never-opened spectra of two measured datasets (`soec-graz-stack` [@subotic2023soec], `metsupercap-edlc` [@zucca2025metsupercap]);
- **U**: 150 never-opened spectra of 19 further measured datasets [@selim2026ammonia; @bera2026bronze; @buchicchio2022; @monrealtrigo2026candida; @mclamore2024cavallaro; @taubmann2026flexum; @xu2020graphene; @jaric2024mmp2; @roy2026lic; @rashid2023aging; @saha2007nasa; @osullivan2024neural; @marrero2025organ; @dellosa2025single; @wang2025skin; @falagario2026tissue; @kollmeyer2018; @moertelmaier2025cells21700; @zhang2020zhu].

Every dataset of M and U had other spectra available during development, so the test measures transfer to unseen spectra of known measurement domains, not to a new laboratory, instrument or chemistry. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets.

All eight endpoints had to pass their gates (Table 5): generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). The comparator is the engine's preceding release, named in the protocol and run with the same configuration. **One gate was amended.** The coverage gate for U was an absolute 90 %; before the opening, and without access to the sealed spectra, it was replaced in a recorded deviation by superiority over the comparator. We report both, and under the original gate E7 fails.

**The dummy-cell test.** A second sealed test, a prospective stress test rather than a performance validation, runs the released engine on public measurements of electrical networks built from discrete components. Their topology is known by construction, and their noise and parasitics are those of a real instrument. The protocol, analysis code and populations were committed before any run, the inputs and the binary were bound in a separate pushed commit, and the test was opened once. Three populations were used:

- **D1**, a Randles dummy cell, `R0-p(R1,C1)` with nominal 100 Ω, 1 kΩ and 1 µF, measured eight times with a potentiostat from 100 kHz to 0.1 Hz [@miranda2026dummy];
- **D2**, the Beaunier model of a coating [@beaunier1976], `p(C1,R1-p(R2,C2))` with resistances of gigaohms, measured by a pulse method and by a high-impedance analyser [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3];
- **D3**, a secondary population with no gate, which adds a diode to a series RC [@lentka2021diode].

Every spectrum is run with 11 seeds, full mode and no split. The test passes when, on the 11 spectra of D1 and D2, the Top-1 has the constructed canonical topology for at least 75 % (P1), the constructed topology is in the raw Top-5 of every spectrum (P2), no `Resolved` verdict names a wrong network (P3), and no spectrum is flagged as noise-free (P4). Two deviations were recorded before the opening (S21).

**The laboratory dummy-cell test.** A third sealed test was frozen and pushed before any engine had seen its spectra: 18 spectra of networks built from discrete components and measured in our laboratory, whose nominal values were not recorded. Ten are networks the library can name (series RC, parallel RC, two RC arcs; L1–L3); seven place an inductor in parallel with a capacitor, which the library cannot express; one network was not recorded. The protocol's candidate is the instrument-accuracy mode and its comparator the released engine, both with 11 seeds, full mode and no split. The yardstick is the effective network: the constructed network up to a response-equivalent form, a lead inductance and a lossy capacitor. The test passes when the Top-1 is that network for at least 75 % of L1–L3 (Q1), it is in the raw Top-5 of at least 90 % (Q2), no `Resolved` verdict names a wrong network (Q3) and no spectrum is flagged as noise-free (Q4) (S21).

---

## Results

We first check the fitting against independent tools and walk through one real report. We then present the five findings, the sealed test and the dummy-cell test. Table 4 collects the headline numbers. Ablations of the ranking rule, the error weighting, the start budget and the candidate sources are in the supplementary material (S22, Table S4); they too change the selected circuit, one more reason to report the competing set.

**Table 4. Headline outcomes.**

| outcome | value |
| --- | --- |
| Raw Top-1 stable in all 20 seeds | {{R-STAB-20-TOP1}} |
| Raw Top-5 stable in all 20 seeds | {{R-STAB-20-RAW-TOP5}} |
| Policy Top-5 stable in all 20 seeds | {{R-STAB-20-PROD-TOP5}} |
| Seed pairs with a candidate-set change / an AICc-order change | {{R-CAUSE-CANDIDATE}} / {{R-CAUSE-AICC}} |
| Harmonised generating-topology recovery: minimum-RMSE rule / AICc rule, same fits | {{R-HARMONIZED-147-ENGINE}} / {{R-HARMONIZED-147-AICC}} |
| Parameter states (within-model stable / cross-topology flag / bound / non-identifiable) | {{R-IDENT-STABLE}} / {{R-IDENT-TOPOLOGY}} / {{R-IDENT-BOUND}} / {{R-IDENT-NONID}} |
| Consensus axis, 100 × 20 (stable / ambiguous / none) | {{R-CONSENSUS-STABLE}} / {{R-CONSENSUS-AMBIGUOUS}} / {{R-CONSENSUS-NONE}} |
| Re-evaluation sets B and C, report coverage | {{R-CORR2-COVERAGE}} and {{R-FINAL-COVERAGE}} |
| Sealed test: synthetic-topology precision of `Resolved` / report coverage on M / on U | {{R-T4-E3}} / {{R-T4-E6-COVERAGE}} / {{R-T4-E7-COVERAGE}} |
| Physical-circuit test: Top-1 is the schematic topology / wrong `Resolved` | {{R-T5-P1}} / {{R-T5-P3}} |
| Laboratory dummy cells (sealed): effective network is the Top-1 / in the Top-5 / wrong `Resolved` | {{R-T6-CLASS}} / {{R-T6-TOP5}} / {{R-T6-FALSE}} |

### The fitting agrees with independent tools

The element equations agree with the independent `pyimpspec` implementation: across 160 vectors (20 per element, 60 frequencies from 1 mHz to 1 MHz) the largest relative complex error is at most {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. Given the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` reaches the same median relative RSS as the engine ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} for the engine on 21 (Figure S3A–B; S12). These controls support the fitting implementation; they say nothing about selection.

### A worked example: one real spectrum

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (S14). It illustrates the three questions of the Introduction.

- **Several circuits fit.** The three best circuits, `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, overlap within the noise inside the band (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$). The first two give the same response: R2 fits at about forty times the largest measured impedance, so its parallel branch reduces to CPE2.
- **Their predictions part outside the band.** One decade below the lowest measured frequency, the three circuits differ by up to 2.4 % in |Z|, an extrapolation that the in-band data cannot arbitrate.
- **The parameters fall into three cases.** Of the primary model's parameters, four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable.

The report is `Valid`: the selection passes its acceptance checks, and the parameter states tell the reader which values to read and which not.

[[FIGCASE]]

### Finding 1: the best-ranked circuit is stable, its competitors much less so

**In short:** in every sample, the best-ranked circuit survives a change of seed much more often than the set of competing circuits.

In the critical campaign, 100 spectra from two battery sources (`lg3500-cathode-eis`, 72, and `zenodo-21700-eis`, 28) were each fitted with 20 seeds in quick mode (Table 4, Figure 3). The raw Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra. The support set (ΔAICc ≤ 8) is the same for 58, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the policy Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats).

A five-model list can never be more stable than its first element, and the raw Top-5 can include models far outside the support window. The informative comparisons are therefore rank by rank, the support set, and the fixed-pool rerun of Finding 2. Rank by rank, the circuit at ranks 1 to 5 is identical in all 20 seeds for 79, 74, 71, 51 and 46 of the 100 spectra (S10).

The contrast is not an artefact of the quick mode or of one sample. In full mode with 11 seeds and the same definitions (the raw Top-1 and the admissible raw Top-5), the Top-1 and the Top-5 are stable for 215/300 and 143/300 spectra of a 300-spectrum design sample from 15 datasets, and for 108/150 and 78/150 of a 150-spectrum replication sample. The registry's earlier counts for these samples, {{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}}, and {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}, use the selected circuit after the parsimony window and the first five distinct circuits of the full ranking; both definitions give the same contrast (S10). On the never-opened stability subset of the sealed test, the protocol's endpoints give {{R-T4-E2-ENGINE}} for the canonical Top-1 and 28/60 for the Top-5. The samples are not pooled; the critical campaign is a stress test on development data.

[[FIG02]]

### Finding 2: most of the instability comes from the search

**In short:** when the selection changes between seeds, it is mostly because one seed generated or fitted a candidate that the other did not; giving every seed the same candidates removes most of the instability.

The engine classifies all 19 000 seed pairs of the critical campaign: {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} are candidate-set changes, in which one seed's selected circuit is absent from the other seed's raw Top-5, and only {{R-CAUSE-AICC}} reorder the same Top-5.

Looking past the Top-5 into the whole fitted pool shows why a selection is absent. We count each pair of seeds with a different selection in both directions (3 088 ordered pairs, twice the 1 544 pairs above). The selection of the first seed was:

- not generated by the second seed in 1 920 (62 %);
- generated but not certified, because its fit failed an acceptance check, in 349 (11 %);
- certified but ranked lower in 819 (27 %).

In the 300 × 11 design sample the counts are 1 585 (44 %), 1 268 (35 %) and 747 (21 %) of 3 600. "Ranked lower" is not an effect of the ranking criterion, which is the same deterministic function of the fits in every seed: the second seed either certified a candidate that the first did not (707 of the 819) or fitted the same candidates to different optima (112; S10). Generation and fitting, the two stages of the search, thus account directly for about three quarters of the changes in the critical campaign and four fifths in the design sample, and indirectly for the rest.

**Fixing the candidate pool.** To separate the search from the data, we re-ran the critical campaign with every seed fitting the same pool, the union of the candidates generated by the 20 original seeds (2 000 runs, no failure). The spectra with an unstable raw Top-1 fall from 21 to 6 of 100 (stable for 94 instead of 79); the support set is stable for 75 instead of 58, and the raw Top-5 for 66 instead of 53. Of the 770 remaining ordered changes, 484 are a circuit certified by one seed and not by another, a difference of optimisation, and 286 a different order: in 160 both circuits were certified in both seeds, so only their fitted values differ, and in 126 the second seed certified a circuit that the first did not.

**The criterion is a separate question.** The ranking criterion does not vary between seeds, so it cannot cause these changes, but it can change the answer. On the same fits, replacing the effective AICc changes the winner in at least one seed of 19, 14 and 4 of the 100 critical spectra under nominal AICc, effective BIC and nominal BIC, and of 426 (13 %), 307 (9 %) and 398 (12 %) of the 3 300 design runs. That sensitivity is not negligible, and it is another reason to report the competing set.

**What this does not show.** None of this establishes convergence to the global optimum. The residual instability with a fixed pool cannot by itself separate an intrinsic ambiguity of the data from an incomplete optimisation, and it is a property of this engine's search; other search algorithms were not tested. The start budget matters less than discovery: 512 starts reproduce the 1 024-start Top-1 on 93.5 % of 1 000 spectrum–seed pairs, and 32 starts on 77.0 % (Table S4).

### Finding 3: a stable circuit can have undetermined parameters

**In short:** many parameters are well determined only inside one circuit, and some are not determined at all, even when the circuit itself is stable.

The identifiability campaign fits five models to each of the 150 spectra of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters; 128 starts, 20 bootstrap resamples, 11 profile points). Of the parameters, {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-BOUND}} (7 %) are bound-limited and {{R-IDENT-NONID}} (14 %) are not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) carry the cross-topology flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 4). Because the flag compares parameters by positional name, part of this 32 % may compare different processes; it is an upper bound on cross-model disagreement, not a count of errors.

These states are screens, and we checked them where the truth is known. On the 10 synthetic spectra of the campaign whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters lie within 10 % of their generating values. So do 11 of 13 flagged parameters, which shows that the flag marks a dependence on the circuit, not an error of the estimate, and none of the one non-identifiable parameter. The check is small, and a 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (S8).

Stability does not imply identifiability. On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, yet 56 of the stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent. A parameter vector reported without its circuit is therefore not a circuit-independent statement.

[[FIG05]]

### Finding 4: disagreement between circuits is not prediction error

**In short:** when competing circuits disagree at held-out frequencies, this shows that the hypotheses differ, not how wrong any of them is.

On 1 800 train-only splits of the design sample (300 spectra × 6 schemes), 1 779 runs answered. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ for the in-band schemes, and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations and are reported apart (Table S2). Disagreement tracks error but does not bound it (Figure S4): the Spearman rank correlation between the largest spread and the held-out error is 0.52 over all splits (0.24 for the high-frequency tail to 0.62 for block holds). Some splits with a small spread have a large error, and some with a large spread predict equally well. The spread is a divergence between hypotheses, not an error estimate; when the alternatives disagree, the model set is the honest output.

### Finding 5: measured spectra rarely support a single circuit

**In short:** the engine names a single circuit (`Resolved`) for about half of the noisy synthetic spectra but for few measured ones, and how often it does depends mostly on one declared threshold.

`Resolved` is reached by 47.9 % of the noisy synthetic development runs, by 2.7 % of the measured development runs (44 of 1 653) and by 10 % to 20 % of the runs of the other partitions; on the noise-free held-out set it does not imply agreement with the label (S17). Most other runs stop because a parameter of the primary model is not determined within a factor of two (`ParametersNotIdentifiable`, 1 329 of the 3 300 design runs) or because the supported circuits disagree on what they can determine (`TopologyDependent`, 912). The state can change with the seed: 231 of the 300 design spectra receive the same state in all 11 seeds. On the 20-seed critical sample no spectrum passes every check; three fail only the last, because their residuals are correlated.

The rate depends on the thresholds. Reclassifying the 3 300 stored design runs without refitting gives 26.2 % `Resolved` at a support window of ΔAICc 2, 15.6 % at 4, 13.2 % at the default 8 and 10.8 % at 16. The fit limit matters less: on the 2 706 runs that are not noise-free, the rate is 10.3 % at a relative RMSE of 0.05 and 11.1 % at 0.075, 0.1, 0.15 and 0.2. The default fit limit sits on a plateau, while the support window decides most single-circuit verdicts (S7).

One check almost never decides. `PredictionUnstable` fired once in the 630 spectra of the sealed test, because circuits that fit the same band within ΔAICc 8 rarely differ by 20 % inside it. Predictive disagreement is therefore reported as a descriptive envelope (equation 3), not used as an effective decision axis.

### The sealed test: verdicts on unseen spectra

**In short:** the engine passed seven of the eight frozen gates; it missed the original coverage target on one measured part.

Seven of the eight endpoints passed their gates as frozen. E7, report coverage on U, failed its frozen absolute gate and passed only the superiority gate that replaced it before the opening (Table 5).

**Synthetic spectra (part S).** On the 200 in-library KK-consistent spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (difference +7.5 points, 95 % Newcombe interval for paired proportions +1.7 to +13.3). Its single-circuit verdict is rare but precise: `Resolved` was issued 65 times and named the generating topology in {{R-T4-E3}} (Wilson lower bound 0.81), and was issued for only {{R-T4-E4}} out-of-library spectra. This measures recovery of the generating syntax under the declared library, not the identification of a mechanism. The Lin-KK judgements work on known data: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} KK-consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. The canonical Top-1 is stable in all 11 seeds for {{R-T4-E2-ENGINE}} spectra of the stability subset, against {{R-T4-E2-COMPARATOR}} (one-sided exact McNemar $p$ = {{R-T4-E2-P}}).

**Measured spectra (parts M and U).** The engine issued a report for {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum that the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % target is reached on M but not on U. Of the 36 unanswered spectra of U, 23 are `DataInvalid`, including all 14 NASA battery spectra, whose Lin-KK residual is at least 2 % across the band (S17). Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`, and most stop at `ParametersNotIdentifiable` (55 and 77) or `TopologyDependent` (26 and 41). In the 132 measured spectra that stop at `ParametersNotIdentifiable`, the undetermined parameters include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103; the parasitic inductance is never the only cause (S17).

**Table 5. The sealed test. Gates fixed in the protocol before the engine was built; the comparator is the build named there. For E7 both the original and the amended gate are shown. Coverage is report coverage (a model set and a reason code issued), not single-topology coverage.**

| endpoint | population | engine | comparator | gate | result |
| --- | --- | --- | --- | --- | --- |
| E1 Top-1 generating-topology recovery | S in-library, KK-consistent (200) | {{R-T4-E1-ENGINE}} | {{R-T4-E1-COMPARATOR}} | lower 95 % bound of the difference > −0.05 | pass (+0.017) |
| E2 canonical Top-1 stable in 11 seeds | stability subset (60) | {{R-T4-E2-ENGINE}} | {{R-T4-E2-COMPARATOR}} | superior, McNemar $p$ < 0.05 | pass ($p$ = {{R-T4-E2-P}}) |
| E3 synthetic-topology precision of `Resolved` | `Resolved` runs of E1's population | {{R-T4-E3}} | no `Resolved` run | ≥ 20 runs, Wilson lower bound ≥ 0.80 | pass (0.81) |
| E4 false certainty | S out-of-library, KK-consistent (78) | {{R-T4-E4}} | 0/78 | ≤ 10 % | pass |
| E5 drift detection | S drift (52) / KK-consistent (278) | {{R-T4-E5-DETECTED}} / {{R-T4-E5-FALSE}} | 0/52 | ≥ 70 % / ≤ 5 % | pass |
| E6 report coverage, error | M (150) | {{R-T4-E6-COVERAGE}}, {{R-T4-E6-RMSE}} | 145/150 | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | pass |
| E7 report coverage, error, original gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | ≥ 90 %; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | **fail** (76.0 % < 90 %) |
| E7 report coverage, error, amended gate | U (150) | {{R-T4-E7-COVERAGE}}, {{R-T4-E7-RMSE}} | {{R-T4-E7-COMPARATOR}} | superior, McNemar $p$ < 0.05; ≥ comparator − 3 points; RMSE ≤ $8.9 \times 10^{-3}$ | pass ($p$ = {{R-T4-E7-P}}) |
| E8 noise-free flag | S exact (52) / noisy (278) | {{R-T4-E8-FLAGGED}} / {{R-T4-E8-FALSE}} | no flag | ≥ 90 % / ≤ 5 % | pass |

The re-evaluation sets used in development agree with these values (S17, Figure S5). A single-seed full-mode run took a median of 80 to 130 s per spectrum on one core, about six times the comparator, and a multiseed report multiplies this: the full report is an offline analysis.

### Dummy cells of known construction

**In short:** on measured dummy cells the engine never selected the schematic circuit. It selected the built elements plus extra structure that the leads and the instrument can explain, and it named no single circuit.

Three references must be kept apart here:

- the **schematic topology**, the network as drawn and built from nominal components;
- the **effective electrical network**, the schematic plus the measurable parasitic elements of the assembly: lead inductance, the dielectric loss of a capacitor and the response of the instrument;
- a **response-equivalent representation**, another circuit syntax with the same impedance for every parameter set, such as the Voigt and ladder forms of a two-arc network.

The frozen gates compare the Top-1 with the schematic topology under canonical equality, so the last two count as misses.

**The test fails** (S21). On the 11 spectra of D1 and D2 the Top-1 is never the schematic topology ({{R-T5-P1}}), and the schematic topology is in no raw Top-5 ({{R-T5-P2}}). P3 and P4 pass: no run is `Resolved`, so no single-circuit verdict names a wrong network, and no measurement is taken for a model-generated curve.

**Where the analysis departs from the schematic.** A post-hoc reading of each stage of the primary runs (S21) places the departure on D1 in the ranking. Every D1 spectrum passes quality control and Lin-KK, the DRT places the main relaxation at 159 to 163 Hz, where $1/(2\pi R_1 C_1)$ is 159 Hz, and the built network is fitted in every run. On the cleanest spectra, however, its residual is {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, systematic and largest above 1 kHz (Figure 5B), where the leads, the dielectric loss of the capacitor and the phase response of the instrument act. The information criterion counts that structure: the selection keeps the built elements within part tolerance in {{R-T5-D1-ELEMENTS}} runs and adds a series inductance and a small arc (Figure 5C). On the two high-impedance analyser spectra of D2 the departure comes earlier, in candidate generation: the DRT resolves no peak, and the ideal two-arc network enters the pool only in CPE versions.

**Why the ranking prefers the larger circuit.** The misfit of the built network, about 0.2 % of |Z|, is below the tightest accuracy contours that instrument makers publish [@biologic2019an54] yet several times the noise, and the default error model has a noise term and no accuracy term. The statistically preferred circuit of the measured assembly, cell, leads and instrument together, need not equal the nominal schematic. The test therefore does not show that the engine recovers schematic topologies, and the validity cascade certified none of these selections.

[[FIG09]]

**Exploratory re-evaluation.** The instrument-accuracy mode was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. Its selection rule applies to {{R-ACC-PHYS-RULE}} spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within {{R-ACC-PHYS-ELEMENT-ERR}} of their nominal values (Figure 5). Accepting a response-equivalent form, a lead inductance and a capacitor's loss, the nominal network is the Top-1 for {{R-ACC-PHYS-CLASS}} spectra of D1 and D2 with the mode, against {{R-ACC-PHYS-CLASS-DEFAULT}} by default; under the frozen canonical gates, P1 and P2 would still fail. The error model is therefore an important contributor to the departure and, on the analyser spectra, so is candidate availability. On clean battery spectra the mode removes arcs of the cell smaller than the floor, which is why it is off by default (S21).

**The laboratory dummy-cell test.** The prospective test of the accuracy mode did not support it, and it confirms the reading of the public dummy cells (S21). Neither engine passes. On the ten in-library networks the released engine's Top-1 is the effective network for {{R-T6-CLASS}} and never the exact schematic ({{R-T6-CANON}}), the built network is in its raw Top-5 for {{R-T6-TOP5}}, and it certified no network on any of the 18 spectra ({{R-T6-FALSE}} wrong `Resolved`). The mode gives the same {{R-T6-ACC-CLASS}}, places the built network in the Top-5 for {{R-T6-ACC-TOP5}}, and certified one wrong network ({{R-T6-ACC-FALSE}}): a parallel RC whose arc lies above the measured band reads as a flat 23 Ω, and the rule reduced it to a resistor and a lead inductance. On the seven networks the library cannot express, neither engine certified anything. The mode therefore stays off.

---

## Discussion

### What the results mean

**Reproducible is not unique.** The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is not inferential robustness. Topological instability and predictive disagreement are also different axes: several circuits can each be well determined and predict alike inside the band (S10, Figure S1). A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

**A single circuit is rarely supported, and that is informative.** On measured spectra `Resolved` is rare: none of 150 in part M, 8 of 150 in part U, 2.7 % of the measured development runs and no spectrum of the 20-seed critical sample. This is not a failure to answer. Every answered spectrum received its model set, its support set and the reason why no single circuit is singled out, most often an undetermined parameter of the best circuit or competing circuits that disagree on what they can determine; the stop is not an artefact of parasitic elements. The factor-of-two criterion and the ΔAICc 8 window are declared, conservative choices. A looser criterion would name more circuits, and the report states which check stopped each spectrum, so a reader can apply another. With a finite band and real noise, a measurement seldom supports one circuit with every parameter determined; this is the practical case for a multimodel report.

**What the tests establish, and what they do not.** The equation and same-topology controls show that the fitting agrees with independent tools, not that one tool ranks better. The sealed test shows three things on unseen data: the single-circuit verdict recovers the generating topology of synthetic spectra with high precision; the abstention states fire on the defects they name (drift, correlated noise, noise-free curves); and the engine answers more unseen measured spectra than its comparator. It does not show that the verdict is correct on measured spectra, and it does not test a new measurement domain. The precision of `Resolved` is known on synthetic spectra only, because the default engine issued no `Resolved` verdict on the dummy cells. The dummy-cell test, a prospective negative stress test, shows the opposite of a recovery claim: on real measurements the engine selected the built elements with additional structure consistent with the leads and the instrument, not the schematic, and withheld a single-circuit verdict. The laboratory dummy-cell test repeats this prospectively: the released engine named the effective network in four of ten in-library cases and certified no network, so across 29 physical spectra it never certified a wrong one. The exploratory re-evaluation points to the error model and to candidate availability as contributors; its prospective test did not reproduce the gain. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit. The work validates computational inference, not electrochemical mechanism.

### Limitations

- **Pre-registration.** The evidence that the protocols preceded the runs is the history of the authors' own repository, in which the protocol, the binding and the opening are separate commits. No third party timestamped them, the commit identifiers were rewritten once with every tree unchanged (S1), and the repository is archived with a DOI only as of submission. The sealed test was the fourth sealed sample: three earlier ones failed between 3 and 5 November 2026, the engine was revised after each, and the released engine passed the fourth, opened on 7 November. The pass is therefore prospective for the released engine only, the last of four attempts made within one week, not a single pre-registered trial.
- **Physical validation.** The physical check is small, 12 public spectra of three dummy networks measured by others and 18 laboratory spectra whose nominal values were not recorded, and the engine failed its topology gates on both. No dummy cell with distributed elements, mechanism-controlled experiment, expert panel or third-party reproduction was performed. The precision of `Resolved` was measured on synthetic spectra generated from the element equations that the engine fits; on measured spectra `Resolved` is rare in the default engine and its correctness is unknown. The exploratory accuracy-aware mode was evaluated on the spectra it was specified with; its floor is a declared constant, not the specification of each instrument, and it removes real arcs smaller than that constant. Its prospective test on laboratory dummy cells did not support it; the next dummy-cell protocol should record the nominal values and characterise the leads and the instrument separately.
- **Statistics of the ranking.** The ranking assumes proportional noise, independent real and imaginary errors and an AR(1)-like correlation across frequency estimated from one lag of the Lin-KK residual signs; the thresholds 2 and 8 are applied on the adjusted scale without re-calibration. Equation (2) was compared with the nominal AICc and the effective and nominal BIC on stored fits, but not with generalised least squares under an explicit covariance. The harmonised ranking rule (minimum RMSE) favours larger circuits by construction, and its AICc reanalysis is post hoc.
- **Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known measurement domains only; coverage on part U did not reach the original 90 % gate. The stability results come from one engine, and whether other automated tools show the same instability across seeds was not tested. The critical 20-seed campaign ran in quick mode on development data, although the full-mode samples show the same contrast. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out set, and the labelled denominators of the measured re-evaluation sets are small (10 and 6 spectra).
- **Diagnostics and design.** The parameter states are screens, not calibrated against a ground truth of identifiability, and the cross-topology flag compares parameters by positional name. Every parameter, parasitic inductances and CPE exponents included, has the same veto in the identifiability check; treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The rate of `Resolved` was measured against the ΔAICc window and the fit limit, but not against the profile factor, the 20 % spread limit or the order of the checks; the state counts are order-dependent (co-occurrence in S10). The library and several policies are domain rules; the ablations reported cover the factors that bear on the five findings (candidate source, start budget, weighting, ranking rule, parsimony window), not every stage of the pipeline.

### Recommendations for reporting automated EIS fits

An automated EIS report can be issued at three levels of cost:

- a **minimum per-spectrum report**, from one seed: the selected circuit, the Top-5 set, the validity state with its reason code, an identifiability state for each parameter read inside its circuit, and the library and configuration;
- an **audit-grade report**, which adds multiseed stability and prediction disagreement on held-out frequencies, at several times the cost;
- a **campaign-level audit**, which runs the audit-grade report on a stratified sample of a large campaign, so that the stability of the whole campaign is measured without multiplying the cost of every spectrum.

The report should also say which parts of the evidence are labels and which are reference comparisons. A single circuit without these objects is not an auditable result.

---

## Conclusion

The evidence from this engine supports five findings:

1. The best-ranked circuit is far more stable across seeds than the five-model set, in every sample evaluated here.
2. Most of the instability comes from the search, which candidates a seed generates and fits acceptably: fixing the candidate pool reduced the spectra with an unstable Top-1 from 21 to 6 of 100. Replacing the deterministic ranking criterion on the same fits, a separate sensitivity, changes the winner of 13 % of the design runs.
3. A stable topology can carry parameters that the data do not determine.
4. Predictive disagreement is a divergence between hypotheses, related to but not a measure of predictive error.
5. Abstention is part of the inference. A single computationally supported circuit is precise on synthetic spectra of known circuit, but measured spectra rarely support one; coverage on unseen measured spectra of known datasets stayed below its original target; and on 29 measured dummy cells in two sealed tests the default engine selected the built elements inside larger circuits and certified none of them. An accuracy-aware policy that recovers the nominal network on the cleanest public spectra did not reproduce the gain in its prospective test on laboratory cells, and it stays off.

A single circuit reported without its competing models and validity evidence is not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and its verdicts still need validation on measurements of known mechanism, with the measurement chain characterised, and on an independent corpus.

## Data and code availability

The engine, schemas, evaluation and paper scripts, exact evaluated spectra, labels, source manifests, final tables, figures, results registry and reproduction capsule are in the public repository `https://github.com/jigonzalez930209/eis-infer`. The submitted version of the repository is archived at Zenodo (doi: [to be inserted on deposit]). The protocol of the sealed test, its recorded deviation, the binding and opening records, and every protocol of the project are in `paper/protocols/` and `paper/manifests/`. The smoke capsule runs the engine on three small spectra and verifies the report artefacts. The per-spectrum campaign reports are not committed, because they are large; they are regenerated from the exact inputs in `datasets/` with the released engine, and the supplementary material (S14) maps every table and figure to the script that produces it.

All spectra are published as a single normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930): 142 691 engine-ready spectra from 48 source datasets in seven sectors, with the source reference, adapter and transformation recorded for every dataset. The raw source archives are not redistributed; the source datasets are cited in the reference list.

---

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de Investigaciones Científicas y Técnicas (CONICET) for institutional support. This work received no specific funding. Eduardo Mayo Yanes is listed without an affiliation at his request.

**Author contributions (CRediT).** José Iván González: conceptualization, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing), visualization and project administration. Romina Carballo: [TBD: CRediT roles]. María Celina Bonetto: [TBD: CRediT roles]. Santiago Sobral: [TBD: CRediT roles]. Eduardo Mayo Yanes: [TBD: CRediT roles]. All authors approved the submitted version.

**Conflict of interest.** The authors declare no competing financial interest or personal relationship that could have influenced this work.

**Use of generative AI.** Claude (Anthropic) was used to assist with software development, data-analysis scripts and language editing. The authors reviewed and verified all output and take full responsibility for the content.

## Supplementary material

The supplementary material contains the frozen configuration, per-dataset tables, the threshold curves, the internal baselines and robustness tests, the external-tool details, the reproduction map, the re-evaluation sets with and without the tuning spectra, the sealed test per endpoint and per dataset, the equations with their code anchors, the scope of the report and the physical-circuit test per spectrum (S21).

[[REFERENCES]]
