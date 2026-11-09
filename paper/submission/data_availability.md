# Data availability

The evaluation uses public EIS banks; the original instrument archives remain
under their source licences. The exact normalized spectra, labels and source
manifests used by the engine are in `datasets/`; the source identifiers and
licence notes are in `datasets/README.md` and `docs/DATA.md`. The frozen dataset
manifests, the sealed-test protocol, binding and opening records, the campaign
summaries and the final tables are in `paper/protocols/`, `paper/manifests/`,
`paper/evidence/` and `paper/tables/final/`. The canonical numeric record is
`paper/results_registry.json`.

Per-spectrum campaign reports are large and regenerable from the committed
inputs; they are not committed. The complete corpus is published as a single
normalized dataset in Zenodo:

| dataset | spectra | DOI |
| --- | ---: | --- |
| normalized complete corpus | 142 691 | [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930) |

The record contains the engine-ready spectra (`id,label,frequency_hz,z_re,z_im`),
the circuit labels where available, optional parameters/metadata, and a manifest
with the source DOI/URL, adapter and transformation for each of the 48 banks. It
also includes `FORMAT.md`, `PROVENANCE.md`, `LICENSE-NOTES.md`, validation tools
and one `CHECKSUMS.txt`. The raw source archives are not redistributed. `corpus/`
contains the build/upload metadata and `corpus/DOI.md` is the generated DOI
table.
