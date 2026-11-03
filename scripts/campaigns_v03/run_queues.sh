#!/usr/bin/env bash
# Runs the remaining campaigns of the v0.3 re-run, in order, in the mirror root.
# Usage: scripts/campaigns_v03/run_queues.sh /path/to/mirror /path/to/eis-infer-rs-v0.2
# Every step resumes: finished outputs are skipped. CPU-heavy (~15 h on 28
# threads); see CAMPAIGN_PLAN.md for the state of each campaign.
set -uo pipefail
M=${1:?mirror root}
export EIS_MIRROR="$(cd "$M" && pwd)"
export EIS_ARCHIVE="$(cd "${2:?v0.2 archive root}" && pwd)"
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$M"
B=target/eval/eis
run() { echo "== $(date -u +%FT%TZ) $*" >> logs/queues.log; scripts/mem-guard.sh "$@" >> logs/queues.log 2>&1 || echo "!! FAILED: $*" >> logs/queues.log; }
# 0. critical stability 100 x 20 (done in the first session; resumes if missing)
[ -f paper-evaluation/development/stability_100x20_full/summary.json ] || run python3 scripts/development/stability_100x20_full.py --binary $B --workers 4 --resume
# 1. large campaigns (design 300 x 11, replication 150 x 11, prediction, seed budget)
run scripts/development/run_large_campaigns.sh
# 2. confirmations (replays), DRT ablation, Top-5 / identifiability, envelope, holdout, hard-case seeds
run python3 scripts/development/v3_confirmation.py --workers 4 --write
run python3 scripts/development/v3_1_confirmation.py --open --replay --write --binary $B --workers 4
run python3 scripts/development/v3_1_confirmation.py --manifest manifests/v3_1_confirmation_r2_manifest.json --out paper-evaluation/development/v3_1_confirmation_r2 --open --replay --write --binary $B --workers 4
run python3 scripts/development/v3_1_final_test.py --open --replay --write --binary $B --workers 4
run python3 scripts/development/drt_ablation.py --source frozen500 --sample-size 304 --tag drt_ablation_frozen500_300 --starts 128 --workers 4 --write
run python3 scripts/development/top5_uncertainty_pilot.py --sample-size 150 --tag top5_uncertainty_150 --workers 4 --write
run python3 scripts/development/identifiability_states.py --write
run python3 scripts/development/split_envelope.py --sample-file --role design --tag split_envelope_design --starts 1024 --mode full --schemes interleaved,block,high-tail,low-tail,random-log-frequency,leave-one-decade-out --workers 4 --write
run python3 scripts/evaluation/frequency_holdout.py --per-split 8 --binary $B --workers 4
run python3 scripts/evaluation/seeds.py --per-category 25 --binary $B --workers 4
run python3 scripts/evaluation/stability_quadrants.py --write
# 3. bank pipelines (development 2 969, held-out 80, external 636)
run python3 "$HERE/rerun_banks.py"
# 4. full-corpus quick pass, bank by bank
run python3 "$HERE/corpus_by_bank.py"
echo "queues finished" >> logs/queues.log
