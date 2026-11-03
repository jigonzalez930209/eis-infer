#!/usr/bin/env bash
# Queue 5 of the v0.3 re-run: the analyses that read the stored bank reports,
# and the robustness / baseline / equal-compute refits.
# Usage: scripts/campaigns_v03/run_queue5.sh /path/to/mirror
# Needs queues 0-4 (the `pipeline*_v03` trees of `rerun_banks.py`, the seeds and
# the 100 x 20 campaign) and a mirror set up by `setup_mirror.py` (its
# `discover_banks` patch reads `EIS_PIPELINE_TREES`).
#
# A. Refits: the engine runs again on samples drawn from the archived v0.2
#    pipelines (the default trees), so every refit uses the v0.2 spectra and
#    the comparison is paired. Same commands and scope as v0.2.
# B. Stored-report analyses (reevaluation, thresholds, certified references,
#    parsimony, stored baselines, large-campaign report) read only the v0.3
#    trees (`EIS_PIPELINE_TREES=v03`). They overwrite the mirror's copy of the
#    v0.2 `reevaluation/` (an input of queues 0-4, kept in paper/evidence).
set -uo pipefail
M=${1:?mirror root}
cd "$M"
B=target/eval/eis
E=paper-evaluation
run() { echo "== $(date -u +%FT%TZ) $*" >> logs/queues.log; scripts/mem-guard.sh "$@" >> logs/queues.log 2>&1 || echo "!! FAILED: $*" >> logs/queues.log; }
echo "== $(date -u +%FT%TZ) queue 5 started" >> logs/queues.log

# A. refits on the v0.2 samples
unset EIS_PIPELINE_TREES
[ -f $E/robustness/multistart/summary.json ] || run python3 scripts/evaluation/multistart.py --binary $B --workers 4
[ -f $E/robustness/weighting/summary.json ] || run python3 scripts/evaluation/weighting.py --binary $B --workers 4
[ -f $E/internal_baselines/refit/summary.json ] || run python3 scripts/evaluation/baseline_runner.py --binary $B --workers 4
[ -f $E/internal_baselines/refit_holdout/summary.json ] || run python3 scripts/evaluation/baseline_runner.py --binary $B --workers 4 \
  --bank batterydev-all \
  --variant B1_single_start_no_structural --variant B2_multistart_no_structural --variant B5_full_pipeline \
  --out $E/internal_baselines/refit_holdout
[ -f $E/internal_baselines/refit_development_confirmation/summary.json ] || run python3 scripts/evaluation/baseline_runner.py --binary $B --workers 4 \
  --bank batterydev500 --bank corrosion-bayesian-sets --bank frozen500 --bank galeotti-lipo \
  --bank leonardi-18650q --bank nrel-capacity-eis --bank single-dispersion --max-per-bank 20 \
  --variant B1_single_start_no_structural --variant B2_multistart_no_structural --variant B5_full_pipeline \
  --out $E/internal_baselines/refit_development_confirmation
[ -f $E/external_tools/equal_compute_14/summary.json ] || run python3 scripts/development/external_equal_compute.py --binary $B
# Independent of the bank trees: the v0.3 hard-case seeds and 100 x 20 campaign.
run python3 scripts/evaluation/candidate_audit.py --write
run python3 scripts/development/stability_causal.py \
  --campaign $E/development/stability_100x20_full --output $E/development/stability_100x20_full_causal

# B. analyses of the stored v0.3 bank reports
export EIS_PIPELINE_TREES=v03
run python3 scripts/evaluation/run.py all
run python3 scripts/evaluation/thresholds.py --write
run python3 scripts/evaluation/indistinguishability.py --write
run python3 scripts/evaluation/sensitivity.py --write
run python3 scripts/development/parsimony_grid.py
run python3 scripts/evaluation/baselines.py --write
run python3 scripts/development/large_campaign_report.py --write
echo "queue 5 finished" >> logs/queues.log
