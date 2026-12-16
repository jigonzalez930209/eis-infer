# Data availability

The evaluation uses public EIS banks; the original instrument archives remain
under their source licenses. The exact normalized spectra, labels and source
manifests used by the engine are in `datasets/`; the source identifiers and
license notes are in `datasets/README.md` and `docs/DATA.md`. The laboratory dummy-cell
exports and their metadata are in `datasets/20261119/`; the test protocol
and its sealed records, the reserved-partition plan and every result are in `paper/protocols/`, `paper/manifests/` and
`paper/evidence/` (`engine/`, `test-7/`, `reserved-e3/`, `calibration/`, `accuracy-window/`, `equivalence/`, `s3-replicate/`, `test-8-public/`). The canonical numeric record is
`paper/results_registry.json`.

Per-spectrum campaign reports are large and regenerable from the committed
inputs; they are not committed. The complete corpus is published as a single
normalized dataset in Zenodo:

| dataset | spectra | DOI |
| --- | ---: | --- |
| normalized complete corpus (v2) | 145 672 | [10.5281/zenodo.25241406](https://doi.org/10.5281/zenodo.25241406) |

The record contains the engine-ready spectra (`id,label,frequency_hz,z_re,z_im`),
the circuit labels where available, optional parameters/metadata, and a manifest
with the source DOI/URL, adapter and transformation for each of the 59 banks. It
also includes `FORMAT.md`, `PROVENANCE.md`, `LICENSE-NOTES.md`, validation tools
and one `CHECKSUMS.txt`. The raw source archives are not redistributed. `corpus/`
contains the build/upload metadata and `corpus/DOI.md` is the generated DOI
table.

The repository itself (engine, schemas, scripts, manuscript, evidence and
reproduction capsule) is archived at Zenodo:
[10.5281/zenodo.25250501](https://doi.org/10.5281/zenodo.25250501).
