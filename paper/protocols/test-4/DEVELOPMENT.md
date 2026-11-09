# Engine revision for sealed test 4 — development log

## Data

Everything here comes from development data (`PROTOCOL.md` §4):
* the opened test 3, which is S3, M3, U3 and the stability subset ST3;
* the synthetic validation draws V1 (seed 118294061) and V2 (seed 772201944);
* dev-A and dev-B.

No engine has been run on any spectrum that test 4 seals.

The scorecard is `scripts/test4/score.py`. It uses the endpoint code of the
sealed tests and pairs every run with the stored outputs of c5 (the test-3
candidate) and of the baseline.

## Starting point (c5 on test 3)

c5 passed E1, E4, E6 and E8. It failed:
* **E2:** 25 vs 26 of 60;
* **E3:** 27/29, Wilson lower bound 0.78;
* **E5:** 0/52;
* **E7:** coverage 0.787.

## Kept

### c6a — sweep-drift test (E5)

Lin-KK gets one extra regressor, `t_k·Ẑ_k`: a measurement that changes
linearly over the sweep.
* **Method.** It is fitted beside an N/2-term ladder and gives an F statistic
  and the drift fraction β. With one ladder element per point (the main
  Lin-KK fit) the drift is absorbed: c5 passes all 52 drift spectra.
* **Prototype check.** The prototype β tracks the true drift with correlation
  0.96.
* **Rule.** Drift is detected when F > 15 and |β| ≥ 2.5 %. The thresholds were
  chosen on S3, V1 and V2 so that every draw passes on its own.

Decision with the author: detected drift sets the validity state
`DataInvalid`, but the run **still answers**.
* The drift test flags about 20 % of real spectra (zhu-zenodo, liion, SOEC).
* As a rejection, it would have cut E6 coverage from 0.98 to about 0.75.

| draw | drift detected (52) | false `DataInvalid` (278) |
| --- | ---: | ---: |
| S3 | 38 (0.73) | 6 (0.022) |
| V1 | 42 (0.81) | 10 (0.036) |
| V2 | 43 (0.83) | 7 (0.025) |

Selection, coverage and held-out error are unchanged.

### c6b — `NoiseCorrelated` state (E3)

Three of the five wrong `Resolved` runs over S3, V1 and V2 have correlated
(AR(1)) noise. The information criterion assumes independent errors.
* **Rule.** When the Lin-KK residual signs fail the runs test
  (z < −1.96, on a spectrum that carries noise), no selection state is
  granted.
* **Synthetic effect.** Pooled `Resolved` precision goes from 91/96 to 85/88.

| draw | `Resolved` correct / total | Wilson lower bound |
| --- | --- | ---: |
| S3 | 25/25 | 0.867 |
| V1 | 32/33 | 0.847 |
| V2 | 28/30 | 0.787 |

Cost on real data: `Resolved` falls from 37 to 4 (M3) and from 17 to 10 (U3).
The residuals of real instruments are mostly correlated. Not yet discussed
with the author.

### c7 — the Levenberg–Marquardt step in scaled coordinates (E2)

**Root cause of the seed instability.** LM solved the unscaled damped system
`JᵀJ + λ·D` by QR with a 1e-12 relative pivot tolerance.
* For deep circuits the columns of `J` span many decades, so at most random
  starts the solve failed. LM then stopped without a trial step: "stalled"
  after one iteration and about 2k evaluations.
* Which circuits a seed could fit was therefore a matter of luck. One fixed
  circuit's AICc ranged from −257 to −904 across seeds.

**Fix** (`lm.rs::damped_step`).
* Solve in √diag-scaled coordinates. The step is the same in exact
  arithmetic.
* Treat a failed solve as a rejected step: shrink the radius and raise λ.
* All seeds now converge, into at most two basins.
* **Cost:** about 5× the CPU time per run. Tier 1 takes about 50 min on 28
  threads.

**Effect on its own (c7):**
* ST3 is **35/60 against 26 for the baseline** (+14/−5, p = 0.032). E2
  passes on development data for the first time.
* The fix exposes a hidden dependency: the earlier engines' truth accuracy and
  `Resolved` counts relied on deep competitors failing to fit.
  * S3 Top-1 falls to 141 (c5: 153).
  * E3 collapses to 10 `Resolved`.

### c7b — effective sample size in the information criterion (E1)

AICc counts every point as independent. Lin-KK measures how correlated the
residuals are, from the fraction of sign changes `p` of its residuals:
* `ρ = cos(π·min(p, ½))`;
* `n_eff/n = (1−ρ)/(1+ρ)`, the AR(1) effective sample size, floored at
  `EFFECTIVE_FRACTION_FLOOR = 0.2`.

The ranking AICc, BIC and AIC use `n_eff` in the likelihood and penalty terms
(`FitResult::ranking_statistics`, `stats::statistics_effective`). A
noise-free spectrum keeps `n_eff = n`.
* S3 Top-1 **159/200** (baseline 138: +29/−8). ST3 **37/60** (+16/−5,
  p = 0.013).
* **Cost on real data:**
  * U3 coverage 113/150 (c7: 121);
  * U3 median held-out RMSE **9.16e-3, above the 8.9e-3 gate** (c7: 7.21e-3);
  * M3 145/150 at 5.86e-3 (c7: 148, 5.30e-3).
* Status: kept for now. The floor or the scope must be tuned (see Open).

### c7e — nested extensions of a determined primary are not competitors (E3, E4)

With every competitor fitted, the support window now contains trivial
extensions of the primary that the data cannot identify, e.g. `R0-p(R1,C1)`
and `R0-CPE1` at ΔAICc ≈ 2.2 beside the true `R0-C1`. They make the run
`topology_dependent`, which is why E3 fell to 10.

**Rule** (`decision.rs`). A model is set aside from the support set when all
of the following hold:
* it **extends** the primary: a chain of edits, each removing a leaf or an
  arc, or specialising a CPE to a capacitor, turns it into the primary
  (`candidates::nesting::extends`);
* its AICc is worse;
* it is never identifiable;
* **the primary is determined:** across seeds, the median of the largest
  relative standard error of its parameters is ≤ `DETERMINED_RELATIVE_ERROR`
  = 0.10. The value travels as `worst_relative_error` in `RankedCandidate`
  and `RankedModel`, and as `median_worst_relative_error` in
  `AggregatedModel`.

**How it got there:**
* **c7c** set aside every larger, worse, non-identifiable model, nested or
  not. E3 67/75 (Wilson lower bound 0.803), but **E4 17/78 = 0.22**: it also
  removed non-nested competitors, the other explanations that had kept
  out-of-library spectra unresolved.
* **c7d** restricted it to true extensions. E3 55/60 (0.819), but E4 still
  **10/78 = 0.128**.
* **Diagnosis of the 10 cases.** They are out-of-library truths
  (fractal-Gerischer 5, modified-inductor 3, de Levie 1, TLM 1) that a
  library circuit fits to noise level. None of these separate them from
  in-library correct runs:
  * the lack-of-fit ratio against Lin-KK;
  * the residual runs test;
  * the AICc gain per parameter;
  * the decision state (all are `ambiguous_selection`).

  What does separate them is precision. 7 of 9 have a primary parameter with
  relative error above 10 %, against 2 of 46 correct in-library runs. A
  library circuit that imitates a distributed element fits well but loosely.
* **c7e** adds the determined-primary condition.

| S3 | baseline | c5 | c7 | c7b | c7c | c7d | **c7e** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| E1 Top-1 (200) | 138 | 153 | 141 | 159 | 159 | 159 | **159** |
| E3 `Resolved` correct/total | — | 27/29 | 10/10 | 10/10 | 67/75 | 55/60 | **54/59** |
| E3 Wilson lower bound | — | 0.78 | 0.72 | 0.72 | 0.803 | 0.819 | **0.816** |
| E4 out-of-library `Resolved` (78) | — | 2 | 1 | 1 | 17 | 10 | **3** |
| E5 drift detected (52) | 0 | 0 | 38 | 38 | 38 | 38 | **38** |
| E8 noise-free (52) | — | 51 | 51 | 51 | 51 | 51 | **51** |

The 0.10 threshold was chosen looking at S3. V1 and V2 (tier 2) are its
independent check.

Real data (tier 1). E6 is M3 and E7 is U3. "Answered" counts runs that return
a model; the RMSE is the median held-out relative RMSE. The E7 gates are
coverage ≥ 0.90 and RMSE ≤ 8.9e-3.

| engine | M3 answered | M3 RMSE | M3 `Resolved` | U3 answered | U3 RMSE | U3 `Resolved` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| baseline | 146 | 5.23e-3 | — | 107 | 7.21e-3 | — |
| c5 | 147 | 5.23e-3 | 37 | 118 | 8.27e-3 | 17 |
| c7 | 148 | 5.30e-3 | 1 | 121 | 7.21e-3 | 7 |
| c7b, c7c, c7d | 145 | 5.86e-3 | 0 / 3 / 2 | 113 | 9.16e-3 | 9 / 17 / 13 |
| c7e | 145 | 5.86e-3 | 1 | 113 | 9.16e-3 | 11 |

Stability (ST3, canonical Top-1 identical in all 11 seeds, 60 spectra): the
baseline gives 26, c5 25, c7 35 (p = 0.032), c7b 37 (p = 0.013).

The scorecards (`score.py compare` outputs) and the SHA-256 of each binary are
in `development/scorecards/<engine>/`.

## In progress — P1 and P2: tuning `n_eff` (2026-11-06, second machine)

`paper/protocols/test-4/development/GUIDELINES_TEST4.md` P1 and P2. One binary carries every variant, so
they share a SHA-256 and differ only in flags:
* `--effective-sample always|correlated|off` (default `always`, = c7e);
* `--effective-fraction-floor <f>` (default 0.2, = c7e).

The pipeline applies the Lin-KK fraction only in the chosen scope and raises
it to the floor (`pipeline.rs`, `AnalysisConfig::effective_sample`,
`effective_fraction_floor`).

**S3 only.** This machine has no copy of the test-3 inputs or references
(`$EIS_MIRROR`), so M3, U3 and ST3, and the E1 pairing with the baseline,
are still to run. All counts are S3 (E1 population 200, E4 population 78).

| S3 | c7e | **c7e-r** | c7f-r (P1) | c7g (P2.1) | c7h (P2.2) |
| --- | ---: | ---: | ---: | ---: | ---: |
| flags | — | (default) | `--effective-sample off` | `--effective-fraction-floor 0.5` | `--effective-sample correlated` |
| E1 Top-1 (200) | 159 | **159** | 141 | 155 | 152 |
| E1 vs c7e-r, gained/lost | — | — | +2/−20 | +3/−7 | +0/−7 |
| E1 vs c7e-r, 95 % CI of the difference | — | — | [−0.136, −0.045] | [−0.054, 0.013] | [−0.065, −0.007] |
| E3 `Resolved` correct/total | 54/59 | 54/59 | 51/55 | 53/58 | 51/55 |
| E3 Wilson lower bound | 0.816 | 0.816 | 0.827 | 0.814 | 0.827 |
| E4 out-of-library `Resolved` (78) | 3 | 3 | 1 | 3 | 1 |
| E5 detected (52) / false (278) | 38 / 6 | 38 / 6 | 38 / 6 | 38 / 6 | 38 / 6 |
| E8 flagged (52) | 51 | 51 | 51 | 51 | 51 |

* **c7e-r reproduces c7e exactly** with a binary built on another machine,
  so the flags leave the default unchanged and the runs are reproducible
  across machines. c7f-r gives E1 141, the same as c7 (no `n_eff`), as
  expected: the c7e rule changes only the decision.
* **P1 (c7f-r)** passes its own rule on S3 (c7 with the same 141 had a lower
  bound of −0.037 against the baseline; E3 and E4 pass) but gives back
  18 points of E1 against c7e.
* **P2.1 (c7g) and P2.2 (c7h)** both keep E1 ≥ 150, the P2 rule.
* **Lin-KK screen.** On S3, `n_eff < 1` on 279 of 330 spectra, and below
  0.5 (the only ones the floor of 0.5 changes) on 92. 51 are noise-free.
  The screen runs in diagnose mode (`--mode diagnose`, ~7 ms per spectrum)
  and tells, before a full run, which spectra a variant can change.
* **Not decided.** The deciding criterion is the U3 median held-out RMSE
  (≤ 8.9e-3). Next: Lin-KK screen of M3/U3, then c7f-r, c7g and c7h on M3
  and U3, then choose one variant.
* **Expectation, not measured.** Real spectra are mostly correlated, so c7h
  may behave like c7e on U3; c7g is the more likely to lower the RMSE.

**Correction and c7q (QAICc), 2026-11-06.** The P1/P2 premise was wrong
(`paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2):
* the median paired U3 RMSE ratio is 1.000 for c7b vs c5 and for c7e vs the
  baseline; the U3 median moved because c7b answers 8 fewer spectra;
* the AICc small-sample correction used `n_eff`; on S3, c7e-r discards 83
  models in 17 runs as "too many parameters for AICc" (c7f-r, c7g: none);
* on U3, 69 of 148 spectra sit at the floor 0.2 (Lin-KK screen,
  `scripts/test4/screen_neff.py`).

c7q keeps `n_eff` in the likelihood term and uses the nominal n in the
correction (QAICc, `--nominal-small-sample`). S3: E1 158 (+2/−3 vs c7e-r),
E3 52/57 (0.811), E4 3, E5 38/6, E8 51, no discards. U3 to run on the mirror
machine (`run_p2.sh`, tag `c7q2`). U3 inputs can now also be built from the
public corpus (`scripts/test4/local_inputs.py`; all 150 match the frozen
hashes).

**Fixed (mirror machine, 2026-11-06).** The 9-point `tissue-bioimpedance`
spectrum aborted with the engine error "a frequency split needs at least 10
points".
* **Cause.** `FrequencySplitPlan` refused any spectrum with fewer than 10
  points. That duplicated the policy of `assess_train_sufficiency`, which
  already rejects a training subset with fewer than 10 points
  (`train_too_few_points`), with a reason.
* **Fix.** The split now builds a plan for any spectrum that leaves both a
  training and a test set. Plans for 10 or more points are unchanged, and so
  are their hashes.
* **Result.** The run now returns `Rejected` with the reason
  "quality control: spectrum unusable for fitting; train subset insufficient:
  train_too_few_points" (7 training points, 2 test points).
* **Effect on the gates.** E7 coverage does not change: the run was
  unanswered before and still is. Only robustness improves.
* **Not in the P1/P2 binary** (`eis-p2-84b0b65`). It enters the next build.

**Run time.** With `RAYON_NUM_THREADS=1` and `--workers 12` on 12 threads,
S3 (330 runs) took 31–33 min for every variant. Whether this setting is
faster than leaving the internal parallelism on was not measured.

### Tier 1 on the mirror machine (2026-11-06)

`scripts/test4/run_p2.sh` was run with `WORKERS=28`, binary `eis-p2-84b0b65`
(SHA-256 `48f29e85…`, commit `84b0b65`). Every column is paired with the
baseline (`24fb7709…`). Scorecards are in
`development/scorecards/<tag>/`.

| tier 1 | c7e2 | c7f2 (off) | c7g2 (floor 0.5) | c7h2 (correlated) | **c7q2 (QAICc)** |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 Top-1 (200), lower bound | 159, 0.046 | 141, −0.037 | 155, 0.029 | 152, 0.014 | **158, 0.045** |
| E3 correct/total (Wilson lower bound) | 54/59 (0.816) | 51/55 (0.827) | 53/58 (0.814) | 51/55 (0.827) | 52/57 (0.811) |
| E4 (78) | 3 | 1 | 3 | 1 | 3 |
| E5 / E8 | 38/6, 51 | same | same | same | same |
| M3 answered, median RMSE | 145, 5.86e-3 | 148, 5.30e-3 | 148, 5.38e-3 | 145, 5.86e-3 | **148, 5.48e-3** |
| U3 answered, median RMSE | 113, 9.16e-3 | 121, 7.21e-3 | 121, 7.51e-3 | 113, 9.03e-3 | **117, 7.21e-3** |
| U3 answered vs baseline, gained/lost | 11/5 | — | 14/0 (p = 0.0001) | — | 11/1 (p = 0.003) |
| U3 paired RMSE ratio, median | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |

**What this establishes.**
* **c7e2 reproduces c7e exactly** (159; M3 145, 5.86e-3; U3 113, 9.16e-3).
  The rebuild and the scripts are faithful.
* **The diagnosis of `paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2 holds.**
  * Removing only the `n_eff` small-sample correction (c7q2) recovers 4 U3
    spectra and brings the U3 RMSE back to 7.21e-3.
  * It keeps 158 of the 159 E1 hits.
  * The paired RMSE ratio is 1.000 everywhere, so the error moved by
    composition only.
* **c7h2 (correlated only) is rejected.** Real spectra are correlated, so it
  behaves like c7e on U3 (9.03e-3, above the gate).
* **c7f2 (off) is rejected.** It loses 18 E1 hits. Its lower bound,
  −0.037, passes the gate but leaves little margin.
* **Two variants pass every tier-1 rule:**
  * c7q2: E1 158, U3 RMSE 7.21e-3, U3 answered 117;
  * c7g2: E1 155, U3 RMSE 7.51e-3, U3 answered 121.

  Either one passes E1, E3, E4, E5, E6 and E8, and the E7 RMSE. **E7 coverage
  (0.78 and 0.81 against 0.90) is the only gate that still fails.**
* **c7q against c7g.**
  * c7q is the textbook QAICc, with no tuned constant, and has the higher E1.
  * c7g answers 4 more U3 spectra, through an empirical floor.
  * The choice is the author's. Tier 2 (V1, V2, ST3) runs on both, on the
    same binary.

### Tier 2 on the mirror machine (2026-11-07)

Same binary (`48f29e85…`), paired with the baseline. Scorecards:
`development/scorecards/{c7q2,c7g2}/compare-{baseline,c5}.json`.

| tier 2 | **c7q2 (QAICc)** | c7g2 (floor 0.5) |
| --- | ---: | ---: |
| V1 E1 Top-1 (200), lower bound | **165 vs 146, 0.041** | 160 vs 146, 0.013 |
| V2 E1 Top-1 (200), lower bound | **159 vs 143, 0.018** | 159 vs 143, 0.018 |
| V1 E3 correct/total (Wilson lower bound) | 67/69 (0.900) | 67/69 (0.900) |
| V2 E3 correct/total (Wilson lower bound) | 56/62 (0.805) | 58/64 (0.810) |
| V1 / V2 E4 (78) | 2 / 7 | 2 / 7 |
| V1 / V2 E5 sensitivity, false `DataInvalid` | 0.81, 0.036 / 0.83, 0.025 | same |
| V1 / V2 E8 sensitivity, false flags | 1.00, 0 / 0.98, 0 | same |
| **ST3 E2 stable (60) vs baseline 26** | **36, p = 0.021 (pass)** | 33, p = 0.072 (**fail**) |

* **c7q2 passes every tier-2 gate.** E2 on ST3 is the strongest so far
  (15 gained, 5 lost). c7g2 fails E2.
* **This confirms the author's choice of c7q (2026-11-06).** c7g is
  dropped.

### c7r — adequacy before parsimony, and the 33 unanswered U3 runs (2026-11-07)

**Diagnosis of the 33 U3 runs that c7q2 leaves unanswered.**

| cause | runs | verdict |
| --- | ---: | --- |
| nasa-pcoe: Re rises with frequency while Im stays negative; Lin-KK reaches only 5 % even with as many terms as points | 13 | honest abstention (data physically inconsistent) |
| Lin-KK fails elsewhere: real drift (ammonia, zhu VIII, F = 524) or high noise (skin) | 6 | honest. pyimpspec Lin-KK also fails on the five checked, with relative RMS 0.47–5.5 (ours 0.34–0.78) |
| Lin-KK itself at 8.6–9.5 % (`approximation_limited`): cavallaro 3, wisconsin 1 | 4 | honest |
| training subset insufficient: buchicchio 14-point spectra at 2.56 points per decade; tissue spectra of 10 and 9 points | 8 | honest; the 9-point spectrum is now a `Rejected` with `train_too_few_points` (`cf5e863`) instead of an engine error |
| non-identifiable: ammonia 150C (listeria rep2 is non-identifiable too, but is counted above under cavallaro) | 1 | honest |
| zhu III-0011: the parsimony-preferred `R0-p(R1,W1)` fits at 0.110, above the 0.100 limit, while `R0-p(R1,CPE1)-W1` fits at 0.095 and is the AICc best | 1 | **engine defect, fixed** |

**The fix (`3cd41bd`, `decision/mod.rs`).** The parsimony tie-break still
orders the identifiable candidates. If the preferred one fits above the
acceptance limit, the first identifiable candidate that fits is selected,
and a warning records it. Before, the run was rejected even though a
fitting identifiable model existed. Unit test
`an_inadequate_preferred_model_yields_to_an_identifiable_one_that_fits`.
End to end, zhu III-0011 is now `Qualified`, `R0-p(R1,CPE1)-W1`, test RMSE
0.036.

**Expected effect.** An offline simulation on the stored c7q2 outputs gives
U3 +1, with M3 and S3 unchanged, so U3 should reach 118/150 = 0.787.
**The honest ceiling of U3 coverage is therefore about 0.79**, just below
the 0.80–0.85 target. Every other unanswered run is a justified abstention.
**Tier 1 of c7r** (c7q + split fix + adequacy rule, `--nominal-small-sample`,
binary `927483b6…` from `3cd41bd`). Scorecards are in
`development/scorecards/c7r/`.

| tier 1 | c7q2 | **c7r** |
| --- | ---: | ---: |
| S3 E1 Top-1 (200), lower bound | 158, 0.045 | 158, 0.045 |
| S3 E3 (Wilson lower bound) / E4 / E5 / E8 | 52/57 (0.811) / 3 / 38/6 / 51 | identical |
| M3 answered, median RMSE | 148, 5.48e-3 | 148, 5.48e-3 |
| U3 answered vs baseline 107 (gained/lost) | 117 (11/1) | **118 (11/0, p = 0.0005)** |
| U3 median test RMSE | 7.21e-3 | 7.83e-3 |
| U3 paired RMSE ratio, median | 1.000 | 1.000 |

* **The fix behaves exactly as simulated.**
  * It gains one U3 run, zhu III-0011, and loses none.
  * S3 and M3 are unchanged, run by run.
* **The RMSE rise is composition only.**
  * The paired ratio is 1.000.
  * The rise comes from adding one spectrum with test RMSE 0.036 to an
    even count, where the median is the mean of the two middle values.
  * 7.83e-3 is still under the 8.9e-3 gate.
* **U3 coverage is 0.787.** This is the honest ceiling.
  * Every one of the remaining 32 unanswered runs is a justified
    abstention (table above).
  * E7 coverage is the only gate that still fails.

**Tier 2 of c7r (2026-11-07).** The result is identical to c7q2, spectrum
by spectrum:
* V1: E1 165 vs 146 (lower bound 0.041); E3 67/69 (0.900); E4 2; E5 42
  detected, 10 false; E8 52, 0 false.
* V2: E1 159 vs 143 (0.018); E3 56/62 (0.805); E4 7; E5 43, 7 false; E8
  51, 0 false.
* ST3: E2 36/60 vs 26, p = 0.021, which passes. There are 0 discordant
  runs against c7q2.

**Every gate except E7 coverage passes on tiers 1 and 2.**

**Tier 3 of c7r (2026-11-07): E2 on dev-A and dev-B, 50 spectra × 11 seeds
each.**

| set | c7r stable | baseline stable | gained/lost | p (one-sided) |
| --- | ---: | ---: | --- | ---: |
| dev-A (`lg3500-cathode-eis`) | **44** | 33 | 12/1 | 0.0017 |
| dev-B (`zenodo-21700-eis`) | **39** | 25 | 15/1 | 0.0003 |

* The baseline reference for dev-A did not exist on this machine. It was run
  here with `dev_stability.py`, using the same rebuilt baseline (`84fa93e4…`)
  as dev-B. Its metadata are in `development/scorecards/baseline-A/`. It gives
  33/50, the same count as c5.
* **A fix in `score.py`.** The first comparison read the missing reference as
  50 failed runs. Since 11 empty selections agree with each other, all 50
  counted as stable, so c7r appeared to "lose 6".
  * `score.py` now refuses to score a run that has neither a report nor an
    `engine_error.txt`.
  * Every stored scorecard was re-scored, and none had a missing run.

**c7r passes every development gate on all three tiers.** Under the E7
amendment (`DEVIATIONS.md`, 2026-11-07), U3 gives 118 against 107: 11 gained,
0 lost, p = 0.0005, RMSE 7.83e-3. The frozen absolute gate (≥ 0.90) still
fails, and is reported as `gate_as_frozen`.

## The bound candidate (2026-11-07)

* **QAICc became the engine default** (`997f430`). The flag
  `--nominal-small-sample` is replaced by the opt-out
  `--effective-small-sample`. The bound binary therefore is c7r with no
  extra option, and both engines run the configuration of `runs.py`
  (§5).
* **Build.** Release build of `f848220` on the evaluation machine. Binary
  SHA-256 `79d228d6…`.
* **Identity check on development data.** The binary was run on S3, M3 and
  U3 with no extra option and compared with c7r run by run: state,
  selection, Top-5, noise flag and test RMSE. There were **0 differences
  in 630 runs**.
* **Format check of the sealed material** (hashes only, no engine run):
  * protocol, baseline binary (`24fb7709…`) and synthetic files match;
  * the points of all 300 measured spectra match;
  * the work directory does not exist yet.
* **Binding.** `scripts/test3/bind.py --test test-4` (generalised in
  `f848220`). E7 uses the amended gate (`DEVIATIONS.md`, 2026-11-07).

## Rejected

* **Non-converged fits inside the support window as competitors.** Offline,
  this blocked 26 of 33 correct `Resolved` runs.
* **S1 (every move around the runners-up).** dev-A20 13/20 vs 15/20.
* **S2 (refit the five leaders with 4 096 starts after the neighbourhood).**
  dev-A20 14/20 vs 15/20, with 1.3× the time.
* **S3 (a runner-up also tries `+L` when the leader carries an inductance).**
  * The motivating case: in `…0018` the DRT reports no inductance (no
    positive Im), yet circuits with L win by 52 AICc, and only one seed finds
    them.
  * Result: dev-A 31/50 vs 33/50 (0 gained, 2 lost).
* **S4 (three independent search passes, pools merged, best fit per
  circuit).**
  * An offline simulation with overlapping seed groups predicted dev-A 41/50.
    It was optimistic.
  * Measured: 34/50 vs 33/50 (+4/−3, p = 0.5), at 2.9× the run time.
* **S5 (three search passes, the most frequent selected topology wins).**
  Kept as the option `--consensus-passes` (default 1).
  * dev-A 39/50 vs 33/50 (+7/−1, p = 0.035), at 2.9× the run time.
  * The full scorecard did not confirm it:
    * ST3 28/60, against 25 for c5 and 26 for the baseline (+5/−3, p = 0.36);
    * S3 Top-1 150 against 153 for c5 (three losses);
    * E3, E4, E5, E8 and M3/U3 coverage unchanged.
* **Lesson.** Every extra exploration tried (S1, S3, earlier C3) adds
  seed-dependent near-ties. Every cut (C1, C4, C5 of the 2026-11-05 lab)
  costs truth.

## Open

* **c7e gate status on development data.**
  * Pass: E1, E2 (from c7b), E3, E4, E5, E6 and E8.
  * **Fail: E7.** Coverage is 113/150 = 0.753 (gate 0.90) and RMSE 9.16e-3
    (gate 8.9e-3).

  The protocol adopts only if every gate passes. The baseline itself has U3
  coverage 0.713, and no engine has reached 0.90.

  Why the 37 U3 runs that c7e does not answer are rejected:

  | cause | runs |
  | --- | ---: |
  | Lin-KK or QC failure | 13 |
  | train subset insufficient, or split | 8 |
  | non-identifiable best candidate, or poor fit | ~15 |
  | engine error ("a frequency split needs at least 10 points") | 1 |

  By bank, nasa-pcoe accounts for 13.

  See `paper/protocols/test-4/development/GUIDELINES_TEST4.md`.
* **c7e tier 2.** Still to run:
  * V1 and V2, to check E1, E3 and E4 and the 0.10 threshold on new draws;
  * ST3, to confirm that E2 holds. The rule changes only the decision, not
    the fits.
* **The real-data cost of `n_eff` (c7b).** U3 RMSE is 9.16e-3 against the
  8.9e-3 gate, and coverage is 113 against 121 without it. P1 (off), the
  floor of 0.5 and the correlated-only scope are measured on S3 (see "In
  progress"); M3 and U3 are still to run. `n_eff` only in the ranking
  penalty is not implemented yet.
* **E3 on real data.** `Resolved` is low (c7d: M3 2, U3 13) because of c6b
  (`NoiseCorrelated`). Not discussed with the author yet.

* **E7 (U3 coverage 118/150).** The unanswered runs come from:
  * nasa-pcoe: mixed-sign spectra, outliers, all candidates non-identifiable;
  * buchicchio: split density;
  * too few points for the split;
  * Lin-KK failures.
* **E2 (seed stability).** Most of the remaining instability is a circuit one
  or two edits away, found by one or two seeds.

## The opening (2026-11-07)

Opened once, from 13:04 to 15:57 UTC, on this machine:
`scripts/test3/analyse.py open --test test-4` with 28 workers.
* Candidate `79d228d6…`, built from `f848220`.
* Baseline `24fb7709…`.
* Before the run, `analyse.py` re-checked every bound hash.
* Evidence is in `paper/evidence/test-4/`, recorded by
  `paper/manifests/test-4-opened.json` (commit `108f8f1`).

**Decision: the candidate is adopted. Every primary gate passes.**

| endpoint | candidate | baseline | gate |
| --- | --- | --- | --- |
| E1, S Top-1 truth (KK-consistent, in library) | 156/200 | 141/200 | diff +0.075, CI [0.017, 0.133] > −0.05: pass |
| E2, ST stable in 11 seeds | 43/60 | 27/60 | discordant 20/4, p = 0.0008: pass |
| E3, precision of `Resolved` | 59/65 | — | Wilson lower bound 0.813 ≥ 0.80: pass |
| E4, out-of-library resolved | 2/78 (0.026) | — | ≤ 0.10: pass |
| E5, drift detected; false `DataInvalid` | 41/52 (0.79); 10/278 (0.036) | — | ≥ 0.70; ≤ 0.05: pass |
| E6, M answered; median held-out RMSE | 146/150 (0.973); 5.66e-3 | 145/150 | pass |
| E7, U answered; median held-out RMSE | 114/150 (0.760); 6.11e-3 | 104/150 (0.693) | discordant 10/0, p = 0.001: pass (amended gate) |
| E8, noise-free flagged; false flags | 51/52; 0/278 | — | pass |

* **E7 under the gate as frozen (answered ≥ 0.90): fail**, 0.760.
  * Recorded as `gate_as_frozen: false` in `summary.json`.
  * The paper must state it with the amendment (`DEVIATIONS.md`,
    2026-11-07).
* Sealed U coverage (0.760) is below the development value on U3 (0.787).
* Candidate U states:
  * not answered: 38 `DataInvalid`, 8 `TrainSubsetInsufficient`;
  * the rest answer under their reason codes (55
    `ParametersNotIdentifiable`, 26 `TopologyDependent`, 8
    `AmbiguousSelection`, …).

**Consequence (§7).** c7r becomes the paper's engine. The paper reports
test 4 as its prospective evidence and keeps tests 1–3 as history. Both
engines' values for every endpoint are in `summary.json`. Nothing about
test 4 may be redefined from here on.
