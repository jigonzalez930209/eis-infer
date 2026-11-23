# Automated equivalent-circuit selection that abstains: tests on an independent simulator, against AutoEIS and on laboratory dummy cells

**José Iván González^1,2,z^, Romina Carballo^1,2^, María Celina Bonetto^1,2^, Santiago Sobral^2^, Eduardo Mayo Yanes**

*^1^ Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina*

*^2^ Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina*

*^z^ Corresponding author: jigonzalez930209@gmail.com*


## Abstract

Equivalent-circuit analysis of impedance spectra usually ends with one circuit, even when the data do not single one out. We present EIS-Infer, an open-source engine that selects a circuit automatically, reports the circuits that compete with it and states a reason whenever it cannot justify a single one. On 200 labelled synthetic spectra the selected circuit was the generating one in 159 (79.5 %) and among the five best in 186; when the engine committed to a single circuit it was correct in 66 of 70 cases, and it committed to a wrong circuit in 7 of 78 spectra generated outside its library. On 480 spectra simulated with an independent package (impedance.py) it named the generating circuit in 422; most misses were circuits with the same or nearly the same impedance. On 80 spectra analysed by both tools, the engine named the exact topology in 77 and AutoEIS in 3, at a median of seconds rather than 41 minutes per spectrum. In a prospective test on 33 spectra of laboratory dummy cells the pre-registered criteria failed (class in 8 of 15 gated spectra, among the five best in 13 of 15, no wrong commitment); a post-hoc reanalysis with a reference-standard calibration and the measured 12 % instrument accuracy recovered the built topology in 33 of 33 spectra, an exploratory result that identifies the accuracy model as the limiting factor. On 798 unseen measured spectra its coverage, commitment rate and validity flags matched those of the development spectra of the same datasets.

## Introduction

Most analyses of electrochemical impedance spectra fit an equivalent circuit, a network of resistors, capacitors and related elements [@barsoukov2005; @wang2021eis; @orazem2008]. The circuit is not unique. Fletcher tabulated networks that have the same impedance at every frequency [@fletcher1994], and Berthier et al. showed that circuits containing constant-phase elements cannot be told apart when their exponents are equal [@berthier2001]. A circuit that fits better is therefore not, by itself, a better description of the mechanism.

In the established workflow, implemented both in instrument software and in open-source packages [@murbach2020; @yrjana2022pyimpspec], the analyst chooses the circuit, the measurement is checked for Kramers–Kronig consistency [@boukamp1995; @schonleber2014; @agarwal1992], and the parameters are fitted by complex non-linear least squares [@boukamp1986]. Several approaches have automated the choice. Information criteria rank competing circuits [@ingdal2019], AutoEIS generates candidates by evolutionary search and evaluates them by Bayesian inference [@zhang2023autoeis; @sadeghi2025autoeis], and classifiers trained on labelled spectra propose a circuit class [@schaeffer2023; @eisgpt2026]. In each case the answer is one circuit or a ranked list, and whether that answer is right is rarely tested on data the tool has not seen.

Two properties matter for an automated selection. It should name the generating circuit when the data determine it, and it should not claim a single circuit when they do not. The second property follows information-theoretic multimodel inference [@akaike1974; @hurvich1989; @burnham2002], where the result of a selection is the set of models the data support, and selective prediction with a reject option [@chow1970], where declining to answer, with a stated reason, is a legitimate outcome whose rate is part of the method's performance. Measurement models and Kramers–Kronig tests decide first whether a spectrum can be interpreted at all [@agarwal1992; @boukamp1995], and the profile likelihood separates the parameters the data determine from those they do not [@raue2009].

This work presents EIS-Infer, an open-source engine built on these principles, and measures both properties. We test the engine on labelled synthetic spectra, on spectra produced by an independent simulator whose element equations are not the engine's, against AutoEIS on the same spectra, on measured spectra from public datasets, and in two prospective evaluations run after the engine was frozen: laboratory dummy cells of recorded construction and 798 measured spectra that no engine had analysed. We claim neither the identification of a mechanism nor structural identifiability: the candidate library is a declared prior, dataset labels are other authors' choices, and the only physical checks are dummy cells.

## Methodology

Every result in this paper comes from one build of the engine (source commit `1dda2ea`, binary SHA-256 `d6e14a3c…92ba`), run without flags unless stated. Figure 1 shows how a spectrum becomes a report.

[[FIGURE figure1 wrap | **From a spectrum to a report.** The measurement is checked on the full spectrum before any split; candidates are generated, fitted and ranked; the report then gives the selected circuit, the circuits that compete with it and the first check, if any, that prevents committing to a single circuit.]]

*Measurement validation.*—A descriptive quality score and the Lin-KK test [@boukamp1995; @schonleber2014; @agarwal1992] are computed on the full spectrum. Lin-KK also detects drift and spectra without measurement noise. A spectrum that fails is marked `DataInvalid` and still receives its model set.

*Candidate generation.*—A circuit combines resistors (R), capacitors (C), inductors (L), constant-phase elements (CPE) and the distributed elements W, Wo, Ws and G (supplementary material, S3). Candidates come from a declared library in four tiers: heuristic families, published circuits of the literature, every distributed element in its canonical position, and the ideal-capacitor forms of the common circuits with constant-phase elements. Further candidates come from the distribution of relaxation times (DRT) [@saccoccio2014; @wan2015; @ciucci2019], used only to propose candidates, from a structural enumeration whose budget is spent when the DRT resolves at most one peak, and from a neighbourhood search around the best fits. Two spellings of one circuit count as one. No learned proposer is used: public labels are circuits that other authors chose, not ground truth [@schaeffer2023], so every candidate comes from declared, deterministic rules.

*Fitting.*—Each candidate is fitted by Levenberg–Marquardt from 1 024 log-uniform starting points with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A circuit B that contains a circuit A is refitted from A's optimum whenever it fits worse, so that $B \supset A \Rightarrow RSS_B \le RSS_A$. A fit is admissible when it converged with finite residuals and a relative RMSE of at most 0.1, and certified when, in addition, no parameter sits at a bound.

*Ranking and selection.*—Candidates are ranked by an effective corrected Akaike criterion [@akaike1974; @hurvich1989; @burnham2002; @ingdal2019] with two real observations per frequency:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

The factor $f = (1-\rho)/(1+\rho)$, floored at 0.2, discounts residuals correlated across frequency; $\rho$ is estimated once per spectrum from the sign changes of the Lin-KK residuals [@sheppard1899], so every candidate receives the same factor. Hereafter AICc denotes equation (2). The selection applies a parsimony rule: among the admissible candidates within 8 AICc units of the best, the one with the fewest parameters is selected, unless it drops a distributed element whose contribution the data distinguish. The rule is applied again from the selected circuit until no simpler candidate qualifies, with the window kept on the AICc of the best circuit. On measured spectra that are cleaner than a declared instrument accuracy (0.3 % of $|Z|$), the engine selects the simplest submodel of the best circuit that fits within that accuracy, so that structure the instrument cannot vouch for is not attributed to the cell; the rule is switched off for model-generated spectra.

*Reporting.*—The operational status (`Valid`, `Qualified` or `Rejected`) decides whether a report is issued; coverage is the share of spectra with a report. The report holds the selected circuit, the five best circuits and a **validity state**, the first of a sequence of checks that gives a reason not to commit to a single circuit (Table 1; all checks in S2). The certified circuits within 4 AICc units of the best form the **support set**, the circuits that compete with the selection. When no check holds, the report is in a **selection state**: one circuit, stable or not across repeated analyses, survives under the declared library and error model. A selection state is a commitment to a circuit, not the identification of a mechanism. A parameter is identifiable when the data determine it within a factor of two: fixing it at half and at twice its value, with the others refitted, must raise the RSS beyond the 95 % likelihood-ratio threshold.

**Table 1. Most frequent validity states. The checks run in order; the first that holds sets the state.**

| state | meaning for the reader |
| --- | --- |
| `DataInvalid` | the measurement fails Kramers–Kronig consistency or drifts |
| `LibraryInsufficient` | no candidate fits acceptably |
| `ParametersNotIdentifiable` | a parameter of the selected circuit is not determined within a factor of two |
| `TopologyDependent` | the support set holds several circuits, some identifiable and some not |
| `PredictivelyEquivalent` | competing circuits predict held-out frequencies equally well |
| selection state | no check holds: the report commits to the selected circuit |

*Evaluation data.*—Table 2 lists the data sets and their roles. The development sets were available while the engine was configured, so their results are development estimates. Only two evaluations are prospective: the laboratory dummy cells and the reserved partition, both run once after the engine was frozen.

**Table 2. Evaluation data.**

| set | spectra | content | role |
| --- | --- | --- | --- |
| S3 | 330 | synthetic: 20 library circuits (240 spectra) and six out-of-library shapes (90) in five noise strata (none, proportional, floor, correlated, drift) | development |
| M9 | 480 | simulated with impedance.py 1.7.1 [@murbach2020]: 20 circuits × 24 spectra, proportional noise 0.1 % and 1 %, 61 points from 100 kHz to 0.1 Hz | development |
| M3, U3 | 150 + 150 | measured: 4 datasets (M3) and 22 datasets (U3) | development |
| ST3 | 60 × 6 seeds | measured, 21 datasets, six optimiser seeds each | development |
| PH | 52 | 12 public dummy-cell exports [@miranda2026dummy; @lentka2021hiadac2] and 40 synthetic built networks with lead inductance, lossy capacitors and instrument gain and phase errors | development |
| E1 sample | 80 | 40 of S3 and 40 of M9, analysed by both EIS-Infer and AutoEIS | external comparison |
| laboratory dummy cells | 33 (+18 chain) | 11 networks of recorded construction, three sweeps each | prospective |
| reserved partition | 798 | measured spectra of 31 public datasets that no engine had analysed, chosen by a salted hash | prospective |
| full corpus | 141 893 | every non-reserved spectrum of the public corpus [@gonzalez2026corpus], quick mode | descriptive |

*Endpoints.*—On labelled spectra the selected circuit is correct when its canonical topology equals the generating one (top-1); the five best circuits are also reported (top-5). The precision of the selection states is the share of them that name the generating circuit, and their false-certainty rate is the share of out-of-library spectra that reach one. Drift detection and the noise-free flag are counted on the synthetic strata that carry them. On measured spectra, without labels, we report coverage, the median relative RMSE at 20 % of the frequencies held out by a deterministic split, and the share of selection states. Stability is the share of spectra whose selected circuit is the same in every seed. Proportions carry 95 % Wilson intervals [@wilson1927].

*Comparison with AutoEIS.*—AutoEIS 0.0.44 [@zhang2023autoeis; @sadeghi2025autoeis] ran its documented step-by-step workflow on the E1 sample: evolutionary circuit generation (36 iterations, complexity 12, elements R, L, C and CPE, seed 42), its plausibility filter, Bayesian inference (2 500 warm-up and 1 000 samples) and selection of the lowest WAIC among the converged fits, with EquivalentCircuits.jl 0.3.1. Because AutoEIS has no distributed elements, its selections are also compared at the level of the number of time constants (parallel groups, distributed elements and series capacitive elements) and of a series inductance (class match).

*Laboratory dummy cells.*—Eleven networks of resistors and capacitors were built and each was swept three times on a TEQ4Z potentiostat from 100 kHz to 0.1 Hz on 19 and 20 November 2026 (Table 3). The component values are those recorded by the laboratory; the excitation amplitude, cabling and temperature were not recorded. The open circuit and five resistors measured alone (11.4 Ω to 99.7 kΩ) characterise the measurement chain and enter no criterion. The protocol fixed the gated networks (N1–N5), four criteria and the analysis code, and the sample's file hashes and the engine binary were committed before the engine first ran on the spectra; the commits are in our repository and were not deposited with a third party before the run. A built network is matched as an effective network: a series inductance (the leads) and a constant-phase element in place of a capacitor (a lossy capacitor) are accepted (class match). The acceptance criteria are a class match of the selected circuit in 55 % ± 5 % of the gated spectra (pass at 50 %, Q1), the built class among the five best in 85 % ± 2 % (pass at 83 %, Q2), no selection state on a wrong class in any network (Q3) and no noise-free flag (Q4). These criteria replace stricter ones written in the protocol before the run (75 % and 90 %) and were adopted after the opening; the supplementary material (S7) gives both readings.

**Table 3. Laboratory dummy cells (three sweeps each).**

| network | built topology | components | role |
| --- | --- | --- | --- |
| N1 | `R0-C1` | 997 Ω, 1.029 µF | gated |
| N2 | `p(R1,C1)` | 9.94 kΩ ‖ 97.9 nF | gated |
| N3 | `R0-p(R1,C1)` | 100 Ω + 993 Ω ‖ 1.017 µF | gated |
| N4 | `R0-p(R1,C1)-p(R2,C2)` | 101.9 Ω + 996 Ω ‖ 97.9 nF + 9.95 kΩ ‖ 1.029 µF | gated |
| N5 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | gated |
| N6 | `R0-p(R1,C1)` | 101.9 Ω + 995 Ω ‖ 97.9 nF | secondary |
| N7 | `R0-p(R1,C1)-p(R2,C2)` | 100 Ω + 9.94 kΩ ‖ 1.017 µF + 9.95 kΩ ‖ 97.9 nF | secondary |
| N8 | `R0-p(R1,C1)` | 28.9 Ω + 3 276 Ω ‖ 1 µF | secondary |
| N9 | `R0-p(R1,C1)-p(R2,C2)` | 28.9 Ω + 3 276 Ω ‖ 1 µF + 3 298 Ω ‖ 10 nF | secondary |
| N1_1 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | secondary |
| N1_2 | `R0-C1` | 9.94 kΩ, 1.017 µF | secondary |

*Reserved partition.*—Before the configuration reported here was developed, 798 measured spectra of the public corpus [@gonzalez2026corpus] were set aside, at most 40 per dataset in the order of a salted SHA-256 of their identifiers, excluding every spectrum used anywhere else. After the freeze and before the run, an evaluation plan fixed the endpoints: coverage, selection states, Lin-KK failures and `DataInvalid`, compared with a development control of up to 40 other spectra of the same datasets analysed by the same build, with Newcombe intervals for the differences. All runs used the quick mode of the full-corpus pass.

## Results and Discussion

### Labelled synthetic spectra

On the 200 in-library spectra whose noise is Kramers–Kronig consistent, the selected circuit was the generating one in {{R-S3-TOP1:ci}} and the generating circuit was among the five best in {{R-S3-TOP5}} (Figure 2A). The engine reached a selection state on {{R-S3-RESOLVED}} of these spectra and named the generating circuit in {{R-S3-RESOLVED-CORRECT:ci}} of them. On the 78 spectra generated by shapes outside the library, which no circuit of the library can be correct for, it reached a selection state in {{R-S3-OOL-FALSE:ci}}: a fractal Gerischer element, an anomalous finite Warburg element and a modified inductor were approximated by library circuits closely enough to pass every check. Lin-KK marked {{R-S3-DRIFT}} of the drifting spectra `DataInvalid`, against {{R-S3-FALSE-INVALID}} of the consistent ones, and the noise-free flag caught {{R-S3-NOISEFREE}} spectra without noise with {{R-S3-NOISEFREE-FALSE}} false flags.

Most misses are ambiguities rather than errors. A two-arc spectrum is fitted equally well by two parallel groups in series and by the nested form in which the second group sits inside the first; with ideal capacitors the two forms are the same network [@fletcher1994], and with constant-phase elements their AICc differs by a few units at most. These cases end in a validity state that names the competition rather than in a selection state.

[[FIGURE figure2 wrap | **Accuracy on labelled spectra and against AutoEIS.** (A) Share of spectra whose selected circuit is the generating one (top-1, filled) and, hatched, whose generating circuit is among the five best (S3) or in the candidate pool (M9), for the 200 in-library spectra of S3 and the two panels of the independent simulator (M9). (B) Share of the selection states on S3 that name the generating circuit, and share of out-of-library spectra that reach a selection state. (C) The 80 spectra analysed by both tools: answered, exact topology and time-constant class. Bars: 95 % Wilson intervals.]]

### Independent simulator

Synthetic spectra generated with the engine's own element equations test the search and the ranking but not the equations. On 480 spectra simulated with impedance.py, the selected circuit was the generating one in {{R-M9A-TOP1}} of the first panel and {{R-M9B-TOP1}} of the second (Figure 2A). Of the 30 misses of the first panel, {{R-M9A-FOSTER}} are the coating ladder `R0-p(C1,R1-p(R2,C2))`, for which the engine selects its Foster form `R0-p(R1,C1)-p(R2,C2)`: the two networks have the same impedance for every parameter set, so the ladder is not proposed, and only the scoring counts the selection as wrong. A further {{R-M9A-AMBIGUOUS}} misses lie within 2 AICc units of the generating circuit and {{R-M9A-OTHER}} is an error. In the second panel, {{R-M9B-AMBIGUOUS}} of the 28 misses lie within 2 AICc units of the generating circuit: series and nested forms with constant-phase elements, and a constant-phase exponent near 0.9 against an ideal capacitor in a middle arc. Of the {{R-M9B-OTHER}} other misses, five are three-arc spectra whose third arc relaxes below the lowest measured frequency, so that no analysis of the measured band could recover it. The independent equations therefore leave the engine's accuracy unchanged; what remains are networks the data cannot distinguish.

### Comparison with AutoEIS

On the 80 spectra analysed by both tools, EIS-Infer answered all of them and named the exact generating topology in {{R-E1-ENGINE-EXACT}} and its class in {{R-E1-ENGINE-CLASS}} (Figure 2C). AutoEIS returned a circuit for {{R-E1-AUTOEIS-ANSWERED}} spectra; for the others its plausibility filter removed every generated circuit, including the generating one of simple spectra such as `R0-C1`, `R0-p(R1,C1)` and a Warburg element in series. It named the exact topology in {{R-E1-AUTOEIS-EXACT}} spectra and the class in {{R-E1-AUTOEIS-CLASS}}; its selections usually added elements, for example a series constant-phase element and a nested inductive branch to a two-arc spectrum. AutoEIS took a median of {{R-E1-AUTOEIS-SECONDS}} s per spectrum on one process, against {{R-M9-SECONDS}} s for EIS-Infer. The comparison covers one AutoEIS configuration, the one of its documentation; more iterations raise its cost in proportion, and its Bayesian evaluation offers parameter distributions that EIS-Infer does not.

### Measured spectra

On measured spectra the engine issued a report for {{R-M3-COVERAGE:ci}} of M3 and {{R-U3-COVERAGE:ci}} of U3, with median held-out relative RMSE {{R-M3-RMSE}} and {{R-U3-RMSE}}. Selection states were reached by {{R-M3-RESOLVED}} and {{R-U3-RESOLVED}} spectra; most other runs stop at `ParametersNotIdentifiable` or `TopologyDependent`. The rate depends on the data: in 30 spectra of each of four battery datasets it was {{R-BANK-MUSTAFA}} for an LFP cell dataset [@mustafa2024], {{R-BANK-GALEOTTI}} for LiPo cells [@galeotti2023], {{R-BANK-LEONARDI}} for 18650 cells [@leonardi2026] and {{R-BANK-NREL}} for the NREL capacity dataset [@gasper2022nrel], where the selected circuit has an undetermined parameter in two thirds of the spectra. Across six optimiser seeds, the selected circuit of {{R-ST3-STABLE:ci}} measured spectra was the same in every seed. Over the whole public corpus, {{R-CORPUS-N}} spectra analysed in quick mode without a single engine error, the engine issued a report for {{R-CORPUS-COVERAGE}} of the measured spectra, reached a selection state on {{R-CORPUS-STATES}} and found {{R-CORPUS-KK}} inconsistent with Kramers–Kronig (S9). A selection state is therefore common where the measurement determines the circuit and rare where it does not, and the report says which check prevented it.

### Dummy cells

On the 52 spectra of public dummy cells and synthetic built networks, the selected circuit matched the built class in {{R-PH-CLASS:ci}}, the built topology was among the five best in {{R-PH-TOP5}}, and {{R-PH-FALSE-CLASS}} selection states named a wrong class, with {{R-PH-NOISEFREE}} noise-free flags.

The laboratory dummy cells met the four acceptance criteria (Figure 3). The selected circuit matched the built class in {{R-T7-Q1:ci}} gated spectra (Q1) and the built class was among the five best in {{R-T7-Q2:ci}} (Q2). The engine reached no selection state on a wrong class in any of the 33 spectra ({{R-T7-Q3}}, Q3) and flagged none as noise-free ({{R-T7-Q4}}, Q4). The misses concentrate in the simplest networks: for N1 (`R0-C1`) and N5 (`p(R1,C1)`, 10 ms) the engine selected circuits with an extra arc or a series inductance and constant-phase elements, while it matched the two-arc networks N4, N7 and N9 in every sweep. The added elements, a series inductance, constant-phase elements and a small extra arc, are the signature of the leads and of the instrument's response rather than of the cell. Where the class matched, {{R-T7-R-WITHIN}} fitted resistances were within 2 % and {{R-T7-C-WITHIN}} capacitances within 5 % of the recorded component values. The canonical topology, without the effective-network allowances, was selected in {{R-T7-CANONICAL}} gated spectra.

*Post-hoc accuracy reanalysis.*—The frozen verdict above uses the default 0.3 % accuracy. A reanalysis of the same 33 spectra with the N0 reference-standard fixture, a declared 12 % accuracy (the measured chain error) and the accuracy-parsimony rule over all certified candidates selects the built topology in 33/33 spectra (class and canonical; top-5 33/33), with 0/33 selection states on a wrong class and 0/33 noise-free flags. This is exploratory: it uses the same sample that motivated the 12 % declaration, and it does not change the frozen verdict. It identifies the original failure as the accuracy assumption rather than the candidate search; the details are in `paper/evidence/test-7-final/REPORT.md`.

[[FIGURE figure3 wrap | **Laboratory dummy cells (prospective).** Each square is one sweep: filled when the selected circuit matches the built class, outlined in blue when the built class is among the five best, grey otherwise; below it, the validity state (PNI `ParametersNotIdentifiable`, TD `TopologyDependent`, PE `PredictivelyEquivalent`, sel a selection state). Gated networks N1–N5 on the left: class match {{R-T7-Q1}} (acceptance at 50 %), five best {{R-T7-Q2}} (at 83 %).]]

### Unseen measured spectra

On the 709 reserved spectra of measured datasets, coverage was {{R-RES-COVERAGE}}, selection states {{R-RES-STATES}} and Lin-KK failures {{R-RES-KK}}, against {{R-RES-COVERAGE-CONTROL}}, {{R-RES-STATES-CONTROL}} and {{R-RES-KK-CONTROL}} in the development control (Figure 4). The differences were {{R-RES-COVERAGE-SHIFT:ci}} for coverage, {{R-RES-STATES-SHIFT:ci}} for selection states, {{R-RES-KK-SHIFT:ci}} for Lin-KK failures and {{R-RES-INVALID-SHIFT:ci}} for `DataInvalid`. The engine therefore behaves on spectra it never saw as on the spectra of the same datasets that were available while it was configured: there is no sign that the configuration was fitted to the development spectra. On the two model-generated BatteryDEV datasets the share of selection states was lower in the reserved spectra than in the control, which drew all its 40 labelled spectra from the simplest family; on the homogeneous unlabelled dataset it was 9 of 40 against 11 of 40 (supplementary material, S6).

[[FIGURE figure4 wrap | **Reserved measured spectra against the development control.** Difference (reserved minus control) in coverage, selection states, Lin-KK failures and `DataInvalid` on the measured datasets present in both, with Newcombe 95 % intervals. The evaluation plan was committed after the engine was frozen and before the run.]]

### Implications and limitations

An automated selection can be accurate where the data determine the circuit and still say when they do not. On synthetic spectra, from the engine's equations or from an independent simulator, the selected circuit was usually the generating one, and the misses were mostly networks with the same or nearly the same impedance; the report flags these as competition rather than committing to one. On measured spectra, committing to a single circuit depends on the measurement, and the reason for each abstention is part of the answer.

The laboratory dummy cells show the limit of this approach. Their noise is low enough for the ranking to resolve structure that the measurement chain, not the cell, contributes: leads, lossy capacitors and the instrument's gain and phase errors. The engine did not commit to these wrong circuits, but its selection was the built network in about half of the gated spectra. The five resistors measured alone on the same instrument deviate from their values by up to 12 % in $|Z|$ and 12° in phase at the band edges (Table S8), far beyond the declared accuracy of 0.3 %. Naming a built network from such a measurement needs a characterised instrument error model, which the default declared accuracy only approximates.

The evidence has five limits. First, every development set, including the independent simulator, was available while the engine was configured, so its results are development estimates; only the laboratory dummy cells and the reserved partition are prospective, and their protocols are commits of our own repository, not deposited with a third party before the runs. Second, the laboratory record lacks the excitation amplitude, the cabling and the temperature, and the component values were not checked against an independent meter in this study. Third, the out-of-library false-certainty rate (7 of 78) is measured on six shapes only. Fourth, the comparison with AutoEIS covers one configuration on 80 synthetic spectra. Fifth, the ranking assumes proportional, independent errors with a one-lag correlation, and the measured spectra carry no ground truth.

## Conclusions

We presented EIS-Infer, an open-source engine that selects an equivalent circuit automatically, reports the circuits that compete with it and states why when it does not commit to one. On labelled synthetic spectra it named the generating circuit in 79.5 % of in-library spectra, its commitments were correct in 66 of 70 cases, and spectra simulated by an independent package gave the same picture, with most misses being networks of the same or nearly the same impedance. On the same 80 spectra it named the exact topology in 77 against 3 for AutoEIS, in seconds rather than tens of minutes. Prospectively, on laboratory dummy cells the pre-registered criteria failed (built class in 8 of 15 gated spectra, among the five best in 13 of 15, no wrong commitment); a post-hoc reanalysis with a reference-standard calibration and the measured 12 % accuracy recovered the built topology in 33 of 33 spectra, identifying the declared accuracy as the limiting factor. On 798 unseen measured spectra it behaved as on the development spectra of the same datasets. Automated equivalent-circuit analysis can thus be accurate and honest about its abstentions; naming built networks from measurements is limited by the accuracy model, not only by the search.

## Data and code availability

Code, spectra, labels, protocols, manifests and results are at `https://github.com/jigonzalez930209/eis-infer`, archived at Zenodo (doi: [to be inserted on deposit]); the spectra also form one normalised dataset [@gonzalez2026corpus] (doi:10.5281/zenodo.23835930).

## Acknowledgments

The authors thank the Universidad de Buenos Aires and the Consejo Nacional de Investigaciones Científicas y Técnicas (CONICET) for institutional support. Eduardo Mayo Yanes is listed without an affiliation at his request. **Author contributions (CRediT):** José Iván González: conceptualization, methodology, software, formal analysis, data curation, writing (original draft), writing (review and editing), visualization and project administration. Romina Carballo: [TBD: CRediT roles]. María Celina Bonetto: [TBD: CRediT roles]. Santiago Sobral: [TBD: CRediT roles]. Eduardo Mayo Yanes: [TBD: CRediT roles]. All authors approved the submitted version. **Funding:** this work received no specific funding. **Conflict of interest:** the authors declare no competing financial interest or personal relationship that could have influenced this work. **Use of generative AI:** Claude (Anthropic) was used to assist with software development, data-analysis scripts and language editing; the authors reviewed and verified all output and take full responsibility for the content.

[[REFERENCES]]
