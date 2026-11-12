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

Electrochemical impedance spectroscopy (EIS) separates processes that overlap in frequency: charge transfer, double-layer charging, diffusion, coatings, porous electrodes and artefacts of the instrument. Most analyses read a spectrum by fitting an equivalent circuit, a network of resistors, capacitors and related elements [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique [@boukamp1986; @fletcher1994]: different circuits can describe the same band within the noise, and a better fit is not, by itself, a better mechanism.

Automation sharpens the problem. Fitting is non-convex, so the answer can change with the optimiser's starting points, the candidate library, the ranking rule and the quality control applied before fitting. A single best circuit hides all of these choices. Three questions are often mixed up, and this paper keeps them apart:

- **Topological instability:** does the selected circuit survive a change of starting points or of candidates?
- **Predictive disagreement:** do competing circuits predict differently at frequencies they were not fitted to?
- **Parameter identifiability:** can the data determine a circuit's parameters, and does their meaning survive a change of circuit?

Existing tools fit circuits well, and some generate candidates automatically: `impedance.py` implements the complex nonlinear least-squares fit [@murbach2020], `pyimpspec` independently implements the standard elements [@yrjana2022pyimpspec], and AutoEIS generates and ranks candidates [@zhang2023autoeis; @sadeghi2025autoeis]. Here they serve as controls of the fitting, not as competitors.

### What we did and what we found

We studied these questions with one automated engine, EIS-Infer, released as open-source software with this paper. Our thesis is that automated circuit selection is a multimodel inference, conditioned on the library, the search, the error model and the measured band, and should be reported as such, not as the identification of a mechanism. The contribution is methodological, not a better selector. The individual tools are established (Table 1); what is new is the evidence for five findings that a single-circuit report hides:

1. **The winner is more stable than the competition.** In every sample, the selected circuit survives a change of starting points far more often than the set of five best circuits or the set the data support.
2. **Most of the instability comes from the search.** When every run fits the same candidates, the spectra whose best circuit changes fall from 21 to 6 of 100.
3. **A stable circuit is not necessarily identifiable.** Stable selections often contain parameters that the data do not determine.
4. **Disagreement between circuits is not prediction error.** Competing circuits can disagree where none is wrong, and agree where all are.
5. **Declining to name one circuit is part of the answer.** When the engine names a single circuit it is precise where this can be checked, but measured spectra rarely support one.

Two design elements make the findings checkable. **Nesting-consistent fitting** guarantees that a circuit never fits worse than a smaller circuit it contains, so a violation exposes a missed optimum. The **sealed test** fixed its protocol, sample, pass criteria and analysis code before the engine was built, so its verdicts are prospective. Two further sealed tests, on dummy cells from the literature and from our laboratory, failed their topology gates: on measurements far more precise than accurate, the ranking preferred a larger circuit describing the measured assembly to the nominal schematic, and it never certified a wrong network.

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1 024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

**What this paper does not claim.** It is not a leaderboard of software, and it neither identifies a unique mechanism nor proves structural identifiability. The library is a declared prior and dataset labels are labels, not adjudicated truths. We validate computational inference, not electrochemical mechanism: the only physical check is the small dummy-cell test. The instability is measured with one engine; the external controls compare fits, not searches.

### Key terms

**Box 1. Key terms used in this paper.**

| term | meaning in this paper |
| --- | --- |
| seed | one run of the optimiser from a different random set of starting points |
| Top-1, Top-5 | the best-ranked circuit and the five best-ranked circuits, duplicates removed |
| certified fit | a fit that passes explicit numerical acceptance checks; an internal check, not a physical validation |
| support set | the circuits whose score lies within ΔAICc 8 of the best (Methods, step 4) |
| generating-topology recovery | on synthetic spectra, the selected circuit has the topology that generated the data; an equivalent circuit written with another topology counts as a miss |
| label agreement | the same comparison on measured spectra with a published circuit |
| operational status | `Valid`, `Qualified` or `Rejected`: whether a report is issued |
| validity state | the first of nine checks that gives a reason not to trust a single circuit |
| `Resolved` | the run passes all nine checks: one topology survives under the declared library and error model, not an identified mechanism |
| consensus state | `StableSelection`, `AmbiguousSelection` or `NoConsensus`: agreement between seeds, not validity |

Status, validity state and consensus state are never mixed (Table 3, Figure 1B).

[[FIG01]]

---

## Methods

The engine turns a spectrum into a report in six steps (Figure 1A): it checks the measurement, generates candidate circuits, fits and certifies them, ranks them, tests the competitors, and reports the model set with a status and a validity state. The subsections follow these steps, after the data, and end with how the engine was evaluated. Every result of the default engine comes from the build released with the paper (commit `0393674`, binary SHA-256 `79d228d6…`); build details are in the supplementary material (S23).

### Data

Partitions are never pooled into one number (Table 2). Only the sealed test is prospective; every other partition was available during development, so its results are development estimates. Two datasets are not measurements: `corrosion-bayesian-sets` is generated from three corrosion circuits with 2 % noise, and the BatteryDEV spectra behave as model-generated curves without noise (the selected circuit reproduces 307 of 499 answered development spectra and 53 of 80 held-out spectra below a relative RMSE of $10^{-6}$, which no measured spectrum reaches). The engine recognises such spectra and Table 2 keeps measured, synthetic and noise-free spectra apart. Every rate has a Wilson 95 % interval in the registry [@wilson1927].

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

Every spectrum, with its source and transformation, is archived in a normalised public corpus [@gonzalez2026corpus]. The sources are BatteryDEV/AutoECM [@schaeffer2023], the corrosion dataset [@zhang2024corrosion], frozen500 (this work), Galeotti et al. [@galeotti2023], Leonardi et al. [@leonardi2026], NREL/DENSO [@gasper2022nrel], single-dispersion [@dellosa2025single], Mustafa et al. [@mustafa2024], Buchicchio et al. [@buchicchio2022], bronze conservation [@bera2026bronze], RealHyFC [@fensterle2026realhyfc], SiOx-PDMS [@prussner2026siox], cobalt corrosion [@yang2026cobalt], Wisconsin/Panasonic [@kollmeyer2018], the EIS-GPT corpus [@eisgpt2026] and the stability records [@kuhn2025lg3500; @moertelmaier2025cells21700].

### Step 1: checking the measurement

The full spectrum is checked before any fitting. A descriptive quality score penalises too few points, gaps, outliers, noise and drift. The Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model [@agarwal1992], checks Kramers–Kronig consistency; a runs test on its residual signs separates structure from noise, and the same test detects drift during the sweep and flags curves without measurement noise (S18). A failing spectrum is marked `DataInvalid`: a measurement-validity concern, not proof of a wrong measurement, and a drifting spectrum still receives its model set. `TrainSubsetInsufficient` applies only when a requested held-out split leaves too little to fit.

### Step 2: candidate circuits

The measured impedance is $Z(\omega) = Z'(\omega) + jZ''(\omega)$, with $\omega = 2\pi f$. A circuit combines in series and parallel resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the distributed elements W, Wo, Ws and G (S18); a canonical signature makes two spellings of the same circuit count as one. The library is a declared prior, not an exhaustive search. Candidates come from the distribution of relaxation times (DRT, by Tikhonov-regularised non-negative least squares with an L-curve selector [@saccoccio2014; @wan2015; @ciucci2019], used only to propose candidates), from heuristic families, from literature shapes (S20) and from a structural enumeration. These are domain rules; the contribution of the DRT, the parsimony window and the start budget is measured in Table S4.

### Step 3: fitting and certification

Each candidate is fitted by Levenberg–Marquardt from 1 024 log-uniform starting points within its bounds, with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

summarised by the relative RMSE $\sqrt{RSS/N}$. A fit is **admissible**, and may be ranked, when it converged with finite residuals and a relative RMSE of at most 0.1. It is **certified** when, in addition, its parameters are finite and none sits at a bound. A parameter at a bound keeps a fit in the ranking but counts as undetermined. Certification is an internal check, not a physical validation; results that depend on the 0.1 limit are reported over a range of limits (S7).

### Step 4: ranking the candidates

Candidates are ranked by fit, penalised by parameter count, with an effective AICc: the quasi-likelihood form of the corrected Akaike criterion [@akaike1974; @hurvich1989; @burnham2002; @ingdal2019], with two real observations per frequency and a discount for residuals correlated across frequency:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

Correlated residuals carry less independent information than their number suggests, so their likelihood term is discounted by $f = (1-\rho)/(1+\rho)$, floored at 0.2, where $\rho$ is the lag-one correlation implied by the sign changes of the Lin-KK residuals [@sheppard1899]. Because Lin-KK does not depend on the candidate, every candidate gets the same factor and the scores stay comparable. Below, AICc and ΔAICc denote equation (2); the thresholds 2 and 8 are declared policy values on this scale (derivation and approximations in S18).

**What the ranking assumes.** Equation (1) is maximum likelihood for independent Gaussian errors proportional to $|Z_i^{\mathrm{obs}}|$ [@orazem2008; @agarwal1992]. Proportional noise is assumed, not measured, and correlation is discounted through one lag only; when it is significant (runs test $z < -1.96$ on a noisy spectrum) no single circuit is named (`NoiseCorrelated`). ΔAICc values are conditional on the library and this error model; they are not probabilities. The choices matter: unit weighting changes the Top-1 for 16 of 30 spectra (S10), and ranking the same fits by AICc instead of minimum RMSE changes generating-topology recovery from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}}.

**From ranking to selection.** Three lists come out:

- the **raw Top-5**, the five best admissible circuits, duplicates removed;
- the **policy Top-5**, after a parsimony window that promotes the candidate with fewer parameters within ΔAICc 8 of the best (never across an evidenced diffusion drop, and never to a candidate that fits above the acceptance limit);
- the **support set**, the admissible candidates within ΔAICc 8 of the best, the primary model included. It assigns no probability. A model that only extends a determined primary with unsupported structure, fits worse and is never identifiable is set aside from it (S23).

**Refining the pool.** A neighbourhood search fits circuits one edit away from the best and keeps a neighbour only if it beats its parent and the best library model by ΔAICc ≥ 2 (S20). **Nesting-consistent fitting** enforces $B \supset A \Rightarrow RSS_B \le RSS_A$: a violation proves a missed optimum, so every model is refitted from the embedding of its best submodel and a surviving inversion is reported. A property of the global optimum becomes an auditable check. An optional, exploratory instrument-accuracy mode, off by default, is described with the dummy-cell test (S21).

### Step 5: testing the competitors

**Stability across seeds.** Each spectrum is analysed with a frozen panel of 11 seeds (20 for the critical audit), each with 1 024 starts, and results are aggregated by canonical topology. The critical campaign runs in the engine's quick mode, the other samples in full mode (S18). A change of selection between two seeds is an **AICc-order change** when each selection is in the other's raw Top-5, and a **candidate-set change** when it is absent; a finer decomposition asks whether the missing circuit was not generated, not certified or ranked lower (S10). Top-5 agreement is the Jaccard overlap and the spread of the vote is its entropy; seed frequency is never read as a probability.

**Predictions at held-out frequencies.** A deterministic split holds out 20 % of the frequencies inside the band, and the engine fits and selects on the rest. The disagreement of the raw Top-5 $\mathcal{T}_5$ is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$; the decision uses $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$ against a declared 20 % limit. An in-band hold-out is an interpolation, so it neither validates a topology nor calibrates uncertainty. It answers one question: do the competitors have observable consequences inside the band?

**Parameter identifiability.** Two layers are kept apart. For the decision, each parameter of every admissible model within ΔAICc 8 (at most five) is fixed at half and at twice its value while the others are refitted; it is identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two (S18). A parameter at a bound counts as undetermined, and a model is identifiable only when all its parameters are. For description, the Jacobian rank, the covariance and the bootstrap [@raue2009; @efron1979] assign `within_model_stable`, `bound_limited` or `not_identifiable`, and a **cross-topology flag** marks a parameter whose interval does not overlap with the parameter of the same name in another Top-5 circuit. Both layers are screens, not calibrated against a ground truth (S8), and parameters are never averaged across circuits.

### Step 6: the report and its verdicts

Every report carries three separate verdicts.

- The **operational status** says whether a report is issued: `Valid`, `Qualified` (with explicit warnings) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). **Coverage** is report coverage: the share of spectra that receive a model set and a reason code, not the share that is `Resolved`.
- The **validity state** says whether one circuit can be trusted. Nine checks run in a fixed order and the first that holds sets the state; a run that passes all nine is `Resolved` (Table 3). The competition checks (5, 7, 8) apply only when the support set holds several topologies. Because only the first check is recorded, every condition is also evaluated on its own (S10).
- The **consensus state** needs several seeds: `StableSelection` when the modal Top-1, its structural class and the mean Top-5 Jaccard overlap all reach 80 %; `NoConsensus` when the modal circuit appears in fewer than half of the seeds; `AmbiguousSelection` otherwise.

**Table 3. Validity states (checked in order) and consensus states (evaluated across seeds).**

| axis | order | state | meaning for the reader |
| --- | --- | --- | --- |
| validity | 1 | `DataInvalid` | quality control, a Kramers–Kronig inconsistency or drift |
| validity | 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small to fit |
| validity | 3 | `LibraryInsufficient` | no acceptable fit, or no exact reproduction of a noise-free spectrum |
| validity | 4 | `OptimizationUnresolved` | too many seed runs failed (several seeds only) |
| validity | 5 | `PredictionUnstable` | several supported topologies whose held-out spread exceeds 20 % of the impedance modulus |
| validity | 6 | `ParametersNotIdentifiable` | a parameter of the primary model is not determined within a factor of two or lies at its bound |
| validity | 7 | `TopologyDependent` | several supported topologies, some identifiable and some not |
| validity | 8 | `PredictivelyEquivalent` | several supported topologies whose held-out spread is within the limit (or no held-out frequencies) |
| validity | 9 | `NoiseCorrelated` | serially correlated residuals break the ranking's independence assumption |
| validity | – | `Resolved` | one topology survives all nine checks under the declared library and error model |
| consensus | – | `StableSelection` | the same circuit, class and Top-5 set recur across seeds |
| consensus | – | `AmbiguousSelection` | a modal circuit exists, but its class or the Top-5 set changes |
| consensus | – | `NoConsensus` | no circuit appears in at least half of the seeds |

### Evaluating the engine: controls and sealed tests

**External controls** answer three questions, none of them a performance ranking. Are the equations right? An independent implementation (`pyimpspec`) evaluates them. Is the fit right? Each tool fits the same circuit to the same data (`pyimpspec`, `impedance.py`, AutoEIS). Does the rule matter? The same candidates and fits are ranked by one rule (harmonised ranking). Tools' own workflows are not compared, because they search different libraries (S6, S12). Four **re-evaluation sets** were frozen apart from development but opened during it; their values are development estimates (S17).

**The sealed test** is the only prospective evaluation. Its protocol fixed sample, endpoints, gates and analysis code before the engine was built; the binary was bound in a separate pushed commit and the test was opened once. It was the fourth sealed sample of the project: three earlier ones, each opened once on an earlier engine, failed, and the released engine is the first that passed. It has three parts:

- **S**: 330 labelled synthetic spectra (240 from 20 library circuits, 90 from six out-of-library shapes), with no noise or with proportional, floor-type, correlated or drifting noise;
- **M**: 150 never-opened spectra of two measured datasets [@subotic2023soec; @zucca2025metsupercap];
- **U**: 150 never-opened spectra of 19 further measured datasets [@selim2026ammonia; @bera2026bronze; @buchicchio2022; @monrealtrigo2026candida; @mclamore2024cavallaro; @taubmann2026flexum; @xu2020graphene; @jaric2024mmp2; @roy2026lic; @rashid2023aging; @saha2007nasa; @osullivan2024neural; @marrero2025organ; @dellosa2025single; @wang2025skin; @falagario2026tissue; @kollmeyer2018; @moertelmaier2025cells21700; @zhang2020zhu].

Other spectra of every M and U dataset were available during development, so the test measures transfer to unseen spectra of known domains, not to a new laboratory or chemistry. A 60-spectrum stability subset runs with 11 seeds. All eight endpoints had to pass (Table 5); the comparator is the engine's preceding release. **One gate was amended:** before the opening, and without access to the sealed spectra, the absolute 90 % coverage gate for U was replaced in a recorded deviation by superiority over the comparator. We report both; under the original gate E7 fails.

**The dummy-cell test** is a second sealed test, a prospective stress test on public measurements of networks built from discrete components, whose topology is known and whose noise and parasitics are those of a real instrument. D1 is a Randles cell, `R0-p(R1,C1)` (100 Ω, 1 kΩ, 1 µF), measured eight times from 100 kHz to 0.1 Hz [@miranda2026dummy]; D2 is the Beaunier coating model [@beaunier1976], `p(C1,R1-p(R2,C2))` with gigaohm resistances, measured by pulse and high-impedance methods [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]; D3, without gate, adds a diode to a series RC [@lentka2021diode]. It passes when, on the 11 spectra of D1 and D2, the Top-1 is the constructed topology for at least 75 % (P1), that topology is in every raw Top-5 (P2), no `Resolved` verdict names a wrong network (P3) and no spectrum is flagged as noise-free (P4). Two deviations were recorded before the opening (S21).

**The laboratory dummy-cell test.** A third sealed test was frozen and pushed before any engine had seen its spectra: 18 spectra of networks built from discrete components and measured in our laboratory, whose nominal values were not recorded. Ten are networks the library can name (series RC, parallel RC, two RC arcs; L1–L3); seven place an inductor in parallel with a capacitor, which the library cannot express; one network was not recorded. The protocol's candidate is the instrument-accuracy mode and its comparator the released engine, both with 11 seeds, full mode and no split. The yardstick is the effective network: the constructed network up to a response-equivalent form, a lead inductance and a lossy capacitor. The test passes when the Top-1 is that network for at least 75 % of L1–L3 (Q1), it is in the raw Top-5 of at least 90 % (Q2), no `Resolved` verdict names a wrong network (Q3) and no spectrum is flagged as noise-free (Q4) (S21).

---

## Results

We first check the fitting and walk through one real report, then present the five findings and the two sealed tests. Table 4 collects the headline numbers; ablations of the ranking rule, weighting, start budget and candidate sources are in S22 and Table S4.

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

Across 160 vectors (20 per element, 1 mHz to 1 MHz) the element equations agree with `pyimpspec` within {{R-EQ-MAX}}, against a tolerance of $10^{-6}$. Given the same circuit and data, `pyimpspec` fits {{R-PYIMPSPEC-COVERAGE}} synthetic spectra with a median relative RMSE of {{R-PYIMPSPEC-RMSE}}, `impedance.py` matches the engine's median relative RSS ({{R-IMP-RSS-OURS}}) on 48 spectra, and AutoEIS reaches {{R-AUTOEIS-SAME-RMSE}} against {{R-AUTOEIS-SAME-ORACLE}} on 21 (Figure S3A–B; S12). These controls support the fitting; they say nothing about selection.

### A worked example: one real spectrum

Figure 2 shows the report for one measured lithium-polymer spectrum (`galeotti-lipo`, `LiPO_2-c020-s009`; 0.199–4 998 Hz, 45 points), chosen by a fixed rule (S14). It shows the three questions at once.

- **Several circuits fit.** `L0-R0-p(R1,CPE1)-CPE2-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1` and `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1` overlap within the noise (relative RMSE $9.62 \times 10^{-4}$, $9.62 \times 10^{-4}$ and $1.43 \times 10^{-3}$). The first two give the same response, because R2 fits at about forty times the largest measured impedance.
- **Their predictions part outside the band.** One decade below the lowest frequency they differ by up to 2.4 % in |Z|, which the in-band data cannot arbitrate.
- **The parameters fall into three cases.** Four are within-model stable, two (R1 and CPE2.Q) are well determined but take different values in competing circuits, and three (L0, CPE2.n and Ws1.R) are not identifiable.

The report is `Valid`, and the parameter states tell the reader which values to read.

[[FIGCASE]]

### Finding 1: the best-ranked circuit is stable, its competitors much less so

In every sample, the best-ranked circuit survives a change of seed far more often than the set of competing circuits. In the critical campaign, 100 spectra of two battery sources (`lg3500-cathode-eis`, 72; `zenodo-21700-eis`, 28) were fitted with 20 seeds in quick mode (Table 4, Figure 3). The raw Top-1 is the same in every seed for {{R-STAB-20-TOP1}} spectra; the support set for 58, the raw Top-5 for {{R-STAB-20-RAW-TOP5}} and the policy Top-5 for {{R-STAB-20-PROD-TOP5}} (median raw Jaccard {{R-STAB-20-JACCARD-RAW}}, median seed entropy {{R-STAB-20-ENTROPY}} nats). A five-model list cannot be more stable than its first element, so the fair comparison is rank by rank: the circuit at ranks 1 to 5 is identical in all 20 seeds for 79, 74, 71, 51 and 46 spectra (S10).

The contrast is not an artefact of quick mode or of one sample. In full mode with 11 seeds, the raw Top-1 and the admissible raw Top-5 are stable for 215/300 and 143/300 spectra of a design sample from 15 datasets, and for 108/150 and 78/150 of a replication sample. The registry's counts with the selected circuit and the full ranking ({{R-DESIGN-300-CANONICAL}} and {{R-DESIGN-300-TOP5}}; {{R-REPLICATION-150-CANONICAL}} and {{R-REPLICATION-150-TOP5}}) give the same contrast (S10). On the never-opened stability subset of the sealed test, the canonical Top-1 is stable for {{R-T4-E2-ENGINE}} and the Top-5 for 28/60.

[[FIG02]]

### Finding 2: most of the instability comes from the search

When the selection changes between seeds, it is mostly because one seed generated or fitted a candidate that the other did not. Of the 19 000 seed pairs of the critical campaign, {{R-CAUSE-STABLE}} are stable, {{R-CAUSE-CANDIDATE}} are candidate-set changes and only {{R-CAUSE-AICC}} reorder the same Top-5.

The whole fitted pool shows why a selection is missing. Over the 3 088 ordered pairs with a change, the first seed's selection was not generated by the second in 1 920 (62 %), generated but not certified in 349 (11 %), and certified but ranked lower in 819 (27 %); in the design sample, 1 585 (44 %), 1 268 (35 %) and 747 (21 %) of 3 600. "Ranked lower" is not an effect of the criterion, which is the same function of the fits in every seed: the second seed either certified a candidate that the first did not (707 of the 819) or fitted the same candidates to different optima (112; S10). The search thus accounts directly for three quarters of the changes in the critical campaign and four fifths in the design sample, and indirectly for the rest.

**Fixing the candidate pool** isolates the search. With every seed fitting the union of the candidates of the 20 original seeds (2 000 runs, no failure), the spectra with an unstable raw Top-1 fall from 21 to 6 of 100; the support set is stable for 75 instead of 58 and the raw Top-5 for 66 instead of 53. Of the 770 remaining ordered changes, 484 are a circuit certified by one seed and not by another, and 286 a different order (160 with both circuits certified in both seeds, 126 with a circuit certified only by the second).

**The criterion is a separate question.** It cannot cause changes between seeds, but it can change the answer: on the same fits, replacing the effective AICc changes the winner in at least one seed of 19, 14 and 4 of the 100 critical spectra under nominal AICc, effective BIC and nominal BIC, and of 426 (13 %), 307 (9 %) and 398 (12 %) of the 3 300 design runs.

None of this establishes convergence to the global optimum, and the residual instability with a fixed pool cannot separate an ambiguity of the data from incomplete optimisation; it is a property of this engine's search. The start budget matters less than discovery: 512 starts reproduce the 1 024-start Top-1 on 93.5 % of 1 000 spectrum–seed pairs, and 32 starts on 77.0 % (Table S4).

### Finding 3: a stable circuit can have undetermined parameters

Many parameters are determined only inside one circuit, and some not at all, even when the circuit is stable. Five models were fitted to each spectrum of the first re-evaluation set ({{R-IDENT-MODELS}} models, {{R-IDENT-PARAMS}} parameters). Of the parameters, {{R-IDENT-STABLE}} (48 %) are within-model stable, {{R-IDENT-BOUND}} (7 %) bound-limited and {{R-IDENT-NONID}} (14 %) not identifiable; {{R-IDENT-TOPOLOGY}} (32 %) carry the cross-topology flag, and the Top-5 of {{R-IDENT-TOPO-SPECTRA}} spectra contains at least one flagged parameter (Figure 4). The flag compares parameters by name, so this 32 % is an upper bound on cross-model disagreement, not a count of errors.

Where the truth is known, the screens behave as intended: on the 10 synthetic spectra whose Top-5 contains the generating circuit, 24 of 25 within-model-stable parameters and 11 of 13 flagged ones lie within 10 % of their generating values (the flag marks a dependence on the circuit, not an error), and the one non-identifiable parameter does not. The check is small (S8).

Stability does not imply identifiability. The consensus axis of the critical sample gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, yet 56 of the stable selections have an undetermined parameter in the primary model, and 22 are topology-dependent. A parameter vector reported without its circuit is not a circuit-independent statement.

[[FIG05]]

### Finding 4: disagreement between circuits is not prediction error

When competing circuits disagree at held-out frequencies, the hypotheses differ; that does not say how wrong any of them is. Of 1 800 train-only splits of the design sample (300 spectra × 6 schemes), 1 779 answered. The median held-out relative RMSE is $4.6 \times 10^{-3}$ to $6.7 \times 10^{-3}$ in band, and $1.70 \times 10^{-2}$ and $2.75 \times 10^{-2}$ for the low- and high-frequency tails, which are extrapolations (Table S2). Disagreement tracks error without bounding it (Figure S4): the Spearman correlation between the largest spread and the held-out error is 0.52 (0.24 to 0.62 by scheme). Some small spreads hide large errors, and some large spreads predict equally well. When the alternatives disagree, the model set is the honest output.

### Finding 5: measured spectra rarely support a single circuit

The engine names a single circuit for about half of the noisy synthetic spectra but for few measured ones. `Resolved` is reached by 47.9 % of the noisy synthetic development runs, 2.7 % of the measured ones (44 of 1 653) and 10 % to 20 % of the other partitions (S17). Most other runs stop because a parameter of the primary model is undetermined (`ParametersNotIdentifiable`, 1 329 of 3 300 design runs) or because the supported circuits disagree on what they can determine (`TopologyDependent`, 912). The state can change with the seed: 231 of 300 design spectra keep it in all 11 seeds. No spectrum of the critical sample passes every check.

The rate depends mostly on one threshold. Reclassifying the stored design runs gives 26.2 % `Resolved` at a support window of ΔAICc 2, 15.6 % at 4, 13.2 % at the default 8 and 10.8 % at 16, while the fit limit barely matters (10.3 % to 11.1 % from 0.05 to 0.2; S7). And one check almost never decides: `PredictionUnstable` fired once in the 630 sealed spectra, because circuits within ΔAICc 8 on the same band rarely differ by 20 % inside it. Predictive disagreement is therefore a descriptive envelope, not an effective decision axis.

### The sealed test: verdicts on unseen spectra

The engine passed seven of the eight frozen gates and missed the original coverage target on one measured part (Table 5).

**Synthetic spectra (S).** On 200 in-library KK-consistent spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (+7.5 points, 95 % Newcombe interval +1.7 to +13.3). Its single-circuit verdict is rare but precise: `Resolved` named the generating topology in {{R-T4-E3}} (Wilson lower bound 0.81) and was issued for only {{R-T4-E4}} out-of-library spectra. The abstention states fire on the defects they name: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. The canonical Top-1 is stable in 11 seeds for {{R-T4-E2-ENGINE}} spectra, against {{R-T4-E2-COMPARATOR}} ($p$ = {{R-T4-E2-P}}).

**Measured spectra (M and U).** The engine reported on {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % target is reached on M but not on U, where 23 of the 36 unanswered spectra are `DataInvalid`, including all 14 NASA battery spectra (Lin-KK residual at least 2 % across the band; S17). Where it answered, the engine rarely named one circuit: 8 spectra of U and none of M are `Resolved`; most stop at `ParametersNotIdentifiable` (55 and 77) or `TopologyDependent` (26 and 41). The undetermined parameters are physical ones, a resistance, capacitance, CPE coefficient or diffusion parameter, in 103 of 132 cases; parasitic inductance is never the only cause.

**Table 5. The sealed test. Gates fixed before the engine was built; for E7 both the original and the amended gate are shown. Coverage is report coverage, not single-topology coverage.**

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

The re-evaluation sets agree with these values (S17, Figure S5). A single-seed full-mode run took a median of 80 to 130 s per spectrum on one core, about six times the comparator; the full multiseed report is an offline analysis.

### Dummy cells of known construction

On measured dummy cells the engine never selected the schematic circuit. It selected the built elements plus extra structure that the leads and the instrument can explain, and named no single circuit. Three references must be kept apart: the **schematic topology**, as drawn; the **effective electrical network**, the schematic plus measurable parasitics (lead inductance, capacitor dielectric loss, instrument response); and a **response-equivalent representation**, another syntax with the same impedance, such as the Voigt and ladder forms of a two-arc network. The frozen gates accept only the first.

**The test fails** (S21). On the 11 spectra of D1 and D2 the Top-1 is never the schematic topology ({{R-T5-P1}}), which is in no raw Top-5 ({{R-T5-P2}}). P3 and P4 pass: no run is `Resolved`, and no measurement is taken for a model-generated curve.

**Why.** On D1 the departure happens in the ranking. Every spectrum passes quality control and Lin-KK, the DRT places the main relaxation at 159 to 163 Hz (nominal 159 Hz), and the built network is fitted in every run. On the cleanest spectra, however, its residual is {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, systematic and largest above 1 kHz (Figure 5B), where leads, dielectric loss and instrument phase act. The criterion counts that structure: the selection keeps the built elements within part tolerance in {{R-T5-D1-ELEMENTS}} runs and adds a series inductance and a small arc (Figure 5C). The misfit, about 0.2 % of |Z|, is below published instrument accuracy [@biologic2019an54] yet several times the noise, and the default error model has a noise term but no accuracy term. On the two high-impedance spectra of D2 the departure comes earlier: the DRT resolves no peak, and the ideal two-arc network enters the pool only in CPE versions. The statistically preferred circuit of the measured assembly need not be the nominal schematic.

[[FIG09]]

**Exploratory re-evaluation.** An instrument-accuracy mode, off by default and specified with these spectra in view, judges models against a declared accuracy floor of 0.003 of $|Z|$; its results generate a hypothesis, not a prospective test. Its rule applies to {{R-ACC-PHYS-RULE}} spectra of D1, and on each the Top-1 is the built network in all 11 seeds, with elements within {{R-ACC-PHYS-ELEMENT-ERR}} of nominal (Figure 5). Accepting response-equivalent forms and parasitics, the nominal network is the Top-1 for {{R-ACC-PHYS-CLASS}} spectra of D1 and D2 with the mode, against {{R-ACC-PHYS-CLASS-DEFAULT}} by default; under the frozen gates P1 and P2 would still fail. On clean battery spectra the mode removes real arcs smaller than the floor, which is why it stays off (S21).

**The laboratory dummy-cell test.** The prospective test of the accuracy mode did not support it, and it confirms the reading of the public dummy cells (S21). Neither engine passes. On the ten in-library networks the released engine's Top-1 is the effective network for {{R-T6-CLASS}} and never the exact schematic ({{R-T6-CANON}}), the built network is in its raw Top-5 for {{R-T6-TOP5}}, and it certified no network on any of the 18 spectra ({{R-T6-FALSE}} wrong `Resolved`). The mode gives the same {{R-T6-ACC-CLASS}}, places the built network in the Top-5 for {{R-T6-ACC-TOP5}}, and certified one wrong network ({{R-T6-ACC-FALSE}}): a parallel RC whose arc lies above the measured band reads as a flat 23 Ω, and the rule reduced it to a resistor and a lead inductance. On the seven networks the library cannot express, neither engine certified anything. The mode therefore stays off.

---

## Discussion

### What the results mean

**Reproducible is not unique.** The same binary and seed reproduce a decision trace, yet the selected circuit changes across seeds and with the ranking rule on the same fits. Exact reproducibility is not inferential robustness. Instability and predictive disagreement are also different axes: several circuits can each be well determined and predict alike inside the band (S10, Figure S1).

**A single circuit is rarely supported, and that is informative.** On measured spectra `Resolved` is rare: none of 150 in M, 8 of 150 in U, 2.7 % of the measured development runs. This is not a failure to answer: every answered spectrum received its model set, its support set and the reason no single circuit was named, most often an undetermined parameter or competing circuits that disagree on what they can determine. The factor-of-two criterion and the ΔAICc 8 window are declared, conservative choices; the report names the check that stopped each spectrum, so a reader can apply another. With a finite band and real noise, a measurement seldom supports one circuit with every parameter determined.

**What the tests establish.** The controls show that the fitting agrees with independent tools, not that one tool ranks better. The sealed test shows, on unseen data, that the single-circuit verdict recovers synthetic generating topologies with high precision, that the abstention states fire on the defects they name, and that the engine answers more measured spectra than its comparator. It does not show that the verdict is correct on measured spectra or in a new domain; the precision of `Resolved` is known on synthetic spectra only. The two dummy-cell tests are negative results with one constant: on 29 real measurements the engine selected the built elements inside a larger circuit, named the effective network in four of ten laboratory cases, and never certified a wrong network. Parameter values must be read inside their circuit.

### Limitations

- **Pre-registration.** The evidence that protocols preceded runs is the authors' own repository history, with protocol, binding and opening as separate commits; no third party timestamped them, commit identifiers were rewritten once with every tree unchanged (S1), and the DOI dates from submission. The sealed test was the fourth sealed sample: three earlier ones failed between 3 and 5 November 2026, the engine was revised after each, and the fourth was opened on 7 November. The pass is prospective for the released engine only, the last of four attempts within one week.
- **Physical validation.** The physical check is 12 public spectra of three dummy networks, and the engine failed its gates on them. No distributed-element dummy cell, mechanism-controlled experiment or third-party reproduction was performed. The precision of `Resolved` was measured on spectra generated from the engine's own element equations. The accuracy-aware mode, specified with the public dummy cells, did not reproduce its gain prospectively on laboratory dummy cells.
- **Statistics of the ranking.** The ranking assumes proportional, independent errors and a one-lag correlation estimated from Lin-KK residual signs, with thresholds applied without re-calibration. Equation (2) was compared with nominal AICc and BIC on stored fits, not with generalised least squares under an explicit covariance. The harmonised minimum-RMSE rule favours larger circuits by construction, and its AICc reanalysis is post hoc.
- **Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known domains only; coverage on U missed the original 90 % gate. The stability results come from one engine. The critical campaign ran in quick mode on development data. Of the development spectra, 44 % are synthetic or noise-free, and the labelled measured re-evaluation denominators are small (10 and 6).
- **Diagnostics and design.** The parameter states are uncalibrated screens, and the cross-topology flag compares parameters by name. Every parameter, parasitic ones included, has the same veto in the identifiability check. The `Resolved` rate was measured against the support window and the fit limit, not against the profile factor, the spread limit or the order of the checks. The library and several policies are domain rules, ablated only for the factors that bear on the five findings.

### Recommendations for reporting automated EIS fits

An automated EIS report can be issued at three levels of cost: a **minimum per-spectrum report**, from one seed, with the selected circuit, the Top-5, the validity state and its reason, an identifiability state for each parameter, and the library and configuration; an **audit-grade report**, adding multiseed stability and held-out disagreement; and a **campaign-level audit**, running the audit-grade report on a stratified sample of a large campaign. The report should say which evidence is a label and which a reference comparison. A single circuit without these objects is not an auditable result.

---

## Conclusion

The evidence from this engine supports five findings. The best-ranked circuit is far more stable across seeds than the set of competing circuits. Most of the instability comes from the search: fixing the candidate pool reduced the spectra with an unstable Top-1 from 21 to 6 of 100, while replacing the deterministic criterion on the same fits, a separate sensitivity, changes the winner of 13 % of the design runs. A stable topology can carry parameters that the data do not determine. Predictive disagreement is a divergence between hypotheses, related to but not a measure of error. And abstention is part of the inference: a single supported circuit is precise on synthetic spectra, but measured spectra rarely support one, coverage on unseen measured spectra stayed below its original target, and on 29 measured dummy cells in two sealed tests the engine selected the built elements inside larger circuits and certified none of them.

A single circuit reported without its competitors and its validity evidence is not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. It offers no calibrated interval or topology probability, and its verdicts still need validation on measurements of known mechanism and on an independent corpus.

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
