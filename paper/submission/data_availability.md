# Data availability

The evaluation uses public EIS banks; the original instrument archives remain
under their source licences. The exact normalized spectra, labels and source
manifests used by the engine are in `datasets/`; the source identifiers and
licence notes are in `datasets/README.md` and `docs/DATA.md`. The frozen dataset
manifests, the confirmation and final-test opening records, the campaign
summaries and the final tables are in `paper/manifests/`, `paper/evidence/` and
`paper/tables/final/`. The canonical numeric record is
`paper/results_registry.json`.

Per-spectrum campaign reports are large and regenerable from the committed
inputs; they are not committed. The complete 142 691-spectrum corpus is
published separately as seven sector datasets at
`https://github.com/jigonzalez930209/eis-infer-paper/releases/tag/corpus-v1`;
`corpus/` contains the sector manifests, source checksums and Zenodo metadata,
and `corpus/ZENODO.md` documents the deposit.
