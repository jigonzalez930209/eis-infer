# EIS Infer

Auditable, library-constrained equivalent-circuit analysis of electrochemical
impedance spectroscopy, with the manuscript, final tables, figures and a
reproduction capsule.

This repository is the public paper release. It contains the Rust engine, the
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
  --input reproduction/data/spectrum-01.csv \
  --output runs/example \
  --mode full
```

The run writes the twelve report artefacts plus `report.json`. Use `--trace`
to add the decision trace and the researcher hints.

For a scientific consensus over a frozen seed panel:

```bash
./target/release/eis multiseed \
  --input reproduction/data/spectrum-01.csv \
  --output runs/multiseed \
  --panel standard
```

The command writes one report per seed and `multiseed_consensus.json`/`.md`.
Seed frequencies are descriptive, not probabilities.

## The paper

| path | content |
| --- | --- |
| `paper/MANUSCRIPT.md` | manuscript source |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.md` | supporting information |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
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
| `schemas/` | result, quality, split, Top-5 and decision contracts |
| `docs/` | method, data, campaign map, multiseed protocol, reproducibility, limitations and runbook |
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
