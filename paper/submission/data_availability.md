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
published as seven sector datasets in Zenodo:

| sector | spectra | DOI |
| --- | ---: | --- |
| batteries | 53 954 | [10.5281/zenodo.23826660](https://doi.org/10.5281/zenodo.23826660) |
| corrosion-coatings | 3 146 | [10.5281/zenodo.23826618](https://doi.org/10.5281/zenodo.23826618) |
| fuel-cells | 138 | [10.5281/zenodo.23826598](https://doi.org/10.5281/zenodo.23826598) |
| biosensors | 1 227 | [10.5281/zenodo.23826592](https://doi.org/10.5281/zenodo.23826592) |
| biointerfaces-tissue | 1 244 | [10.5281/zenodo.23826587](https://doi.org/10.5281/zenodo.23826587) |
| materials-devices | 1 470 | [10.5281/zenodo.23826566](https://doi.org/10.5281/zenodo.23826566) |
| synthetic | 81 512 | [10.5281/zenodo.23826579](https://doi.org/10.5281/zenodo.23826579) |

`corpus/` contains the sector manifests, source checksums and deposit records;
`corpus/DOIS.md` is the generated DOI table and `corpus/ZENODO.md` documents the
upload.
