# Supplementary material

**Manuscript:** EIS-Infer: Automated Equivalent-Circuit Selection That Abstains, Tested on Simulated Spectra and Dummy Cells.

The engine of the paper is source commit `a058d00`: commit `be536a4` with one opt-in flag (`--profile-overdispersion`, off in every run unless named) and the graded drift correction (Section S3). The drift correction acts only on a spectrum whose drift test fires, so it can change only spectra that the earlier builds left `DataInvalid`; on 3045 paired measured spectra of 18 datasets, every report without a drift flag was identical (`paper/evidence/equivalence/graded-drift.json`). Every evidence set that holds a flagged spectrum was therefore analyzed again with `a058d00`: the development sets of Table 2 (S3, M3, U3, ST3, PH), the measured corpus in quick and full mode (the spectra left `DataInvalid` re-run, Section S8), test 8P, the S3 replicate with its sensitivity and risk–coverage runs, the extrapolating split of S3 and the confirmation run of test 9. The other sets hold no flagged spectrum and are carried over from the build that produced them. The prospective evaluations, test 7 and the reserved partition, are reported as run under their protocols, on build `1dda2ea`, whose reports the default configuration of `be536a4` reproduces, except for run times, on the 141 893 spectra of the full corpus (`paper/evidence/equivalence/corpus-diff.json`); the reserved partition was analyzed again with `a058d00` after its plan, and that run is reported as a later analysis (Section S6). The remaining analyses ran on rebuilds of `be536a4`, which reproduced the stored reports they were checked against: the S3R endpoints, every test-7 report and every report of the declared-accuracy sweep. Table S13 (Section S9) gives the binary hash of every build and what it ran, and the results registry names the build behind every value (`source.engine_commit` in `paper/results_registry.json`). Every value is computed from `paper/evidence/engine/summary.json`, the test-7 evidence, the declared-accuracy sweep and the reserved-partition evidence by the scripts named below; none is typed by hand.

## S1. Terms and configuration

**Table S1. Terms used in the paper.**

| term | meaning |
| --- | --- |
| selected circuit (top-1), five best (top-5) | the circuit the selection rule returns, and ranks 1–5 of the AICc order after duplicate spellings are removed |
| admissible fit | converged (or stalled at a minimum), finite residuals and a finite AICc; it can be ranked. The decision compares the best one with an absolute limit, max(0.1, 1.3 × the high-frequency Lin-KK residual), above which the library is insufficient |
| certified fit | admissible, converged, relative RMSE ≤ 0.1, with finite parameters and none at a bound; an internal check, not a physical validation |
| support set | the certified candidates within ΔAICc 4 of the best, the selected one included; they compete with the selection and assign no probability |
| validity state | the first check of Table S3 that holds: a reason not to commit to a single circuit |
| selection state (a commitment in the manuscript) | no validity check holds; a commitment to one circuit under the declared library and error model, not an identified mechanism. `StableSelection`: the ranked circuits (the support set, when the declared accuracy simplified the selection) share the structural class of the selected one, and over several seeds the same circuit is selected in at least 80 % of the runs. `AmbiguousSelection`: circuits of another structural class remain among the ranked ones, or the modal circuit is selected in 50–80 % of the runs. Both count as commitments; the manuscript reports the stable share separately. `NoConsensus` (several seeds only: no circuit selected in half of the runs) is reported by the engine beside these two, but the paper counts it as an abstention, not a commitment; it occurred in none of the runs reported here, so no count depends on the choice |
| coverage | the share of spectra with a report (status not `Rejected`) |
| class match | the built (or generating) network accepted with a series inductance (leads), a series resistance (leads and contacts) and a constant-phase element in place of a capacitor (lossy capacitor), up to a response-equivalent form (`scripts/paper/physical_set.py`). The series resistance is accepted because the frozen scoring code compares circuits without a leading series resistor; the strict count also requires the built number of series resistors (Section S10) |
| time-constant class (E1) | number of parallel groups, distributed elements and series capacitive elements, with a series inductance noted |

**Table S2. Engine configuration.**

| item | value |
| --- | --- |
| optimizer | Levenberg–Marquardt multistart, analytic Jacobian; 1024 log-uniform starts per candidate in full mode, 32 in quick mode; root seed 42 |
| ranking | effective AICc, equation (2) of the manuscript, effective fraction floored at 0.2 |
| parsimony | the simplest admissible candidate within ΔAICc 8 of the best, never across a distributed element the data distinguish; applied again from the selected circuit until no simpler one qualifies, the window kept on the best AICc |
| support window | ΔAICc 4 |
| instrument accuracy $a_{\mathrm{inst}}$ | 0.3 % of abs(Z), on by default; off (`--instrument-accuracy=0`) for model-generated spectra. Below 1 % it only replaces the AICc winner by its simplest sub-circuit within $a_{\mathrm{inst}}$, and only when the Lin-KK residual is at most $a_{\mathrm{inst}}/4$ |
| declared accuracy in the error model $a_{\mathrm{err}}$ | `--accuracy-floor a`: the ranking uses $RSS + N a^2$ (equation 4 of the manuscript); 0 by default; $a$ chosen as in Table 1 of the manuscript |
| calibrated measurements | fixture of equation (3) fitted to same-instrument precision resistors (`eis calibrate-standard`), applied with `--calibration`; `--require-calibration` sets `CalibrationNotIdentifiable` when no fixture is given |
| accuracy over all candidates | `--accuracy-all-candidates`, active only at a declared accuracy of at least 1 %: among the converged, non-discarded candidates within the accuracy that contain a series resistance and a reactive element, the one with the fewest parameters, then the fewest non-ideal elements, then the lowest AICc (`crates/eis-pipeline/src/pipeline/accuracy.rs`); certification is not required, and a purely resistive circuit is never selected |
| held-out evaluation | when requested, a deterministic random log-frequency split with 20 % held out (seed 7); Lin-KK on the full spectrum |
| identifiability | profile check at half and twice each value for the admissible models within ΔAICc 8 (at most five); for the other ranked models, relative standard error ≤ 0.5 and no parameter at a bound |
| candidate sources | declared library (heuristic, literature, diffusion and ideal-capacitor tiers), DRT proposals, structural enumeration, neighborhood search; no learned proposer |

## S2. Validity states

**Table S3. Validity states, checked in order.** The competition checks (5, 7 and 8) apply only when the support set holds more than one topology.

| order | state | meaning for the reader |
| --- | --- | --- |
| 1 | `DataInvalid` | a Kramers–Kronig inconsistency not confined to one edge, or a drift that dividing by a linear drift does not remove |
| 2 | `TrainSubsetInsufficient` | the training part of a requested split is too small or too narrow |
| 3 | `LibraryInsufficient` | no admissible candidate, the best fit above the absolute limit max(10 %, 1.3 × the high-frequency Lin-KK residual), or no exact reproduction of a noise-free spectrum |
| 4 | `OptimizationUnresolved` | too many seed runs failed (several seeds only) |
| 4b | `NoConsensus` | no circuit selected in half of the seed runs (several seeds only); an abstention, not a commitment; it occurred in none of the runs reported here |
| 5 | `PredictionUnstable` | several supported topologies whose held-out spread exceeds 20 % of abs(Z) |
| 6 | `ParametersNotIdentifiable` | a parameter of the selected circuit is not determined within a factor of two or lies at its bound |
| 7 | `TopologyDependent` | several supported topologies, some identifiable and some not |
| 8 | `PredictivelyEquivalent` | several supported topologies within the spread limit; without held-out frequencies (as in the dummy-cell tests) their predictions are not compared and several supported topologies suffice |
| 9 | `NoiseCorrelated` | serially correlated residuals (runs test z < −1.96 on a noisy spectrum) |
| 10 | `DriftCorrected` | the measurement drifted during the sweep and was analyzed divided by the fitted linear drift; the circuits depend on that drift model, so none is committed to |
| – | selection state | none of the above |

The support window of 4 is set on S3 so that out-of-library false certainty stays below 10 %. Sensitivity: at ΔAICc 4, 6 and 8 the selection states of the 200 in-library spectra are 70 (66 correct), 60 (56 correct) and 54 (50 correct), and the out-of-library spectra in a selection state 7, 6 and 4 of 78; coverage and top-1 are the same at every window.

## S3. Ranking, fitting and elements

**Effective AICc.** Equation (2) of the manuscript follows the QAICc form of Burnham and Anderson [@burnham2002]: the log-likelihood term is divided by $\hat c = 1/f$ and the small-sample term keeps the nominal $n = 2N$; $\hat c$ is used as an approximate correction for serial correlation across frequency, not for classical overdispersion. For a stationary Gaussian AR(1) process with lag-one correlation $\rho$, two consecutive residuals change sign with probability $p = 1/2 - \arcsin(\rho)/\pi$ [@sheppard1899], so $\rho = \cos(\pi p)$, and $f = (1-\rho)/(1+\rho)$ is the effective fraction of independent observations. The engine measures $p$ on the Lin-KK residuals [@boukamp1995; @schonleber2014; @agarwal1992], which do not depend on the candidate, so one factor serves every candidate (a factor from each candidate's residuals would reward the worst fits). Negative correlation is not credited ($p \le 1/2$) and $f \ge 0.2$, because a larger inflation points to lack of fit [@burnham2002]; a noise-free spectrum keeps $f = 1$ and a residual floor of $10^{-5}$ per observation. The parsimony window (8) is declared and the support window (4) calibrated (S2); $k$ counts the circuit parameters only. The common residual variance $\sigma^2$, profiled out of the Gaussian likelihood, would add one parameter to every candidate alike: it shifts every AICc by the same amount to first order and leaves the differences ΔAICc, on which every decision rests, unchanged up to a term of order $1/n$ in the small-sample correction. The Lin-KK residuals are not pure noise and $(1-\rho)/(1+\rho)$ is the effective fraction for a mean, so equation (2) is a declared approximation, not a full error model. The Akaike criterion has been examined for weighted regression of immittance data [@ingdal2019].

**What the ranking assumes.** With the modulus weighting of equation (1), minimizing the RSS is maximum likelihood for zero-mean Gaussian errors of the real and imaginary parts, independent of each other, with a standard deviation proportional to $|Z|$ [@orazem2008]. Proportional noise is assumed, not measured. When the correlation across frequency is significant, the ranking is reported but no single circuit is named (`NoiseCorrelated`). ΔAICc values are conditional on the library and this error model and are not probabilities.

**Lin-KK configuration** (`crates/eis-validation`, default of the pipeline). One RC element per measured frequency, at most 200, with time constants spaced log-uniformly from $1/(2\pi f_{\max})$ to $1/(2\pi f_{\min})$; a series resistance, inductance and capacitance; modulus weighting and Tikhonov regularization $10^{-10}$. The number of elements is also chosen by the under/over-fitting measure of Schönleber et al. [@schonleber2014] (cutoff 0.85, at most 50 elements), and the fit is repeated at a half and a quarter of the elements as a sensitivity check. A relative RMS residual of at most 2 % passes (3 % at the low-frequency edge) and up to 5 % passes conditionally. $\varepsilon_{\mathrm{KK}}$ is the relative RMS residual of this fit; with this many elements it can absorb part of a smooth systematic deviation and is a noise floor only where the remaining deviation is random [@agarwal1995stochastic].

**Measurement checks.** Lin-KK is evaluated on the full spectrum; a runs test on its residual signs separates structure from noise, and a residual above the pass limit with random-looking signs ($z > -1.96$) is a conditional pass. A violation confined to one edge leaves the consistent band (at least two thirds of the points and two decades) to be fitted. A regressor $t_k \hat Z_k$ ($t_k$ the sweep position, from 0 to 1 in increasing frequency) detects drift (F > 15 and a change $\beta$ above 2.5 %). Drift is graded: the measurement is divided by $1 + \beta t_k$ and checked again; if the corrected spectrum no longer drifts and does not fail Lin-KK, the analysis continues on it, the report records $\beta$ and F, and no selection state is granted (`DriftCorrected`); otherwise the spectrum is `DataInvalid`. A change that is not linear in the sweep, such as a step, leaves serially correlated residuals after the correction. The correction is not a model of the cell's evolution: it makes the circuits a drifting measurement supports visible without committing to one of them. A spectrum is noise-free when its Lin-KK residual is below $10^{-5}$, or when it has at least 20 points and a residual below $6 \times 10^{-4}$ and below 0.4 times that of the half-size ladder.

**Profile check.** Each parameter of every admissible model within ΔAICc 8 (at most five) is fixed at half and at twice its value and the others are refitted; it is identifiable when both refits exceed $RSS + 3.84\,RSS/(2N-k)$, with the nominal $2N$ observations (a permissive choice). The threshold does not apply the correlation factor $\hat c$ of equation (2); with correlated residuals it would rise by $\hat c$, so the check calls more parameters determined than a correlation-aware threshold would. A side that would leave the parameter's box is evaluated at the box edge; a side clamped onto the fitted value and a failed refit count as not determined.

**Variance floor of equation (4).** With the modulus weighting of equation (1), each of the $N$ frequencies contributes $(\Delta Z'^2 + \Delta Z''^2)/|Z|^2$ to the RSS. Adding $a^2$ per frequency gives $(RSS + N a^2)/(2N) = RSS/(2N) + a^2/2$: a variance floor of $a^2/2$ on each of the $2N$ relative components, that is, a relative RMS error of $a$ on $|Z|$, real and imaginary parts together. An element whose contribution is below $a$ therefore lowers $RSS_a$ by a small fraction of its value and earns almost no likelihood.

**Profile of a constant-phase exponent.** The profile check fixes each parameter at half and at twice its value; it is a coarse two-point profile, not a scan of the likelihood. For a CPE exponent near 1 the upper side, $2n$, lies outside the box and is evaluated at its edge, $n = 1$. That side therefore asks whether the arc is distinguishable from one with an ideal capacitor: when the data cannot tell the two apart, the refit at $n = 1$ does not exceed the threshold and the exponent is not determined, which sends the spectrum to `ParametersNotIdentifiable` rather than to a commitment to the constant-phase form. In practice this is a minor cause: of the {{R-PNI-N}} seed-42 reports in `ParametersNotIdentifiable` on S3, ST3 and test 7, a constant-phase exponent of 0.95 or more was the only undetermined parameter in {{R-PNI-ONLY-N1}} and one of several in {{R-PNI-WITH-N1}} (`scripts/paper/pni_causes.py`); in the others no such exponent was undetermined.

**Parameter boxes** (`crates/eis-core/src/scale.rs`). Every fit runs inside a box per parameter, derived from the spectrum before any fit: $R_\infty$ (median real part of the highest tenth of the frequencies), $R_{\min}$ (smallest of them), $R_p = \max(\max Z' - R_\infty, 0.1 R_\infty)$, $\tau_{\min} = 1/(2\pi f_{\max})$, $\tau_{\max} = 1/(2\pi f_{\min})$, a Warburg scale $\sigma_0 = |Z(f_{\min})|\sqrt{2\pi f_{\min}}$ and a high-frequency inductance scale $L_0$. A DRT peak at $\tau_p$ with contribution $R_k$ centers the box of its block; a block without a peak takes $R_p/2$ and a time constant spread between the last resolved peak and $\tau_{\max}$.

**Table S3b. Parameter boxes.**

| parameter | lower bound | upper bound |
| --- | --- | --- |
| series resistance (on the series path) | $0.01\,R_{\min}$ | $10\,R_\infty$ |
| arc resistance | $\min(0.005\,R_k, 0.01\,R_{\min})$ | $200\,R_k$ |
| C in an arc | $10^{-4}\,\tau_p/R_k$ | $10^{4}\,\tau_p/R_k$ |
| C in series (blocking) | $10^{-4} C_{\mathrm{LF}}$ | $10^{4} C_{\mathrm{LF}}$, $C_{\mathrm{LF}} = 1/(2\pi f_{\min}\,\lvert Z''(f_{\min})\rvert)$ |
| CPE $Q$ | $10^{-6}\,\tau_p^{0.8}/R_k$ | $10^{6}\,\tau_p^{0.8}/R_k$ (series CPE: the low-frequency estimate with $n = 0.7$) |
| CPE $n$ | 0.4 | 1.0 |
| $L$ | $10^{-4} L_0$ | $10^{4} L_0$ |
| Warburg $\sigma$ | $10^{-4}\sigma_0$ | $10^{4}\sigma_0$ |
| $R$ of Wo, Ws, G | $10^{-3} R_p$ | $10^{2} R_p$ |
| $\tau$ of Wo, Ws, G | $10^{-4}\tau_{\min}$ | $10^{4}\tau_{\max}$ |

Two steps can widen a box. A fit whose relative RMSE exceeds $10^{-3}$ with a parameter on an edge is polished once with that edge moved by three decades (an exponent opens to [0.05, 1]). The refit of a circuit from a simpler one it contains (the nesting refit described after equation (1) of the manuscript) widens the boxes to contain the embedded values, with a margin of a factor of 4; when the embedded exponent sits at 1, this lets the exponent of the larger circuit go up to 4. The box of $n$ is then no longer a physical limit: on the laboratory dummy cells, 13 of the 33 selected circuits had an exponent above 1, up to 4.0 (the widened edge), all of them in the `L0-R0-p(R1,CPE1)-p(R2,CPE2)` and related forms that follow the measurement chain (Figure 4). None of these 13 reports was a commitment: each ended in `ParametersNotIdentifiable`. A certified fit only requires that no parameter sit on its box, so such a fit is certified; its exponent is not a physical CPE exponent and should not be read as one. Over all stored runs of the paper (S3, ST3, M3, U3, both M9 panels and test 7), {{R-CPE-ABOVE}} selected circuits had an exponent above 1 and {{R-CPE-COMMIT}} of these ended in a commitment, both `AmbiguousSelection` on model-generated spectra (`scripts/paper/cpe_exponent_audit.py`, `paper/evidence/engine/cpe-exponent.json`). Bounding the exponent at 1 in the nested refit is planned for the next version of the engine.

**Candidate library.** Table S3c lists the circuits the declared library proposed on every one of 423 stored runs (S3, ST3 and test 7, seed 42; `scripts/paper/library_inventory.py`, `paper/evidence/engine/library.json`), and those it proposed only when the data showed the feature that gates them. A pool keeps one name per circuit, so each entry is counted by its circuit. The tiers are those of the candidate generator (`crates/eis-pipeline/src/candidates.rs`): generic shapes (heuristic), published circuits of the development banks (literature), every distributed element in its canonical position (diffusion), the ideal-capacitor forms of shapes proposed elsewhere with constant-phase elements, and the inductive form proposed by the DRT. Structural enumeration (53 families of series ladders, below) and the neighborhood search, which edits the best circuits one element at a time, add further circuits per spectrum, so the searched space is larger than the declared library.

**Table S3c. Circuits of the declared library by tier (48: 32 always proposed, 16 gated; the gate and the share of the 423 runs on which it held are given).**

| tier | proposed | circuits |
| --- | --- | --- |
| heuristic | always | `R0-C1`, `R0-CPE1`, `R0-p(R1,C1)`, `R0-p(R1,CPE1)`, `R0-p(R1,CPE1)-p(R2,C2)`, `R0-p(R1,CPE1)-p(R2,CPE2)`, `R0-p(R1,CPE1)-p(R2,CPE2)-W1` |
| literature | always | `L0-R0-p(R1,CPE1)`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)`, `R0-G1`, `R0-Ws1`, `R0-p(CPE1,R1-p(CPE2,R2-CPE3))`, `R0-p(CPE1,R1-p(R2,CPE2))`, `R0-p(R1,CPE1)-CPE2`, `R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-Wo1`, `R0-p(R1,CPE1)-Ws1`, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`, `R0-p(R1,W1)`, `p(CPE1,CPE2-R0)-R1`, `p(R0,C0)-G1-G2`, `p(R0,C0)-p(R1,C1)-p(R2,CPE2)-p(R3,CPE3)` |
| literature | inductive DRT, 148/423 | `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Wo1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-Ws1`, `L0-R0-p(R1,CPE1)-p(R2,CPE2)-W1`, `L0-R0-p(R1,C1)-p(R2,C2)-Wo1-C3` |
| literature | parallel-first shape, 96/423 | `p(R1,CPE1)-p(R2,CPE2)`, `p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)-p(R4,CPE4)`, `p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)` |
| literature | resonance or inductive low frequencies, 29/423 | `R0-p(C1,R1-L1)`, `R0-p(C1,R1-L1)-p(R2,CPE2)`, `R0-p(C1,R1-L1)-p(R2,C2)`, `R0-p(C1,R1-L1,R2)`, `R0-p(CPE1,R1-L1)` |
| literature | inductive low frequencies, 23/423 | `R0-p(CPE1,R1-p(R2,L1))-p(R3,CPE2)`, `R0-p(CPE1,R1-p(R2,L1))` |
| diffusion | always | `R0-W1`, `R0-p(CPE1,R1-G1)`, `R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-Wo1)`, `R0-p(CPE1,R1-Ws1)`, `R0-p(R1,CPE1)-G1` |
| ideal capacitor | always | `L0-R0-p(R1,C1)`, `R0-p(R1,C1)-CPE2`, `R0-p(R1,C1)-p(R2,C2)` |
| ideal capacitor | parallel-first shape, 96/423 | `p(R1,C1)-p(R2,C2)` |
| drt | inductive DRT, 148/423 | `R0-L0-p(R1,CPE1)` |

**DRT proposals** (`crates/eis-fit/src/drt/`). The distribution of relaxation times is solved by non-negative least squares on a logarithmic grid of time constants spanning the measured band at 10 points per decade (10 to 200 points), with a series resistance and inductance, modulus weighting and Tikhonov regularization on the second differences of $\gamma(\ln\tau)$. The regularization strength runs over 13 values from $10^{-6}$ to 1, logarithmically spaced, and the reported solution is the corner of the L-curve (triangle method in log–log space). A peak is a local maximum above 5 % of the largest value that persists in at least 80 % of the regularization grid; its contribution is its amplitude times its width in decades times ln 10. The DRT proposes no circuit by itself: the number of peaks inside the measured band, $k$, sets the structural enumeration to series ladders of 1 to $\min(k+1, 3)$ arcs with capacitors or constant-phase elements (one arc more when $k \le 1$), with a series inductance when the DRT flags an inductive high-frequency end and with diffusion tails when the low-frequency end calls for them; the peak time constants and contributions center the boxes of Table S3b. Every proposal is then fitted and ranked like any other candidate.

**Element impedances** ($\omega = 2\pi f$; capacitive arcs have $Z'' < 0$): $R$; $1/(j\omega C)$; $j\omega L$; CPE $1/(Q(j\omega)^n)$, with $n$ in the box $[0.4, 1]$ (Table S3b; a widened box can exceed 1, as described there); Warburg $(1 - j)\,\sigma/\sqrt{\omega}$; finite Warburg open (Wo) $R\coth(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$ and short (Ws) $R\tanh(\sqrt{j\omega\tau})/\sqrt{j\omega\tau}$; Gerischer $R/\sqrt{1 + j\omega\tau}$. Five generalized distributed elements are implemented but opt-in and unused here.

## S4. Evaluation data

**S3, labeled synthetic spectra.** 330 spectra: 240 from the 20 library circuits `R0-C1`, `R0-CPE1`, `R0-G1`, `R0-Ws1`, `R0-p(R1,C1)`, `R0-p(R1,CPE1)`, `R0-L0-p(R1,C1)`, `R0-L0-p(R1,CPE1)`, `R0-p(R1,W1)`, `R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-G1)`, `R0-p(R1,CPE1)-W1`, `R0-p(R1,CPE1)-Wo1`, `R0-p(R1,CPE1)-Ws1`, `R0-p(R1,C1)-p(R2,C2)`, `R0-p(R1,CPE1)-p(R2,C2)`, `R0-p(R1,CPE1)-p(R2,CPE2)`, `R0-p(R1,CPE1)-p(R2,CPE2)-W1`, `R0-p(R1,CPE1)-p(R2,CPE2)-Wo1` and `R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)`, and 90 from six shapes outside the library (Havriliak–Negami, de Levie, transmission line with blocking CPE, fractal Gerischer, anomalous finite Warburg, modified inductor), 15 each. Five noise strata: none (52), proportional (122), floor (52), correlated (52) and drift (52). The endpoints on in-library spectra use the 200 of them whose noise is Kramers–Kronig consistent (all strata but drift); out-of-library false certainty uses the 78 consistent out-of-library spectra. Lin-KK flagged {{R-S3-DRIFT}} of the drifting spectra (all of them corrected and analyzed without a commitment), against {{R-S3-FALSE-INVALID}} of the consistent ones, and the noise-free flag caught {{R-S3-NOISEFREE}} spectra without noise with {{R-S3-NOISEFREE-FALSE}} false flags.

**M9, independent simulator.** impedance.py 1.7.1 [@murbach2020], whose element equations are not the engine's, generated 24 spectra of each of 20 circuits in two panels (`scripts/benchmark/m9_impedancepy.py`, seed 20261121): 12 with proportional complex Gaussian noise of 0.1 % and 12 of 1 %, 61 points from 100 kHz to 0.1 Hz. Panel a: `R0-p(R1,C1)`, `R0-p(R1,CPE1)`, `R0-p(R1,CPE1)-p(R2,CPE2)`, `L0-R0-p(R1,CPE1)`, `R0-p(C1,R1-p(R2,C2))`, `R0-p(CPE1,R1-W1)`, `R0-p(CPE1,R1-Wo1)`, `R0-Ws1`, `R0-p(R1,CPE1)-Ws1`, `R0-p(R1,CPE1)-G1`. Panel b: `R0-p(R1,CPE1)-Wo1`, `R0-p(CPE1,R1-Ws1)`, `R0-p(CPE1,R1-p(R2,CPE2))`, `R0-W1`, `R0-CPE1`, `R0-p(R1,C1)-CPE2`, `R0-p(R1,CPE1)-p(R2,CPE2)-W1`, three ZARC elements in series, `L0-R0-p(R1,CPE1)-p(R2,CPE2)`, `R0-p(CPE1,R1-G1)`. The time constants are drawn inside the measured band, except for the third arc of the three-ZARC family, which can fall to $10^{-4}$ Hz. A miss is ambiguous when the generating circuit is in the pool within 2 AICc units of the selected one.

**PH, public dummy cells and built networks.** The 12 public exports are eight sweeps of a Randles cell `R0-p(R1,C1)` [@miranda2026dummy], three of the Beaunier coating model [@beaunier1976; @lentka2020pulse; @lentka2021hiadac2; @lentka2021hiadac3] and one diode network [@lentka2021diode]. The 40 synthetic built networks (`scripts/fastsuite/physical_synth.py`) add, with element equations written outside the engine, a series lead inductance (0.05–2 µH), a dielectric loss of every capacitor (a constant-phase element with n in [0.995, 1]), an instrument gain error up to $10^{-3}$, a phase lag of a single pole at 5–50 MHz and proportional noise of 0.01–0.05 %.

**Two scores for model-generated spectra.** The exact score requires the canonical form of the generating circuit; the class score accepts what the class match of the dummy cells accepts (Table S1). On S3 the selected circuit was exact in {{R-S3-TOP1}} and of the class in {{R-S3-CLASS}}; on M9 in {{R-M9A-TOP1}} and {{R-M9A-CLASS}} (panel a) and {{R-M9B-TOP1}} and {{R-M9B-CLASS}} (panel b) (`scripts/paper/synthetic_metrics.py`, `paper/evidence/engine/synthetic-metrics.json`). On panel a the generating circuit was among the fitted candidates in {{R-M9A-FITTED}}: the coating ladder with ideal capacitors, `R0-p(C1,R1-p(R2,C2))`, is in the library only with constant-phase elements, and its two-arc equivalent took its place; adding the ideal-capacitor ladder is planned for the next version of the engine.

**M3, U3 and ST3, measured spectra.** M3 holds 150 spectra of four datasets and U3 150 of 22 further datasets; ST3 holds 60 measured spectra of 21 datasets analyzed with six seeds (42 and 1–5). Table S4 lists every dataset.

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

AutoEIS 0.0.44 ran its documented step-by-step workflow: evolutionary circuit generation (36 iterations, complexity 12, elements R, L, C and CPE, seed 42), its plausibility filter, Bayesian inference (2500 warm-up and 1000 samples) and selection of the lowest WAIC among the converged fits. It ran in its own environment (EquivalentCircuits.jl 0.3.1 and Optim 1.7.0 pinned by `scripts/evaluation/setup_autoeis.py`, arviz 0.23.4) through `scripts/benchmark/e1_autoeis.py`, one spectrum per process with serial circuit generation; the score is `scripts/benchmark/e1_score.py`. The sample (`paper/evidence/engine/e1_sample.csv`) takes two spectra of each of the 20 in-library S3 families in file order and one spectrum per circuit and noise level of each M9 panel. On 31 spectra the plausibility filter of AutoEIS removed every generated circuit, so it returned none. On each of them the evolutionary search had produced 32 to 36 circuits, so the search ran; the filter then applied its three rules (`filter_implausible_circuits` of AutoEIS 0.0.44): it drops every circuit that contains an ideal capacitor, every circuit without a parallel branch and every circuit without an ohmic resistance. The first rule removes the generating circuit of every spectrum built with capacitors, `R0-p(R1,C1)` included, by design of the tool, not by our configuration; across the 80 spectra the generating circuit was among the generated ones in 19. Two further configurations ran afterwards on the same 80 spectra (post hoc; `paper/evidence/engine/e1_rows_nofilter.json`, `e1_rows_iters100.json`): the same workflow without the plausibility filter (`--no-filter`), and with it but with 100 generation iterations instead of 36 (`--iters 100`; 100 is the default of `generate_equivalent_circuits`). Table S5 gives the three.

*Run times.* AutoEIS took a median of {{R-E1-AUTOEIS-SECONDS}} s per spectrum in the documented configuration, {{R-E1NF-SECONDS}} s without the filter and {{R-E1IT-SECONDS}} s with 100 iterations, or {{R-E1-AUTOEIS-HOURS}}, {{R-E1NF-HOURS}} and {{R-E1IT-HOURS}} h of wall time over the 80 spectra; each spectrum ran in one process with one Julia thread, six spectra at a time, on a 14-core Intel Xeon E5-2680 v4 (2.4 GHz, 28 threads, 14 GiB of memory). EIS-Infer took a median of {{R-E1-ENGINE-SECONDS}} s per spectrum in full mode on the same spectra (`duration_ms` of each report), {{R-E1-ENGINE-MINUTES}} min in all. The two tools ran at different times, on different numbers of threads and under different machine loads, so the times give the order of magnitude (between two and three orders of magnitude), not a benchmark.

**Table S5. E1 by set.** Answered / exact topology / time-constant class for EIS-Infer and the three AutoEIS configurations: documented (36 iterations, plausibility filter), without the filter, and with 100 iterations. Last row: median wall time per spectrum.

| set | n | EIS-Infer | AutoEIS documented | AutoEIS without filter | AutoEIS 100 iterations |
| --- | ---: | --- | --- | --- | --- |
| S3 | 40 | 40 / 40 / 40 | 21 / 1 / 8 | 36 / 1 / 9 | 32 / 0 / 9 |
| M9 panel a | 20 | 20 / 18 / 20 | 17 / 2 / 6 | 19 / 2 / 7 | 19 / 3 / 7 |
| M9 panel b | 20 | 20 / 19 / 20 | 11 / 0 / 3 | 19 / 1 / 6 | 18 / 0 / 7 |
| total | 80 | 80 / 77 / 80 | 49 / 3 / 17 | 74 / 4 / 22 | 69 / 3 / 23 |
| median s per spectrum | | {{R-E1-ENGINE-SECONDS}} | {{R-E1-AUTOEIS-SECONDS}} | {{R-E1NF-SECONDS}} | {{R-E1IT-SECONDS}} |

Without the filter AutoEIS returned a circuit for almost every spectrum, and with 100 iterations it generated more candidates, but neither named the exact circuit more often: the filter and the search budget do not explain the gap.

The exact topology is the canonical form of the circuit, so a constant-phase element in place of a capacitor is a miss. AutoEIS generates constant-phase elements rather than capacitors; counting that substitution as a match, the exact circuit was named in {{R-E1-AUTOEIS-CPE}} by AutoEIS and {{R-E1-ENGINE-CPE}} by EIS-Infer. Table S5b gives the selections of both tools on the simplest generating circuits of the sample, as written by each tool; a dash is a spectrum for which AutoEIS returned no circuit.

**Table S5b. Selections on the one- and two-arc circuits of E1.**

| set | generating circuit | EIS-Infer | AutoEIS |
| --- | --- | --- | --- |
| S3 | `R0-p(R1,C1)` | `R0-p(R1,C1)` | `p(R1,CPE2)-R3` |
| S3 | `R0-p(R1,C1)` | `R0-p(R1,C1)` | – |
| S3 | `R0-p(R1,CPE1)` | `R0-p(R1,CPE1)` | `CPE1-p(R2,CPE3)-R4` |
| S3 | `R0-p(R1,CPE1)` | `R0-p(R1,CPE1)` | `R1-p(CPE2,R3)` |
| S3 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,C1)-p(R2,C2)` | – |
| S3 | `R0-p(R1,C1)-p(R2,C2)` | `R0-p(R1,C1)-p(R2,C2)` | `p(R1,CPE2)-R3` |
| S3 | `R0-p(R1,CPE1)-p(R2,CPE2)` | `R0-p(R1,CPE1)-p(R2,CPE2)` | – |
| S3 | `R0-p(R1,CPE1)-p(R2,CPE2)` | `R0-p(R1,CPE1)-p(R2,CPE2)` | – |
| M9 a | `R0-p(R1,C1)` | `R0-p(R1,C1)` | `R1-p(R2-CPE3,p(CPE4,R5))` |
| M9 a | `R0-p(R1,C1)` | `R0-p(R1,C1)` | `p(R1,CPE2)-R3` |
| M9 a | `R0-p(R1,CPE1)` | `R0-p(R1,CPE1)` | `p(R1,CPE2)-R3` |
| M9 a | `R0-p(R1,CPE1)` | `R0-p(R1,CPE1)` | `R1-p(R2,p(CPE3,R4))` |
| M9 a | `R0-p(R1,CPE1)-p(R2,CPE2)` | `R0-p(R1,CPE1)-p(R2,CPE2)` | `CPE1-p(R2,CPE3)-R4` |
| M9 a | `R0-p(R1,CPE1)-p(R2,CPE2)` | `R0-p(R1,CPE1)-p(R2,CPE2)` | `L1-R2-p(R3,p(R4,CPE5))` |

**Reduced forms.** AutoEIS can return redundant forms, two resistors in parallel or in series, or a parallel group of one element. Every selection of both tools was reduced to its simplest form (nested series and parallel groups flattened, like elements in one group merged, single-member groups collapsed) and compared again with the generating circuit (`scripts/paper/e1_reduced.py`, `paper/evidence/engine/e1_reduced.json`). Up to a response-equivalent form, EIS-Infer named the generating circuit in {{R-E1R-ENGINE}} and AutoEIS in {{R-E1R-AUTOEIS}}; reading every constant-phase element as a capacitor in both circuits, in {{R-E1R-ENGINE-C}} and {{R-E1R-AUTOEIS-C}}. The redundant forms do not explain the gap.

**Ablation.** The same 80 spectra were analyzed by EIS-Infer restricted to the fixed list of 29 circuits of the AICc baseline (`--candidates`) and with its full candidate generation, each with the plain AICc (no parsimony rule, $\hat c = 1$), with the parsimony rule and $\hat c = 1$, and with the default ranking (`scripts/paper/e1_ablation.py`, `paper/evidence/engine/e1_ablation.json`). On the fixed list the exact circuit was named in {{R-AB-LIST-PLAIN}}, {{R-AB-LIST-PARS}} and {{R-AB-LIST-DEFAULT}}; with the full generation and the plain AICc in {{R-AB-LIB-PLAIN}}, against {{R-E1-ENGINE-EXACT}} by default. The impedance.py baseline on the same list named {{R-E1-AICC}}: the optimizer accounts for the step from that baseline to the plain ranking of the engine, the parsimony rule for the rest, and the correlation factor for nothing on these spectra. A search that is not given the answer loses one spectrum against the list that contains it, and without the parsimony rule it loses fourteen.

**Laboratory dummy cells (post hoc).** After test 7 was opened, AutoEIS was run in its documented configuration on its 33 sweeps, uncorrected for the measurement chain (`scripts/paper/e1_test7.py`, `paper/evidence/test-7/autoeis.json`); the comparison was not part of the protocol of the test. AutoEIS returned a circuit for {{R-T7AE-ANSWERED}} sweeps; none equaled the built network ({{R-T7AE-EXACT}}), since every built network contains a capacitor and the plausibility filter removes every circuit with one, although the built network was among the generated circuits in {{R-T7AE-GENERATED}}. The returned circuit had the built number of time constants in {{R-T7AE-CLASS}} sweeps. The primary seed-42 run of the engine, at the default accuracy, selected the built network in {{R-T7AE-ENGINE-EXACT}} and the built number of time constants in {{R-T7AE-ENGINE-CLASS}}, with the same class rule (an inductance counts as a different class); its single commitment, `L0-R0-p(R1,CPE1)` on the network `p(R1,C1)` (sweep N2_2), is a miss under this rule and the built class under the rule of the test, which accepts a series lead inductance and reads a constant-phase element as a capacitor. On these uncorrected spectra neither tool recovers the built networks reliably; the measurement chain dominates both, and the comparison shows no advantage of either tool on measured data. AutoEIS took a median of {{R-T7AE-SECONDS}} s per sweep ({{R-T7AE-HOURS}} h in all, six sweeps at a time), the engine {{R-T7AE-ENGINE-SECONDS}} s per sweep and seed in full mode with 1024 starts per candidate, on the same workstation and under different loads.

## S6. Reserved partition

The partition (`paper/protocols/reserved/RESERVED.csv`) holds 798 spectra of 31 datasets, at most 40 per dataset in the order of SHA-256 of a salt, the dataset and the identifier, excluding every spectrum named in a test, a development set or a campaign (`scripts/benchmark/reserved.py`). The evaluation plan (`paper/protocols/reserved/EVALUATION.md`) was fixed before any engine ran on the partition. The development control takes the first 40 non-reserved spectra of each dataset in file order. Unlike the reserved spectra, it is not a hashed draw, so where a dataset is stored in the order of its experimental conditions, the control samples the first conditions only. Results by dataset are in `paper/evidence/reserved-e3/results.json`; the script is `scripts/benchmark/e3_reserved.py`.

On the two model-generated BatteryDEV datasets [@schaeffer2023] the share of selection states was 22.5 % in the reserved spectra and 41.3 % in the control (difference −18.8 points, 95 % CI −32.2 to −4.3), beyond the 10-point limit that the plan names as a sign of tuning to the seen spectra: the plan's criterion is not met on these datasets. The control's 40 labeled spectra all belong to the simplest family (`L-R-RCPE`), while the reserved 40 span nine families; on the homogeneous unlabeled dataset the shares were 9 of 40 (reserved) and 11 of 40 (control). The explanation was found after the run. A control drawn afterwards by the same salted hash as the reserved spectra, among the non-reserved spectra with at least 10 points (`scripts/benchmark/corpus_run.py --hash-order --limit 40`, same frozen binary and flags; `paper/evidence/reserved-e3/hash-control.json`), gave 14 of 80 selection states on the two BatteryDEV datasets against 18 of 80 reserved (difference +5.0 points, 95 % CI −7.5 to +17.3), within the plan's limit; this analysis is post hoc and accompanies, not replaces, the result of the plan. Among the measured datasets (Table S6), the shares of selection states differ by up to 47.5 points within one dataset (`zhu-zenodo`, 19 against 0 of 40; `single-dispersion`, 24 against 40), in opposite directions; the pooled comparison of the manuscript hides these differences, and the file-order control cannot separate them from the conditions sampled. With the hashed control the largest difference in the share of selection states within a dataset fell from 47.5 to 25 points and the mean absolute difference from 10 to 6 points (`zhu-zenodo` 19 against 21 of 40; `single-dispersion` 24 against 17), and on the measured datasets the pooled shift was at most 1.6 points for every endpoint, every 95 % CI within ±6 points.

**Stratified by dataset.** The pooled comparison of the plan treats spectra as independent, while spectra of one dataset share an instrument and a system. Over the 24 measured datasets with a control ({{R-RES-N-RESERVED}} reserved and {{R-RES-N-CONTROL}} control spectra), a Mantel–Haenszel difference with the Sato variance gave {{R-RES-COVERAGE-MH:ci}} in coverage and {{R-RES-STATES-MH:ci}} in commitments, and a bootstrap that resamples whole datasets (20 000 replicates) gave {{R-RES-COVERAGE-BOOT:ci}} and {{R-RES-STATES-BOOT:ci}} (`scripts/paper/reserved_stratified.py`, `paper/evidence/reserved-e3/stratified.json`). Both stratified intervals lie within the 10-point limit of the plan; the bootstrap interval of the commitments is about twice as wide as the pooled one, as the clustering by dataset implies.

**Re-run with graded drift (post hoc).** The values above and in Table S6 are those of the plan's run (build `1dda2ea`). After the plan, the partition and its controls were analyzed again with the final engine `a058d00`, whose drift correction acts on the {{R-RESX-FLAGGED}} reserved spectra with a drift flag (`paper/evidence/reserved-e3/graded-drift-rerun/`). The counts of selection states and of Lin-KK failures were unchanged; the correction lowered `DataInvalid` in both arms, raised the coverage of the control and left that of the reserved spectra unchanged. On the measured datasets the differences became {{R-RESX-COVERAGE-SHIFT:ci}} in coverage, {{R-RESX-STATES-SHIFT:ci}} in commitments and {{R-RESX-INVALID-SHIFT:ci}} in `DataInvalid`; stratified by dataset, the coverage difference was {{R-RESX-COVERAGE-MH:ci}}, an interval that excludes zero and lies within the 10-point limit of the plan. The hashed control gave the same selection states with both builds.

**Table S6. Reserved partition and development control by dataset.** Coverage and selection states, reserved / control, for the 26 datasets with a development control (789 reserved spectra). The 9 reserved spectra of the five datasets without one (`carbon-microelectrode-eis` 1, `corrosion-bayesian` 3, `impedance-mixed` 3, `microneedle-eis` 1, `thermo-electrochemical-cell` 1) enter no comparison.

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

**Protocol and seal.** The protocol (`paper/protocols/test-7/PROTOCOL.md`) fixed the networks, the gated population, the criteria Q1–Q4, the run configuration (11 seeds, full mode, 1024 starts, no split; the seed-42 run is primary) and the analysis code (`scripts/test7/lab.py`). The freeze (commit `afeb446`) recorded the SHA-256 of all 78 source files, the importer and the analysis code and imported the bank; the binding (`0905fab`) recorded the binary; the single opening (`2fdd4a0`) wrote the results. The seal is light: these commits are in our repository and were not deposited with a third party before the opening. The metadata (`datasets/20261119/metadata.csv`, `components.csv`) were transcribed from the laboratory record by `scripts/test7/write_metadata.py`; fields not recorded by the laboratory are written `not recorded`. The excitation amplitude, written `not recorded` there, is stored in the technique parameters of every TEQ4Z export (the value after the start and end frequencies): 50 mV rms in all 51 files of the bank, open circuit and standards included. The metadata files are part of the frozen bank and are left unchanged.

**Table S7. Laboratory dummy cells (three sweeps each).**

| network | built topology | components | role |
| --- | --- | --- | --- |
| N1 | `R0-C1` | 997 Ω, 1.029 µF | gated |
| N2 | `p(R1,C1)` | 9.94 kΩ ‖ 97.9 nF | gated |
| N3 | `R0-p(R1,C1)` | 100 Ω + 993 Ω ‖ 1.017 µF | gated |
| N4 | `R0-p(R1,C1)-p(R2,C2)` | 101.9 Ω + 996 Ω ‖ 97.9 nF + 9.95 kΩ ‖ 1.029 µF | gated |
| N5 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | gated |
| N6 | `R0-p(R1,C1)` | 101.9 Ω + 995 Ω ‖ 97.9 nF | secondary |
| N7 | `R0-p(R1,C1)-p(R2,C2)` | 100 Ω + 9.94 kΩ ‖ 1.017 µF + 9.95 kΩ ‖ 97.9 nF | secondary |
| N8 | `R0-p(R1,C1)` | 28.9 Ω + 3276 Ω ‖ 1 µF | secondary |
| N9 | `R0-p(R1,C1)-p(R2,C2)` | 28.9 Ω + 3276 Ω ‖ 1 µF + 3298 Ω ‖ 10 nF | secondary |
| N1_1 | `p(R1,C1)` | 9.94 kΩ ‖ 1.017 µF | secondary |
| N1_2 | `R0-C1` | 9.94 kΩ, 1.017 µF | secondary |

N1_1 and N1_2 are networks of their own, not replicates of N1; they keep the names of their laboratory files. N1_1 has the components of N5, so the 11 networks hold 10 distinct ones.

**Acceptance criteria.** Q1 (class match in at least 75 % of the gated spectra), Q2 (built class among the five best in at least 90 %), Q3 and Q4 were fixed by the protocol before the opening. The prospective run fails Q1 ({{R-T7-Q1}}) and Q2 ({{R-T7-Q2}}) and passes Q3 ({{R-T7-Q3}}) and Q4 ({{R-T7-Q4}}). The protocol and its results file are kept unchanged.

**Series resistance in the class match.** The prose of the protocol defines the class match as the built network with a series inductance and constant-phase elements; its frozen scoring code (`scripts/test7/lab.py`, through `reports.canonical`) also drops a leading series resistor before comparing. The difference decides only the parallel RC network N2, built `p(R1,C1)` and selected as `L0-R0-p(R1,CPE1)` in its three sweeps, with a fitted series resistance of {{R-T7S-R0-MIN}} to {{R-T7S-R0-MAX}}. Requiring the built number of series resistors (`scripts/paper/test7_strict.py`, `paper/evidence/test-7/strict.json`), Q1 is {{R-T7S-Q1}}, Q2 {{R-T7S-Q2}}, the class over all sweeps {{R-T7S-ALL}}, and the single commitment (N2_2, `AmbiguousSelection`) becomes a wrong one ({{R-T7S-WRONG}}). Q3 as fixed by the protocol is unaffected. On the calibrated reanalysis the strict class is {{R-T7CS-CLASS}} with the chain floor, {{R-T7NS-CLASS}} with the noise-floor rule, and {{R-T7RS-CLASS}} with the noise-floor rule without the fixture; the added series resistances, {{R-T7CS-R0-MIN}} to {{R-T7CS-R0-MAX}}, are of the scale of the offsets of the resistors after de-embedding (below).

**Counts by network.** The three sweeps of a network share its components and the chain, so they are not independent. Counted by network (`scripts/paper/cluster_counts.py`, `paper/evidence/engine/cluster-counts.json`), the prospective run matched the class in the majority of the sweeps of {{R-CL-T7}} networks; the calibrated reanalysis matched every sweep of {{R-CL-T7C}} networks. In test 8P the rule matched the majority of the sweeps of {{R-CL-T8P}} resistor–capacitor devices, and the default configuration committed to a wrong class on {{R-CL-T8P-DEF}} devices.

**Table S8. Laboratory dummy cells, prospective run (seed 42), every spectrum.**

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

**Measurement chain.** The open circuit and five resistors measured alone characterize the leads and the instrument (Table S9). The open-circuit sweeps were not used to fit the capacitance of equation (3): their apparent capacitance changed by a factor of 2.4 between three consecutive sweeps (230–541 pF), at impedances of $10^6$–$10^9$ Ω where the current is near the resolution of the instrument, so they measure the current floor of the instrument rather than a stable shunt path; the resistors, whose impedances span the range of the networks, gave about 3 pF consistently (Table S10). The 1 kΩ, 9.97 kΩ and 99.7 kΩ resistors deviate from their values by 0.7–5.8 % in abs(Z) and by up to 12° in phase at the band edges, far more than the declared accuracy of 0.3 %; this is the scale of the structure the selected circuits add to the simplest networks. The 11.4 Ω and 100.6 Ω resistors deviate by up to 12 % and 2.9 %, mostly a constant offset of their value (see the calibration below).

**Table S9. Measurement chain, raw deviations of the open circuit and the resistors.**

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

**Reference-standard calibration.** The fixture of equation (3) of the manuscript was fitted, by `eis calibrate-standard`, to the 1 kΩ, 9.97 kΩ and 99.7 kΩ resistors of each of the three sweeps of the chain bank (150 points per fit, relative residuals, each standard weighing alike). Table S10 gives the three fixtures and, for each standard, the largest relative deviation $|Z_{\mathrm{d}} - R|/R$ after de-embedding; the largest over a fit is its chain floor. The gain and the capacitance agree across sweeps to 0.03 % and 10 %; the inductance varies between 1.7 and 2.4 µH. The chain floor is set in every sweep by the 99.7 kΩ standard above 30 kHz, where the shunt path of the leads is not a single capacitance. The 11.4 Ω and 100.6 Ω resistors were not used: after de-embedding, their impedance sits a constant 1.13 Ω and 1.70 Ω below the recorded value at every frequency (10 % and 1.7 %), an offset of the value itself, while the 1 kΩ resistor sits 0.4–0.5 Ω (0.05 %) below it. An offset of 0.4 to 1.7 Ω, independent of frequency and of the same sign for the three, is what a two-wire reading of the recorded values would add through the resistance of its probes, which a four-terminal impedance measurement excludes; how the recorded values were read was not logged, so this explanation is a hypothesis that a four-wire measurement of the resistors will settle. The reanalysis de-embedded every network spectrum with the first fixture (`paper/evidence/calibration/fixture.json`), whose own floor is {{R-CALF-S1-FLOOR}}, and declared the accuracy at the largest chain floor of the three, {{R-CAL-CHAIN}}; full mode, seed 42. The choice matters: each fixture declared at its own floor (`scripts/paper/calibration_floor.py`, `paper/evidence/calibration/fixture-floor.json`) gave the built class in {{R-CALF-S1}} (S1), {{R-CALF-S2}} (S2) and {{R-CALF-S3}} (S3) sweeps, with no commitment to a wrong class ({{R-CALF-FALSE}}). Every miss was a sweep of N5 or N1_1, the 10 ms parallel RC (9.94 kΩ ‖ 1.017 µF), and each ended in `ParametersNotIdentifiable` or `TopologyDependent`. Their measured impedance falls to 0.9 Ω at 100 kHz (1.6 Ω for the capacitor alone, partly canceled by the lead inductance), where the spread of the fitted lead inductance, 1.7–2.4 µH, is about 0.4 Ω, nearly half of it; the standards, of 1 kΩ and more, do not bound the error of the chain at such low impedances.

**Table S10. Reference-standard calibrations of the measurement chain.**

| sweep of the standards | $g$ | $L$ (µH) | $C$ (pF) | 1 kΩ | 9.97 kΩ | 99.7 kΩ | chain floor |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S1 | $0.9940\angle{-0.061^\circ}$ | 2.14 | 3.20 | 0.60 % | 2.41 % | 5.86 % | 5.86 % |
| S2 | $0.9942\angle{-0.056^\circ}$ | 1.69 | 3.10 | 0.61 % | 2.03 % | 7.20 % | 7.20 % |
| S3 | $0.9943\angle{-0.067^\circ}$ | 2.38 | 2.90 | 0.63 % | 2.08 % | 5.44 % | 5.44 % |

**Declared-accuracy sweep.** Every dummy-cell sweep was analyzed at eleven declared accuracies (Table S11), the same value entering the error model (equation 4 of the manuscript) and the accuracy rule over all converged candidates; 0.3 % is the default configuration (`scripts/paper/accuracy_window.py`, `paper/evidence/accuracy-window/summary.json`). On the calibrated cells the class matched in every sweep from 7 % to 30 %; at 0.3 %, with the fixture, in {{R-T7C-DEFAULT-CLASS}}. No calibrated sweep reached a selection state on a wrong class at any accuracy. The same spectra without the fixture matched in 16, 27 and 32 of 33 at 0.3 %, 5 % and 12 %. With the accuracy in the error model alone, at the chain floor, the class matched in {{R-T7C-AICC-CLASS}}.

**Table S11. Class match of the selected circuit by declared accuracy (sweeps).**

| set | n | 0.3 % | 1 % | 2 % | 3 % | 5 % | 7 % | 10 % | 12 % | 15 % | 20 % | 30 % |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| laboratory N1–N9, calibrated | 33 | 23 | 26 | 27 | 27 | 28 | 33 | 33 | 33 | 33 | 33 | 33 |
| laboratory L1–L5, no fixture | 17 | 3 | 6 | 6 | 5 | 5 | 6 | 8 | 7 | 7 | 7 | 7 |
| public D1, no fixture | 8 | 6 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 | 8 |
| public D2, no fixture | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

**Noise-floor rule.** The rule declares $a = \max(1\,\%, 3\,\varepsilon_{\mathrm{KK}})$, where $\varepsilon_{\mathrm{KK}}$ is the relative RMS residual of the Lin-KK fit reported by the default run of the same spectrum (`lin_kk.relative_rms`). On the calibrated cells the best fit of the built class left {{R-AW-RATIO-MIN}} to {{R-AW-RATIO}} times $\varepsilon_{\mathrm{KK}}$ (Figure 5b of the manuscript). It was applied, besides the calibrated and uncalibrated laboratory cells, to the 11 Randles and Beaunier sweeps of PH (D1, `R0-p(R1,C1)`, eight sweeps; D2, `p(C1,R1-p(R2,C2))`, three sweeps) and to 17 sweeps of five further laboratory networks measured on the same instrument model: L1 `R0-C1`, L2 `p(R1,C1)` and L3 `R0-p(R1,C1)-p(R2,C2)` (ten sweeps), and the inductive L4 and L5. Under the rule, the class matched in {{R-T7C-NOISE-CLASS}} calibrated sweeps, {{R-T7R-NOISE-CLASS}} uncalibrated sweeps, {{R-D12-CLASS}} public sweeps and {{R-L-CLASS}} sweeps of L1–L3, with {{R-T7C-NOISE-FALSE}}, {{R-T7R-NOISE-FALSE}}, {{R-D12-FALSE}} and {{R-L-FALSE}} selection states on a wrong class. The public miss is a pulse-excitation sweep of D2 that the engine rejects; the two L1–L3 misses are a parallel RC (L2) whose corner lies outside the band, selected as a resistor with a lead inductance, and a two-arc network (L3) selected with one arc. On the parallel inductor–capacitor networks L4 (`R0-p(C1,L1)`, four sweeps) and L5 (`R0-p(C1,L1)-p(R2,C2)`, three sweeps) the class matched in {{R-LL-CLASS}} and {{R-LL-FALSE}} selection states named a wrong class (default configuration: {{R-LL-DEFAULT-FALSE}}): every L4 sweep selects `R0-p(C1,R1-L1)`, the tank with the winding resistance of the inductor, and two L5 sweeps select RC circuits without the tank.

**Scope of the policy.** At the default 0.3 % the all-candidates scope is inactive, and 20 spectra of S3 gave identical selections with and without the flag (`paper/evidence/equivalence/s3_scope_guard.json`). On model-generated spectra a declared accuracy of a few percent hides structure those spectra contain by construction: on M9 panel a at 12 %, the top-1 truth fell from {{R-M9A-TOP1}} to 71/240 (`m9_negative_control.json`), and under the noise-floor rule, which declares 1–3 % (median 2 %) on these spectra, the top-1 truth was {{R-M9N-A-TOP1}} and {{R-M9N-B-TOP1}} in the two panels against {{R-M9A-TOP1}} and {{R-M9B-TOP1}} by default, while the truth stayed among the five best in 214/240 and 220/240 (`paper/evidence/accuracy-window/m9-noise-rule.json`). The development sets, the reserved partition and the full corpus were analyzed without the policy.

**Blind test on public measured networks (test 8P).** The noise-floor rule was tested, unchanged, on public measured networks that no engine run had seen. The protocol (`paper/protocols/test-8-public/PROTOCOL.md`), with the sources and their published checksums, the ground truth read from the documentation, the gates and the analysis script (`scripts/paper/test8_public.py`), was committed to the public repository (commit `0f4bfbf`) before any file was downloaded; the converted spectra were frozen by SHA-256 (commit `62aa36e`) before any run, and the result was committed once (commit `fb81e2a`). Two deviations, both recorded before any result was read (`DEVIATIONS.md`): the passive networks of [@aouichak2026passive], the only public measurements of networks with inductors, were excluded because their sweep is linear (eight points below 1 MHz), and the test was restricted to groups A (resistor–capacitor networks) and D (diffusion), because no public measured data exist for inductor networks in the electrochemical band or for a characterized constant-phase element. The sample: {{R-T8P-UDC}} sweeps of the Randles section of a Gamry Universal Dummy Cell 4 (200 Ω in series with 3.01 kΩ ∥ 1 µF [@gamry_udc4]) measured with a Gamry 1010E from 1 MHz to 0.1 Hz in two Faraday cages, galvanostatic and potentiostatic, at several amplitudes and grounding configurations [@gulyas2026artefacts]; two discrete networks `R0-p(R1,C1)` and `R0-p(R1,C1)-p(R2,C2)` with measured components and three equimolar ferri/ferrocyanide cells (10, 15 and 20 mM) measured from 100 kHz to 10 Hz with an AD5941-based analyzer [@zarkasi2026electrocore]. Runs: full mode, seed 42, no calibration, default configuration and the rule. The blind run used a rebuild of `be536a4` (`paper/evidence/test-8-public/result-blind.json`). Because 51 of the 393 spectra carry a drift flag, the test was run again with `a058d00` (`result.json`); the re-run reproduced every count of Table S12 and of this section.

**Table S12. Test 8P (rule runs; default configuration in brackets).**

| question | population | result | gate |
| --- | --- | --- | --- |
| Q1 built class selected | {{R-T8P-G}} RC sweeps | {{R-T8P-Q1}} ({{R-T8P-UDC}} sweeps of one commercial dummy cell, 2/2 discrete RC networks) [{{R-T8P-DEF-Q1}}]; Wilson lower bound {{R-T8P-Q1-LOW}} | lower bound ≥ 0.70: passed |
| Q2 built class among the five best | {{R-T8P-G}} RC sweeps | {{R-T8P-Q2}} | ≥ 90 %: passed |
| Q3 wrong commitments | {{R-T8P-N}} spectra | {{R-T8P-Q3}} [{{R-T8P-DEF-Q3}}] | ≤ 1: passed |
| Q4 wrong commitments on networks with inductors | none (excluded: linear sweep) | not evaluated | none: no spectra |
| Q5 Warburg element selected | 3 ferri/ferrocyanide spectra | {{R-T8P-Q5}} [{{R-T8P-DEF-Q5}}] | every spectrum: failed |

The test failed on Q5. The Lin-KK residual of the ferri/ferrocyanide spectra, {{R-T8P-FERRI-KK-MIN}} to {{R-T8P-FERRI-KK-MAX}}, set the declared accuracy at {{R-T8P-RULE-MIN}} to {{R-T8P-RULE-MAX}}, at which the diffusion tail above 10 Hz is not resolved: the rule selected a single or double arc with a series inductance or abstained (`LibraryInsufficient`). With the rule the engine reached a selection state on {{R-T8P-COMMIT}} spectra; on the other resistor–capacitor spectra the selected circuit was the built one, reported with its competitors. At the default accuracy, the misses on the dummy cell were a constant-phase element in place of the capacitor or a second arc. Three features narrow Q1: {{R-T8P-UDC}} of the RC sweeps are of a single device, so the sweeps are not independent cells and the Wilson bound overstates the evidence; in {{R-T8P-FLOOR}} RC sweeps the rule declared its 1 % minimum, so Q1 tests that minimum more than the factor of three; and Q1 scores the selected circuit, on which the engine committed in {{R-T8P-COMMIT}} spectra.

**Two measured spectra.** Figure S1 shows the two situations of this section in the measured data (`scripts/paper/figure_s1_data.py`, `paper/evidence/figure-s1/curves.json`; each fitted curve is the measurement minus the residual stored in the report). On sweep 2 of network N7, two arcs in series, the engine abstained (`PredictivelyEquivalent`): the series form and the nested ladder `R0-p(CPE1,R1-p(R2,CPE2))` fit to the same relative RMS error, and their curves cannot be told apart. On the 10 mM ferri/ferrocyanide cell, measured down to 10 Hz, Lin-KK left residuals of {{R-T8P-FERRI-KK-MIN}} to {{R-T8P-FERRI-KK-MAX}} on these cells, and the Randles form with a Warburg element fits worse than two arcs over the measured band (legend of Figure S1): the diffusion tail lies below the band and inside the scatter, so the rule, declaring {{R-T8P-RULE-MIN}} to {{R-T8P-RULE-MAX}}, does not resolve it.

[[FIGURE figureS1 | **Two measured spectra, each with two competing fits.** (a) Nyquist plot of sweep 2 of the dummy cell N7, built `R0-p(R1,C1)-p(R2,C2)`, with the series two-arc circuit the engine selected (solid) and the nested ladder (dashed); the engine abstained as predictively equivalent. (b) The 10 mM ferri/ferrocyanide cell of test 8P, whose reference model is `R0-p(C1,R1-W1)`, with the circuit selected by the noise-floor rule (solid) and the Randles form with a Warburg element (dashed). The relative RMS error of each fit is given in the legend; filled points mark measured frequencies, labeled. Axes are equally scaled.]]

## S8. Full-corpus pass

Every non-reserved spectrum of the normalized public corpus [@gonzalez2026corpus] (141 893 spectra) was analyzed in quick mode without uncertainty analysis (`scripts/benchmark/corpus_run.py`), with build `1dda2ea`; the spectra it left `DataInvalid`, the only ones the drift correction can change, were analyzed again with `a058d00`; model-generated spectra (the synthetic sector and the three BatteryDEV datasets) ran with `--instrument-accuracy=0`. No run failed. On the 32 062 spectra of measured datasets, coverage was {{R-CORPUS-COVERAGE}}, selection states {{R-CORPUS-STATES}}, Lin-KK failures {{R-CORPUS-KK}}, `DataInvalid` {{R-CORPUS-INVALID}} and `DriftCorrected` {{R-CORPUS-DRIFTCORR}}. On the 28 319 BatteryDEV spectra, which carry no measurement noise, coverage was 99.9 % and selection states 23.8 %; the synthetic sector (81 512 spectra) mostly ends in `LibraryInsufficient`, because a spectrum without noise is accepted only when a candidate reproduces it exactly. The per-sector and per-dataset counts are in `paper/evidence/engine/corpus_summary.json`. The measured spectra were analyzed again in full mode (1024 starts, otherwise the same flags), by a rebuild of `be536a4` and, for the spectra it left `DataInvalid`, by `a058d00`; Section S10 compares the two passes.

## S9. Reproduction

Table S13 lists every build with the analyses it ran; the build is not bit-reproducible, so each rebuild of one source is listed separately.

**Table S13. Build provenance (binary SHA-256).**

| build | binary SHA-256 | used for |
| --- | --- | --- |
| `a058d00` | `7cdf5e4d1afebbed6c10f0896dce1fa4a510cd129a895a4a4b8b5ffc7c68a904` | the engine described in the paper: development sets of Table 2, measured corpus (spectra left `DataInvalid`), test 8P (re-run), S3 replicate with its sensitivity and risk–coverage runs, extrapolating split of S3, reserved partition (re-run, Section S6), test-9 confirmation |
| `be536a4` | `b98b82ce670e30f17e9e0e67ed0d5bcccf9fbe7cf652621666be380bada5f8e3` | the engine before graded drift; its default configuration reproduces build `1dda2ea` on the full corpus |
| `1dda2ea` | `d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba` | prospective evaluations (test 7, reserved partition) |
| rebuild of `be536a4` | `ed5a615e127e78292a5fb8b1cadaa308bc56319467365ae8f6100f4ed5d655f6` | analyses of Section S10 |
| rebuild of `be536a4` | `ed3fdea1121aec9d206af82ad39eb9911e19116f99400559f87665c0e2486209` | constant sensitivity, test-7 equivalence, validity thresholds, full-mode corpus pass, blind run of test 8P |
| `be536a4` with the opt-in `--profile-overdispersion` flag (off unless named) | `b6ed5638259e4a38f84e203d986231e0e45a1da0652c4c8da2d9e574b79a7c1a` | fixture floors, E1 ablation, error structure on M9, first opening of test 9; it reproduced the stored test-7 and declared-accuracy reports before use |


| result | script | evidence |
| --- | --- | --- |
| development sets (S3, M3, U3, ST3, PH) | `scripts/fastsuite/suite.py` | `paper/evidence/engine/fastsuite.json` |
| independent simulator | `scripts/benchmark/m9_impedancepy.py`, `eis bench` | `m9_panel_a.json`, `m9_panel_b.json` |
| selection states on four measured datasets | `scripts/benchmark/resolved_eval.py` | `measured_banks.json` |
| AutoEIS comparison | `scripts/benchmark/e1_autoeis.py`, `e1_score.py` | `e1_rows.json`, `e1_rows_nofilter.json`, `e1_rows_iters100.json` |
| AutoEIS on the laboratory dummy cells (post hoc) | `scripts/benchmark/e1_autoeis.py`, `scripts/paper/e1_test7.py` | `paper/evidence/test-7/autoeis.json` |
| laboratory dummy cells | `scripts/test7/lab.py` | `paper/evidence/test-7/` |
| reference-standard calibration | `eis calibrate-standard` (three sweeps of the 1 kΩ, 9.97 kΩ and 99.7 kΩ standards) | `paper/evidence/calibration/` |
| declared-accuracy sweep, chain-floor and noise-floor rules | `scripts/paper/accuracy_window.py` | `paper/evidence/accuracy-window/summary.json` |
| noise-floor rule on M9 | `scripts/paper/accuracy_noise_m9.py` | `paper/evidence/accuracy-window/m9-noise-rule.json` |
| scope of the all-candidates flag | `eis bench --accuracy-all-candidates` | `paper/evidence/equivalence/` |
| test 8P, blind test on public measured networks | `scripts/paper/test8_public_ingest.py`, `test8_public.py` | `datasets/banks/test8-public/`, `paper/evidence/test-8-public/result.json` |
| class score of the model-generated sets | `scripts/paper/synthetic_metrics.py` | `paper/evidence/engine/synthetic-metrics.json` |
| strict class match on the dummy cells | `scripts/paper/test7_strict.py` | `paper/evidence/test-7/strict.json` |
| each fixture at its own chain floor | `scripts/paper/calibration_floor.py` | `paper/evidence/calibration/fixture-floor.json` |
| counts by network or device | `scripts/paper/cluster_counts.py` | `paper/evidence/engine/cluster-counts.json` |
| constant-phase exponents above 1 | `scripts/paper/cpe_exponent_audit.py` | `paper/evidence/engine/cpe-exponent.json` |
| reserved partition stratified by dataset | `scripts/paper/reserved_stratified.py` | `paper/evidence/reserved-e3/stratified.json` |
| reduced forms and ablation of E1 | `scripts/paper/e1_reduced.py`, `e1_ablation.py` | `paper/evidence/engine/e1_reduced.json`, `e1_ablation.json` |
| seed consensus | `scripts/paper/commitment_stability.py` | `paper/evidence/engine/commitment-stability.json` |
| extrapolating held-out frequencies on S3 | `scripts/paper/s3_extrapolation.py` | `paper/evidence/engine/s3_extrapolation.json` |
| error structure and measurement chain on M9 | `scripts/benchmark/m9_noise_variants.py`, `scripts/paper/accuracy_noise_m9.py` (noise-floor rule), `scripts/paper/m9_noise_score.py` | `paper/evidence/engine/m9_noise.json`, `paper/evidence/engine/m9_noise_rule.json` (declared levels) |
| reserved partition | `scripts/benchmark/corpus_run.py --reserved-only`, `e3_reserved.py` | `paper/evidence/reserved-e3/` (plan's run); `graded-drift-rerun/` (re-run) |
| full corpus | `scripts/benchmark/corpus_run.py` | `corpus.json`, `corpus_summary.json` |
| factor of the noise-floor rule | `scripts/paper/accuracy_factor.py` | `paper/evidence/accuracy-window/factor-sensitivity.json` |
| S3 replicate, risk and coverage | `scripts/paper/s3_replicate.py`, `risk_coverage.py` | `paper/evidence/s3-replicate/` |
| constants of the ranking on S3R | `scripts/paper/s3r_sensitivity.py` | `paper/evidence/s3-replicate/sensitivity.json` |
| test-7 reports of the paper engine | `scripts/paper/test7_equivalence.py` | `paper/evidence/equivalence/test7-diff.json` |
| validity thresholds on the measured corpus | `scripts/paper/validity_sensitivity.py` | `paper/evidence/engine/validity-sensitivity.json` |
| full mode against quick mode on the measured corpus | `scripts/benchmark/corpus_run.py --mode full`, `scripts/paper/quick_vs_full.py` | `paper/evidence/equivalence/quick-vs-full.json`, `quick-vs-full/` |
| plain-AICc baseline on E1 | `scripts/paper/e1_aicc_baseline.py` | `e1_aicc_baseline.json` |
| summary and registry | `scripts/paper/evidence_summary.py`, `registry_build.py` | `paper/evidence/engine/summary.json`, `paper/results_registry.json` |
| figures | `scripts/paper/jes_figures.py` | `paper/figures/jes/` |
| commitment stability across seeds | `scripts/paper/commitment_stability.py` | `paper/evidence/engine/commitment-stability.json` |
| declared library inventory | `scripts/paper/library_inventory.py` | `paper/evidence/engine/library.json` |
| undetermined parameters behind `ParametersNotIdentifiable` | `scripts/paper/pni_causes.py` | `paper/evidence/engine/pni-causes.json` |
| Figure S1, two measured spectra | `scripts/paper/figure_s1_data.py`, `jes_figures.py` | `paper/evidence/figure-s1/curves.json` |

## S10. Robustness analyses

None of these analyses changes the engine or its configuration. The recounts of the dummy cells by the strict class match and by network are in Section S7, the class score of the model-generated sets in Section S4, and the reduced forms and the ablation of E1 in Section S5.

**Seed consensus** (`scripts/paper/commitment_stability.py`, `paper/evidence/engine/commitment-stability.json`). A commitment of the seed-42 run is reported whether or not the other seeds agree; every seed selected the same circuit on {{R-ST3-COMMIT-ALL}} ST3 spectra on which some seed committed. A majority consensus over the six seeds, which commits only to a circuit selected by more than half of the runs, would have kept {{R-ST3-CONSENSUS}} of the seed-42 commitments. A consensus over seeds is planned as an option of the next version of the engine.

**Factor of the noise-floor rule** (`scripts/paper/accuracy_factor.py`, `paper/evidence/accuracy-window/factor-sensitivity.json`). The rule $a = \max(1\,\%, k\,\varepsilon_{KK})$ was rerun at $k$ = 1.5, 2, 2.5, 3, 4, 5 and 7 on every dummy-cell spectrum. On the calibrated laboratory cells the built class was selected in every spectrum ({{R-FK-CAL-MIN}}) at every $k$ from 2 to 7, so the result does not hinge on $k = 3$; without calibration the class matched in 29 to 32 of 33 over the same factors, with one wrong commitment at $k = 2.5$. With $k$ chosen on the other networks and scored on the network left out (most class matches, then fewest wrong commitments, then the smallest $k$), the built class was selected in {{R-FK-CAL-LONO}} calibrated and {{R-FK-RAW-LONO}} uncalibrated spectra. The networks with inductors are the exception: wrong commitments fall to none ({{R-FK-LC-K4-FALSE}}) only at $k = 4$, so the rule is not established for them.

**Replicate of S3** (`scripts/paper/s3_replicate.py`, `paper/evidence/s3-replicate/`). The generator and configuration of S3 drew 330 new spectra with seed 348790058, fixed before the draw, and the engine ran with the configuration of S3, recalibrating nothing. The selected circuit was the generating one in {{R-S3R-TOP1}} of the in-library spectra; commitments were correct in {{R-S3R-RESOLVED}}; out-of-library false certainty was {{R-S3R-OOL}}, which misses the 10 % limit the support window was set to meet on S3: the window calibrated on S3 does not hold that limit on a new draw.

**Held-out frequencies at the edges of the band** (`scripts/paper/s3_extrapolation.py`, `paper/evidence/engine/s3_extrapolation.json`). The held-out 20 % of S3 is drawn at random over log-frequency, so the held-out points lie between training points and the prediction check of `PredictionUnstable` is an interpolation. The 330 spectra of S3 were run again with the held-out 20 % at the high end or at the low end of the band, everything else unchanged, beside the random split as a control, which reproduced the S3 endpoints ({{R-S3X-RANDOM-TOP1}}). Holding out the high end, the selected circuit was the generating one in {{R-S3X-HIGH-TOP1}}, commitments were correct in {{R-S3X-HIGH-CORRECT}} and out-of-library false certainty was {{R-S3X-HIGH-OOL}}; holding out the low end, {{R-S3X-LOW-TOP1}}, {{R-S3X-LOW-CORRECT}} and {{R-S3X-LOW-OOL}}. `PredictionUnstable` rose from {{R-S3X-RANDOM-PU}} spectra to {{R-S3X-HIGH-PU}} and {{R-S3X-LOW-PU}}: when competing circuits must extrapolate, their predictions part, and the check that is nearly idle under the random split begins to abstain. The fewer correct selections reflect a narrower fitted band, not wrong commitments, whose share of correct ones stays near 90 %.

**Error structure and measurement chain on M9** (`scripts/benchmark/m9_noise_variants.py`, `scripts/paper/m9_noise_score.py`, `paper/evidence/engine/m9_noise.json`). The M9 spectra carry proportional noise, the error model the engine assumes. Both panels were generated again with the same circuits, parameter values and frequencies and with noise of the structure measured on electrochemical systems [@agarwal1995stochastic], equal in the real and imaginary parts, $\sigma = \alpha |Z''| + \beta |Z' - R_0| + \gamma |Z|^2/R_m + \delta$ with $\alpha = \beta = 0.002$, $\gamma = 0.001$, $R_m$ the largest $|Z|$ of the spectrum and $\delta$ equal to $10^{-4}$ times the smallest, so that the error is not proportional to |Z|. A second set added the same noise to the impedance seen through the measured chain of equation (3), with the gain, lead inductance (2.1 µH) and stray capacitance of fixture S1. The engine ran with its default settings (seed 42, the review binary of Table S13). With this error structure the generating circuit was selected in {{R-M9-OZA-TOP1}} and {{R-M9-OZB-TOP1}} spectra, against {{R-M9A-TOP1}} and {{R-M9B-TOP1}} with proportional noise, and in its class in {{R-M9-OZA-CLASS}} and {{R-M9-OZB-CLASS}}; {{R-M9-OZA-WRONG}} and {{R-M9-OZB-WRONG}} commitments were to a wrong class, against {{R-M9-PROPA-WRONG}} and {{R-M9-PROPB-WRONG}}. Through the chain, the lead inductance entered the selected circuits, so the generating circuit itself was selected in {{R-M9-OZCA-TOP1}} and {{R-M9-OZCB-TOP1}}; with the class match, which accepts series inductances, in {{R-M9-OZCA-CLASS}} and {{R-M9-OZCB-CLASS}}, and {{R-M9-OZCA-WRONG}} and {{R-M9-OZCB-WRONG}} commitments were to a wrong class. With the noise-floor rule declared on the same spectra, the class match rose to {{R-M9-OZRA-CLASS}} and {{R-M9-OZRB-CLASS}}, and the commitments to a wrong class to {{R-M9-OZRA-WRONG}} and {{R-M9-OZRB-WRONG}}. Nearly all of these wrong commitments were on spectra generated with a diffusion element or a nested constant-phase network, selected as a series of constant-phase arcs: the error of the chain, not the error structure, is what the default configuration does not absorb, and declaring a coarser accuracy lets the engine commit to the simpler, wrong, form. The class match counts a constant-phase element in place of a Warburg element, or the Foster form of a nested constant-phase network, as wrong.

**Risk and coverage** (`scripts/paper/risk_coverage.py`, `paper/evidence/s3-replicate/risk-coverage.json`). On the Kramers–Kronig-consistent spectra of S3R, out-of-library ones included, the engine committed on {{R-RC-ENGINE-COV}} spectra and {{R-RC-ENGINE-RISK}} commitments were wrong. A naive rule that commits to the lowest-AICc circuit when the next one is at least 4 AICc units behind committed on {{R-RC-NAIVE-COV}} spectra with {{R-RC-NAIVE-RISK}} wrong: fewer commitments at a higher risk. The file also gives the naive rule at gaps from 0 to 20 and the engine's support window from 2 to 10 (`eis reclassify`, no refit).

**AutoEIS on circuits it can express.** On the 40 spectra of E1 whose generating circuit has no distributed element (W, Wo, Ws, G), EIS-Infer named the exact topology in {{R-E1X-ENGINE}} and AutoEIS in {{R-E1X-AUTOEIS}} (class {{R-E1X-AUTOEIS-CLASS}}). A baseline that fits a fixed list of 29 circuits, including every generating circuit of the sample, with impedance.py and selects by plain AICc without abstention (`scripts/paper/e1_aicc_baseline.py`, `paper/evidence/engine/e1_aicc_baseline.json`) named the exact topology in {{R-E1-AICC}} spectra.

**Constants of the ranking** (`scripts/paper/s3r_sensitivity.py`, `paper/evidence/s3-replicate/sensitivity.json`). S3R was rerun changing one declared constant at a time: the floor of the effective sample fraction that sets $\hat c$ (0.1 and 0.4 against 0.2), the largest relative standard error called identifiable (0.25 and 1.0 against 0.5) and the parsimony window (ΔAICc 2, 4 and 16 against 8). The rerun at the production values reproduced every S3R endpoint. Over the floor and the identifiability ratio the selected circuit was the generating one in {{R-SENS-TOP1-MIN}} in-library spectra in every variant, and the share of correct commitments ranged from {{R-SENS-PREC-MIN}} to {{R-SENS-PREC-MAX}}. The parsimony window moves the top-1 truth from {{R-SENS-PARS2}} at the Akaike convention of 2 to {{R-SENS-PARS16}} at 16. Out-of-library false certainty was at most {{R-SENS-OOL}} in every variant: the constants trade a few commitments, not the safety of the selection states.

**Profile threshold with the correlation factor** (post hoc; `--profile-overdispersion`, variant `profile-chat` of `scripts/paper/s3r_sensitivity.py`, `paper/evidence/s3-replicate/sensitivity.json`). The profile check of the parameters (Section S3) uses the threshold $3.84\,\mathrm{RSS}/(2N-k)$ without the factor $\hat c$ of the ranking. S3R was rerun with that threshold multiplied by $\hat c$, beside a paired rerun at the production configuration, which reproduced every S3R endpoint and every selection. With $\hat c$, the selected circuit was the generating one in {{R-CHAT-TOP1}} in-library spectra, unchanged; commitments were correct in {{R-CHAT-RESOLVED}} against {{R-CHAT-BASE-RESOLVED}}, with {{R-CHAT-WRONG}} wrong commitments in both; out-of-library false certainty was {{R-CHAT-OOL}}, unchanged. Twelve spectra changed state, none changed the selected circuit, and the three commitments lost were correct: the factor makes the profile check more conservative without removing a wrong commitment.

**Equivalence on the test-7 spectra** (`scripts/paper/test7_equivalence.py`, `paper/evidence/equivalence/test7-diff.json`). The 33 dummy-cell spectra of test 7 were analyzed again with the paper engine, with the 11 seeds and arguments of the prospective opening. {{R-T7EQ}} reports (`final_report.json` and `report.json`) were identical to those of the frozen build except for run times, so the prospective result is also the result of the engine described here.

**Validity thresholds** (`scripts/paper/validity_sensitivity.py`, `paper/evidence/engine/validity-sensitivity.json`). A spectrum is flagged when Lin-KK fails (relative RMS above 5 %, unless the residual is approximation-limited or noise-dominated) or the sweep drifts (F above 15 and a drift of at least 2.5 %); a drifting spectrum is then corrected (`DriftCorrected`, S3) or, when the correction does not remove the drift, `DataInvalid`. The grid below concerns the flag, which both outcomes share. The diagnose mode of the engine reports every quantity these rules read; on the 32 062 measured spectra the rules were re-evaluated over a grid of thresholds (Lin-KK 5–20 %, F 7.5–60, drift 1.25–5 %), reproducing the engine's own flags at the production values ({{R-VAL-PROD}}). Raising the Lin-KK threshold to 20 % leaves {{R-VAL-KK20}} failures against 8.3 %, because the failing spectra fail by a wide margin. Over the whole grid `DataInvalid` ranged from {{R-VAL-MIN}} to {{R-VAL-MAX}}; the share depends mainly on the drift rule. In the full-corpus pass a spectrum that fails the quality control (too few points, too short a range, or a drift flagged by the quality score) is also `DataInvalid`, whatever these two rules say.

**Full mode against quick mode** (`scripts/paper/quick_vs_full.py`, `paper/evidence/equivalence/quick-vs-full.json`). The measured spectra of the full-corpus pass were analyzed again in full mode. On the paired spectra, full mode reached a selection state on {{R-QF-STATES-FULL}} against {{R-QF-STATES-QUICK}} in quick mode, with coverage {{R-QF-COVERAGE-FULL}}; the two modes gave the same validity or selection state on {{R-QF-STATE-AGREE}} spectra and agreed on whether a selection state was reached on {{R-QF-RESOLVED-AGREE}}; validity and the Lin-KK verdict, which do not depend on the optimizer, were identical on every spectrum. Where both reached one, the selected circuit was the same in {{R-QF-SELECTED-AGREE}}: the corpus-level shares do not depend on the mode, but the circuit a single quick-mode run commits to on a measured spectrum often changes with the optimizer budget, which is why every other result of the paper uses full mode.

## S11. Ferricyanide at a glassy-carbon and a gold disc (test 9)

**Design.** Potassium ferricyanide (0, 1, 5, 10, 15 and 20 mM) in 0.1 M KCl, measured on a glassy-carbon disc of 3 mm diameter and a gold disc of 0.8 mm diameter (TEQ4Z, 100 kHz to 0.1 Hz, 60 points). Potentials are given against a chlorided silver wire immersed directly in the solution (Ag/AgCl quasi-reference electrode), the laboratory's standard reference; the secondary glassy-carbon set of 2026-12-10 was measured with an earlier wire of the same kind, before it was replaced. The protocol (`paper/protocols/test-9/PROTOCOL.md`) was frozen before the first run: a diffusion element in the selected circuit of at least 15 of 18 ferricyanide spectra, at most one wrong commitment, no diffusion element in the blanks, a slope of ln $Z_\mathrm{diff}$(1 Hz) against ln $c$ between −1.5 and −0.5, and an Au/GC ratio of the diffusion impedance within a factor of two of the area ratio.

**First opening.** With the engine before graded drift, the drift test made {{R-T9-FIRST-INVALID}} spectra `DataInvalid` and the test failed. The cells drifted during the 0.1 Hz sweeps by 3 to 44 % of $|Z|$, as a diffusion layer growing under the DC bias does. The design explains the growth: the solutions held ferricyanide without ferrocyanide, so the cell had no reversible rest potential, and at a fixed DC bias the ferrocyanide formed at the electrode diffused away into a bulk that held none. The electrode therefore drew a net reduction current throughout the sweep, and the diffusion layer thickened as the frequency fell. An equimolar ferri/ferrocyanide solution at its open-circuit potential would avoid this; the protocol did not use one. This failure motivated graded drift (S3), which was then developed and checked on the synthetic, public and corpus sets without these spectra.

**Confirmation.** A confirmation protocol fixed before the run (`CONFIRMATION.md`) ran the same spectra and gates once with the final engine. `DataInvalid` fell to {{R-T9-CONF-INVALID}} and no spectrum received a wrong commitment, but a diffusion element was selected in {{R-T9-CONF-T1}} ferricyanide spectra, and the test failed again. The spectra had been seen before the change, so this run is a confirmation, not a blind test.

**Post hoc subset.** After the confirmation, the spectra recorded at 170 mV on glassy carbon, at 135 and 140 mV on gold and with the earlier silver wire were judged by the authors to carry spurious features and are excluded; the published dataset holds the remaining 11 (both discs at 110 mV and the two blanks). Because the subset was chosen after the result, it is described, not tested. On glassy carbon, the selected circuit held a diffusion element in {{R-T9-GC-DIFF}} spectra and one was among the five best in {{R-T9-GC-TOP5}}; the diffusion impedance at 1 Hz fell with concentration with a slope of {{R-T9-SLOPE}} ± {{R-T9-SLOPE-SE}} ({{R-T9-SLOPE-N}} spectra), as planar semi-infinite diffusion predicts (−1). On gold the selected circuit held a diffusion element in {{R-T9-AU-DIFF}} spectra (among the five best in {{R-T9-AU-TOP5}}); the method returned ladders of three and four arcs instead. The cause was not established: at 0.1 Hz the diffusion length $\sqrt{D/\omega}$, about 35 µm for ferricyanide, is still small against the 400 µm radius, so radial diffusion alone does not explain it, and the gold spectra may carry surface processes that the series does not resolve; specific adsorption of chloride on gold in 0.1 M KCl is one candidate that these spectra cannot separate. No spectrum of the subset received a commitment ({{R-T9-COMMIT}}): the method reported its best circuit and abstained. Of the blanks, the glassy-carbon one held no diffusion element and the gold one did.

[[REFERENCES]]
