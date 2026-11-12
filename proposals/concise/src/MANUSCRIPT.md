<!--
Proposal A (concise). Same content and claims as paper/MANUSCRIPT.md, main text
cut to about 10 000 words. What leaves the main text goes, verbatim, to the
supplement (S10, S17, S18, S21; see src/SUPPLEMENT.md). Blocks marked "include"
are copied from production at build time; blocks marked "derived" were
shortened by hand and are flagged by `proposals.py check` when production
changes. Build: python3 scripts/paper/proposals.py all concise
-->
<!-- include block MANUSCRIPT "Topological instability and parameter identifiability in an automated equivalent-circuit analysis engine" -->

<!-- include block MANUSCRIPT "Abstract" -->

<!-- include block MANUSCRIPT "Introduction" -->

<!-- include block MANUSCRIPT "One spectrum, several plausible circuits" -->

<!-- include block MANUSCRIPT "Why a top-1 answer is not enough" -->

<!-- include block MANUSCRIPT "What existing tools do" -->

<!-- derived block MANUSCRIPT "Thesis and findings" sha=3da27c26668a -->
### Thesis and findings

The thesis of this paper is that automated equivalent-circuit selection is a multimodel inference conditioned on the library, the search, the error model and the measured band, and that it should be reported as one, not as the identification of a mechanism. The contribution is methodological, not a better selector. The individual tools are established (Table 1); what is new is the evidence, measured with one engine, EIS-Infer (the open-source software released with this paper), for five propositions that a single-circuit report hides:

1. **The winner is more stable than the competition.** Across every sample evaluated here, the selected circuit survives a change of seed far more often than the five-model set, and more often than the set of circuits the data support within the ΔAICc window.
2. **Fixing the candidate pool removes most of the instability.** With every seed fitting the same candidates, the spectra whose best-ranked circuit changes between seeds fall from 21 to 6 of 100. The ranking criterion, deterministic for given fits, is a separate sensitivity and is reported apart.
3. **A stable topology is not an identifiable one.** Stable selections often contain parameters that the data do not determine.
4. **Predictive disagreement is not predictive error.** Competing circuits can disagree where none of them is wrong, and agree where all of them are.
5. **Abstention is part of the inference.** A single computationally supported circuit is precise where it can be checked, but measured spectra rarely support one.

Two technical elements make these propositions auditable. Nesting-consistent fitting turns a mathematical property, a circuit never fits worse than a circuit it contains, into a check of the optimiser. A sealed test, whose protocol, sample, gates and analysis code were committed before the engine was built, measures the verdicts prospectively, and two further sealed tests, on dummy cells from the literature and from our laboratory, fail their topology gates: on measurements far more precise than they are accurate, the ranking prefers a larger effective representation of the measured assembly to the nominal schematic, and it never certifies a wrong network.

**Table 1. What existing practice reports, and what the multimodel report adds.**

| object | common practice | this work |
| --- | --- | --- |
| candidates | one circuit chosen by the analyst, or a generated list ranked by one rule [@zhang2023autoeis] | declared library, DRT-derived and neighbouring candidates; raw and policy Top-5 |
| optimisation | one fit, or a multistart whose spread is not reported [@murbach2020; @yrjana2022pyimpspec] | 1 024 starts per candidate and several seeds; changes between seeds classified by cause |
| model choice | lowest residual or χ² | an effective AICc, a quasi-likelihood form adjusted for correlated residuals; the support set is reported, not only the winner |
| prediction | in-band residual of the chosen fit | disagreement of the Top-5 on held-out frequencies |
| parameters | confidence intervals of one circuit | within-model identifiability and cross-model interpretation, kept apart |
| no answer | rarely reported | validity states with reason codes; a sealed prospective test |

The paper does not claim a leaderboard against other software, a unique physical mechanism or structural identifiability. The circuit library is a declared prior, the reference circuit is fitted outside the ranking, and the labels of public datasets are labels, not adjudicated truths. The work validates computational inference, not electrochemical mechanism: its only physical check is the small dummy-cell test, and no mechanism-controlled electrochemical measurement was made. The instability is measured with one engine; the external controls compare fits, not searches.

<!-- include block MANUSCRIPT "Terms used throughout" -->

<!-- include block MANUSCRIPT "Methods" -->

<!-- include block MANUSCRIPT "Data partitions and governance" -->

<!-- include block MANUSCRIPT "Impedance, circuits and candidates" -->

<!-- derived block MANUSCRIPT "Measurement quality and training sufficiency" sha=5f0c97b3ca7f -->
### Measurement quality and training sufficiency

Measurement quality and the Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model of Agarwal et al. [@agarwal1992], are evaluated on the full ingested spectrum before any split, so that held-out frequencies are not mistaken for acquisition gaps. The quality score is a descriptive penalty (points, span, gaps, outliers, noise, drift and similar defects), not a probability. Lin-KK decides consistency, with a runs test on the signs of its residuals separating structure from noise; it also detects an impedance that drifts over the sweep and flags spectra without measurement noise (criteria and thresholds in the supplementary material, S18).

`DataInvalid` therefore records a **measurement-validity concern**: failed quality control, a Kramers–Kronig inconsistency that is not confined to one edge, or drift. It does not prove the measurement wrong, and a drifting spectrum still receives its model set. When a held-out split is requested, a training subset that is too short, too narrow or too sparse is reported as `TrainSubsetInsufficient`, never as `DataInvalid` (S18); a spectrum analysed without a split cannot receive this state.

<!-- derived block MANUSCRIPT "Fitting and certification" sha=239fedbc596a -->
### Fitting and certification

Each candidate is fitted by Levenberg–Marquardt multistart (1 024 starts, log-uniform over the parameter boxes, root seed 42) with an analytic Jacobian [@marquardt1963; @boukamp1986], minimising the normalised complex residual

$$
RSS(\theta) = \sum_{i=1}^{N} \left| \frac{Z_i^{\mathrm{obs}} - Z_i^{\mathrm{model}}(\theta)}{|Z_i^{\mathrm{obs}}|} \right|^2 ,
\tag{1}
$$

with relative RMSE $\sqrt{RSS/N}$. A fit is **certified** when the objective, the residuals and the parameters are finite, no parameter sits at a bound, the optimiser converged and the relative RMSE is at most 0.1. Certification is stricter than **admissibility**, the bar for ranking and for the support set: a fit is admissible when it converged, its residuals are finite, it was not discarded and its relative RMSE is at most 0.1. A parameter at a bound therefore removes a fit from the certified set but not from the ranking. It counts as not determined, so a primary model that carries one stops at `ParametersNotIdentifiable`. Certification is an internal acceptance check, not a physical validation; the results that depend on the 0.1 limit are reported over a range of limits (supplementary material, S7).

<!-- derived block MANUSCRIPT "Ranking and its assumptions" sha=f14ae757c4dc -->
### Ranking and its assumptions

**The ranking statistic.** Candidates are ranked by an effective AICc, a quasi-likelihood form of the corrected Akaike information criterion [@akaike1974; @hurvich1989; @burnham2002] adjusted for serially correlated residuals, with two real observations per frequency. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019]; equation (2) adds to that setting an approximate correction for serial correlation:

$$
\mathrm{AIC}_c^{\mathrm{eff}} = \frac{n}{\hat c} \ln\left(\frac{RSS}{n}\right) + 2k + \frac{2k(k+1)}{n - k - 1}, \qquad n = 2N, \quad \hat c = \frac{1}{f}.
\tag{2}
$$

Equation (2) follows the QAICc form of Burnham and Anderson [@burnham2002], with the variance-inflation factor $\hat c$ used as an approximate correction for serial correlation across frequency rather than for overdispersion; the small-sample term keeps the nominal $n$. The effective fraction $f = (1-\rho)/(1+\rho)$, floored at 0.2, comes from the lag-one correlation $\rho$ implied by the sign changes of the Lin-KK residuals [@sheppard1899]; because that model does not depend on the candidate, one common factor applies to every candidate. A spectrum without measurement noise keeps $f = 1$ with a residual floor, so that among exact fits the parameter count decides. The thresholds 2 and 8 are declared policy values on this adjusted scale, not re-calibrated. AICc and ΔAICc denote the effective values of equation (2) throughout, and $k$ counts the circuit parameters only. Equation (2) is a declared, approximate correction, not a full error model; its derivation and approximations are in the supplementary material (S18).

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for a proportional error model: zero-mean Gaussian errors of the real and imaginary parts, independent of each other, with a standard deviation proportional to $|Z_i^{\mathrm{obs}}|$ and a common, unknown scale [@orazem2008; @agarwal1992]. Proportional noise is assumed, not measured, and correlation across frequencies is discounted through one lag only; when it is significant (runs test $z < -1.96$ on a noisy spectrum), the ranking is still reported but no single circuit is named (`NoiseCorrelated`, Table 3). The ΔAICc values are therefore read conditionally on the library and on this error model; they are not probabilities of a circuit. The sensitivity to these choices is measured directly: changing to unit weighting changes the Top-1 for 16 of 30 spectra (supplementary material, S10), and ranking the same fits by AICc instead of minimum RMSE changes the generating-topology recovery from {{R-HARMONIZED-147-ENGINE}} to {{R-HARMONIZED-147-AICC}}.

The **raw Top-5** is the order of equation (2) after admissibility and removal of duplicates. The default parsimony window promotes, within ΔAICc 8 of the best model, the candidate with fewer parameters, but never across an evidenced diffusion drop. Adequacy comes before parsimony: if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. The **policy Top-5** applies this window and is reported beside the raw one.

The **support set** is the admissible candidates within ΔAICc 8 of the best, the primary model always included. It is descriptive and assigns no probability. A model is set aside from it when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Instrument-accuracy mode.** An optional, exploratory mode (`--instrument-accuracy`), off by default, also judges the models against a declared relative accuracy floor of the measurement, 0.003 of $|Z|$ [@biologic2019an54]: on precise measured spectra it prefers the smallest submodel of the AICc winner that fits within that floor, and it reserves a candidate slot for the ideal two-arc network. Every result outside the physical-circuit analysis is from the default engine, whose reports the mode leaves byte-identical (supplementary material, S21).

<!-- include block MANUSCRIPT "Refining the pool" -->

<!-- derived block MANUSCRIPT "Stability, prediction and identifiability" sha=d11bd823352a -->
### Stability, prediction and identifiability

Stability uses a frozen panel of 11 seeds (20 for the critical audit), each with 1 024 starts and its own random stream, aggregated by canonical topology. The design and replication samples and the sealed stability subset run in full mode; the critical 20-seed campaign runs in the engine's quick mode, with a smaller library budget and no structural enumeration (supplementary material, S18). Every pair of seeds whose selected circuit differs is classified by the engine as an **AICc-order change** (each seed's selection is in the other seed's raw Top-5, in a different order), a **candidate-set change** (one seed's selection is absent from the other seed's raw Top-5) or an alias; a finer decomposition over the whole fitted pool separates selections that were not generated, not certified or ranked lower (S10). Top-5 agreement is the Jaccard overlap and the spread of the selection is the entropy of the seed vote (S18); both are descriptive, and seed frequency is never read as a probability.

For prediction, a deterministic split holds out 20 % of the frequencies inside the measured band (band tails and extrapolation are reported separately); the pipeline fits and selects on the training indices only. For the raw Top-5 set $\mathcal{T}_5$, the disagreement at a held-out frequency is

$$
D(\omega) = \max_{m \in \mathcal{T}_5} d_m(\omega) - \min_{m \in \mathcal{T}_5} d_m(\omega),
\tag{3}
$$

where $d_m$ is the response of model $m$. The decision uses its modulus relative to the impedance, $\max_\omega |\Delta Z(\omega)| / |Z(\omega)|$. The held-out layer has a limited role. An in-band held-out point is an interpolation that a flexible circuit passes easily, so it does not validate a topology, and the spread is not an interval, so it does not calibrate uncertainty. It answers one question, whether the competing hypotheses have observable consequences inside the measured band. The 20 % limit on the spread is a declared value, not one calibrated against error.

**Parameters** are diagnosed on two separate layers. For the decision, profile likelihood is the criterion: every admissible model within ΔAICc 8 of the best (at most five) is refitted with each parameter fixed at half and at twice its value, and the parameter counts as identifiable only when both refits exceed the 95 % likelihood-ratio threshold $RSS + 3.84\,RSS/(2N-k)$, that is, when the data determine it within a factor of two (S18). A parameter at its bound, or with a failed refit, counts as not determined. A model is identifiable only when all its parameters are, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. For the descriptive identifiability campaign, the weighted Jacobian rank, the relative covariance and the bootstrap [@raue2009; @efron1979] assign `within_model_stable`, `bound_limited` or `not_identifiable`. Across circuits, a **cross-topology flag** (`topology_dependent` in the report) marks a parameter whose interval does not overlap with the parameter of the same positional name in another Top-5 circuit; it is an interpretational flag, distinct from the `TopologyDependent` validity state (Table 3). Both layers are screening states, not calibrated against a ground truth of identifiability (S8). Parameters are never averaged across circuits.

<!-- include block MANUSCRIPT "External controls" -->

<!-- derived block MANUSCRIPT "Re-evaluation sets and the sealed tests" sha=5e60f8fe5f7f -->
### Re-evaluation sets and the sealed tests

Four re-evaluation sets of 100 to 150 spectra were frozen apart from the development data and opened while the engine was developed; their values are development estimates, not confirmations, and they are reported in the supplementary material (S17).

The **sealed test** is the only prospective evaluation, and it is a within-domain test. Its protocol fixed the sample, the endpoints, the gates and the analysis code before the engine was built, and was committed to the public repository; the engine binary and the hash of the analysis code were bound to it in a separate pushed commit, and the test was opened once. It was the fourth sealed sample of the project: three earlier samples, opened once each on earlier versions of the engine, failed their gates (supplementary material), and the released engine is the first that passed. It has three parts, frozen with a recorded seed: S, 330 labelled synthetic spectra from a sealed generator draw (240 from 20 library circuits and 90 from six out-of-library shapes, with no noise or with proportional, floor-type, serially correlated or drifting noise); M, 150 never-opened spectra of two measured datasets (`soec-graz-stack` [@subotic2023soec], `metsupercap-edlc` [@zucca2025metsupercap]); and U, 150 never-opened spectra of 19 further measured datasets [@selim2026ammonia; @bera2026bronze; @buchicchio2022; @monrealtrigo2026candida; @mclamore2024cavallaro; @taubmann2026flexum; @xu2020graphene; @jaric2024mmp2; @roy2026lic; @rashid2023aging; @saha2007nasa; @osullivan2024neural; @marrero2025organ; @dellosa2025single; @wang2025skin; @falagario2026tissue; @kollmeyer2018; @moertelmaier2025cells21700; @zhang2020zhu]. Every dataset of M and U had other spectra available during development, so the test measures transfer to unseen spectra of known measurement domains, not to a new laboratory, instrument or chemistry. A stability subset of 60 spectra (30 of M, 30 of U) is run with 11 seeds; S, M and U are run once with the split of the re-evaluation sets. Spectra of S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent).

Each endpoint has a pass criterion fixed in the protocol (its gate), and all of them had to pass (Table 5): generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). The comparator is a build named in the protocol, the engine's preceding release, run with the same configuration. **One gate was amended.** The protocol's coverage gate for U was an absolute 90 %; before the opening, and without access to the sealed spectra, it was replaced in a recorded deviation by superiority over the comparator. Both gates are reported, and under the original one E7 fails.

**The physical-circuit test.** A second sealed test, a prospective stress test rather than a performance validation, runs the released engine on public measurements of electrical networks built from discrete components, whose topology is known by construction and whose noise and parasitics are those of a real instrument; its protocol, analysis code and populations were committed before any run, the inputs and the binary were bound in a separate pushed commit, and it was opened once. D1 is a Randles dummy cell, `R0-p(R1,C1)` with nominal 100 Ω, 1 kΩ and 1 µF, measured eight times with a potentiostat from 100 kHz to 0.1 Hz [@miranda2026dummy]. D2 is the Beaunier model of a coating [@beaunier1976], `p(C1,R1-p(R2,C2))` with resistances of gigaohms, measured by a pulse method and by a high-impedance analyser [@lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3]. D3, a secondary population with no gate, adds a diode to a series RC [@lentka2021diode]. Every spectrum is run with 11 seeds, full mode and no split. The test passes when, on the 11 spectra of D1 and D2, the Top-1 has the constructed canonical topology for at least 75 % (P1), the constructed topology is in the raw Top-5 of every spectrum (P2), no `Resolved` verdict names a wrong network (P3), and no spectrum is flagged as noise-free (P4). Two deviations were recorded before the opening (S21).

**The laboratory dummy-cell test.** A third sealed test was frozen and pushed before any engine had seen its spectra: 18 spectra of networks built from discrete components and measured in our laboratory, whose nominal values were not recorded. Ten are networks the library can name (series RC, parallel RC, two RC arcs; L1–L3); seven place an inductor in parallel with a capacitor, which the library cannot express; one network was not recorded. The protocol's candidate is the instrument-accuracy mode and its comparator the released engine, both with 11 seeds, full mode and no split. The yardstick is the effective network: the constructed network up to a response-equivalent form, a lead inductance and a lossy capacitor. The test passes when the Top-1 is that network for at least 75 % of L1–L3 (Q1), it is in the raw Top-5 of at least 90 % (Q2), no `Resolved` verdict names a wrong network (Q3) and no spectrum is flagged as noise-free (Q4) (S21).

<!-- derived block MANUSCRIPT "Report status and decision states" sha=f8d0cd0696a4 -->
### Report status and decision states

The operational status is `Valid` (a certified, identifiable fit that separates the competing hypotheses), `Qualified` (a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses) or `Rejected` (no convergent, identifiable candidate with an acceptable fit). A spectrum counts as answered unless its status is `Rejected` or its training subset is structurally insufficient. **Coverage** in this paper is report coverage, the share of spectra that receive a model set and a reason code; it is not the share that is `Resolved`, which is reported separately.

The validity checks run in a fixed order and the first that holds sets the state (Figure 1B, Table 3). The competition checks (5, 7 and 8) read the support set and apply only when it holds more than one topology. State counts are therefore order-dependent; every condition is also evaluated on its own, and their co-occurrence on the design sample is in the supplementary material (S10). A spectrum is `StableSelection` when its modal Top-1 circuit appears in at least 80 % of the seeds, the structural class of that circuit in at least 80 % and the mean Top-5 Jaccard overlap is at least 0.80; it is `NoConsensus` when the modal circuit appears in fewer than half of the seeds, and `AmbiguousSelection` otherwise. A stable consensus is agreement between seeds, not a validity verdict.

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

---

<!-- derived block MANUSCRIPT "Results" sha=b263c7c9e55e -->
## Results

Table 4 gives the headline outcomes. The main text reports three experiments: the stability of the selection across seeds, with its causes; the sealed test of the verdicts; and the test on physical circuits of known construction. The ablations of the ranking rule, the error weighting, the start budget and the candidate sources change the selected circuit (supplementary material, S22, Table S4), one more reason to report the competing set.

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

<!-- include block MANUSCRIPT "Fitting agrees with independent tools" -->

<!-- include block MANUSCRIPT "A real spectrum, read through the report" -->

<!-- include block MANUSCRIPT "The best-ranked circuit is more stable than the model set" -->

<!-- include block MANUSCRIPT "Competing circuits can predict alike or differently" -->

<!-- include block MANUSCRIPT "Parameter interpretation depends on the circuit" -->

<!-- derived block MANUSCRIPT "How often a spectrum is Resolved" sha=8192b4a7e7b7 -->
### How often a spectrum is Resolved

`Resolved` is reached by 47.9 % of the noisy synthetic development runs, by 2.7 % of the measured development runs (44 of 1 653), and by 10 % to 20 % of the runs of the other partitions; on the noise-free held-out set it does not imply agreement with the label (supplementary material, S17). Most of the other runs stop at `ParametersNotIdentifiable` (1 329 of the 3 300 design runs: a parameter of the primary model is not determined within a factor of two by its profile likelihood) or at `TopologyDependent` (912). The state is seed-dependent: 231 of the 300 design spectra receive the same state in all 11 seeds. `PredictionUnstable` decided once in the 630 spectra of the sealed test: competing circuits that fit the same band within ΔAICc 8 rarely differ by 20 % inside it, so predictive disagreement is reported as a descriptive envelope (equation 3), not as an effective decision axis.

`Resolved` depends on the decision thresholds. Reclassifying the 3 300 stored design runs without refitting gives 26.2 % at a support window of ΔAICc 2, 15.6 % at 4, 13.2 % at the default 8 and 10.8 % at 16. The relative-RMSE limit is less consequential above the default value: on the 2 706 runs that are not noise-free, the rate is 10.3 % at 0.05 and 11.1 % at 0.075, 0.1, 0.15 and 0.2. The default fit limit therefore sits on a plateau, while the support window is the threshold that decides most single-circuit verdicts (supplementary material, S7).

On the 20-seed critical sample the consensus axis gives {{R-CONSENSUS-STABLE}} `StableSelection`, {{R-CONSENSUS-AMBIGUOUS}} `AmbiguousSelection` and {{R-CONSENSUS-NONE}} `NoConsensus`, but no spectrum passes every check of the validity axis; three fail only the last, because their residuals are correlated. Agreement between seeds is not validity: 56 stable selections have a primary model with a parameter that the data do not determine, and 22 are topology-dependent.

<!-- derived block MANUSCRIPT "The sealed test" sha=071b8102ecef -->
### The sealed test

Seven of the eight endpoints passed their gates as frozen; E7, report coverage on U, failed its frozen absolute gate and passed only the superiority gate that replaced it before the opening (Table 5). On the 200 in-library KK-consistent synthetic spectra the engine selects the generating circuit for {{R-T4-E1-ENGINE}}, against {{R-T4-E1-COMPARATOR}} for the comparator (difference +7.5 points, 95 % Newcombe interval for paired proportions +1.7 to +13.3). Its single-circuit verdict is rare but precise on these spectra: `Resolved` was issued 65 times and named the generating topology in {{R-T4-E3}} (Wilson lower bound 0.81), and was issued for only {{R-T4-E4}} out-of-library spectra. This is a synthetic-topology precision: it measures recovery of the generating syntax under the declared library, not the identification of a mechanism. The Lin-KK judgements work as intended on known data: {{R-T4-E5-DETECTED}} drifting spectra are `DataInvalid` against {{R-T4-E5-FALSE}} KK-consistent ones, and the noise-free flag marks {{R-T4-E8-FLAGGED}} exact spectra and {{R-T4-E8-FALSE}} noisy ones. The canonical Top-1 is stable in all 11 seeds for {{R-T4-E2-ENGINE}} spectra of the stability subset, against {{R-T4-E2-COMPARATOR}} (one-sided exact McNemar $p$ = {{R-T4-E2-P}}).

On measured spectra the engine issued a report for {{R-T4-E6-COVERAGE}} of M (median held-out relative RMSE {{R-T4-E6-RMSE}}) and {{R-T4-E7-COVERAGE}} of U ({{R-T4-E7-RMSE}}), against {{R-T4-E7-COMPARATOR}} for the comparator, which answered no spectrum that the engine left unanswered ($p$ = {{R-T4-E7-P}}). The 90 % report-coverage target is reached on M and not on U. Of the 36 unanswered spectra of U, 23 are `DataInvalid`, including all 14 NASA battery spectra, whose Lin-KK residual is at least 2 % across the band (supplementary material, S17). Where it answered, the engine rarely named one circuit: 8 of the 150 U spectra and none of M are `Resolved`, and most stop at `ParametersNotIdentifiable` (55 and 77) or `TopologyDependent` (26 and 41). In the 132 measured spectra that stop at `ParametersNotIdentifiable`, the undetermined parameters include a resistance, a capacitance, a CPE coefficient or a diffusion parameter in 103; the parasitic inductance is never the only cause (supplementary material, S17).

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

The re-evaluation sets used in development agree with these values (supplementary material, S17, Figure S5). A single-seed full-mode run took a median of 80 to 130 s per spectrum on one core, about six times the comparator, and a multiseed report multiplies this: the full report is an offline analysis.

<!-- derived block MANUSCRIPT "Physical circuits of known topology" sha=dca10fc72598 -->
### Physical circuits of known topology

Three references are kept apart in this section. The **schematic topology** is the network as drawn and built from nominal components. The **effective electrical network** is the schematic with the measurable parasitic elements of the assembly: lead inductance, the dielectric loss of a capacitor and the response of the instrument. A **response-equivalent representation** is another circuit syntax with the same impedance for every parameter set, such as the Voigt and ladder forms of a two-arc network. The frozen gates compare the Top-1 with the schematic topology under canonical equality, so both count as misses.

The physical-circuit test fails (supplementary material, S21). On the 11 spectra of D1 and D2 the Top-1 is never the schematic topology ({{R-T5-P1}}), and the schematic topology is in no raw Top-5 ({{R-T5-P2}}). P3 and P4 pass: no run is `Resolved`, so no single-circuit verdict names a wrong network, and no measurement is taken for a model-generated curve.

**Where the analysis departs from the schematic.** A post-hoc reading of each stage of the primary runs (supplementary material, S21) places the departure on D1 in the ranking. Every D1 spectrum passes quality control and Lin-KK, the DRT places the main relaxation at 159 to 163 Hz, where $1/(2\pi R_1 C_1)$ is 159 Hz, and the built network is fitted in every run; but on the cleanest spectra its residual is {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, systematic and largest above 1 kHz (Figure 5B), where the leads, the dielectric loss of the capacitor and the phase response of the instrument act. The information criterion counts that structure: the selection keeps the built elements within part tolerance in {{R-T5-D1-ELEMENTS}} runs and adds a series inductance and a small arc (Figure 5C). On the two high-impedance analyser spectra of D2 the departure comes earlier, in candidate generation: the DRT resolves no peak, and the ideal two-arc network enters the pool only in CPE versions.

The misfit of the built network, about 0.2 % of |Z|, is below the tightest accuracy contours that instrument makers publish [@biologic2019an54] yet several times the noise, and the default error model has a noise term and no accuracy term. The statistically preferred circuit of the measured assembly, cell, leads and instrument, need not equal the nominal schematic. The test therefore does not show that the engine recovers schematic topologies, and the validity cascade certified none of these selections.

[[FIG09]]

**Exploratory re-evaluation.** The instrument-accuracy mode was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. Its selection rule applies to {{R-ACC-PHYS-RULE}} spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within {{R-ACC-PHYS-ELEMENT-ERR}} of their nominal values (Figure 5). Accepting a response-equivalent form, a lead inductance and a capacitor's loss, the nominal network is the Top-1 for {{R-ACC-PHYS-CLASS}} spectra of D1 and D2 with the mode, against {{R-ACC-PHYS-CLASS-DEFAULT}} by default; under the frozen canonical gates, P1 and P2 would still fail. The error model is therefore an important contributor to the departure and, on the analyser spectra, so is candidate availability. On clean battery spectra the mode removes arcs of the cell smaller than the floor, which is why it is off by default (S21).

**The laboratory dummy-cell test.** The prospective test of the accuracy mode did not support it, and it confirms the reading of the public dummy cells (S21). Neither engine passes. On the ten in-library networks the released engine's Top-1 is the effective network for {{R-T6-CLASS}} and never the exact schematic ({{R-T6-CANON}}), the built network is in its raw Top-5 for {{R-T6-TOP5}}, and it certified no network on any of the 18 spectra ({{R-T6-FALSE}} wrong `Resolved`). The mode gives the same {{R-T6-ACC-CLASS}}, places the built network in the Top-5 for {{R-T6-ACC-TOP5}}, and certified one wrong network ({{R-T6-ACC-FALSE}}): a parallel RC whose arc lies above the measured band reads as a flat 23 Ω, and the rule reduced it to a resistor and a lead inductance. On the seven networks the library cannot express, neither engine certified anything. The mode therefore stays off.

<!-- include block MANUSCRIPT "Discussion" -->

<!-- derived block MANUSCRIPT "Reproducible is not unique" sha=f3530b6ca52a -->
### Reproducible is not unique

The same binary and seed reproduce a decision trace, yet the selected circuit can change across seeds, and it changes with the ranking rule on the same fits. Exact reproducibility is therefore not inferential robustness. Topological instability and predictive disagreement are also different axes: several circuits can each be well determined and predict alike inside the band (supplementary material, S10, Figure S1), and on the critical sample 56 stable selections have a non-identifiable parameter. A report that shows only one seed's circuit hides the instability that a multiseed campaign makes measurable.

<!-- derived block MANUSCRIPT "Why a single circuit is rarely supported on measured spectra" sha=4d2c89c8d771 -->
### Why a single circuit is rarely supported on measured spectra

On measured spectra `Resolved` is rare: none of 150 in part M, 8 of 150 in part U, 2.7 % of the measured development runs and no spectrum of the 20-seed critical sample. This is not a failure to answer. Every answered spectrum received its model set, its support set and the reason why no single circuit is singled out, most often an undetermined parameter of the best circuit or competing circuits that disagree on what they can determine, and the stop is not an artefact of parasitic elements. The factor-of-two criterion and the ΔAICc 8 window are declared, conservative choices: a looser criterion would name more circuits, and the report states which check stopped each spectrum so that a reader can apply another. With a finite band and real noise, a measurement seldom supports one circuit with every parameter determined, which is the practical case for a multimodel report. It also limits what the sealed tests show: the precision of `Resolved` is known on synthetic spectra, but the default engine issued no `Resolved` verdict on the dummy cells, so its precision on physical measurements remains unmeasured.

<!-- derived block MANUSCRIPT "What the controls and the sealed tests establish" sha=ffdb0291d8b7 -->
### What the controls and the sealed tests establish

The equation and same-topology controls establish that the fitting agrees with independent tools, not that one tool ranks better. Parameter values must be read inside their circuit, because a well-determined parameter can take a different value in a competing circuit. The sealed test establishes three things on unseen data: the single-circuit verdict recovers the generating topology of synthetic spectra with high precision, the abstention states fire on the defects they name (drift, correlated noise, noise-free curves), and the engine answers more unseen measured spectra than its comparator. It does not establish that the verdict is correct on measured spectra, and it does not test a new measurement domain. The physical-circuit test, a prospective negative stress test, establishes the opposite of a recovery claim: on dummy cells measured with real instruments, the engine selected the built elements with additional structure consistent with the leads and the instrument, not the schematic, and withheld a single-circuit verdict. The laboratory dummy-cell test repeats this prospectively: the released engine named the effective network in four of ten in-library cases and certified no network, so across 30 physical spectra it never certified a wrong one. The exploratory re-evaluation points to the error model and to candidate availability as contributors; its prospective test did not reproduce the gain. The work validates computational inference, not electrochemical mechanism.

<!-- derived block MANUSCRIPT "Limitations" sha=a9fc4c5328bc -->
### Limitations

**Pre-registration.** The evidence that the protocols preceded the runs is the history of the authors' own repository, in which the protocol, the binding and the opening are separate commits. No third party timestamped them, the commit identifiers were rewritten once with every tree unchanged (S1), and the repository is archived with a DOI only as of submission. The sealed test was the fourth sealed sample: three earlier ones failed between 3 and 5 November 2026, the engine was revised after each, and the released engine passed the fourth, opened on 7 November. The pass is therefore prospective for the released engine only, the last of four attempts made within one week, not a single pre-registered trial.

**Physical validation.** The physical check is small, 12 public spectra of three dummy networks measured by others and 18 laboratory spectra whose nominal values were not recorded, and the engine failed its topology gates on both. No dummy cell with distributed elements, mechanism-controlled experiment, expert panel or third-party reproduction was performed. The precision of `Resolved` was measured on synthetic spectra generated from the element equations that the engine fits; on measured spectra `Resolved` is rare in the default engine and its correctness is unknown. The exploratory accuracy-aware mode was evaluated on the spectra it was specified with; its floor is a declared constant, not the specification of each instrument, and it removes real arcs smaller than that constant. Its prospective test on laboratory dummy cells did not support it; the next dummy-cell protocol should record the nominal values and characterise the leads and the instrument separately.

**Statistics of the ranking.** The ranking assumes proportional noise, independent real and imaginary errors and an AR(1)-like correlation across frequency estimated from one lag of the Lin-KK residual signs; the thresholds 2 and 8 are applied on the adjusted scale without re-calibration. Equation (2) was compared with the nominal AICc and the effective and nominal BIC on stored fits, but not with generalised least squares under an explicit covariance. The harmonised ranking rule (minimum RMSE) favours larger circuits by construction, and its AICc reanalysis is post hoc.

**Scope of the evidence.** Every partition but the sealed test was available during development, and the sealed test covers known measurement domains only; coverage on part U did not reach the original 90 % gate. The stability results come from one engine, and whether other automated tools show the same instability across seeds was not tested; the critical 20-seed campaign ran in quick mode on development data, although the full-mode samples show the same contrast. Of the 2 969 development spectra, 1 316 (44 %) are synthetic or noise-free, as is the whole held-out set, and the labelled denominators of the measured re-evaluation sets are small (10 and 6 spectra).

**Diagnostics and design.** The parameter states are screens, not calibrated against a ground truth of identifiability, and the cross-topology flag compares parameters by positional name. Every parameter, parasitic inductances and CPE exponents included, has the same veto in the identifiability check; treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The rate of `Resolved` was measured against the ΔAICc window and the fit limit, but not against the profile factor, the 20 % spread limit or the order of the checks; the state counts are order-dependent (co-occurrence in S10). The library and several policies are domain rules; the ablations reported cover the factors that bear on the five propositions (candidate source, start budget, weighting, ranking rule, parsimony window), not every stage of the pipeline.

<!-- include block MANUSCRIPT "A practical recommendation for EIS reporting" -->

<!-- derived block MANUSCRIPT "Conclusion" sha=e8d1e1aa9c46 -->
## Conclusion

Five propositions are supported by the evidence of this engine. The best-ranked circuit is far more stable across seeds than the five-model set, in every sample evaluated here. Most of the instability comes from the search, which candidates a seed generates and fits acceptably: fixing the candidate pool reduced the spectra with an unstable Top-1 from 21 to 6 of 100, while replacing the deterministic ranking criterion on the same fits changes the winner of 13 % of the design runs, a separate sensitivity. A stable topology can carry parameters that the data do not determine. Predictive disagreement is a divergence between hypotheses, related to but not a measure of predictive error. And abstention is part of the inference: a single computationally supported circuit is precise on synthetic spectra of known circuit, but measured spectra rarely support one, coverage on unseen measured spectra of known datasets stayed below its original target, and on 30 measured dummy-cell spectra in two sealed tests the default engine selected the built elements inside larger circuits and certified none of them. An accuracy-aware policy that recovers the nominal network on the cleanest public spectra did not reproduce the gain in its prospective test on laboratory cells, and it stays off.

A single circuit reported without its competing models and validity evidence is not an auditable inference. The defensible output is a multimodel report: the competing circuits, their stability across seeds, their disagreement on held-out frequencies, the identifiability of their parameters read inside each circuit, and a reason for every abstention. The report gives no calibrated interval, universal abstention rule or calibrated topology probability, and its verdicts still need validation on measurements of known mechanism, with the measurement chain characterised, and on an independent corpus.

---

<!-- include block MANUSCRIPT "Data and code availability" -->

<!-- include block MANUSCRIPT "Acknowledgments" -->

<!-- include block MANUSCRIPT "Supplementary material" -->
