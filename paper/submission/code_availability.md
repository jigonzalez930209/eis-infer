# Code availability

The Rust engine, the schemas, the paper scripts and the evaluation layer are in
the public repository `https://github.com/jigonzalez930209/eis-infer`. A Python interface (`python/`, package `eis_infer`, with the native extension
`crates/eis-py`) runs the engine in-process and writes a self-contained HTML
report. The reproduction capsule is
`reproduction/`; the smoke test is `make smoke`.
The exact evaluated inputs, labels and manifests are in `datasets/`. The final
artifacts are `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf`,
`paper/EIS-INFER-complete.pdf` and `paper/figures/jes/`. The repository is
archived at Zenodo, doi:[10.5281/zenodo.25250501](https://doi.org/10.5281/zenodo.25250501).
