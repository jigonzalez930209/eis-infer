# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the paper release. It contains the Rust engine, the
result and decision schemas, the method and data documentation, the
manuscript, the supplementary material, the canonical result registry and the
small artefacts needed to audit a published number.

## Dataset

The normalized, engine-ready corpus (145 672 spectra, 59 banks) is published in
Zenodo: [10.5281/zenodo.25241406](https://doi.org/10.5281/zenodo.25241406). It
contains the exact `spectra.csv` used by the library, with the source reference,
adapter and transformation recorded for every bank.

## Software archive

This repository is archived at Zenodo: [10.5281/zenodo.25250501](https://doi.org/10.5281/zenodo.25250501).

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

## What the engine does

- **Candidates.** A declared circuit library, DRT-derived candidates and an
  evidence-gated neighbourhood search around the best fitted models. The
  classical distributed elements (`W`, `Wo`, `Ws`, `G`) are on by default; five
  extended ones (`Wog`, `Wsg`, `Gf`, `Gs`, `Wsph`) are opt-in with
  `--extended-diffusion`.
- **Fitting.** Levenberg–Marquardt with 1 024 starts per candidate, and
  nesting-consistent fitting: a circuit never fits worse than a circuit it
  contains, and a surviving inversion is reported.
- **Ranking.** An effective AICc adjusted for serially correlated residuals,
  with the raw Top-5 and the production (parsimony) Top-5 reported side by side.
- **Evidence.** Seed stability, disagreement of the Top-5 on held-out
  frequencies and profile-likelihood identifiability of every parameter.
- **Decision.** Nine validity checks in a fixed order, each with a reason code;
  a run that passes all of them is `Resolved`. Several seeds add a consensus
  state.
- **Instrument-accuracy mode.** `--instrument-accuracy[=a]` is an exploratory,
  opt-in policy that also judges the models against a declared accuracy floor.
  It is off by default and leaves the default reports byte-identical.

The method is described in `docs/METHOD.md` and in the documentation site
(`docs-site/`, built with `make docs`); the candidate sources and the extended
elements are in `docs/DIFFUSION_ENGINE.md`.

## The paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` | manuscript source |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.md` | supplementary material |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/EIS-INFER-complete.pdf` | manuscript and supplement in one PDF (`make complete`) |
| `paper/FINAL_NUMBERS.md` | human index of the published numbers |
| `paper/results_registry.json` | canonical number source |
| `paper/tables/final/` | twelve final tables |
| `paper/figures/final/` | final figures as SVG, PDF and PNG |
| `paper/audits/` | release, equation, claim and denominator audits |
| `paper/submission/` | cover letter, author statement, highlights, availability and checklist |
| `paper/protocols/`, `paper/manifests/` | protocols, manifests and opening records of the sealed tests |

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
| `crates/eis-wasm` | WebAssembly surface (JSON in, JSON out), used by the documentation playground |
| `crates/eis-py` | PyO3 extension `eis_infer._eis_infer` (own workspace, built by maturin) |
| `python/` | `eis_infer` package: typed Python interface and HTML report |
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations and runbook |
| `docs-site/` | documentation site (VitePress): guide, algorithms, API references and a WebAssembly playground |
| `evidence/` | scored benchmark runs kept from development |
| `datasets/` | exact evaluated spectra, labels and source manifests |
| `corpus/` | single normalized Zenodo dataset: manifest, provenance, format, checksums and build scripts |
| `reproduction/` | smoke data, expected outputs and checksums |
| `scripts/` | build, verification, paper regeneration and the development suite (`scripts/fastsuite/`) |

## Verification

```bash
make check        # registry tokens, tables, references, sealed chain, checksums and paper files
make smoke        # the engine on three small spectra, report artefacts verified
scripts/verify.sh # formatting, file size, lints and Rust tests
```

`make tables` and `make figures` regenerate the paper artefacts from
`paper/evidence/`. `make paper` compiles the PDFs with the local LaTeX
toolchain. The committed figures and PDFs are final; regeneration is optional.

## What the framework does not claim

- It does not identify a unique physical mechanism from a single spectrum.
- It does not claim to recover the schematic of a physical circuit: the
  physical-circuit test on dummy cells failed its gates.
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
