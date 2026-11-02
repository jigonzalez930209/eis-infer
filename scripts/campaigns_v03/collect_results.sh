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
for d in "$M"/paper-evaluation/development/* "$M"/paper-evaluation/robustness/* "$M"/paper-evaluation/predictive-validation/*; do
  [ -d "$d" ] || continue
  name=$(basename "$d")
  # only small, top-level result files: summaries, tables, markdown, jsonl
  files=$(find "$d" -maxdepth 1 -type f \( -name '*.json' -o -name '*.jsonl' -o -name '*.csv' -o -name '*.md' \) -size -20M)
  [ -n "$files" ] || continue
  mkdir -p "$OUT/$name"
  echo "$files" | while read -r f; do cp -u "$f" "$OUT/$name/"; done
  n=$((n+1)); echo "collected $name"
done
echo "$n campaign folders copied into $OUT"
