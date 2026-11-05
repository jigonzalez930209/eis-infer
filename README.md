# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the paper release (private during review, public with the
library release). It contains the Rust engine, the
result and decision schemas, the compact method/data documentation, the final
manuscript, the supporting information, the canonical result registry and the
small artefacts needed to audit a published number.

## Dataset

The normalized, engine-ready corpus (142 691 spectra, 48 banks) is published in
Zenodo: [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930). It
contains the exact `spectra.csv` used by the library, with the source reference,
adapter and transformation recorded for every bank.

## Quick start

```bash
cargo build --release -p eis-pipeline --bin eis

./target/release/eis analyze \
  --input reproduction/data/spectrum-02.csv \
  --output runs/example \
  --mode full
```

The run writes the twelve report artefacts plus `report.json`. Use `--trace`
to add the decision trace and the researcher hints. `spectrum-01.csv` is a useful
abstention example: its sweep ends at 5 kHz before the ohmic intercept is
reached (the engine's own coverage hint), no library circuit fits it (best
relative RMSE about 0.2) and the engine returns `library_insufficient` instead
of forcing a circuit.

From Python (no extra dependencies; it drives the `eis` binary):

```python
import eis_infer   # pip install ./python
result = eis_infer.analyze_file("reproduction/data/spectrum-02.csv", mode="full")
result.model_set_state, [m.circuit for m in result.top5]
result.write_html("report.html")   # self-contained Nyquist/Bode and Top-5 table
```

The compiled extension (`crates/eis-py`, built with `maturin`) runs the engine
in-process; without it the package drives the `eis` binary. See
`python/README.md`.

For a scientific consensus over a frozen seed panel:

```bash
./target/release/eis multiseed \
  --input reproduction/data/spectrum-02.csv \
  --output runs/multiseed \
  --panel standard
```

The command writes one report per seed and `multiseed_consensus.json`/`.md`.
Seed frequencies are descriptive, not probabilities.

## Engine v0.3 (unreleased)

The working tree carries the v0.3 engine on top of the paper engine; the
paper numbers are unchanged. By default it works with the classical
distributed elements (`W`, `Wo`, `Ws`, `G`); five extended ones (`Wog`,
`Wsg`, `Gf`, `Gs`, `Wsph`) are opt-in with `--extended-diffusion` (Python
`extended_diffusion=True`, WASM `"extended_diffusion": true`). It adds an
evidence-gated neighbourhood search around the best fitted models and a
synthetic-truth benchmark:

```bash
cargo run --release -p eis-pipeline --bin eis -- bench \
  --bank datasets/banks/eisbench-d --runs runs/bench/eisbench-d \
  --out runs/bench/eisbench-d.json --extended-diffusion
```

Top-1 on `frozen500` rises from 411/512 to 445/512, and on the
diffusion-complete `eisbench-d` from 117/384 to 324/384 with the extended
elements, at 1.30× the run time. A nesting-consistent fitting pass (no model
may fit worse than a model it contains) cuts the inverted nested fits on 172
development spectra from 24 % to 1.8 % and makes the decision more seed-stable than
v0.2 (129 against 120 stable spectra over three seeds); agreement with the
published labels stays slightly below v0.2. The changes, the evidence and the
regressions are in `docs/DIFFUSION_ENGINE.md`.

## The paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` | manuscript source |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.md` | supporting information |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/EIS-INFER-complete.pdf` | manuscript and supplement in one PDF (`make complete`) |
| `paper/FINAL_NUMBERS.md` | human index of the published numbers |
| `paper/results_registry.json` | canonical number source |
| `paper/tables/final/` | twelve final tables |
| `paper/figures/final/` | eight final figures as SVG, PDF and PNG |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, highlights, availability and checklist |

Every `{{R-...}}` token resolves to `paper/results_registry.json`; the registry
covers the headline endpoints, while the remaining values are read from the
frozen evidence in `paper/evidence/`. Tables and figures are regenerated from
that evidence and are never retyped.

## Repository map

| path | responsibility |
| --- | --- |
| `crates/eis-core` | spectra, circuit AST, impedance, ingestion, canonicalisation |
| `crates/eis-fit` | QC, Lin-KK, DRT, CNLS fitting, ranking, uncertainty, decisions |
| `crates/eis-ml` | synthetic generation, features, MLP training and inference |
| `crates/eis-pipeline` | orchestration, reports and the `eis` CLI |
| `crates/eis-wasm` | WebAssembly surface for the D4.2 annotator |
| `crates/eis-py` | PyO3 extension `eis_infer._eis_infer` (own workspace, built by maturin) |
| `python/` | `eis_infer` package: typed Python interface and HTML report |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations, runbook and the v0.3 engine (`DIFFUSION_ENGINE.md`) |
| `evidence/v0.3/` | scored benchmark runs of the v0.2 and v0.3 engines |
| `datasets/` | exact evaluated spectra, labels and source manifests |
| `corpus/` | single normalized Zenodo dataset: manifest, provenance, format, checksums and build scripts |
| `reproduction/` | smoke data, expected outputs and checksums |
| `scripts/` | build, verification and paper regeneration |

## Verification

```bash
make check        # registry tokens, tables, checksums and paper files
scripts/verify.sh # formatting, file size, lints and Rust tests
```

`make tables` and `make figures` regenerate the paper artefacts from
`paper/evidence/`. `make paper` compiles the PDFs with the local LaTeX
toolchain. The committed figures and PDFs are final; regeneration is optional.

## What the framework does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It does not claim universal superiority over other EIS tools.
- It does not provide calibrated probabilistic predictive intervals.
- It does not provide a universal abstention operating point.
- It does not provide structural identifiability.
- It does not claim an expert panel or an independent reproduction that was not
  performed.

The complete claim boundary is `docs/LIMITATIONS.md` and
`paper/audits/CLAIM_MATRIX.md`.

## Citation and licence

See `CITATION.cff`. The code is dual-licensed under MIT or Apache-2.0; see
`LICENSE`, `LICENSE-MIT` and `LICENSE-APACHE`.
