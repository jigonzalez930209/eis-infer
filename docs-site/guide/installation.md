# Installation

All three interfaces are built from the same Rust workspace.

```bash
git clone https://github.com/jigonzalez930209/eis-infer.git
cd eis-infer
```

The toolchain is pinned by `rust-toolchain.toml` (stable, with `rustfmt` and
`clippy`). Install Rust with [rustup](https://rustup.rs); the first `cargo`
command downloads the right toolchain.

## Command line <Icon name="terminal" />

```bash
cargo build --release -p eis-pipeline --bin eis
./target/release/eis --help
```

The binary has no runtime dependencies. Copy `target/release/eis` anywhere on
your `PATH`.

::: tip Evaluation profile
The published results were produced with the `eval` profile
(`scripts/build-eval.sh`), which records the engine commit in every report.
For everyday use `--release` is equivalent.
:::

## Python <Icon name="python" />

The package `eis_infer` (Python ≥ 3.9, no runtime dependencies) works in two
modes:

| backend    | how                                           | runs                                 |
| ---------- | --------------------------------------------- | ------------------------------------ |
| **native** | the compiled extension `eis_infer._eis_infer` | in-process, no files                 |
| **binary** | the `eis` executable                          | a subprocess, writes a run directory |

Install with the native extension (needs `maturin`):

```bash
pip install maturin
pip install ./python          # builds crates/eis-py through maturin
```

For development, build the extension in place:

```bash
cd python && maturin develop --release
```

Without the extension the package drives the binary. It looks for it in this
order: the `binary=` argument, the `EIS_BIN` environment variable, the
repository build (`target/release/eis`), then `PATH`.

```bash
export EIS_BIN=$PWD/target/release/eis
```

Check which backend is active:

```python
import eis_infer
print(eis_infer.native_module() is not None)   # True: native extension
print(eis_infer.find_binary())                 # the binary fallback
```

## WebAssembly <Icon name="wasm" />

The module is built for `wasm32-unknown-unknown` and bound with
`wasm-bindgen`. The CLI version **must match** the `wasm-bindgen` crate in
`Cargo.lock` (currently `0.2.129`).

```bash
rustup target add wasm32-unknown-unknown
cargo install wasm-bindgen-cli --version 0.2.129

cargo build --release --target wasm32-unknown-unknown -p eis-wasm
wasm-bindgen --target web --out-dir web/pkg \
  target/wasm32-unknown-unknown/release/eis_wasm.wasm
```

`web/pkg/` then contains `eis_wasm.js` (an ES module), `eis_wasm_bg.wasm` and
TypeScript declarations. Use `--target bundler` for Vite or webpack and
`--target nodejs` for Node. See the [WebAssembly API](/api/wasm) for loading
and calling it.

## Verify the installation

```bash
make python-test           # Python package tests
scripts/verify.sh          # formatting, lints and the Rust test suite
./target/release/eis analyze --input reproduction/data/spectrum-02.csv \
  --output runs/check --mode quick
```

A successful run writes `final_report.json` and `final_report.md` to
`runs/check`.
