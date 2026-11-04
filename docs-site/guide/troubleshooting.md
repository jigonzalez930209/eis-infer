# Troubleshooting

## `DataInvalid` on a spectrum that looks fine

- **Lin-KK fail.** Read `quality_report.json` and `kk_residuals.csv`. A long
  run of same-sign residuals at low frequency is drift (non-stationary
  cell); at high frequency, cable or reference-electrode artefacts. Re-measure
  after the cell stabilises.
- **Too few points or too narrow.** At least 10 points, 3 per decade and one
  decade are required.
- **Units.** A header in `mΩ` is read as mega-ohm; see
  [input formats](./input-formats#instrument-exports).

## `LibraryInsufficient`

No certified fit reached a relative RMSE of 0.10. The process is outside the
library: try `--extended-diffusion`, pass the circuit you expect with
`--candidates` or `--reference-expression`, or check that the spectrum is
not two measurements concatenated.

## Results change between seeds

That is the instability the engine reports. Run [`eis multiseed`](./multiseed)
and report the consensus state instead of one seed's circuit.

## The run is slow

A full run fits up to 16 library candidates and their neighbours with 1 024
starts each. For a first look use `--mode quick`, `--multistarts 256`, or
`--no-uncertainty`. Do not report results at a reduced budget: fewer starts
can miss the optimum of multi-arc circuits.

## Python: `EisBinaryNotFound`

The native extension is not installed and no `eis` binary was found. Build
the binary and set `EIS_BIN`, or install the extension with
`pip install ./python` (needs `maturin`).

## WebAssembly: `wasm-bindgen` version mismatch

The `wasm-bindgen` CLI must have the same version as the crate in
`Cargo.lock`: `cargo install wasm-bindgen-cli --version 0.2.129`.
