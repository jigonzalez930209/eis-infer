#!/usr/bin/env bash
# Build the scientific evaluation binary with the locked toolchain.
# CPU only, eval profile, no default features, memory guard.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

export EIS_GIT_COMMIT="$(git rev-parse HEAD 2>/dev/null || echo unknown)"

scripts/mem-guard.sh cargo build \
    --locked \
    --profile eval \
    --no-default-features \
    -p eis-pipeline \
    --bin eis

echo "built target/eval/eis"
