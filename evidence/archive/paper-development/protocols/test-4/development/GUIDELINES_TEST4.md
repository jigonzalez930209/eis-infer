# Guidelines for continuing the test-4 engine revision

These were written on 2026-11-06, when the runs were stopped.
* Results and history: `paper/protocols/test-4/DEVELOPMENT.md`.
* Machine setup and data: `paper/protocols/test-4/development/HANDOFF_TEST4.md`.

## 1. Where we are

The current candidate is **c7e** (commit `8ed2b61` plus the logs). These are
its development values against the baseline (`24fb7709…`):

| gate | rule | c7e | status |
| --- | --- | --- | --- |
| E1 Top-1 truth (S3, 200) | lower bound of the difference > −0.05 | 159 vs 138, difference +0.105 [0.046, 0.164] | pass |
| E2 stability (ST3, 60 × 11 seeds) | better than baseline, McNemar p < 0.05 | 37 vs 26, p = 0.013 (c7b, same fits) | pass; confirm on c7e |
| E3 `Resolved` precision | ≥ 20 runs, Wilson lower bound ≥ 0.80 | 54/59, lower bound 0.816 | pass, thin margin |
| E4 out-of-library `Resolved` (78) | ≤ 0.10 | 3/78 = 0.038 | pass |
| E5 drift | sensitivity ≥ 0.70, false ≤ 0.05 | 38/52 = 0.73, 6/278 = 0.022 | pass, thin margin |
| E6 new banks (M3, 150) | answered ≥ 0.90 and ≥ baseline − 0.03; RMSE ≤ 8.9e-3 | 0.967; 5.86e-3 | pass |
| E7 unseen spectra (U3, 150) | same as E6 | **0.753; 9.16e-3** | **fail** |
| E8 noise-free | ≥ 0.90 / ≤ 0.05 | 51/52 | pass |

**What the revision achieved.**
* E2 passes for the first time, through the fix to the LM step.
* E1 gains 10 points.
* E5 goes from 0 to 0.73.
* E3 and E4 pass together.

**What blocks adoption.**
* **E7 coverage.** The 0.90 gate was not reached by any engine: baseline
  0.713, c5 0.787, best 0.807 (c7).
* **E7 RMSE.** It now exceeds the gate. The cause is the `n_eff` correction
  (c7b): without it, c7 gives 7.21e-3.

### Correction 2026-11-06: the premise of P1/P2 was wrong

`paper/protocols/test-4/development/ENGINE_STRATEGY.md` §2 shows from the stored scorecards that `n_eff`
does not worsen prediction: the median paired RMSE ratio on commonly
answered U3 spectra is 1.000 (c7b vs c5, c7e vs baseline). The U3 median
moved because c7b answers 8 fewer spectra. The likely cause is the AICc
small-sample correction computed on `n_eff` instead of the nominal n (not
the QAICc of Burnham and Anderson): on S3 it discards 83 models in 17 runs as
"too many parameters for AICc". The fix under test is `--nominal-small-sample`
(1a in the strategy). **P2.3 ("`n_eff` only in the penalty") is dropped**; it
goes the wrong way. U3 now also runs on any machine from the public corpus
(`scripts/test4/local_inputs.py`).

### Update 2026-11-06 (second machine): P1 and P2 on S3

The flags `--effective-sample always|correlated|off` and
`--effective-fraction-floor` are in the engine (default = c7e). Results on
S3 only, in `paper/protocols/test-4/DEVELOPMENT.md` ("In progress"):

| S3 | c7e-r | c7f-r (off) | c7g (floor 0.5) | c7h (correlated) |
| --- | ---: | ---: | ---: | ---: |
| E1 Top-1 (200) | 159 | 141 | 155 | 152 |
| E3 correct/total (lower bound) | 54/59 (0.816) | 51/55 (0.827) | 53/58 (0.814) | 51/55 (0.827) |
| E4 (78) | 3 | 1 | 3 | 1 |

**Next, in order.** On the machine with the evaluation mirror, steps 1–3 are
one command, `scripts/test4/run_p2.sh` (it builds the binary, imports the
references, screens Lin-KK and runs and scores the four variants; it can be
restarted). The V1/V2 draws are now in the repo
(`paper/protocols/test-4/development/draws/`), so they need no regeneration.
1. Copy the test-3 inputs and the c5/baseline reports from the evaluation
   mirror (`final_report.json`, `report.json`, `*.csv` only), then
   `python3 scripts/test4/score.py import`.
2. Lin-KK screen of M3/U3 in diagnose mode: which spectra each variant can
   change.
3. c7f-r, c7g and c7h on M3 and U3 (same binary, flags in `meta.json`);
   E1 compare against `baseline` for the lower bound.
4. Choose one variant: U3 RMSE ≤ 8.9e-3, E1 lower bound > −0.05, E3 and E4
   pass. If none passes, implement P2.3 (`n_eff` only in the penalty).
5. Then P3 and P4 as below.

### Update 2026-11-06 (mirror machine): tier 1 of P1/P2 done

`run_p2.sh` finished. Full table: `DEVELOPMENT.md`, "Tier 1 on the mirror
machine".

| variant | E1 (lower bound) | U3 answered, RMSE | verdict |
| --- | --- | --- | --- |
| c7e2 | 159 (0.046) | 113, 9.16e-3 | = c7e; fails E7 RMSE |
| c7q2 (QAICc) | 158 (0.045) | 117, 7.21e-3 | **passes tier 1** |
| c7g2 (floor 0.5) | 155 (0.029) | 121, 7.51e-3 | **passes tier 1** |
| c7h2 (correlated) | 152 (0.014) | 113, 9.03e-3 | rejected |
| c7f2 (off) | 141 (−0.037) | 121, 7.21e-3 | rejected (E1 −18) |

**Now.** Tier 2 (V1, V2, ST3) runs on c7q2 and c7g2. E7 coverage stays
below 0.90 for both, so §3 (the author's decision) is still needed.

### Update 2026-11-07: tier 2 done, c7q confirmed, adequacy fix

| variant | V1 / V2 E1 | V1 / V2 E3 lower bound | ST3 E2 | verdict |
| --- | --- | --- | --- | --- |
| c7q2 | 165 / 159 | 0.900 / 0.805 | 36/60 vs 26, p = 0.021 | **passes tier 2** |
| c7g2 | 160 / 159 | 0.900 / 0.810 | 33/60 vs 26, p = 0.072 | fails E2, dropped |

* Of the 33 U3 runs c7q2 leaves unanswered, 32 are honest abstentions
  (`DEVELOPMENT.md`, "c7r"). The remaining one, zhu III-0011, exposed a
  decision defect, fixed in `3cd41bd`: a preferred model above the
  acceptance limit now yields to an identifiable one that fits.
* **The new candidate is c7r** (c7q + split fix + adequacy rule). It is
  expected to answer 118/150 = 0.787 on U3, so the honest ceiling is
  about 0.79.
* **c7r tier 1 is done (2026-11-07).**
  * U3 118/150 = 0.787, with no losses.
  * U3 median RMSE 7.83e-3, a composition effect: the paired ratio is
    1.000.
  * S3 and M3 are identical to c7q2.
* **Next steps.**
  * Tier 2 of c7r: **done**, identical to c7q2. All gates pass, ST3 36/60
    (p = 0.021).
  * Tier 3: **done**. dev-A 44/50 vs 33 (p = 0.0017); dev-B 39/50 vs 25
    (p = 0.0003).
  * E7 amendment: **adopted by the author** (superiority over the baseline,
    `DEVIATIONS.md` 2026-11-07). c7r passes it on U3 (118 vs 107,
    p = 0.0005).
  * **Remaining, each only with the author's yes:**
    * generalise `scripts/test3/{bind,analyse}.py` to `--test test-4`, with
      E7 through `coverage_endpoint(..., superiority=True)`;
    * rebuild c7r on the evaluation machine;
    * bind the binary and analysis hashes, push, and open.

### Result 2026-11-07: test 4 opened, candidate adopted

Opened once (13:04–15:57 UTC). Every primary gate passes, so c7r
(`79d228d6…`, commit `f848220`) becomes the paper's engine (§7).
* E1: 156 vs 141 of 200.
* E2: 43 vs 27 of 60, p = 0.0008.
* E3: 59/65, lower bound 0.813.
* E4: 2/78.
* E5: 41/52 detected, 10/278 false.
* E6: 146/150, RMSE 5.66e-3.
* E7: 114 vs 104 of 150, p = 0.001, RMSE 6.11e-3. It fails the gate as
  frozen (0.76 < 0.90).
* E8: 51/52 flagged, 0/278 false.

The full table is in `paper/protocols/test-4/DEVELOPMENT.md`, "The
opening".

**What remains:**
* re-run the paper's evaluation with the adopted engine. **Running since
  2026-11-07 17:20 UTC.**
  * Mirror `~/github/eis-infer-c7r-eval`, built by `setup_mirror.py` with
    `--binary .../eis-candidate-test4` (`79d228d6…`).
  * Driver: `run_all.sh`, the final-eval driver with the mirror path
    changed: `run_queues.sh`, then `run_queue5.sh`, both under
    `guarded_queue.sh`.
  * Since 17:57 UTC it runs with `EIS_GUARD_CPU_PCT=2800` and
    `RAYON_NUM_THREADS=10`, about 97 % CPU. Results do not depend on the
    thread count: the reports are byte-identical with this binary at 1, 4,
    8 and 14 threads.
  * Logs: `logs/queues.log` and `logs/run_all.log`. `logs/run_all.done`
    marks the end.
  * It is resumable: re-running `run_all.sh` skips finished outputs.
  * The baseline run took about 8 h. The adopted engine is about 5× slower.
  * When it ends, import with `scripts/campaigns_v03/import_evidence.py
    --mirror ~/github/eis-infer-c7r-eval --check`, then `--write`, then
    run the `DERIVED` scripts.
* The manuscript is a snapshot of the adopted engine only. It has no
  development history, and its negative results are the current engine's
  own.
* update the engine hash and every number in the manuscript;
* write tests 3 and 4 into the manuscript (§2.8, §3.8, Limitations), with
  the E7 amendment disclosed;
* regenerate the PDFs and `submission/`.

**Status 2026-11-09.**
* The re-run finished with no failed step. The evidence is imported
  (`4190ace`), and the registry, tables and figures are rebuilt (`b7054a1`).
* The manuscript is rewritten as a snapshot of the adopted engine
  (`46f4111`).
  * Test 4 is "the sealed test". The baseline is "the comparator, the
    engine's preceding release".
  * E7 is reported under both gates, and the deviation is disclosed.
  * Tests 1–3 and the earlier prospective samples are not in the paper.
    They stay in `paper/protocols/`, and the Data availability statement
    points there.
* `state_analysis.py` now reads the engine's stored states, and
  `linkk_scope.py` includes the drift test (`92f0a06`).
* The harmonised AutoEIS track was re-run on the adopted engine's reports
  (`harmonized.py --pipeline pipeline_v03 --per-family 21 --tag
  harmonized_c7r`, 147 spectra). Result: top-1 agreement 52, truth 28
  (engine) against 59 (AutoEIS); the AICc rescore reproduces the engine
  column on 147 of 147. It is now imported like every other source
  (`import_evidence.py` `COPIES`).
* Every PDF is rebuilt. Nothing of the manuscript step is left.

## 2. Experiments, in priority order

Change one thing at a time, and give every build a new tag (`eis-c7f`,
`eis-c7g`, …).

### P1 — c7f: c7e without `n_eff` (expected to fix the E7 RMSE)

Rationale: c7 (no `n_eff`) gave U3 121/150 at 7.21e-3, M3 148 at 5.30e-3,
ST3 35/60 (p = 0.032), and E1 141 vs 138 with lower bound −0.037, which
passes. What is unknown is E3/E4 with the c7e rule on top.
* **Implementation.** Add a switch that keeps `effective_fraction = 1.0` in
  `analyze_pass`. Add it as a config/CLI option (`--no-effective-sample`)
  rather than a code fork, so both engines stay buildable from one commit.
* **Run tier 1**, then ST3.
* **Keep it if** E1 stays above −0.05, E3 ≥ 20 with lower bound ≥ 0.80,
  E4 ≤ 0.10, and ST3 p < 0.05.

### P2 — milder `n_eff`, only if P1 loses E1 or E3

Try them in this order, each against c7e:
1. floor 0.5 instead of 0.2 (`EFFECTIVE_FRACTION_FLOOR`, `crates/eis-fit/src/kk/mod.rs`);
2. `n_eff` only when Lin-KK flags correlation (`residual_runs_z < −1.96`);
3. `n_eff` only in the penalty term, not in the likelihood term.

**Keep a variant if** U3 RMSE ≤ 8.9e-3 and E1 ≥ 150.

### P3 — E7 coverage (U3 answered 113/150)

c7e leaves 37 U3 runs unanswered. Their causes:

| cause | runs | lead |
| --- | ---: | --- |
| Lin-KK / QC failure | 13 | Check whether the failures are real (nasa-pcoe mixed-sign spectra, outliers) or come from the band limits. Accept only fixes that are physically justified. |
| train subset insufficient / split | 8 | For short spectra, fall back to an unsplit analysis instead of rejecting. The engine error "a frequency split needs at least 10 points" (tissue-bioimpedance) is fixed (2026-11-06): the run now ends `Rejected` with `train_too_few_points`. |
| non-identifiable best candidate / poor fit | ~15 | Check whether a simpler identifiable circuit inside the support window could answer. This is a policy question: discuss with the author first. |

By bank: nasa-pcoe 13, buchicchio 5, and 2–3 each in seven other banks.
* Reaching 0.90 needs **at least 22 more answered runs**, without losing
  E6/E7 RMSE or E3/E4. That is unlikely to be honest.
* Measure each fix on U3 *and* M3, and against S3 (E3/E4 must not move).

### P4 — validation of the chosen candidate

* **Tier 2:** V1 and V2 (the 0.10 threshold of c7e was chosen on S3; this is
  its independent check), and ST3.
* **Tier 3:** dev-A and dev-B (E2 on other spectra), if time allows.

## 3. The decision the author must take before the opening

Under the pre-registered rule, every gate must pass. If E7 coverage stays
below 0.90, the options are:
1. **Open test 4 as registered.** The expected result is "not adopted"
   (E7), as in test 3. Report it as a negative result, with the gains on
   E1, E2, E3, E4 and E5.
2. **Amend the E7 gate before the opening.** For example, keep only the two
   non-inferiority conditions. Record it in `paper/protocols/test-4/DEVIATIONS.md`
   with the reason, before anyone runs an engine on the sealed sample. The
   change is visible and weakens the test, because the gate was set before
   these development results were known.
3. **Keep developing** until E7 passes honestly.

Recommendation: do not change any gate silently. If option 2 is chosen, it
must be a deliberate, dated, pushed amendment, made before the binding.

## 4. Working rules (unchanged)

* **Never run an engine on test-4 sealed data:**
  * `paper/manifests/test-4/synthetic/`;
  * unopened spectra of `soec-graz-stack` and `metsupercap-edlc`;
  * the sampled U spectra in `paper/manifests/test-4-manifest.json`.
* **Nested test workflow.** One small change, then tier 1 (S3, M3, U3), then
  tier 2 (V1, V2, ST3), then tier 3 (dev-A, dev-B). Revert on a significant
  regression.
* **Log every experiment** in `DEVELOPMENT.md`, kept or rejected, with its
  numbers. Copy its scorecards into `development/scorecards/<tag>/`.
* **Before long runs**, check `df -h /`; `target/debug` can be deleted.
* **Binding and opening** follow `paper/protocols/test-4/development/HANDOFF_TEST4.md` §2.5. Push only with
  the author's yes.
* **No co-author trailers** or assistant configuration in the repository.
