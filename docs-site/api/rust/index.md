# Rust crates

| crate | depends on | role |
| --- | --- | --- |
| [`eis-core`](./eis-core) | — | spectra, ingestion, the circuit language, impedance, canonical signatures |
| [`eis-fit`](./eis-fit) | `eis-core` | quality control, Lin-KK, DRT, fitting, certification, ranking, uncertainty |
| [`eis-pipeline`](./eis-pipeline) | `eis-core`, `eis-fit`, `eis-ml` | the pipeline, candidates, multiseed, reports, the `eis` binary |
| `eis-ml` | `eis-core` | synthetic generation, features, the MLP proposer |
| `eis-wasm` | `eis-core`, `eis-fit` | the [WebAssembly](../wasm) surface |
| `eis-py` | `eis-pipeline` | the [Python](../python) extension (own workspace, built by maturin) |

The crate pages list every item re-exported at the crate root, generated
from the source (`npm run gen`). `cargo doc --open` renders the complete
documentation, including private modules.

## A complete analysis

```rust
use eis_pipeline::{analyze_path, AnalysisConfig, AnalysisMode};

let config = AnalysisConfig::for_mode(AnalysisMode::Full);
let report = analyze_path("cell.csv", &config)?;
println!("{:?}", report.decision.status);
```

## One fit

```rust
use eis_core::{Circuit, Spectrum};
use eis_fit::{drt, fit_circuit, DrtConfig, FitConfig};
use eis_fit::fitting::data_ranges;

let circuit: Circuit = "R0-p(R1,CPE1)-Wo1".parse()?;
let drt = drt(&spectrum, &DrtConfig::default())?;
let ranges = data_ranges(&circuit, &spectrum, &drt);
let fit = fit_circuit(&spectrum, &circuit, &ranges, &FitConfig {
    multistarts: 1024,
    max_evaluations: 100_000,
    ..FitConfig::default()
})?;
```

## The data checks

```rust
use eis_fit::{lin_kk, KkConfig, assess, QualityConfig};

let quality = assess(&spectrum, &QualityConfig::default());
let kk = lin_kk(&spectrum, &KkConfig::default())?;
println!("{} {}", quality.usable_for_fitting, kk.status);
```
