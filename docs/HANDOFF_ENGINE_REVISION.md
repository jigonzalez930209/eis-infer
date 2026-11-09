# Handoff — engine revision and sealed test 3

> Test 3 is opened. The current work is test 4: see `paper/protocols/test-4/development/HANDOFF_TEST4.md`.

How to continue the engine revision on another machine. Read first:
* `paper/protocols/test-3/PROTOCOL.md`: the pre-registered test;
* `paper/protocols/test-3/DEVIATIONS.md`;
* `paper/protocols/test-3/DEVELOPMENT.md`: results, decisions and rejected
  hypotheses.

## 1. Where things stand (2026-11-05)

* **The paper text** is corrected to what the evidence supports (commits
  `79e483d` to `c327efb`). It still describes the paper engine (binary
  `24fb7709…`).
* **Sealed test 3, phase 1** is done. The sample was frozen and pushed before
  any engine change (`d2ac27e` and `10bb29f`, pushed at 15:54:25 UTC).
* **Phase 2 is pending.** It binds the candidate binary hash and the analysis
  script in a separate commit, pushed before the opening.
* **The engine revision** is in progress on `main`:
  * c5 = `d6e7487`;
  * development tooling = `7db3061`;
  * these docs = the commit that adds this file.
* **The test baseline** is the frozen paper binary `24fb7709…`, which exists
  only on the evaluation machine (Xeon). It is not rebuilt.

## 2. Rules that must not be broken

`PROTOCOL.md` §4:
* **Never run any engine** on the sealed synthetic draw
  (`paper/manifests/test-3/synthetic/`), on **any** spectrum of the four new
  banks (`soec-graz-stack`, `pouch-wind-64ah`, `perovskite-urjc`,
  `metsupercap-edlc`, sampled or not), or on the sampled U spectra listed in
  `paper/manifests/test-3-manifest.json`.
* **Do not inspect their contents** beyond format checks.
* **Use the guarded tools.** `scripts/test3/dev_stability.py` refuses sealed
  spectra; `scripts/test3/synthetic.py --seed` refuses the sealed seed.
* **Record departures.** Any departure from the protocol goes to
  `DEVIATIONS.md` before the opening.
* **E5 stays as pre-registered** (author's decision). Do not change gates or
  populations.

## 3. Set up the new machine

```bash
git clone https://github.com/jigonzalez930209/eis-infer-paper.git
cd eis-infer-paper
scripts/setup_envs.sh                     # .venv/paper and .venv/autoeis (uv)
uv pip install --python .venv/autoeis/bin/python statsmodels openpyxl   # endpoint checks, one adapter
cargo build --release -p eis-pipeline --bin eis
cargo test --workspace                    # 488 tests on 2026-11-05
make check                                # paper gates
```

The working session used these versions:
* numpy 2.5.4 and scipy 1.18.1;
* pyimpspec 5.2.0, statsmodels 0.15.0 and openpyxl 3.1.5;
* the stable Rust toolchain.

The sealed synthetic draw regenerates byte-exact with them. It never has to
be regenerated, because the files and their SHA-256 are committed.

### The evaluation mirror

The scripts read the spectra from a mirror. On the original laptop it lives
at `~/eis-mirror-v03`, 5.1 GB, of which `benchmarks/` is 647 MB and
`data/real/` holds the raw sources.

Two ways to get it:

1. **Copy it** from the laptop (simplest):
   `rsync -a ~/eis-mirror-v03/ <new>:~/eis-mirror-v03/`.
2. **Rebuild it** from the v0.2 archive, following
   `scripts/campaigns_v03/CAMPAIGN_PLAN.md`
   (`setup_mirror.py --archive … --mirror …`). Then rebuild the four new banks:

   ```bash
   ln -s ~/eis-mirror-v03/data data                     # adapters read data/real
   python3 scripts/test3/fetch_sources.py               # checksummed downloads
   for b in soec-graz-stack pouch-wind-64ah perovskite-urjc metsupercap-edlc; do
     .venv/autoeis/bin/python -m scripts.adapters $b --out ~/eis-mirror-v03/benchmarks/$b
   done
   ```

   The adapters only parse and check signs; they run no engine. Every
   sampled spectrum carries the SHA-256 of its points in
   `test-3-manifest.json`. The opening script (still to be written, step 5)
   must verify them and refuse any mismatch, as `prospective_test.py` did.

Environment variables used by the development scripts:

```bash
export EIS_MIRROR=~/eis-mirror-v03
export EIS_DEV_WORK=~/eis-dev-work        # any scratch directory
```

### The development baseline

Build the paper engine's sources once, to compare the candidate against:

```bash
git worktree add /tmp/eis-baseline 10bb29f
(cd /tmp/eis-baseline && cargo build --release -p eis-pipeline --bin eis)
cp /tmp/eis-baseline/target/release/eis $EIS_DEV_WORK/eis-baseline
```

## 4. Reproduce the development results

```bash
cp target/release/eis $EIS_DEV_WORK/eis-c5
# synthetic endpoints (validation draw only)
.venv/autoeis/bin/python -I scripts/test3/synthetic.py --draw validation --out $EIS_DEV_WORK/s3val
python3 scripts/test3/runs.py dev-synthetic --binary $EIS_DEV_WORK/eis-c5 --name c5 \
  --draw $EIS_DEV_WORK/s3val --workers 4 --baseline baseline --baseline-binary $EIS_DEV_WORK/eis-baseline
# seed stability (dev-A, 11 seeds, full mode)
python3 scripts/test3/dev_stability.py run --binary $EIS_DEV_WORK/eis-c5 --name c5-A \
  --spectra paper/protocols/test-3/development/devA.txt --seeds 42,1,2,3,4,5,6,7,8,9,10 \
  --mode full --workers 4
python3 scripts/test3/dev_stability.py summary --name c5-A --aicc-tolerance 0.5
```

Run time on a 12-thread laptop:
* one full-mode run takes about 3 s;
* a 330-spectrum synthetic pass takes about 10 min;
* 50 × 11 stability runs take about 15 min.

## 5. Next steps, in order

1. ~~**Confirm c5 on a second synthetic draw** (seed 772201944).~~ Done
   2026-11-05: E1, E3, E4 and E8 hold. E3 has almost no margin (31/33);
   see `DEVELOPMENT.md`.
2. ~~**Target 1, seed stability (E2).**~~ Closed without a gain (S1 rejected;
   dev-B 25/50 for both engines). The notes below stay for later work.
   * Stronger neighbourhood search (`--neighbour-rounds 4 --neighbour-starts
     1024`) and 4 096 starts each gave 16/20, against 15/20, on dev-A20; that
     is not significant.
   * The remaining cause is a better circuit two edits away that only some
     seeds reach.
   * Candidates to try, on dev-A then dev-B:
     * deterministic multi-round exploration until the leader stops changing;
     * full-budget fits for second-round neighbours;
     * seeding the neighbourhood from every support-set model, not only the
       top 3.
   * Measure the CPU cost each time.
3. **Target 4, coverage.**
   * Check the Kramers–Kronig band on already-opened measured spectra: the
     replay of the first prospective sample (`paper/evidence/prospective-test-replay/`),
     whose 9 `zhu-zenodo` failures are low-frequency only.
   * Check that coverage on the measured development banks does not fall
     (E6/E7 non-inferiority).
4. ~~**Re-run dev-B**~~ Done: 25/50 for both engines.
5. **Phase 2 of the seal.** `scripts/test3/bind.py` and
   `scripts/test3/analyse.py` are written and dry-run tested on development
   data. Bind c5 in its own commit, push it, then open on the evaluation
   machine:
   `EIS_MIRROR=… python3 scripts/test3/analyse.py open --candidate <c5> --workers 14`.
6. **Update the paper** with the test-3 outcome, whichever way the gates go,
   and correct §2.2 (Randles).

## 6. Pitfalls already met

* MetSuperCap files use a decimal comma in some tables and lab-specific
  Im(Z) signs (INRIM −Im, WE +Im). The adapter asserts both; do not relax the
  assertions.
* The development harness used to compare selected circuits as raw strings
  outside the Top-5, which counted aliases (`L0-R0-…` versus `R0-L0-…`) as
  instability. It now uses `reports.canonical`, like E2.
* `synthetic.py` fails for some seeds (three separated arcs in a ~2-decade
  band). Pick another development seed; do not change the generator.
* Before acting on a hypothesis about the engine, verify it in the code.
  "Screening exhausts the budget" looked right and was false.
