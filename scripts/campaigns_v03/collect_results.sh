#!/usr/bin/env bash
# Copies the small result files of the v0.3 re-run from the mirror into this
# repository (evidence/v0.3/campaigns/<campaign>/), leaving the thousands of
# per-run reports behind. Run it after (or between) the queues.
# Usage: scripts/campaigns_v03/collect_results.sh <mirror root>
set -uo pipefail
M=${1:?mirror root}
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="$HERE/evidence/v0.3/campaigns"
n=0
E="$M"/paper-evaluation
for d in "$E"/development/* "$E"/robustness/* "$E"/predictive-validation/* "$E"/corpus_survey_v03 \
         "$E"/reevaluation "$E"/reevaluation/* "$E"/internal_baselines "$E"/internal_baselines/* "$E"/external_tools/*; do
  [ -d "$d" ] || continue
  name=$(basename "$d")
  # v0.2 inputs copied into the mirror by setup_mirror.py (INPUTS), not v0.3 results;
  # reevaluation/ is a v0.3 result only once queue 5 has rewritten it from the _v03 trees
  [ "$name" = stability_100x20 ] && continue
  # one file per spectrum (3 600+), kept in the mirror like the per-run trees
  [ "$name" = fit_diagnostics ] && continue
  case "$d" in "$E"/reevaluation*) grep -q '_v03/' "$E/reevaluation/outcomes.csv" || continue ;; esac
  # only small, top-level result files: summaries, tables, markdown, jsonl
  files=$(find "$d" -maxdepth 1 -type f \( -name '*.json' -o -name '*.jsonl' -o -name '*.csv' -o -name '*.md' \) -size -20M)
  [ -n "$files" ] || continue
  mkdir -p "$OUT/$name"
  echo "$files" | while read -r f; do cp -u "$f" "$OUT/$name/"; done
  n=$((n+1)); echo "collected $name"
done
echo "$n campaign folders copied into $OUT"
