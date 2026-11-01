# Code availability

The Rust engine, the schemas, the paper scripts and the evaluation layer are in
the repository `https://github.com/jigonzalez930209/eis-infer`. The
repository is private during review and becomes public with the library
release; reviewers can request access. A Python interface (`python/`, package `eis_infer`, with the native extension
`crates/eis-py`) runs the engine in-process and writes a self-contained HTML
report. The reproduction capsule is
`reproduction/`; the smoke test is `make smoke`.
The exact evaluated inputs, labels and manifests are in `datasets/`. The final
artefacts are `paper/MANUSCRIPT.pdf`, `paper/SUPPLEMENT.pdf`,
`paper/tables/final/` and `paper/figures/final/`. An archival release DOI is
assigned at acceptance.
