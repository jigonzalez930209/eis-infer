# eis-pipeline

Auditable multimodel equivalent-circuit analysis of impedance spectra: the EIS-Infer engine and the `eis` CLI.

Part of [EIS-Infer](https://github.com/jigonzalez930209/eis-infer), auditable
multimodel equivalent-circuit analysis of electrochemical impedance spectra.
Documentation: <https://jigonzalez930209.github.io/eis-infer/>.

Licensed under either of MIT or Apache-2.0, at your option.

## Command line

```bash
cargo install eis-pipeline     # installs the `eis` binary
eis analyze --input spectrum.csv --output runs/example --mode full
eis multiseed --input spectrum.csv --output runs/multiseed --panel standard
```
