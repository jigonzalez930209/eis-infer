<!--
Body of the concise supplement. Production sections are included verbatim;
the "derived" passages hold the text that the concise main text shortens.
-->
<!-- include section SUPPLEMENT "S1. Reproducibility" -->

<!-- include section SUPPLEMENT "S2. Datasets and roles" -->

<!-- include section SUPPLEMENT "S3. Outcome schema" -->

<!-- include section SUPPLEMENT "S4. Decision and coverage by bank" -->

<!-- include section SUPPLEMENT "S5. Hierarchical agreement" -->

<!-- include section SUPPLEMENT "S6. Certified-reference breakdown (BatteryDEV held-out)" -->

<!-- include section SUPPLEMENT "S7. Threshold curves" -->

<!-- include section SUPPLEMENT "S8. Identifiability pilot" -->

<!-- include section SUPPLEMENT "S9. Internal baselines" -->

<!-- include section SUPPLEMENT "S10. Robustness" -->

<!-- derived block MANUSCRIPT "Reproducible is not unique" sha=f3530b6ca52a -->
**Topology and parameter stability (Figure S1).** Topological instability and predictive disagreement are different axes: in the 11-seed `batterydev500` panel the largest group after the fully stable one is an unstable topology with stable conditional parameters ({{R-QUADRANT-US}} of 100; Figure S1), so several circuits can each be well determined and predict alike inside the band. That panel is noise-free, so it shows the behaviour of the optimiser on exact curves; on measured spectra the same separation is shown by the critical sample, where 56 stable selections have a non-identifiable parameter.

<!-- include section SUPPLEMENT "S11. Frequency holdout" -->

<!-- include section SUPPLEMENT "S12. External tools" -->

<!-- include section SUPPLEMENT "S13. Expert panel" -->

<!-- include section SUPPLEMENT "S14. Reproduce" -->

<!-- include section SUPPLEMENT "S15. Grammar, canonicalisation and aliases" -->

<!-- include section SUPPLEMENT "S16. Diagnostic consensus" -->

<!-- include block SUPPLEMENT "S17. Re-evaluation sets and the sealed test" -->

<!-- derived block MANUSCRIPT "The sealed test" sha=071b8102ecef -->
The re-evaluation sets used in development agree with the sealed test (Figure S5): set B answered {{R-CORR2-COVERAGE}} of its spectra (median held-out relative RMSE {{R-CORR2-RMSE}}) and set C {{R-FINAL-COVERAGE}} ({{R-FINAL-RMSE}}), with and without the spectra used for tuning (below).

<!-- include block SUPPLEMENT "Spectra used for tuning" -->

<!-- include block SUPPLEMENT "Bank composition of sets B and C" -->

<!-- include block SUPPLEMENT "The sealed test" -->

<!-- derived block MANUSCRIPT "The sealed test" sha=071b8102ecef -->
<!-- derived block MANUSCRIPT "Fitting and certification" sha=239fedbc596a -->
**Further detail of the main-text results.** Most `Resolved` verdicts fall on noise-free and proportional-noise spectra (24 of 40 and 31 of 80 in-library runs); under correlated or drifting noise the engine names one circuit only once in 40 runs each, as the `NoiseCorrelated` and `DataInvalid` states require. The 36 unanswered spectra of U are `DataInvalid` (23), `TrainSubsetInsufficient` (8 short sweeps that fail only because a fifth of their points is held out) and `LibraryInsufficient` (5). A parameter at its bound accounts for 40 of the 132 measured spectra of the sealed test that stop at `ParametersNotIdentifiable`; such a fit is admissible but not certified.

<!-- include block SUPPLEMENT "Scope of the Lin-KK test" -->

<!-- include block SUPPLEMENT "Validity states in the frozen sets" -->

<!-- include block SUPPLEMENT "How often a spectrum is `Resolved`" -->

<!-- derived block MANUSCRIPT "How often a spectrum is Resolved" sha=8192b4a7e7b7 -->
On the held-out set `Resolved` does not mean that the selected circuit is the labelled one: there the selected circuit agrees with the label exactly on 0 of 80 spectra and canonically on 16, and 41 of the 80 noise-free spectra are `LibraryInsufficient` because no candidate reproduces them exactly.

<!-- include block SUPPLEMENT "Consensus axis on the critical 100 × 20 sample" -->

<!-- include block SUPPLEMENT "S18. Equations and implementation anchors" -->

<!-- derived block MANUSCRIPT "Measurement quality and training sufficiency" sha=5f0c97b3ca7f -->
### Measurement quality, Lin-KK and training sufficiency

This is the full description that the main text (Methods) summarises.

Measurement quality is computed on the full ingested spectrum before any split, so that deliberately held-out frequencies are not mistaken for acquisition gaps, as a descriptive penalty score (points, span, density, duplicates, gaps, outliers, noise, continuity, drift, saturation and sign mix), not a probability. The Lin-KK test [@boukamp1995; @schonleber2014], a linear form of the measurement model of Agarwal et al. [@agarwal1992], is also evaluated on the full spectrum. It decides consistency: a Wald–Wolfowitz runs test on the signs of its residuals separates structure from noise, and a residual above the pass limit whose signs look random ($z > -1.96$) is a conditional pass. When the violation is confined to one edge, the band that remains consistent (at least two-thirds of the points and two decades) is fitted. One extra regressor, $t_k \hat Z_k$, detects an impedance that changes linearly over the sweep (F > 15 and a change above 2.5 %). A Lin-KK residual below $10^{-5}$, or one that still falls with the ladder size below $6 \times 10^{-4}$, flags a spectrum without measurement noise.

Training sufficiency applies only when a held-out split is requested. It is computed on the training indices: a subset is structurally insufficient when it has fewer than ten points, spans less than one decade, is sparser than three points per decade, keeps less than half of the ingested points, or overlaps the test indices. This is reported as `TrainSubsetInsufficient`, never as `DataInvalid`. A spectrum analysed without a split is fitted on all its points and cannot receive this state.

<!-- derived block MANUSCRIPT "Ranking and its assumptions" sha=f14ae757c4dc -->
### Assumptions of the effective AICc

This completes the description of equation (2) of the main text.

The engine measures $p$, the fraction of sign changes, on the residuals of the Lin-KK fit, not of each candidate. The Lin-KK model is a flexible Kramers–Kronig-consistent description of the same spectrum and does not depend on the candidate, so one common factor is applied to every candidate, preserving comparability of the adjusted scores [@burnham2002]; a factor estimated from each candidate's own residuals would reward the circuits that fit worst. Negative correlation is not credited ($p$ is capped at 1/2), and $f$ is floored at 0.2, that is $\hat c \le 5$, because a variance-inflation factor much above about 4 points to a structural lack of fit rather than to correlated noise [@burnham2002]. A spectrum without measurement noise keeps $f = 1$, and a residual floor of $10^{-5}$ per observation is added to its RSS, so fits below that floor tie on likelihood and the parameter count decides. The common error variance is profiled out and adds the same constant to every candidate, so it does not change the order.

Two further approximations are declared. First, the residuals of the Lin-KK model are not pure measurement noise: its ladder of RC terms leaves a small oscillation of its own, so $p$ is a pragmatic proxy of the correlation, not a clean estimator. Second, $(1-\rho)/(1+\rho)$ is the effective sample fraction for estimating a mean under AR(1) errors; it is used here as a heuristic discount of the likelihood term, not as an exact effective size for a nonlinear fit.

The errors of the real and the imaginary part at one frequency are taken as independent, so each frequency contributes two observations; the Kramers–Kronig relations couple the expected values of the two parts, not their measurement errors, and independent errors of equal variance are the usual description of potentiostat noise [@orazem2008; @agarwal1992].

<!-- derived block MANUSCRIPT "Stability, prediction and identifiability" sha=d11bd823352a -->
### Held-out spread and profile likelihood: further detail

The held-out spread $\Delta Z$ of equation (3) of the main text combines the spread of the real and of the imaginary parts. The split is an evaluation device; a report without a split is fitted on every point. The profile-likelihood threshold uses the nominal $2N$ observations rather than the effective number of the ranking, a deliberately permissive choice: the effective number would widen the interval and leave more parameters undetermined. Parasitic and electrochemical elements have the same veto; on the measured spectra of the sealed test, the inductance is never the only undetermined parameter.

<!-- include section SUPPLEMENT "S19. Scope of the report" -->

<!-- include section SUPPLEMENT "S20. Candidate sources, neighbourhood search and nesting-consistent fitting" -->

<!-- include block SUPPLEMENT "S21. Physical circuits of known topology" -->

<!-- derived block MANUSCRIPT "Ranking and its assumptions" sha=f14ae757c4dc -->
<!-- derived block MANUSCRIPT "Physical circuits of known topology" sha=dca10fc72598 -->
### The instrument-accuracy mode and its exploratory results

This is the full text that the main text (Methods; Results, physical circuits) summarises.

**Definition.** Equation (2) judges a model against the measurement noise only; it has no term for the accuracy of the measurement. An optional, exploratory mode (`--instrument-accuracy`) adds one; it is off by default, its prospective test on laboratory dummy cells did not support it, every result outside the physical-circuit analysis and this section is from the default engine, and the mode's code leaves the default reports byte-identical. It uses a **declared relative accuracy floor** $a$, by default 0.003 of $|Z|$: an assumed generic floor of the order of the tightest contours that instrument makers publish [@biologic2019an54], neither a vendor contour, which varies with frequency, impedance and current range, nor the accuracy of the experiment; a deployed version would take $a(f, |Z|, \text{range})$. The mode combines two interventions. The **accuracy-aware selection rule** applies to a measured spectrum that passes Lin-KK with a relative residual of at most $a/4$: among the submodels of the AICc winner (the reductions and CPE-to-capacitor specialisations that keep its series resistance), the one with the fewest parameters whose relative RMSE is at most $a$ becomes the primary model; the raw Top-5 is kept and the replaced winner is named in a warning. The **ideal-network reserve candidate** keeps a slot for the ideal two-arc network `R0-p(R1,C1)-p(R2,C2)`, which the DRT does not always resolve. Structure that changes the impedance by less than $a$ is then not attributed to the cell, whether it comes from the measurement chain or from the cell itself.

**The built network under the default engine.** On the seven D1 spectra whose Lin-KK residual is below $10^{-3}$, the built network fits with a relative RMSE of {{R-T5-D1-BUILT-RMSE}}, {{R-T5-D1-BUILT-OVER-KK}} times the Lin-KK residual, and its residual is systematic and largest above 1 kHz ({{R-T5-D1-RESID-HF}}; Figure 5B of the main text). The built network alone ranks far behind the selection. On the two high-impedance analyser spectra of D2 the ideal two-arc network enters the pool in neither of its response-equivalent forms, only in CPE versions.

**Exploratory re-evaluation.** The mode was specified with these spectra in view, so its results on them generate a hypothesis; they are not a prospective test. With the protocol's configuration and seeds, its selection rule applies to {{R-ACC-PHYS-RULE}} spectra, the D1 spectra whose Lin-KK residual is below a quarter of the declared accuracy floor, and on each of them the Top-1 is the built network in all 11 seeds, with its elements within {{R-ACC-PHYS-ELEMENT-ERR}} of their nominal values. With ideal capacitors, and a response-equivalent form and a lead inductance accepted, the nominal network is the Top-1 for {{R-ACC-PHYS-EQUIV-DEFAULT}} spectra of D1 and D2 by default, {{R-ACC-ABL-RULE-EQUIV}} with the accuracy-aware selection rule alone (the D1 spectra), {{R-ACC-ABL-RESERVE-EQUIV}} with the ideal-network reserve candidate alone (the two analyser spectra) and {{R-ACC-PHYS-EQUIV}} with both. Accepting a capacitor's loss as well, it is the Top-1 for {{R-ACC-PHYS-CLASS}} with both against {{R-ACC-PHYS-CLASS-DEFAULT}} by default, and for {{R-ACC-ABL-RULE-CLASS}} with the rule alone, because the reserve candidate gives the breadboard spectrum an extra ideal arc. Under the frozen canonical gates, P1 and P2 would still fail ({{R-ACC-PHYS-TOP1}} and {{R-ACC-PHYS-TOP5}}), with {{R-ACC-PHYS-RESOLVED}} `Resolved` runs, {{R-ACC-PHYS-FALSE}} of them on a wrong network. The re-evaluation with an instrument-accuracy-aware policy indicates that the error model is an important contributor to the departure. On the analyser spectra, the reserved ideal two-arc candidate also shows that candidate availability contributes. On a synthetic dataset of 40 instrument-like networks, a regime that the paper's synthetic draws never reach, the nominal network is the Top-1 for {{R-ACC-PS-MODE}} with the policy and {{R-ACC-PS-DEFAULT}} without it. On the same dataset, `Resolved` was issued with a Top-1 that is not the canonical built topology on {{R-ACC-PS-FALSE-DEFAULT}} spectra by default and on {{R-ACC-PS-FALSE-MODE}} with the policy ({{R-ACC-PS-FALSE-CLASS-MODE}} when a CPE in place of a capacitor is accepted): on precise spectra of ideal networks the verdict certifies over-parameterised relatives of the built circuit. Finally, the registered numerical endpoints of the sealed test were not degraded when its sets were replayed with the policy.

**Cost on real cells.** The policy has a cost on clean measurements of real cells, which is why it is off by default. Its precondition holds for {{R-ACC-CAMPAIGN}} stored runs of the paper's campaigns. On 80 clean battery spectra the rule applied to {{R-ACC-BATT-APPLIED}}, removed an arc in {{R-ACC-BATT-FEWER-ARCS}} of these applications, and left a held-out relative RMSE of up to {{R-ACC-BATT-RMSE-MAX}}: a process of the cell whose contribution is smaller than the accuracy floor cannot be told from the instrument's.

<!-- include block SUPPLEMENT "The laboratory dummy-cell test (sealed)" -->

<!-- include section SUPPLEMENT "S22. Analyses reported outside the main text" -->
