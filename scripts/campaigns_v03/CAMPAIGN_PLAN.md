# v0.3 re-run of the paper campaigns

Mirror root of the v0.2 evaluation harness (`../eis-infer-rs-v0.2`): copied
`scripts/` (only change: `report_v2.json` → `report.json`, the public engine's
name for the same versioned report), the v0.3 eval binary at
`target/{eval,debug,release}/eis`, `benchmarks/` and `data/` as read-only
links to the archive inputs. No output is written in the archive.

| queue | campaign | script | output |
|---|---|---|---|
| 0 | critical stability 100 × 20 | development/stability_100x20_full.py | development/stability_100x20_full |
| 1 | design 300 × 11, replication 150 × 11, prediction design/replication, seed budget | development/run_large_campaigns.sh | development/{representative300,replication150,predictive_*,seed_budget} |
| 2 | first confirmation, corrected A/B, sealed final test (replays) | development/v3_confirmation.py, v3_1_confirmation.py, v3_1_final_test.py | development/v3_*, v3_1_* |
| 2 | DRT ablation (frozen500, 304 × 2 arms, 128 starts) | development/drt_ablation.py | development/drt_ablation_frozen500_300 |
| 2 | Top-5 uncertainty 150 → identifiability states | development/top5_uncertainty_pilot.py, identifiability_states.py | development/top5_uncertainty_150, identifiability_states |
| 2 | prediction envelope (300 × 6 schemes) | development/split_envelope.py | development/split_envelope_design |
| 2 | frequency holdout; hard-case seeds 100 × 11 → quadrants | evaluation/frequency_holdout.py, seeds.py, stability_quadrants.py | robustness/{frequency_holdout,seeds} |
| 3 | bank pipelines (development 2 969; held-out 80; external 636) | rerun_banks.py | benchmarks/*/{pipeline,pipeline-holdout}_v03 |
| 4 | full-corpus quick pass (142 691) | corpus_by_bank.py | corpus_survey_v03 |
| 5 | reevaluation, parsimony, large-campaign report, internal baselines, robustness (candidates, multistart, weighting), stability causal, equal compute | evaluation/*, development/* | after swapping the `_v03` pipeline trees in |

Unchanged (engine-independent): the AutoEIS, pyimpspec and impedance.py tool
sides, the equation-equivalence check and the same-topology controls (a fixed
circuit is fitted exactly as in v0.2).

Independence: the confirmation sets and the sealed final test were opened in
v0.2, so every v0.3 run on them is a replay (`--replay`), and 22 of their
spectra (plus their `frozen500` members) were seen while v0.3 was developed;
results are reported on the full sets and without those spectra.

## State (updated 2026-11-02, second session)

Machine A (12 threads, 71 GB free): the archive was found at
`~/Downloads/eis-infer-rs-v0.2` (30 GB, not 120 GB: it holds no `benchmarks/*/results`
trees and no `paper-evaluation/reevaluation/outcomes.csv`; `setup_mirror.py`
now takes that file from `paper/evidence/reevaluation/`). The binary was built
with the `eval` profile and the mirror lives at `~/eis-mirror-v03`
(outside the repository). Throughput measured there: ~75 engine runs/min with
`--workers 4`.

| campaign | state |
|---|---|
| critical stability 100 x 20 | **done** (first session), `evidence/v0.3/campaigns/stability_100x20_full/` |
| replays: `v3_confirmation`, `v3_1_confirmation` (+ r2), `v3_1_final_test` | **quick queue, running** |
| design 300 x 11 (`representative300`) | **quick queue**, ~900 of 3 300 runs done in the mirror, resumes |
| replication 150 x 11 (`replication150`) | **quick queue**, queued |
| hard-case seeds 100 x 11 + quadrants, frequency holdout | **quick queue**, queued |
| DRT ablation (frozen500, 304 x 2 arms, 128 starts) | **pending, big machine** |
| Top-5 uncertainty 150 -> identifiability states | **pending, big machine** |
| prediction envelope (300 x 6 schemes, 1024 starts) | **pending, big machine** |
| predictive_v2 design / replication, seed budget | **pending, big machine** |
| bank pipelines (2 969 development, 80 held-out, 636 external) | **pending, big machine** |
| full-corpus quick pass (142 691 spectra) | **pending, big machine** |
| queue 5: reevaluation, parsimony, large-campaign report, internal baselines, robustness, stability causal, equal compute | **pending**, needs the `_v03` pipeline trees from the bank pipelines |
| paper integration (evidence, registry, tables, figures, checksums) | **pending**, last step |

### Two queues

* `run_queues_quick.sh` — about 2 h on 12 threads: the replays, design 300 x 11,
  replication 150 x 11, hard-case seeds, quadrants, frequency holdout.
* `run_queues.sh` — everything. Run it on the big machine; every step resumes
  and finished outputs are skipped, so it only does what the quick queue left.
  Steps it repeats inside the quick subset resume from stored reports.

### Running under guards (use this on the laptop)

The 2026-11-02 session froze the machine during a queue. Run every queue through
the guard, which keeps the same commands and `--workers` (so the same results)
but lets the queue use 80 % of the RAM and 80 % of the hardware threads, and
stops it if memory runs out or the CPU package reaches 95 °C:

    nohup scripts/campaigns_v03/guarded_queue.sh scripts/campaigns_v03/run_queues_quick.sh ~/eis-mirror-v03 ~/Downloads/eis-infer-rs-v0.2 > /dev/null 2>&1 &

The heartbeat (temperature, memory, pressure, load, once a minute) is in
`~/eis-mirror-v03/logs/guard.log`. Tune with `EIS_GUARD_CPU_PCT` (default 80 % of the threads, 960 on this laptop),
`EIS_GUARD_TEMP_MAX` (95), `EIS_GUARD_FLOOR_MB` (2048); see the header of
`guarded_queue.sh`. A stopped queue exits with code 3 and writes the reason to
`logs/queues.log`; it resumes with the same command.

Do not stop a queue with a broad `pkill -f`: kill by PID or with a bracketed
pattern (`pkill -f "[r]un_queues"`), otherwise the shell running the command
is killed too. Stop the queue, the `mem-guard.sh` wrapper and the `eis`
processes.

### Keeping the results in this repository

The mirror holds thousands of per-run reports and is not versioned. After a
queue, bring the small result files into the repo:

    scripts/campaigns_v03/collect_results.sh ~/eis-mirror-v03

This copies the top-level summaries / tables / jsonl of each campaign folder to
`evidence/v0.3/campaigns/<campaign>/` (the per-run `runs/` trees stay in the
mirror). The mirror itself can be rebuilt from the archive, the binary and
`setup_mirror.py`, so only these summaries need to travel to the other PC (or
the other PC writes its own and collects them the same way).

## Resuming on another machine

1. Have the v0.2 archive (`eis-infer-rs-v0.2`; 30 GB as extracted here, ~120 GB with all `benchmarks/`
   and `paper-evaluation/`) and ~15 GB free for the mirror outputs.
2. Build the eval binary of this repository:
   `cargo build --locked --profile eval --no-default-features -p eis-pipeline --bin eis`.
3. `python3 scripts/campaigns_v03/setup_mirror.py --archive <archive> --mirror <mirror> --binary target/eval/eis`.
4. `scripts/campaigns_v03/run_queues.sh <mirror> <archive>` (~15 h on 28
   threads; every step resumes).
5. Copy each summary into `paper/evidence/` (the mapping is in the table at the
   top; the release copies add only a `note` and a campaign label), regenerate
   the registry in the mirror with `scripts/evaluation/results_registry.py`,
   port its values to `paper/results_registry.json`, then `make tables figures
   paper` and `python3 scripts/paper/checksums.py --write`.
