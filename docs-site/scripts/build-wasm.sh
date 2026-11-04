#!/usr/bin/env bash
# Builds the eis-wasm module for the documentation playground into
# public/wasm/ (web target). Needs the wasm32 target and wasm-bindgen-cli at the
# version of the wasm-bindgen crate in Cargo.lock.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OUT="$ROOT/docs-site/public/wasm"
WANT="$(grep -A1 '^name = "wasm-bindgen"$' "$ROOT/Cargo.lock" | sed -n 's/^version = "\(.*\)"/\1/p')"
if ! command -v wasm-bindgen >/dev/null || [ "$(wasm-bindgen --version | awk '{print $2}')" != "$WANT" ]; then
  echo "wasm-bindgen-cli $WANT is required: cargo install wasm-bindgen-cli --version $WANT" >&2
  exit 1
fi
cd "$ROOT"
cargo build --release --target wasm32-unknown-unknown -p eis-wasm
wasm-bindgen --target web --no-typescript --out-dir "$OUT" \
  target/wasm32-unknown-unknown/release/eis_wasm.wasm
echo "wrote $OUT"
