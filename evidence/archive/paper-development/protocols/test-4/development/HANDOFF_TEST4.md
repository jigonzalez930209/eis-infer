# Handoff — engine revision for sealed test 4

How to continue the test-4 engine revision on another machine.

Read first:
* `paper/protocols/test-4/PROTOCOL.md`: the pre-registered test. It has the
  same gates as test 3.
* `paper/protocols/test-4/DEVELOPMENT.md`: every change tried, with its
  results, and what is kept, rejected and open.
* `docs/HANDOFF_ENGINE_REVISION.md`: setup details from test 3. They still
  apply.

## 1. Where things stand (2026-11-06)

* **Test 3** was opened on 2026-11-05. Candidate c5 was not adopted. The paper
  write-up of test 3 is postponed by the author.
* **Test 4, phase 1** (frozen sample) is done and pushed (`0ec9d06`).
* **Phase 2** (bind the candidate, then open once) is pending.
* **The current candidate is c7e**, the working tree at the commit that adds
  this file. It contains:
  * c6a: sweep-drift flag (E5);
  * c6b: `NoiseCorrelated` state;
  * c7: the LM step in scaled coordinates (E2);
  * c7b: effective sample size `n_eff` in AICc (E1);
  * c7e: nested extensions of a determined primary are not competitors
    (E3, E4);
  * the option `--consensus-passes` (S5), default 1, which is off.

### Development scorecard of c7e against the baseline (`24fb7709…`)

| gate | value | passes |
| --- | --- | --- |
| E1 Top-1 truth, S3 | 159 vs 138 of 200 (+29/−8) | yes |
| E2 seed stability, ST3 | 37 vs 26 of 60, p = 0.013 (measured on c7b, the same fits) | yes; confirm on c7e |
| E3 `Resolved` precision | 54/59, Wilson lower bound 0.816 | yes |
| E4 out-of-library `Resolved` | 3/78 = 0.038 | yes |
| E5 drift detection | 38/52 = 0.73 | yes |
| E6 new banks (M3) | 145/150 = 0.967, RMSE 5.86e-3 | yes |
| E7 unseen spectra (U3) | 113/150 = 0.753, RMSE 9.16e-3 | **no** (coverage and RMSE) |
| E8 noise-free | 51/52 | yes |

**Known weak point: E7 on U3.**
* With `n_eff` (c7b), U3 coverage is 113/150 and the median held-out RMSE is
  9.16e-3, above the 8.9e-3 gate.
* Without it (c7), they are 121/150 and 7.21e-3.
* The coverage gate of 0.90 looks out of reach with honest means: too few
  points, nasa-pcoe QC, split density.

**Update 2026-11-06 (second machine).** P1 and P2.1/P2.2 are implemented as
flags and measured on S3 only (`paper/protocols/test-4/development/GUIDELINES_TEST4.md`, "Update"). The
binary of c7e-r, c7f-r, c7g and c7h has SHA-256 `71e21151…` (built from
`ab409d3`; rebuild from the current commit and use new tags); c7e-r
reproduces c7e exactly. M3, U3 and ST3 wait for the mirror data. On the machine
that holds the mirror, run `scripts/test4/run_p2.sh`. The V1/V2 draws are in
`paper/protocols/test-4/development/draws/` (the script warns if an older
`$EIS_DEV_WORK/s3val*` copy differs from them).

**Update 2026-11-06, end of the second-machine session.** Read
`paper/protocols/test-4/development/ENGINE_STRATEGY.md` first: the `n_eff` diagnosis changed. The leading
variant is c7q (`--nominal-small-sample`, QAICc), which keeps S3 E1 at 158.
Its U3/M3 result decides. On the mirror machine run
`scripts/test4/run_p2.sh` (c7e2 and c7q2 first, then c7f2, c7g2, c7h2).

## 2. Next steps, in order

1. **Follow `paper/protocols/test-4/development/GUIDELINES_TEST4.md`.** It gives the experiment order and
   the keep/reject rules. Tier 1 of c7e finished. All runs were stopped at
   handoff.
2. **Tune `n_eff` for real data.** Make one change at a time and run tier 1
   each time. Try:
   * a floor of 0.5 (`EFFECTIVE_FRACTION_FLOOR` in `crates/eis-fit/src/kk/mod.rs`);
   * `n_eff` only when Lin-KK flags correlation (`residual_runs_z < −1.96`);
   * `n_eff` only in the penalty term.

   Keep a variant only if E1 stays ≥ 150 and U3 RMSE drops below 8.9e-3.
3. **Tier 2 on the chosen candidate.** Run V1, V2 and ST3. V1 and V2 check
   the 0.10 precision threshold of c7e, which was chosen on S3. ST3 checks E2.
4. **Tier 3.** Run dev-A and dev-B, if time allows.
5. **Commit, bind, open.**
   * Generalise `scripts/test3/bind.py` and `analyse.py` with `--test test-4`.
   * Bind the candidate's SHA-256 in its own commit and push it.
   * Then open test 4 once on the evaluation machine.

   The author must say yes before the push and before the opening.

## 3. Rules that must not be broken

* **Never run any engine** on test-4 sealed data:
  * the synthetic draw `paper/manifests/test-4/synthetic/`;
  * any not-yet-opened spectrum of `soec-graz-stack` or `metsupercap-edlc`;
  * the sampled U spectra in `paper/manifests/test-4-manifest.json`.

  Format checks only. `scripts/test3/dev_stability.py` refuses them.
* **Test 3 is opened**, so its data (S3, M3, U3, ST3) is development data.
* **Keep the nested test workflow.** Make one small change, run tier 1, then
  tier 2. Revert on a significant regression. Record every result in
  `DEVELOPMENT.md`, under "Rejected" too.
* **No co-author trailers or assistant configuration in the repository.**

## 4. Set up the new machine

```bash
git clone https://github.com/jigonzalez930209/eis-infer.git eis-infer-paper
cd eis-infer-paper
scripts/setup_envs.sh
cargo build --release -p eis-pipeline --bin eis
cargo test --workspace            # all green at handoff
export EIS_MIRROR=~/github/eis-infer-final-eval
export EIS_DEV_WORK=~/eis-dev-work
mkdir -p $EIS_DEV_WORK && cp target/release/eis $EIS_DEV_WORK/eis-c7e
```

### What the scorecard needs, and how to get it

None of it is in git, because it is large. Copy it from the old machine
(`rsync -a`) or rebuild it.

| path | size | content | rebuild |
| --- | ---: | --- | --- |
| `$EIS_MIRROR/benchmarks/<bank>/` | part of the mirror | measured spectra of M3/U3 | `HANDOFF_ENGINE_REVISION.md` §3 |
| `$EIS_MIRROR/paper-evaluation/test-3/` | 2.1 GB | test-3 outputs of c5 and the baseline: the S3/M3/U3/ST3 references | copy only, since it is the opened evidence |
| `paper/protocols/test-4/development/draws/V1`, `V2` (in git) | 1 MB | V1/V2 draws | `.venv/autoeis/bin/python -I scripts/test3/synthetic.py --draw validation --out $EIS_DEV_WORK/s3val`; V2: the same with `--seed 772201944 --out $EIS_DEV_WORK/s3val2` |
| `$EIS_DEV_WORK/synthetic/seed-*/{c5,baseline}` | 1 GB | V1/V2 reference runs | `scripts/test3/runs.py dev-synthetic …` (see `HANDOFF_ENGINE_REVISION.md` §4) |
| `$EIS_DEV_WORK/{c5,baseline}-{A,B}` | — | dev-A/dev-B reference runs | `scripts/test3/dev_stability.py run …` |
| `$EIS_DEV_WORK/eis-baseline` | 10 MB | paper engine | build `10bb29f` in a worktree (`HANDOFF_ENGINE_REVISION.md` §3); the frozen `24fb7709…` lives on the evaluation machine |

Then link the references once:

```bash
python3 scripts/test4/score.py import
```

To compare candidates without re-running them, the stored scorecards are in
`paper/protocols/test-4/development/scorecards/<engine>/compare-<ref>.json`,
with each binary's SHA-256 in `meta.json`.

### Run times on 28 threads (after c7, about 5× slower than c5)

* Tier 1 (S3 + M3 + U3): about 50 min.
* ST3 (60 × 11 seeds): about 35 min per engine.
* Run two engines in parallel with `--workers 14` each.

## 5. Pitfalls met in this phase

* **The disk filled up during a run** (exit 120, half-written JSON).
  * `target/debug` grows to about 25 GB and is safe to delete.
  * Check `df -h /` before long runs.
  * After a crash, delete the runs whose `final_report.json` or `report.json`
    is not valid JSON, and the empty `meta.json`. Then re-run; finished runs
    are skipped.
* **`score.py run` refuses a name already used with another binary.** Use a
  new tag for every build.
* **Before acting on a hypothesis about the engine, verify it in the data.**
  * The out-of-library `Resolved` runs of c7d looked like a lack-of-fit
    problem. They were not.
  * Only the parameter precision of the primary separates them.
