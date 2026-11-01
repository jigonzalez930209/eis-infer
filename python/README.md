# eis-infer (Python)

Python interface to the EIS-Infer engine. The package has no Python
dependencies. It ships a compiled extension (`eis_infer._eis_infer`, crate
`crates/eis-py`, PyO3 with the stable ABI) that runs the same pipeline as
`eis analyze` in-process. From a source checkout without the extension it falls
back to the `eis` binary and returns the same report.

```bash
# native extension (needs a Rust toolchain)
python -m venv .venv && .venv/bin/pip install maturin
cd python && ../.venv/bin/maturin develop --release

# or, from a source checkout, drive the binary
cargo build --release -p eis-pipeline --bin eis        # or set EIS_BIN
```

```python
import eis_infer

# frequencies in Hz, complex impedance in ohms, capacitive arcs with Z'' < 0
result = eis_infer.analyze(frequency_hz, impedance, mode="full")

result.backend                  # "native" or "cli"
result.decision_status          # "valid" | "qualified" | "rejected"
result.model_set_state          # e.g. "topology_dependent", "library_insufficient"
result.reason_codes             # why the engine answered or abstained
[(m.rank, m.circuit, m.delta_aicc) for m in result.top5]
result.write_html("report.html")  # self-contained Nyquist/Bode + Top-5 table
```

`analyze_file(path)` accepts a CSV or instrument export. `mode` is `diagnose`,
`quick` or `full` (1 024 starts); `multistarts` and `seed` override the budget
and the root seed. `backend="auto"` (default) uses the native extension when it
is installed; `"native"` and `"cli"` force one. `output=` and `extra_args=`
(any `eis analyze` flag) need the binary and therefore select the CLI backend.

The native module and the binary give the same Top-5, ΔAICc and decision
state on the three smoke spectra in every mode (`python/tests`). The Top-5 is
a set of competing hypotheses, not a probability of truth; an abstention is a
result, not an error.

## Development

```bash
cd crates/eis-py && cargo fmt -- --check && cargo clippy --all-targets -- -D warnings
python -m unittest discover -s python/tests -q
```

`crates/eis-py` is its own Cargo workspace (it links libpython), so
`cargo test --workspace` at the repository root does not build it.
