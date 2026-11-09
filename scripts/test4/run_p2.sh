#!/usr/bin/env bash
# P1/P2 of paper/protocols/test-4/development/GUIDELINES_TEST4.md on the machine that holds the evaluation
# mirror: the `n_eff` variants on M3 and U3 (the deciding E7 RMSE), then on
# S3 for the E1 pairing with the baseline. Development data only.
#
#   EIS_MIRROR=~/github/eis-infer-final-eval EIS_DEV_WORK=~/eis-dev-work \
#     scripts/test4/run_p2.sh            # WORKERS=14 by default
#
# Finished runs are skipped, so the script can be restarted after a crash.
set -euo pipefail

ROOT=$(cd "$(dirname "$0")/../.." && pwd)
cd "$ROOT"
: "${EIS_MIRROR:=$HOME/github/eis-infer-final-eval}"
: "${EIS_DEV_WORK:=$HOME/eis-dev-work}"
: "${WORKERS:=14}"
export EIS_MIRROR EIS_DEV_WORK

test -d "$EIS_MIRROR/paper-evaluation/test-3/inputs" \
  || { echo "missing $EIS_MIRROR/paper-evaluation/test-3/inputs" >&2; exit 1; }
df -h / | tail -1

# The V1/V2 draws now live in the repo. If an older local copy exists, it
# must be the same draw, or the stored c5/baseline V1/V2 references do not pair.
for pair in "s3val:V1" "s3val2:V2"; do
  old="$EIS_DEV_WORK/${pair%%:*}/spectra.csv"
  new="paper/protocols/test-4/development/draws/${pair##*:}/spectra.csv"
  if [ -f "$old" ] && ! cmp -s "$old" "$new"; then
    echo "WARNING: $old differs from $new; V1/V2 references would not pair" >&2
  fi
done

cargo build --release -p eis-pipeline --bin eis
SHA=$(git rev-parse --short HEAD)
BIN="$EIS_DEV_WORK/eis-p2-$SHA"
mkdir -p "$EIS_DEV_WORK"
cp target/release/eis "$BIN"
sha256sum "$BIN"

python3 scripts/test4/score.py import
python3 scripts/test4/screen_neff.py --binary "$BIN" --sets S3,M3,U3 --workers "$WORKERS"

run() {  # tag sets flags...
  local tag=$1 sets=$2; shift 2
  python3 scripts/test4/score.py run --binary "$BIN" --name "$tag" --sets "$sets" \
    --workers "$WORKERS" -- "$@"
}

# Same flags as the S3 tags of the second machine (c7e-r, c7f-r, c7g, c7h);
# the suffix 2 marks the rebuilt binary.
run c7e2 M3,U3
run c7q2 M3,U3 --nominal-small-sample
run c7f2 M3,U3 --effective-sample off
run c7g2 M3,U3 --effective-fraction-floor 0.5
run c7h2 M3,U3 --effective-sample correlated
for tag in c7e2 c7f2 c7g2 c7h2 c7q2; do
  python3 scripts/test4/score.py compare --name "$tag" --ref baseline --sets M3,U3
done

run c7e2 S3
run c7f2 S3 --effective-sample off
run c7g2 S3 --effective-fraction-floor 0.5
run c7h2 S3 --effective-sample correlated
run c7q2 S3 --nominal-small-sample
for tag in c7e2 c7f2 c7g2 c7h2 c7q2; do
  python3 scripts/test4/score.py compare --name "$tag" --ref baseline --sets S3,M3,U3
  [ "$tag" = c7e2 ] || python3 scripts/test4/score.py compare --name "$tag" --ref c7e2 --sets S3,M3,U3
done

python3 - <<'EOF'
import json, os
from pathlib import Path
work = Path(os.environ["EIS_DEV_WORK"]) / "score"
print("tag   E1   E1 lower   E3 c/r (lower)   E4   M3 ans RMSE   U3 ans RMSE")
for tag in ("c7e2", "c7f2", "c7g2", "c7h2", "c7q2"):
    d = json.loads((work / tag / "compare-baseline.json").read_text())
    s, m, u = d["S3"], d["M3"], d["U3"]
    print(tag, s["E1"]["candidate_top1_truth"], round(s["E1"]["ci95"][0], 3),
          f'{s["E3"]["correct"]}/{s["E3"]["resolved"]} ({s["E3"]["wilson95"][0]:.3f})',
          s["E4"]["resolved"], m["answered"], f'{m["median_test_relative_rmse"]:.2e}',
          u["answered"], f'{u["median_test_relative_rmse"]:.2e}')
print("Keep a variant if U3 RMSE <= 8.9e-3, E1 lower > -0.05, E3 and E4 pass.")
EOF
