#!/usr/bin/env bash
# Subset of run_queues.sh sized for about 2 h on 12 threads: the replays of the
# confirmation / sealed test, the design and replication stability campaigns,
# the hard-case seed screen with its quadrants, and the frequency holdout.
# Left for the big machine (run_queues.sh): DRT ablation, Top-5 uncertainty /
# identifiability, prediction envelope, predictive_v2, seed budget, bank
# pipelines and the 142 691-spectrum corpus pass. Every step resumes.
# Usage: scripts/campaigns_v03/run_queues_quick.sh <mirror> <v0.2 archive>
set -uo pipefail
M=${1:?mirror root}
export EIS_MIRROR="$(cd "$M" && pwd)"
export EIS_ARCHIVE="$(cd "${2:?v0.2 archive root}" && pwd)"
cd "$M"
B=target/eval/eis
SEEDS=42,1,2,3,4,5,6,7,8,9,10
run() { echo "== $(date -u +%FT%TZ) $*" >> logs/queues.log; scripts/mem-guard.sh "$@" >> logs/queues.log 2>&1 || echo "!! FAILED: $*" >> logs/queues.log; }
# replays (150 spectra each, a few minutes)
run python3 scripts/development/v3_confirmation.py --workers 4 --write
run python3 scripts/development/v3_1_confirmation.py --open --replay --write --binary $B --workers 4
run python3 scripts/development/v3_1_confirmation.py --manifest manifests/v3_1_confirmation_r2_manifest.json --out paper-evaluation/development/v3_1_confirmation_r2 --open --replay --write --binary $B --workers 4
run python3 scripts/development/v3_1_final_test.py --open --replay --write --binary $B --workers 4
# design 300 x 11 (resumes), then replication 150 x 11
run python3 scripts/development/representative_stability.py --sample-file --role design --seeds $SEEDS --tag representative300 --workers 4 --resume
run python3 scripts/development/representative_stability.py --sample-file --role confirmation --seeds $SEEDS --tag replication150 --workers 4 --resume
# hard-case seeds and quadrants, frequency holdout (v0.2 scope: 100 and 24 spectra)
run python3 scripts/evaluation/seeds.py --per-category 25 --binary $B --workers 4
run python3 scripts/evaluation/stability_quadrants.py --write
run python3 scripts/evaluation/frequency_holdout.py --per-split 8 --binary $B --workers 4
echo "quick queues finished" >> logs/queues.log
