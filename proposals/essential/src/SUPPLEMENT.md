<!--
Proposal C (essential): the accessible supplement (reader's guide, production
supplement and the passages moved by the concise version) plus S23, which keeps,
verbatim from proposal B, the detail that this version removes from the main text.
-->
<!-- template ../../accessible/src/SUPPLEMENT.md -->

## S23. Detail condensed in the main text

The main text of this version states each method and result once, at the level needed to follow the argument. The passages below keep the detail it leaves out, in the order of the main text.

<!-- derived block MANUSCRIPT "Methods" sha=8337fb7609d8 -->
**Software.** Every result of the default engine comes from one build, the version released with the paper (repository commit `0393674`, binary SHA-256 `79d228d6…`; Data and code availability). The exploratory accuracy-aware re-evaluation uses a later build of the same engine (commit `e7e6566`; its binary hash is recorded with the evidence), whose default reports are byte-identical to the released build on the 202 spectra checked (S21). The equation-equivalence and `pyimpspec` same-topology controls do not run the engine: they compare the element equations and fixed-circuit fits with an independent implementation. The sealed test also runs a comparator build named in its protocol.

<!-- derived block MANUSCRIPT "Data partitions and governance" sha=501a868e9791 -->
**Development-exposed partitions.** Every partition other than the sealed test was available while the engine was developed: the development datasets, the internal held-out set (a leave-family-out set that was not fitted during development, although its results were consulted), the additional measured datasets, the stability samples and the re-evaluation sets.

<!-- derived block MANUSCRIPT "Impedance, circuits and candidates" sha=dda7ec5db1f2 -->
**Candidates.** A capacitive arc has $Z'' < 0$. Five generalised distributed elements are implemented but off by default, and every result uses the classical set. The literature shapes always include a charge-transfer arc with a Warburg or a Gerischer element (in series and in the Randles arrangement) and a two-arc circuit with a finite-length Warburg tail, plus two adsorption-loop circuits when inductive low-frequency points are present (S20).

<!-- derived block MANUSCRIPT "Fitting and certification" sha=239fedbc596a -->
**Fitting.** Starting points are drawn log-uniformly within the parameter bounds from root seed 42. A fit is admissible when it converged, its residuals are finite, it was not discarded and its relative RMSE is at most 0.1; certified when its objective, residuals and parameters are finite, the optimiser converged, its relative RMSE is at most 0.1 and no parameter sits at a bound. A primary model with a parameter at a bound stops at `ParametersNotIdentifiable`.

<!-- derived block MANUSCRIPT "Ranking and its assumptions" sha=2fd01625d376 -->
<!-- derived block MANUSCRIPT "Refining the pool" sha=a0b55ad2b3ef -->
**Ranking.** The factor $\hat c$ of equation (2) is the variance-inflation factor of the QAICc form of Burnham and Anderson [@burnham2002], used here as an approximate correction for serial correlation rather than for overdispersion; the small-sample term keeps the nominal $n$, and $k$ counts the circuit parameters only. A spectrum without measurement noise keeps $f = 1$ with a residual floor, so that among exact fits the parameter count decides. In the policy Top-5, if the preferred candidate fits above the acceptance limit, the first identifiable candidate that fits is selected instead, and a warning records it. A model is set aside from the support set when it only extends the primary (a chain of edits, each removing a leaf or an arc or specialising a CPE to a capacitor, turns it into the primary), fits worse, is never identifiable, and the primary is determined (the largest relative standard error of its parameters is at most 0.10): such a model is the primary plus unsupported structure, not another explanation of the data.

**Instrument-accuracy mode.** An optional, exploratory mode (`--instrument-accuracy`), off by default, also judges the models against a declared relative accuracy floor of the measurement, 0.003 of $|Z|$ [@biologic2019an54]. On precise measured spectra it prefers the smallest submodel of the AICc winner that fits within that floor, and it reserves a candidate slot for the ideal two-arc network. Every result outside the dummy-cell analysis comes from the default engine, whose reports the mode leaves byte-identical (S21).

<!-- derived block MANUSCRIPT "Stability, prediction and identifiability" sha=d11bd823352a -->
**Testing the competitors.** Each seed has its own random stream. The quick mode of the critical campaign uses a smaller library budget and no structural enumeration. Besides AICc-order and candidate-set changes, a change between seeds can be an alias. In the held-out split, band tails and extrapolation are reported separately. Profile likelihood is applied to every parameter, a parasitic inductance included, and `ParametersNotIdentifiable` holds when the primary model is not identifiable in any seed. The cross-topology flag (`topology_dependent` in the report) is an interpretational flag, distinct from the `TopologyDependent` validity state.

<!-- derived block MANUSCRIPT "Report status and decision states" sha=f8d0cd0696a4 -->
**Report status.** `Valid` is a certified, identifiable fit that separates the competing hypotheses; `Qualified` a fit with explicit warnings, such as a non-identifiable AICc winner or tied hypotheses. A spectrum counts as answered unless it is `Rejected` or its training subset is structurally insufficient. `StableSelection` requires the modal Top-1 circuit in at least 80 % of the seeds, its structural class in at least 80 % and a mean Top-5 Jaccard overlap of at least 0.80. In a single run without held-out frequencies, several supported topologies give `PredictivelyEquivalent`, because one run cannot single one out.

<!-- derived block MANUSCRIPT "External controls" sha=59d7b12ce6af -->
<!-- derived block MANUSCRIPT "Re-evaluation sets and the sealed tests" sha=bc73bd0eee15 -->
**Controls and sealed tests.** AutoEIS is used only for the same-topology and harmonised-ranking controls; no comparison of each tool's workflow, budget or speed is reported, because AutoEIS cannot express the W, Wo, Ws and Gerischer families. A reference circuit, fitted outside the ranking, gives a secondary agreement diagnostic (S6). The parts of the sealed test were frozen with a recorded seed; the spectra of part S with no noise or with proportional, floor or correlated noise are Kramers–Kronig consistent (KK-consistent), and M is `soec-graz-stack` and `metsupercap-edlc`. The stability subset is 30 spectra of M and 30 of U; S, M and U are run once with the split of the re-evaluation sets. The endpoints are generating-topology recovery (E1), seed stability (E2), the precision of `Resolved` (E3), false certainty out of the library (E4), drift detection (E5), coverage and held-out error on M and U (E6, E7) and the noise-free flag (E8). In the dummy-cell test every spectrum is run with 11 seeds, full mode and no split; D2 was measured by a pulse method and by a high-impedance analyser.

<!-- derived block MANUSCRIPT "Parameter interpretation depends on the circuit" sha=b7a788abe6fe -->
**Identifiability campaign.** Each model was fitted with 128 starts, 20 bootstrap resamples and 11 profile points. A 100-spectrum pilot found the local warning weakly aligned with profile likelihood and bootstrap (S8).

<!-- derived block MANUSCRIPT "How often a spectrum is Resolved" sha=8192b4a7e7b7 -->
**`Resolved`.** On the noise-free held-out set `Resolved` does not imply agreement with the label. On the 20-seed critical sample three spectra fail only the last check, because their residuals are correlated. The fit-limit curve is computed on the 2 706 runs that are not noise-free: 10.3 % at a relative RMSE of 0.05 and 11.1 % at 0.075, 0.1, 0.15 and 0.2.

<!-- derived block MANUSCRIPT "Limitations" sha=175dbe7f8cc8 -->
**Limitations in full.** The accuracy floor is a declared constant, not the specification of each instrument, and the mode removes real arcs smaller than that constant; its prospective test needs the leads and the instrument characterised separately. Treating parasitic elements as nuisance parameters, or bounded exponents with a one-sided criterion, was not evaluated. The state counts are order-dependent (co-occurrence in S10). The ablations cover candidate source, start budget, weighting, ranking rule and parsimony window, not every stage of the pipeline. Whether other automated tools show the same instability across seeds was not tested, although the full-mode samples show the same contrast as the quick-mode critical campaign; 1 316 of the 2 969 development spectra, and the whole held-out set, are synthetic or noise-free.
