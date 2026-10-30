#!/usr/bin/env bash
# Workspace verification for the public paper release.
# Heavy commands run through scripts/mem-guard.sh.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== cargo fmt --check =="
cargo fmt --all -- --check

echo "== file-size budget =="
./scripts/check-file-size.sh

echo "== python tests =="
python3 -m unittest discover -s scripts/tests -t . -q

echo "== paper checks =="
python3 scripts/paper/verify.py

echo "== clippy (-D warnings) =="
scripts/mem-guard.sh cargo clippy --workspace --all-targets -- -D warnings

echo "== workspace tests =="
scripts/mem-guard.sh cargo test --workspace

if [[ "${EIS_VERIFY_GPU:-0}" == "1" ]]; then
  echo "== eis-ml GPU feature check =="
  scripts/mem-guard.sh cargo check -p eis-ml --features gpu
  echo "== eis-ml GPU smoke =="
  scripts/mem-guard.sh cargo test -p eis-ml --features gpu -- --ignored --test-threads=1
else
  echo "GPU gates skipped (set EIS_VERIFY_GPU=1 to run them)"
fi

echo "ALL GATES PASSED"
