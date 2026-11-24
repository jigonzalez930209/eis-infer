# Supplementary material

**Manuscript:** Automated equivalent-circuit selection that abstains: tests on an independent simulator, against AutoEIS and on laboratory dummy cells.

Every result comes from one build of the engine (source commit `1dda2ea`, binary SHA-256 `d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba`). Every value is computed from `paper/evidence/frozen-engine/summary.json`, the test-7 evidence and the reserved-partition evidence by the scripts named below; none is typed by hand.

## S1. Terms and configuration

**Table S1. Terms used in the paper.**

| term | meaning |
| --- | --- |
| selected circuit (top-1), five best (top-5) | the circuit the selection rule returns, and ranks 1–5 of the AICc order after duplicate spellings are removed |
| admissible fit | converged, finite residuals, relative RMSE ≤ 0.1; it can be ranked |
| certified fit | admissible, with finite parameters and none at a bound; an internal check, not a physical validation |
| support set | the certified candidates within ΔAICc 4 of the best, the selected one included; they compete with the selection and assign no probability |
| validity state | the first check of Table S3 that holds: a reason not to commit to a single circuit |
| selection state | no validity check holds (`StableSelection`, `AmbiguousSelection` or `NoConsensus` in the report, by agreement across seeds); a commitment to one circuit under the declared library and error model, not an identified mechanism |
| coverage | the share of spectra with a report (status not `Rejected`) |
| class match | on dummy cells, the built network accepted with a series inductance (leads) and a constant-phase element in place of a capacitor (lossy capacitor), up to a response-equivalent form |
| time-constant class (E1) | number of parallel groups, distributed elements and series capacitive elements, with a series inductance noted |

**Table S2. Frozen configuration.**

| item | value |
| --- | --- |
| optimiser | Levenberg–Marquardt multistart, analytic Jacobian; 1 024 log-uniform starts per candidate in full mode, 32 in quick mode; root seed 42 |
| ranking | effective AICc, equation (2) of the manuscript, effective fraction floored at 0.2 |
| parsimony | the simplest admissible candidate within ΔAICc 8 of the best, never across a distributed element the data distinguish; applied again from the selected circuit until no simpler one qualifies, the window kept on the best AICc |
| support window | ΔAICc 4 |
| instrument accuracy | 0.3 % of abs(Z), on by default; off (`--instrument-accuracy=0`) for model-generated spectra |
| calibrated measurements | fixture of equation (3) fitted to same-instrument precision resistors (`eis calibrate-standard`), applied with `--calibration`; `--require-calibration` sets `CalibrationNotIdentifiable` when no fixture is given |
| accuracy over all candidates | `--accuracy-all-candidates`, active only at a declared accuracy of at least 1 %: the certified candidate within the accuracy with the fewest parameters, then the fewest non-ideal elements, then the lowest AICc; a purely resistive circuit is never selected |
| held-out evaluation | when requested, a deterministic random log-frequency split with 20 % held out (seed 7); Lin-KK on the full spectrum |
| identifiability | profile check at half and twice each value |
| candidate sources | declared library (heuristic, literature, diffusion and ideal-capacitor tiers), DRT proposals, structural enumeration, neighbourhood search; no learned proposer |

## S2. Validity states

**Table S3. Validity states, checked in order.** The competition checks (5, 7 and 8) apply only when the support set holds more than one topology.

| order | state | meaning for the reader |
| --- | --- | --- |
| 1 | `DataInvalid` | a Kramers–Kronig inconsistency not confined to one edge, or drift |
| 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small or too narrow |
| 3 | `LibraryInsufficient` | no admissible candidate, the best fit above the absolute limit, or no exact reproduction of a noise-free spectrum |
| 4 | `OptimizationUnresolved` | too many seed runs failed (several seeds only) |
| 5 | `PredictionUnstable` | several supported topologies whose held-out spread exceeds 20 % of abs(Z) |
| 6 | `ParametersNotIdentifiable` | a parameter of the selected circuit is not determined within a factor of two or lies at its bound |
| 7 | `TopologyDependent` | several supported topologies, some identifiable and some not |
| 8 | `PredictivelyEquivalent` | several supported topologies within the spread limit, or a single run without held-out frequencies |
| 9 | `NoiseCorrelated` | serially correlated residuals (runs test z < −1.96 on a noisy spectrum) |
| – | selection state | none of the above |

The support window was calibrated on S3: at ΔAICc 8, 4 and 6 the selection states of the 200 in-library spectra were 54 (50 correct), 70 (66 correct) and 60 (56 correct), and the out-of-library spectra in a selection state 4, 7 and 6 of 78; coverage and top-1 were unchanged at every window, and at 4 the public dummy cells and seed stability were also unchanged. The window of 4 was adopted with the 10 % limit on out-of-library false certainty as the constraint.

## S3. Ranking, fitting and elements

**Effective AICc.** Equation (2) of the manuscript follows the QAICc form of Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by $\hat c = 1/f$ and the small-sample term keeps the nominal $n = 2N$; $\hat c$ is used as an approximate correction for serial correlation across frequency, not for classical overdispersion. For a stationary Gaussian AR(1) process with lag-one correlation $\rho$, two consecutive residuals change sign with probability $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$, and $f = (1-\rho)/(1+\rho)$ is the effective fraction of independent observations. The engine measures $p$ on the Lin-KK residuals [@boukamp1995; @schonleber2014; @agarwal1992], which do not depend on the candidate, so one factor serves every candidate (a factor from each candidate's residuals would reward the worst fits). Negative correlation is not credited ($p \le 1/2$) and $f \ge 0.2$, because a larger inflation points to lack of fit [@burnham2002]; a noise-free spectrum keeps $f = 1$ and a residual floor of $10^{-5}$ per observation. The parsimony window (8) is declared and the support window (4) calibrated (S2); $k$ counts the circuit parameters. The Lin-KK residuals are not pure noise and $(1-\rho)/(1+\rho)$ is the effective fraction for a mean, so equation (2) is a declared approximation, not a full error model. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019].

**What the ranking assumes.** With the modulus weighting of equation (1), minimising the RSS is maximum likelihood for zero-mean Gaussian errors of the real and imaginary parts, independent of each other, with a standard deviation proportional to $|Z|$ [@orazem2008]. Proportional noise is assumed, not measured. When the correlation across frequency is significant, the ranking is reported but no single circuit is named (`NoiseCorrelated`). ΔAICc values are conditional on the library and this error model and are not probabilities.

**Measurement checks.** Lin-KK is evaluated on the full spectrum; a runs test on its residual signs separates structure from noise, and a residual above the pass limit with random-looking signs ($z > -1.96$) is a conditional pass. A violation confined to one edge leaves the consistent band (at least two thirds of the points and two decades) to be fitted. A regressor $t_k \hat Z_k$ ($t_k$ the sweep position) detects drift (F > 15 and a change above 2.5 %). A spectrum is noise-free when its Lin-KK residual is below $10^{-5}$, or when it has at least 20 points and a residual below $6 \times 10^{-4}$ and below 0.4 times that of the half-size ladder.

**Profile check.** Each parameter of every admissible model within ΔAICc 8 (at most five) is fixed at half and at twice its value and the others are refitted; it is identifiable when both refits exceed $RSS + 3.84\,RSS/(2N-k)$, with the nominal $2N$ observations (a permissive choice). A side that would leave the parameter's box is evaluated at the box edge; a side clamped onto the fitted value and a failed refit count as not determined.

**Element impedances** ($\omega = 2\pi f$; capacitive arcs have $Z'' < 0$): $R$; $1/(j\omega C)$; $j\omega L$; CPE $1/(Q(j\omega)^n)$ with $0 < n \le 1$; Warburg $(1 - j)\,\sigma/\sqrt{\omega}$; finite Warburg open (Wo) $R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ and short (Ws) $R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$; Gerischer $R/\sqrt{1 + j\omega\tau}$. Five generalised distributed elements are implemented but opt-in and unused here.

## S4. Evaluation data

**S3, labelled synthetic spectra.** 330 spectra: 240 from the 20 library circuits `R0-C1`, `R0-CPE1`, `R0-G1`, `R0-Ws1`, `R0-p(R1,C1)`, `R0-p(R1,CPE1)`, `R0-L0-p(R1,C1)`, `R0-L0-p(R1,CPE1)`, `R0-p(R1,W1)`, `R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`, `R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-Wo1`, `R0-p(R1,CPE1)-Ws1`, `R0-p(R1,C1)-p(R2,C2)`, `R0-p(R1,CPE1)-p(R2,C2)`, `R0-p(R1,CPE1)-p(R2,CPE2)`, `R0-p(R1,CPE1)-p(R2,CPE2)-W1`, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)`, and 90 from six shapes outside the library (Havriliak–Negami, de Levie, transmission line with blocking CPE, fractal Gerischer, anomalous finite Warburg, modified inductor), 15 each. Five noise strata: none (52), proportional (122), floor (52), correlated (52) and drift (52). The endpoints on in-library spectra use the 200 of them whose noise is Kramers–Kronig consistent (all strata but drift); out-of-library false certainty uses the 78 consistent out-of-library spectra.

**M9, independent simulator.** impedance.py 1.7.1 [@murbach2020], whose element equations are not the engine's, generated 24 spectra of each of 20 circuits in two panels (`scripts/revision/m9_impedancepy.py`, seed 20261121): 12 with proportional complex Gaussian noise of 0.1 % and 12 of 1 %, 61 points from 100 kHz to 0.1 Hz. Panel a: `R0-p(R1,C1)`, `R0-p(R1,CPE1)`, `R0-p(R1,CPE1)-p(R2,CPE2)`, `L0-R0-p(R1,CPE1)`, `R0-p(C1,R1-p(R2,C2))`, `R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-Wo1)`, `R0-Ws1`, `R0-p(R1,CPE1)-Ws1`, `R0-p(R1,CPE1)-G1`. Panel b: `R0-p(R1,CPE1)-Wo1`, `R0-p(CPE1,R1-Ws1)`, `R0-p(CPE1,R1-p(R2,CPE2))`, `R0-W1`, `R0-CPE1`, `R0-p(R1,C1)-CPE2`, `R0-p(R1,CPE1)-p(R2,CPE2)-W1`, three ZARC elements in series, `L0-R0-p(R1,CPE1)-p(R2,CPE2)`, `R0-p(CPE1,R1-G1)`. The time constants are drawn inside the measured band, except for the third arc of the three-ZARC family, which can fall to $10^{-4}$ Hz. A miss is ambiguous when the generating circuit is in the pool within 2 AICc units of the selected one.

**PH, public dummy cells and built networks.** The 12 public exports are eight sweeps of a Randles cell `R0-p(R1,C1)` [@miranda2026dummy], three of the Beaunier coating model [@beaunier1976; @lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3] and one diode network [@lentka2021diode]. The 40 synthetic built networks (`scripts/fastsuite/physical_synth.py`) add, with element equations written outside the engine, a series lead inductance (0.05–2 µH), a dielectric loss of every capacitor (a constant-phase element with n in [0.995, 1]), an instrument gain error up to $10^{-3}$, a phase lag of a single pole at 5–50 MHz and proportional noise of 0.01–0.05 %.

**M3, U3 and ST3, measured spectra.** M3 holds 150 spectra of four datasets and U3 150 of 22 further datasets; ST3 holds 60 measured spectra of 21 datasets analysed with six seeds (42 and 1–5). Table S4 lists every dataset.

**Table S4. Measured and model-generated datasets of the evaluation.** Spectra per set; the source of every dataset is documented in the public corpus [@gonzalez2026corpus].

| dataset | M3 | U3 | ST3 | reserved | reference |
| --- | ---: | ---: | ---: | ---: | --- |
| `ammonia-gas-sensor` | – | 4 | 1 | 40 | [@selim2026ammonia] |
| `batterydev-all` | – | – | – | 40 | [@schaeffer2023] |
| `batterydev-unlabeled` | – | – | – | 40 | [@schaeffer2023] |
| `bronze-conservation` | – | 3 | 2 | 37 | [@bera2026bronze] |
| `buchicchio` | – | 5 | 2 | 40 | [@buchicchio2022] |
| `buchicchio-allsoc` | – | – | – | 40 | [@buchicchio2022] |
| `candida-aptasensor` | – | 10 | 1 | 40 | [@monrealtrigo2026candida] |
| `carbon-microelectrode-eis` | – | – | – | 1 | corpus |
| `cavallaro-pathogens` | – | 4 | – | 40 | [@mclamore2024cavallaro] |
| `corrosion-bayesian` | – | – | – | 3 | [@zhang2024corrosion] |
| `corrosion-bayesian-sets` | – | – | – | 40 | [@zhang2024corrosion] |
| `flexum-soec` | – | 4 | 1 | 40 | [@taubmann2026flexum] |
| `graphene-epoxy-corrosion` | – | 3 | 1 | 6 | [@xu2020graphene] |
| `impedance-mixed` | – | – | – | 3 | corpus |
| `jaric-mmp2` | – | 4 | – | 40 | [@jaric2024mmp2] |
| `kana-aptasensor` | – | – | – | 1 | corpus |
| `liion-100kcycles` | – | 11 | 3 | 40 | corpus |
| `metsupercap-edlc` | 89 | – | 17 | – | [@zucca2025metsupercap] |
| `microneedle-eis` | – | – | – | 1 | corpus |
| `multistage-aging` | – | 7 | 1 | 40 | [@rashid2023aging] |
| `nasa-pcoe` | – | 13 | 2 | 40 | [@saha2007nasa] |
| `neural-electrode-eis` | – | 10 | 2 | 40 | [@osullivan2024neural] |
| `organ-on-chip` | – | 4 | – | 40 | [@marrero2025organ] |
| `perovskite-urjc` | 6 | – | 1 | – | corpus |
| `porous-microelectrode-eis` | – | 3 | 1 | 1 | corpus |
| `pouch-wind-64ah` | 10 | – | 4 | – | corpus |
| `rgo-egt-immunosensor` | – | – | – | 1 | corpus |
| `single-dispersion` | – | 11 | 3 | 40 | [@dellosa2025single] |
| `skin-contact-impedance` | – | 3 | 1 | 4 | [@wang2025skin] |
| `soec-graz-stack` | 45 | – | 8 | – | [@subotic2023soec] |
| `textrode-mxene` | – | 2 | 1 | – | corpus |
| `thermo-electrochemical-cell` | – | – | – | 1 | corpus |
| `tissue-bioimpedance` | – | 3 | – | 9 | [@falagario2026tissue] |
| `wisconsin-panasonic` | – | 4 | 3 | 30 | [@kollmeyer2018] |
| `zenodo-21700-eis` | – | 3 | – | 20 | [@moertelmaier2025cells21700] |
| `zhu-zenodo` | – | 37 | 3 | 40 | [@zhang2020zhu] |
| `zr-alloys-14981665` | – | 2 | 2 | – | corpus |

## S5. Comparison with AutoEIS

AutoEIS 0.0.44 ran in its own environment (EquivalentCircuits.jl 0.3.1 and Optim 1.7.0 pinned by `scripts/evaluation/setup_autoeis.py`, arviz 0.23.4) through `scripts/revision/e1_autoeis.py`, one spectrum per process with serial circuit generation; the score is `scripts/revision/e1_score.py`. The sample (`paper/evidence/frozen-engine/e1_sample.csv`) takes two spectra of each of the 20 in-library S3 families in file order and one spectrum per circuit and noise level of each M9 panel. On 33 spectra the plausibility filter of AutoEIS removed every generated circuit, so it returned none.

**Table S5. E1 by set.**

| set | n | EIS-Infer answered / exact / class | AutoEIS answered / exact / class |
| --- | ---: | --- | --- |
| S3 | 40 | 40 / 40 / 40 | 21 / 1 / 8 |
| M9 panel a | 20 | 20 / 18 / 20 | 17 / 2 / 6 |
| M9 panel b | 20 | 20 / 19 / 20 | 11 / 0 / 3 |
| total | 80 | 80 / 77 / 80 | 49 / 3 / 17 |

## S6. Reserved partition

The partition (`paper/protocols/reserved/RESERVED.csv`) holds 798 spectra of 31 datasets, at most 40 per dataset in the order of SHA-256 of a salt, the dataset and the identifier, excluding every spectrum named in a test, a development set or a campaign (`scripts/revision/reserved.py`). The evaluation plan (`paper/protocols/reserved/EVALUATION.md`) was committed after the engine was frozen and before any engine ran on the partition. The development control takes the first 40 non-reserved spectra of each dataset in file order. Results by dataset are in `paper/evidence/reserved-e3/results.json`; the script is `scripts/revision/e3_reserved.py`.

On the two model-generated BatteryDEV datasets [@schaeffer2023] the share of selection states was 22.5 % in the reserved spectra and 41.2 % in the control (difference −18.8 points, 95 % CI −32.2 to −4.3), beyond the 10-point limit that the plan names as a sign of tuning to the seen spectra. The control's 40 labelled spectra all belong to the simplest family (`L-R-RCPE`), while the reserved 40 span nine families; on the homogeneous unlabelled dataset the shares were 9 of 40 (reserved) and 11 of 40 (control).

**Table S6. Reserved partition and development control by dataset.** Coverage and selection states, reserved / control.

| dataset | reserved n | coverage | selection states | control n | coverage | selection states |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| `ammonia-gas-sensor` | 40 | 18 | 1 | 40 | 19 | 0 |
| `batterydev-all` | 40 | 40 | 9 | 40 | 40 | 22 |
| `batterydev-unlabeled` | 40 | 40 | 9 | 40 | 40 | 11 |
| `bronze-conservation` | 37 | 37 | 1 | 40 | 40 | 3 |
| `buchicchio` | 40 | 40 | 13 | 40 | 40 | 6 |
| `buchicchio-allsoc` | 40 | 40 | 3 | 40 | 40 | 11 |
| `candida-aptasensor` | 40 | 40 | 9 | 40 | 40 | 5 |
| `cavallaro-pathogens` | 40 | 22 | 0 | 40 | 24 | 0 |
| `corrosion-bayesian-sets` | 40 | 40 | 5 | 40 | 40 | 0 |
| `flexum-soec` | 40 | 40 | 6 | 40 | 40 | 3 |
| `graphene-epoxy-corrosion` | 6 | 5 | 1 | 12 | 11 | 5 |
| `jaric-mmp2` | 40 | 40 | 5 | 40 | 40 | 2 |
| `kana-aptasensor` | 1 | 1 | 0 | 2 | 2 | 0 |
| `liion-100kcycles` | 40 | 40 | 1 | 40 | 40 | 0 |
| `multistage-aging` | 40 | 40 | 5 | 40 | 40 | 4 |
| `nasa-pcoe` | 40 | 0 | 0 | 40 | 0 | 0 |
| `neural-electrode-eis` | 40 | 40 | 4 | 40 | 40 | 6 |
| `organ-on-chip` | 40 | 40 | 9 | 40 | 40 | 10 |
| `porous-microelectrode-eis` | 1 | 1 | 0 | 8 | 8 | 0 |
| `rgo-egt-immunosensor` | 1 | 1 | 0 | 2 | 2 | 0 |
| `single-dispersion` | 40 | 40 | 24 | 40 | 40 | 40 |
| `skin-contact-impedance` | 4 | 0 | 0 | 12 | 0 | 0 |
| `tissue-bioimpedance` | 9 | 7 | 0 | 12 | 11 | 0 |
| `wisconsin-panasonic` | 30 | 30 | 4 | 28 | 27 | 6 |
| `zenodo-21700-eis` | 20 | 20 | 10 | 34 | 34 | 20 |
| `zhu-zenodo` | 40 | 34 | 19 | 40 | 40 | 0 |

## S7. Laboratory dummy cells

**Protocol and seal.** The protocol (`paper/protocols/test-7/PROTOCOL.md`) fixed the networks, the gated population, the criteria Q1–Q4, the run configuration (11 seeds, full mode, 1 024 starts, no split; the seed-42 run is primary) and the analysis code (`scripts/test7/lab.py`). Before the freeze it was amended to the networks actually built and to the frozen engine. The freeze (commit `afeb446`) recorded the SHA-256 of all 78 source files, the importer and the analysis code and imported the bank; the binding (`0905fab`) recorded the binary; the single opening (`2fdd4a0`) wrote the results. The seal is light: these commits are in our repository and were not deposited with a third party before the opening. The metadata (`datasets/20261119/metadata.csv`, `components.csv`) were transcribed from the laboratory record by `scripts/test7/write_metadata.py`; fields not recorded by the laboratory are written `not recorded`.

**Acceptance criteria.** Q1 (class match in at least 75 % of the gated spectra), Q2 (built class among the five best in at least 90 %), Q3 and Q4 were fixed by the protocol before the opening. The prospective run fails Q1 ({{R-T7-Q1}}) and Q2 ({{R-T7-Q2}}) and passes Q3 ({{R-T7-Q3}}) and Q4 ({{R-T7-Q4}}). The protocol and its results file are kept unchanged.

**Calibrated reanalysis.** After the opening, the 33 spectra were reanalysed with the calibrated-measurement policy of the manuscript: the fixture of equation (3) fitted to the 1 kΩ, 9.97 kΩ and 99.7 kΩ chain resistors (150 points; $g = 0.99475\angle 0.0032°$, $L = 1.408$ µH, $C = 4.14$ pF), a declared accuracy of 12 % (the largest deviation of the chain resistors in Table S8: 11.96 % in abs(Z), 11.73° in phase) and the accuracy rule over all certified candidates; full mode, seed 42. Table S7b gives the result next to the prospective run. The model-set states of the calibrated reports are 18 `PredictivelyEquivalent`, 6 ambiguous selections, 4 stable selections, 3 `TopologyDependent` and 2 `ParametersNotIdentifiable`. The reanalysis is exploratory: the 12 % value and the policy were set after the prospective run and are evaluated on the same spectra. The N5 sweeps were measured on 20 November, a day after the standards; a prospective confirmation would need a fixture measured in the same session as the networks.

**Table S7b. Laboratory dummy cells, all 33 sweeps.**

| configuration | class match | canonical topology | class among the five best |
| --- | ---: | ---: | ---: |
| prospective, 0.3 %, no calibration | 16/33 | 5/33 | 26/33 |
| calibrated, 12 %, selection by AICc | {{R-T7C-AICC-CLASS}} | 29/33 | 29/33 |
| calibrated, 12 %, accuracy rule over all candidates | {{R-T7C-CLASS}} | {{R-T7C-CANONICAL}} | {{R-T7C-TOP5}} |
| calibrated, 6 %, accuracy rule over all candidates | {{R-T7C-ACC06-CLASS}} | 27/33 | 27/33 |

At 6 %, the six misses are the three sweeps of N5 and of N1_1, the 10 ms parallel RC, for which the engine selects `R0-p(R1,CPE1)-p(R2,CPE2)`; one of them is a selection state on a wrong class. Their one-arc fit keeps a relative residual of 9–11 % after de-embedding, so a declared accuracy below that excludes the built circuit. The full development suite at 6 % says revert: S3 E1 is 66/200 against 158/200, E4 is 27/78 against 3/78, the M3/U3 held-out RMSE is 5.1×/4.8× worse, and the ST3 stability rise to 59/60 comes from simpler models, not from better prediction.

**Further dummy cells.** The same policy at 12 %, without a fixture, was applied to the 11 Randles and Beaunier sweeps of PH (D1, `R0-p(R1,C1)`, eight sweeps; D2, `p(C1,R1-p(R2,C2))`, three sweeps) and to 18 sweeps of six earlier laboratory networks measured on the same instrument model: L1 `R0-C1`, L2 `p(R1,C1)` and L3 `R0-p(R1,C1)-p(R2,C2)` (gated, 10 sweeps), L4 `R0-p(C1,L1)` and L5 `R0-p(C1,L1)-p(R2,C2)` (inductive, outside the gated set) and L6 (a resistor network without a recorded topology). On D1 and D2 the class matched in {{R-D12-CLASS}} (canonical 8/11), the built class was among the five best in {{R-D12-TOP5}}, and {{R-D12-FALSE}} selection states named a wrong class; the miss is a pulse-excitation sweep that the engine rejects. On L1–L3 the class matched in {{R-L-CLASS}} and was among the five best in {{R-L-TOP5}}; over L1–L6, {{R-L-FALSE}} selection states named a wrong class and none was flagged noise-free. Two of the three L1–L3 misses are parallel RC sweeps (L2) fitted by a series RC within 12 %; the third (L3) selects one arc for two. Below the 75 % line of Q1, these laboratory networks are not claimed as a pass.

**Scope of the policy.** The policy is for calibrated measurements. At the default 0.3 % it is inactive, and 20 spectra of S3 gave identical selections with and without it. Forced on model-generated spectra it loses accuracy: on S3 at 0.3 %, with the 1 % threshold disabled, the top-1 truth was 137/200 and the out-of-library selection states 11/78, against {{R-S3-TOP1}} and {{R-S3-OOL-FALSE}} without it; on M9 panel a at 12 %, the top-1 truth fell from {{R-M9A-TOP1}} to 71/240, with the truth among the five best in 204/240, because a 12 % accuracy hides the constant-phase and distributed structure these spectra contain by construction. Every reported result of the policy is therefore on measured spectra (62 sweeps). The development sets, the reserved partition and the full corpus were analysed without it; a rerun of the full corpus with the policy enabled at the default accuracy reproduced every count of S8 without an error.

**Table S7. Laboratory dummy cells, primary run (seed 42), every spectrum.**

| network | sweep | built | selected | class | five best | state | stable over 11 seeds |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| N1 | 1 | `R0-C1` | `R0-C1` | yes | yes | `parameters_not_identifiable` | no |
| N1 | 2 | `R0-C1` | `R0-p(R1,CPE1)-p(R2,C2)` | no | no | `parameters_not_identifiable` | yes |
| N1 | 3 | `R0-C1` | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | no | yes | `parameters_not_identifiable` | yes |
| N1_1 | 1 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N1_1 | 2 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N1_1 | 3 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N1_2 | 1 | `R0-C1` | `R0-p(R1,CPE1)-p(R2,C2)` | no | no | `parameters_not_identifiable` | no |
| N1_2 | 2 | `R0-C1` | `p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` | no | no | `parameters_not_identifiable` | yes |
| N1_2 | 3 | `R0-C1` | `R0-p(R1,CPE1)-p(R2,C2)` | no | yes | `parameters_not_identifiable` | yes |
| N2 | 1 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)` | yes | yes | `parameters_not_identifiable` | yes |
| N2 | 2 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)` | yes | yes | `ambiguous_selection` | yes |
| N2 | 3 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)` | yes | yes | `topology_dependent` | yes |
| N3 | 1 | `R0-p(R1,C1)` | `R0-p(R1,CPE1)-p(R2,C2)` | no | no | `parameters_not_identifiable` | no |
| N3 | 2 | `R0-p(R1,C1)` | `R0-p(R1,CPE1)-p(R2,CPE2)-W1` | no | yes | `parameters_not_identifiable` | yes |
| N3 | 3 | `R0-p(R1,C1)` | `R0-p(R1,CPE1)` | yes | yes | `topology_dependent` | yes |
| N4 | 1 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` | yes | yes | `parameters_not_identifiable` | yes |
| N4 | 2 | `R0-p(R1,C1)-p(R2,C2)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | yes | yes | `parameters_not_identifiable` | yes |
| N4 | 3 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,C1)-p(R2,C2)` | yes | yes | `parameters_not_identifiable` | yes |
| N5 | 1 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N5 | 2 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N5 | 3 | `p(R1,C1)` | `L0-R0-p(R1,CPE1)-p(R2,CPE2)` | no | yes | `parameters_not_identifiable` | yes |
| N6 | 1 | `R0-p(R1,C1)` | `R0-p(R1,C1)-p(R2,C2)` | no | no | `parameters_not_identifiable` | no |
| N6 | 2 | `R0-p(R1,C1)` | `R0-L0-p(R1,CPE1)-p(R2,C2)` | no | yes | `parameters_not_identifiable` | yes |
| N6 | 3 | `R0-p(R1,C1)` | `R0-L0-p(R1,CPE1)-p(R2,CPE2)` | no | no | `parameters_not_identifiable` | yes |
| N7 | 1 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,C1)-p(R2,C2)` | yes | yes | `topology_dependent` | yes |
| N7 | 2 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` | yes | yes | `predictively_equivalent` | yes |
| N7 | 3 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` | yes | yes | `topology_dependent` | yes |
| N8 | 1 | `R0-p(R1,C1)` | `R0-p(R1,CPE1)` | yes | yes | `topology_dependent` | yes |
| N8 | 2 | `R0-p(R1,C1)` | `R0-p(R1,C1)` | yes | yes | `predictively_equivalent` | yes |
| N8 | 3 | `R0-p(R1,C1)` | `p(R0,C0)-G1-G2` | no | no | `parameters_not_identifiable` | yes |
| N9 | 1 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` | yes | yes | `parameters_not_identifiable` | no |
| N9 | 2 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,C1)-p(R2,C2)` | yes | yes | `topology_dependent` | yes |
| N9 | 3 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,CPE1)-p(R2,C2)` | yes | yes | `predictively_equivalent` | yes |

**Measurement chain.** The open circuit and five resistors measured alone characterise the leads and the instrument (Table S8). The resistors deviate from their values by 0.7–12 % in abs(Z) and by up to 12° in phase at the band edges, far more than the declared accuracy of 0.3 %; this is the scale of the structure the selected circuits add to the simplest networks.

**Table S8. Measurement chain.**

| measurement | value |
| --- | --- |
| open circuit `N0_abierto_S1_14-Pot_Z` | C = 4.16e-10 F |
| open circuit `N0_abierto_S2_14-Pot_Z` | C = 2.3e-10 F |
| open circuit `N0_abierto_S3_14-Pot_Z` | C = 5.41e-10 F |
| resistor 100.6 Ω `N0_con_100.6ohms_S1_14-Pot_Z` | max abs error of abs(Z) 2.41 %, max phase 0.42° |
| resistor 100.6 Ω `N0_con_100.6ohms_S2_14-Pot_Z` | max abs error of abs(Z) 2.90 %, max phase 0.44° |
| resistor 100.6 Ω `N0_con_100.6ohms_S3_14-Pot_Z` | max abs error of abs(Z) 2.85 %, max phase 0.46° |
| resistor 1000 Ω `N0_con_1000ohms_S1_14-Pot_Z` | max abs error of abs(Z) 0.74 %, max phase 0.09° |
| resistor 1000 Ω `N0_con_1000ohms_S2_14-Pot_Z` | max abs error of abs(Z) 0.71 %, max phase 0.12° |
| resistor 1000 Ω `N0_con_1000ohms_S3_14-Pot_Z` | max abs error of abs(Z) 0.76 %, max phase 0.12° |
| resistor 11.4 Ω `N0_con_11.4ohms_S1_14-Pot_Z` | max abs error of abs(Z) 11.83 %, max phase 3.91° |
| resistor 11.4 Ω `N0_con_11.4ohms_S2_14-Pot_Z` | max abs error of abs(Z) 11.96 %, max phase 3.84° |
| resistor 11.4 Ω `N0_con_11.4ohms_S3_14-Pot_Z` | max abs error of abs(Z) 11.82 %, max phase 3.85° |
| resistor 9970 Ω `N0_con_9.97Kohms_S1_14-Pot_Z` | max abs error of abs(Z) 1.07 %, max phase 1.72° |
| resistor 9970 Ω `N0_con_9.97Kohms_S2_14-Pot_Z` | max abs error of abs(Z) 0.89 %, max phase 1.49° |
| resistor 9970 Ω `N0_con_9.97Kohms_S3_14-Pot_Z` | max abs error of abs(Z) 1.11 %, max phase 1.51° |
| resistor 99700 Ω `N0_con_99.7Kohms_S1_14-Pot_Z` | max abs error of abs(Z) 2.57 %, max phase 11.73° |
| resistor 99700 Ω `N0_con_99.7Kohms_S2_14-Pot_Z` | max abs error of abs(Z) 5.80 %, max phase 11.39° |
| resistor 99700 Ω `N0_con_99.7Kohms_S3_14-Pot_Z` | max abs error of abs(Z) 4.27 %, max phase 9.63° |

## S8. Full-corpus pass

Every non-reserved spectrum of the normalised public corpus [@gonzalez2026corpus] (141 893 spectra) was analysed once with the frozen engine in quick mode without uncertainty analysis (`scripts/revision/corpus_run.py`); model-generated spectra (the synthetic sector and the three BatteryDEV datasets) ran with `--instrument-accuracy=0`. No run failed. On the 32 062 spectra of measured datasets, coverage was {{R-CORPUS-COVERAGE}}, selection states {{R-CORPUS-STATES}}, Lin-KK failures {{R-CORPUS-KK}} and `DataInvalid` 17.5 %. On the 28 319 BatteryDEV spectra, which carry no measurement noise, coverage was 99.9 % and selection states 23.8 %; the synthetic sector (81 512 spectra) mostly ends in `LibraryInsufficient`, because a spectrum without noise is accepted only when a candidate reproduces it exactly. The per-sector and per-dataset counts are in `paper/evidence/frozen-engine/corpus_summary.json`.

## S9. Reproduction

| result | script | evidence |
| --- | --- | --- |
| development sets (S3, M3, U3, ST3, PH) | `scripts/fastsuite/suite.py` | `paper/evidence/frozen-engine/fastsuite.json` |
| independent simulator | `scripts/revision/m9_impedancepy.py`, `eis bench` | `m9_panel_a.json`, `m9_panel_b.json` |
| selection states on four measured datasets | `scripts/revision/resolved_eval.py` | `measured_banks.json` |
| AutoEIS comparison | `scripts/revision/e1_autoeis.py`, `e1_score.py` | `e1_rows.json` |
| laboratory dummy cells | `scripts/test7/lab.py` | `paper/evidence/test-7/` |
| calibrated reanalysis | `scripts/robust/reference_calibration.py`, `score_runs.py` | `paper/evidence/test-7-final/`, `test-7-calibrated/`, `final-engine-tests/` |
| reserved partition | `scripts/revision/corpus_run.py --reserved-only`, `e3_reserved.py` | `paper/evidence/reserved-e3/` |
| full corpus | `scripts/revision/corpus_run.py` | `corpus.json`, `corpus_summary.json` |
| summary and registry | `scripts/paper/frozen_evidence.py`, `registry_build.py` | `paper/evidence/frozen-engine/summary.json`, `paper/results_registry.json` |
| figures | `scripts/paper/frozen_figures.py` | `paper/figures/jes/` |

[[REFERENCES]]
