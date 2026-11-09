# Engine strategy: problems, causes and solutions

Written on 2026-11-06, after the S3 runs of P1/P2 and the first U3 runs on
the second machine. It complements, and where they disagree corrects:
* `paper/protocols/test-4/development/GUIDELINES_TEST4.md` (the experiment order of the test-4 revision);
* `paper/protocols/test-4/DEVELOPMENT.md` (every result, kept or rejected).

Labels used below:
* **verified:** shown on development data, with the numbers given;
* **hypothesis:** consistent with the evidence, not tested yet;
* **proposal:** a change to make, with its test.

## 1. The goal, made measurable

"An engine that is good compared with what exists" is too vague to test.
Existing tools do different jobs, so each job needs its own comparison:

| job | typical tools | what "good" means | where we stand |
| --- | --- | --- | --- |
| fit a circuit the user chose | ZView, EC-Lab, Gamry Echem Analyst, RelaxIS, impedance.py, pyimpspec | parameter recovery, residual, uncertainty | parity with pyimpspec and AutoEIS on the same topology: median relative RMSE 5.45e-3 (ours, oracle) vs 5.69e-3 and 5.59e-3; impedance identical to pyimpspec to 1.5e-15 (`paper/FINAL_NUMBERS.md`) |
| check the data | Lin-KK (pyimpspec, impedance.py), Boukamp KK, Z-HIT | false alarms and missed invalid data | Lin-KK with band, drift (E5 0.73) and noise-free (E8 51/52) detection |
| find the circuit automatically | AutoEIS, ML classifiers | correct circuit, and saying when it is unsure | the differentiator: S3 Top-1 159/200; `Resolved` precision 54/59; harmonised set 115/147 under AICc against 56/147 for AutoEIS (post hoc) |
| predict unseen frequencies | any fitted model | held-out error over the spectra answered | median 5.9e-3 (M3), 7.2–9.2e-3 (U3) |

The claim within reach is the third row, with honest abstention. **Automatic
selection that is as accurate as an AutoEIS-class tool, deterministic and
faster, and that says when it does not know.** `docs/LIMITATIONS.md` §2
forbids "the best selector". §5 below is the benchmark that would support the
narrower claim.

**Compare an abstaining engine on a risk–coverage curve, not by coverage
alone.** A tool that always answers and an engine that abstains are only
comparable that way:
* order the spectra by the engine's own confidence;
* plot the held-out error of the answered spectra against the share
  answered.

At equal coverage, the engine with the lower error is better. Selective
prediction uses this standard metric. Our current endpoints (coverage ≥ 0.90
plus a median error) read only two points of that curve.

## 2. Problem 1 — `n_eff` and the E7 error (the current blocker)

### What was believed

The guidelines (P1/P2) assumed that `n_eff` worsens prediction on real data.
U3's median held-out RMSE went from 7.21e-3 (c7) to 9.16e-3 (c7b), above the
8.9e-3 gate.

### What the data show (verified)

1. **The selected models predict just as well.** On the spectra both engines
   answer, the median paired RMSE ratio is 1.000:
   * c7b vs c5, U3: 1.000000;
   * c7e vs baseline, U3: 1.000000.

   (`development/scorecards/c7b/compare-c5.json`, `c7e/compare-baseline.json`.)
   The shift of the median is a **composition** effect: c7b answers 113
   spectra instead of 121. The baseline and c7 both land on exactly 7.21e-3,
   which suggests the median sits on a cluster of one bank's values.
2. **The AICc small-sample correction uses `n_eff`, and that is what
   discards models.** The current code (`stats::statistics_effective`)
   computes `2k(k+1)/(n_eff − k − 1)`.
   * On S3, c7e-r has 17 runs with 83 models discarded as "too many
     parameters for AICc" (infinite AICc). With the floor at 0.5 (c7g) and
     without `n_eff` (c7f-r), there are none.
   * On U3, 69 of 148 spectra sit at the floor of 0.2. For a median spectrum
     (60 points, 48 training, `n_eff` ≈ 19), a model with k = 10 pays
     ≈ 27 AICc units of correction, against 2.6 with the nominal n.
3. **This is not the textbook criterion.** The QAICc of Burnham and Anderson
   (2002, §2.5) divides the log-likelihood by the variance-inflation factor
   ĉ (here `n/n_eff`) and keeps the nominal n in the small-sample
   correction. The likelihood term is already QAIC. Only the correction is
   off.

### Cause, and what follows

The penalty grows far beyond the intended QAIC on short or strongly
correlated spectra. The ranking then picks circuits too simple for the data.
On real spectra, those fit above the 10 % acceptance limit and are rejected,
which lowers coverage and moves the median. (Hypothesis for the U3 part; see
1a for the test.)

**Implication for the guidelines.** Option P2.3, "`n_eff` only in the
penalty", goes the wrong way and has no theoretical basis. Drop it.

### Solutions, in order

* **1a — QAICc (proposal, implemented as `--nominal-small-sample`).** Keep
  `n_eff` in the likelihood term and use the nominal n in the correction.
  * One line of code, backed by the textbook definition.
  * Test: S3 (E1, E3, E4) and U3 (answered, median RMSE), against c7e-r and
    c7f-r. Results in §2.1.
* **1b — estimate ĉ from the global model, not from Lin-KK (proposal).**
  Burnham and Anderson estimate ĉ from the goodness of fit of the most
  general adequate model.
  * The Lin-KK sign runs mix serial noise correlation with Lin-KK's own
    approximation error. On real data, the second dominates, and 69/148 U3
    spectra pinned at the floor show it.
  * A two-pass ranking would take the runs test on the residuals of the
    best-fitting model in the support window. It needs no extra fits.
  * Try it only if 1a leaves E1 or U3 short.
* **1c — gate `n_eff` by adequacy (proposal).** Apply `n_eff` only when the
  best model fits at the Lin-KK level (RSS ratio ≤ 2). When every library
  model shows lack of fit, the library is misspecified. Then the classical
  AIC, the predictive criterion under misspecification, is the right choice.

### 2.1 Results of 1a

S3, 2026-11-06 (c7q = c7e + `--nominal-small-sample`, binary `d0d508e5…`
built from `c3d0290` plus the option):

| S3 | c7e-r | **c7q (QAICc)** | c7f-r (no `n_eff`) |
| --- | ---: | ---: | ---: |
| E1 Top-1 (200) | 159 | **158** (+2/−3 vs c7e-r, 95 % CI [−0.031, 0.021]) | 141 |
| E3 correct/total (Wilson lower bound) | 54/59 (0.816) | 52/57 (0.811) | 51/55 (0.827) |
| E4 (78) | 3 | 3 | 1 |
| E5 detected / false | 38 / 6 | 38 / 6 | 38 / 6 |
| E8 flagged | 51 | 51 | 51 |
| runs with "too many parameters for AICc" | 17 | **0** | 0 |

QAICc keeps the E1 gain of `n_eff` and removes the discards.

**U3 is not measured yet.** The runs were stopped when the session moved to
the mirror machine. `scripts/test4/run_p2.sh` runs c7q there (tag `c7q2`)
with the other variants. The decision rule: keep c7q if U3 answered ≥ 121
(the c7 level) or the median RMSE ≤ 8.9e-3, with E1, E3 and E4 as above.

## 3. Problem 2 — the E6/E7 error gate measures composition

**Verified:**
* the median over answered spectra mixes banks whose noise levels differ by
  an order of magnitude;
* eight spectra moved it from 7.21e-3 to 9.16e-3, while the paired ratio
  stayed at 1.000.

**For test 4.** Nothing can change silently (`PROTOCOL.md` §7–8). The
options are those of `GUIDELINES_TEST4.md` §3.

**For any later protocol (proposal).**
* Judge error by the median paired ratio over spectra both engines answer.
* Report the bank-macro median.
* Judge coverage by non-inferiority, or by the risk–coverage curve of §1.

## 4. Problem 3 — E7 coverage (113/150 against 0.90)

The breakdown of the 37 unanswered c7e runs is in `DEVELOPMENT.md`. For each
cause, what is honest:

| cause (runs) | honest fix | coverage effect | status |
| --- | --- | --- | --- |
| engine error "a frequency split needs at least 10 points" (1) | return a structured `Rejected` with a reason | none; robustness | **done** 2026-11-06: the split no longer refuses short spectra, and `train_too_few_points` rejects them |
| training subset insufficient after the 20 % split (8; U3 has spectra of 9 points) | none within the endpoint: a 9-point spectrum cannot spare 20 % and still validate. As a product feature, answer on the full spectrum in a separate state `AnsweredUnvalidated`, which the endpoint counts as unanswered | none on E7 | proposal (product) |
| Lin-KK / QC failure (13, mostly nasa-pcoe) | first check whether the data are invalid. If they are, abstaining is correct and is the engine's value. The robust IRLS Lin-KK exists (`KkConfig::robust`, off). Test it on these 13 and on the S3 drift stratum: E5 must keep sensitivity ≥ 0.70 and false `DataInvalid` ≤ 0.05 | a few runs, only if the failures come from outliers | proposal, diagnose first |
| best fit above 10 % relative RMSE (~15) | classify each run by Lin-KK RMSE against best-fit RMSE. If Lin-KK fits at noise level but no circuit does, either the library lacks the shape or the optimiser missed it (check with more starts). Then add a missing element family the domain needs, if one is found, and nothing else | some, if a missing family exists | proposal, diagnose first |
| `n_eff` (8 of the 37, the c7 → c7b loss) | 1a / 1b / 1c above | up to 8 | **done**: QAICc (c7q) recovers 4 (U3 117) |
| preferred identifiable model above the acceptance limit while a larger identifiable one fits (1, zhu III-0011) | select the first identifiable candidate that fits | +1 | **done** 2026-11-07 (`3cd41bd`) |

* **Not acceptable for test 4: a descriptive fallback.** This means
  answering with a Voigt chain or DRT model when no circuit fits.
  * By the letter of `PROTOCOL.md` §6, a new state not `Rejected` counts as
    answered. In substance, it redefines "answered" from "a circuit" to "a
    curve".
  * It is a good product feature, if reported apart.
* **Diagnosis done (2026-11-07).** Of the 33 U3 runs c7q leaves
  unanswered, 32 are honest abstentions. The 13 nasa-pcoe runs are
  physically inconsistent data. The 6 other Lin-KK failures are confirmed
  by pyimpspec. The rest are Lin-KK at 8.6–9.5 %, too few training points,
  or non-identifiable. The table is in `DEVELOPMENT.md`, "c7r".
* **Realistic ceiling.** With 1a and the honest fixes, U3 coverage is
  probably 0.80–0.85. **0.90 is not reachable honestly.** The baseline
  itself answers 0.713. The gate came from earlier sets with other banks
  (set B 0.96).

## 5. Problem 4 — seed stability (E2 passes, thinly)

* **Verified:** E2 is 37 vs 26, p = 0.013, on c7b, with the same fits as
  c7e.
* **Cause:** the remaining instability is discovery. A better circuit, 22 to
  311 AICc units better, is found by only one or two seeds. Every extra
  exploration tried (S1–S5) adds seed-dependent near-ties.
* **Proposal:** do not touch the search before test 4. Confirm E2 on the
  chosen variant:
  * ST3: the U half runs here; the M half on the mirror machine;
  * dev-A and dev-B: both banks are in the public corpus, so they run here.
* **After test 4:** make the neighbourhood exploration independent of the
  seed-dependent ranking order. One way is to explore the one-edit
  neighbours of every canonical model inside the support window, with a
  deterministic budget. Measure cost and near-ties on dev-A first.

## 6. Problem 5 — E3 and E5 have thin margins and were tuned on S3

* **Verified:**
  * E3 lower bound 0.816 against the 0.80 gate;
  * E5 0.73 against 0.70;
  * the 0.10 threshold of c7e was chosen on S3.
* **Proposal:** run V1 and V2 on the chosen variant. The draws are now in the
  repository and run here.
  * Pooled over S3, V1 and V2, the precision of `Resolved` is the honest
    estimate.
  * If a draw falls below 0.80, report it before the opening.

## 7. Problem 6 — run time

* **Verified:** after c7 (the LM step in scaled coordinates), a run is about
  5× slower than c5.
* **Measured here** with `RAYON_NUM_THREADS=1` and one process per core:
  * S3: 330 runs in 31–33 min on 12 threads, about 70 s per run;
  * timed alone with internal parallelism on, two S3 spectra took 6–7 s.
* **Proposal (after test 4):**
  * profile one S3 and one U3 spectrum (`perf`, flamegraph);
  * check the iteration count per LM call against c5;
  * reuse the factorisation of the scaled normal equations.

  For a product, analysing a 1 000-spectrum campaign in hours rather than
  days matters more than one more point of E1.

* **Measured on the paper re-run (2026-11-07, 28 threads, 97 % CPU).**
  * The critical-stability campaign, 2 000 quick runs, does about 12 runs
    per minute with the adopted engine.
  * The baseline engine did about 78 per minute on the same campaign.
  * So the adopted engine is about 6.5× slower here.
* **Proposal (after the paper): GPU offload of the multistart.** The machine
  has an RTX 5050 with 8 GB.
  * *What does not pay:* moving single LM solves to the GPU. Each problem
    is small (about 70 frequencies, fewer than 20 parameters), so kernel
    launch and transfer costs dominate.
  * *What might pay:* batching every start of one candidate into one
    kernel. Each candidate has 1 024 random starts, each start is an
    independent LM run, and all of them evaluate the same impedance model.
    The batched kernel would evaluate Z(ω) and the Jacobian for every start
    at once, then do a batched small dense solve. `wgpu` keeps it portable
    (it also runs on WebGPU for the playground); CUDA through `cudarc` is
    faster on NVIDIA.
  * *Constraints:*
    * the GPU path changes floating-point results, so it is a new engine;
    * it must be compared run for run with the CPU path (same selected
      circuit and AICc within a tolerance);
    * it needs a new sealed test before any paper uses it;
    * the CPU path stays the reference and the default.
  * *First step:* a prototype for one fixed circuit
    (R0-p(R1,CPE1)-p(R2,CPE2)-W1, 1 024 starts), timed against the
    current CPU multistart on the same spectrum.

## 8. Problem 7 — how the revision is judged

* **Verified:**
  * Test 4, like test 3, adopts only if all eight gates pass.
  * Several gates have little margin (E3, E5, E2), and one (E7 coverage) has
    never been reached by any engine.
  * Even an engine better on every axis has a small chance of passing all
    eight at once.
* **Proposal for later protocols:**
  * three primary gates: truth non-inferiority, stability superiority, and
    paired coverage and error non-inferiority;
  * the rest as secondary endpoints;
  * before spending a sealed test, a leave-one-bank-out estimate on the
    development corpus: run each change on every opened bank, and report the
    per-bank and bank-macro values. The corpus now covers this on any
    machine (§9).

## 9. Data we have, and where each set runs

| set | source | this machine | mirror machine |
| --- | --- | --- | --- |
| S3 | `paper/manifests/test-3/synthetic` (git) | yes | yes |
| V1, V2 | `paper/protocols/test-4/development/draws` (git) | yes | yes |
| U3 (150) | public corpus, Zenodo 10.5281/zenodo.23835930, via `scripts/test4/local_inputs.py`; every spectrum checked against the frozen hash | **yes (from 2026-11-06)** | yes |
| dev-A, dev-B | the same corpus (`lg3500-cathode-eis`, `zenodo-21700-eis`) | yes | yes |
| ST3 | U half: corpus; M half: not public in the corpus | U half only | yes |
| M3 | `soec-graz-stack`, `metsupercap-edlc`, `pouch-wind-64ah`, `perovskite-urjc`, which are not in the corpus | no | yes |
| c5 / baseline references | test-3 outputs | no: c7e-r is run here as the paired reference | yes |
| market benchmark | the 48 corpus banks; `.venv/autoeis` (AutoEIS); pyimpspec, impedance.py | yes | yes |

Governance is unchanged. The corpus contains the U spectra test 4 seals.
`local_inputs.py` copies whole banks but writes inputs only for test-3 items,
and `score.py` never selects other spectra.

## 10. Benchmark against existing tools (after test 4)

Pre-register it, with an equal CPU budget per spectrum and the tools we can
run here. It has three tracks, one per job of §1:

**A. Fit a given circuit.**
* Tools: pyimpspec, impedance.py, AutoEIS's fitter.
* Data: S3, V1 and V2 truths, and measured spectra with the published
  circuit.
* Metrics: parameter recovery, residual, coverage of the reported
  uncertainty.

**B. Identify the circuit.**
* Tools: AutoEIS, on the subset of circuits it can express (no W, Wo, Ws or
  G) and on everything.
* Data: S3, V1 and V2.
* Metrics: Top-1 truth, `Resolved` precision, out-of-library false
  certainty.

**C. Measured spectra.**
* Data: leave-one-bank-out over the corpus banks, with the held-out split.
* Metrics: the risk–coverage curve of §1 and its area, plus run time.

Report every track, including the ones we lose. The claim boundary of
`docs/LIMITATIONS.md` stays.

## 11. Roadmap

| step | what | where | cost here | decision after it |
| --- | --- | --- | --- | --- |
| 1 | 1a (QAICc) on S3 and U3, against c7e-r and c7f-r | here | ~30 min S3, ~20 min per U3 engine | choose the `n_eff` form (author) |
| 2 | if needed, 1c, then 1b | here | same | — |
| 3 | V1, V2, dev-A, dev-B and the U half of ST3 on the chosen variant | here | ~3–4 h | is E3/E5/E2 robust? |
| 4 | diagnose the U3 Lin-KK failures and the poor fits (§4), fix the engine error | here | minutes | which honest fixes enter |
| 5 | `run_p2.sh`-style full run (M3, ST3, pairing with the frozen baseline) | mirror | ~2–3 h | GUIDELINES §3: open as registered, or amend E7 first |
| 6 | bind and open test 4 | mirror | — | adopted or negative result |
| 7 | after the opening: speed (§7), search determinism (§5), short-spectrum state (§4), benchmark (§10) | here | days | the next protocol |

The decisions in the last column are the author's.
