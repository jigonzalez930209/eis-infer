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

## State when the first session stopped (2026-11-02)

| campaign | state |
|---|---|
| critical stability 100 × 20 | **done** — `evidence/v0.3/campaigns/stability_100x20_full/` (Top-1 stable 46/100 vs 35/100 in v0.2; Top-5 set stable 17/100; mean Top-5 Jaccard 0.757 vs 0.834) |
| design 300 × 11 (`representative300`) | partial: ~5 200 report files in the first mirror, no `results.jsonl`; rerun with `--resume` |
| everything else in queues 1–4 | not started |

## Resuming on another machine

1. Have the v0.2 archive (`eis-infer-rs-v0.2`, ~120 GB with `benchmarks/`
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
