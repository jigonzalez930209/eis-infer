# EIS corpus — sector manifest

The raw corpus is published as separate sector datasets. The repository
keeps the manifests, source identifiers, checksums and Zenodo metadata;
the raw files are not committed because they exceed the GitHub repository
budget.

| sector | banks | spectra | files | size |
| --- | ---: | ---: | ---: | ---: |
| `batteries` | 16 | 53954 | 12822 | 4.4 GB |
| `corrosion-coatings` | 10 | 3146 | 3759 | 0.7 GB |
| `fuel-cells` | 2 | 138 | 259 | 0.7 GB |
| `biosensors` | 11 | 1227 | 1669 | 0.2 GB |
| `biointerfaces-tissue` | 3 | 1244 | 2325 | 0.3 GB |
| `materials-devices` | 4 | 1470 | 245 | 0.0 GB |
| `synthetic` | 2 | 81512 | 528 | 0.3 GB |

## Build the sector archives

```bash
python3 scripts/corpus/build_archives.py --sector all
sha256sum -c datasets/CHECKSUMS.txt   # the paper's exact subset
```

The archives are written to `../eis-infer-paper-corpus-release/` (outside the
repository) and the Zenodo metadata are in `corpus/zenodo/`. See
`corpus/ZENODO.md` for the upload procedure and `corpus/LICENSE-NOTES.md` for
the source licence boundary.

## Reproducibility

Each bank has a `manifest.json` with the source identifier and the
upstream file hashes, and a `corpus/checksums/<bank>.sha256` with the
checksums of the normalized files in this corpus. Source data retain
their original licences; see `corpus/LICENSE-NOTES.md`.

## Built archives

| sector | archive | compressed size |
| --- | --- | ---: |
| batteries | `batteries.tar.zst` | 2.89 GB |
| corrosion-coatings | `corrosion-coatings.tar.zst` | 0.58 GB |
| fuel-cells | `fuel-cells.tar.zst` | 0.18 GB |
| biosensors | `biosensors.tar.zst` | 0.13 GB |
| biointerfaces-tissue | `biointerfaces-tissue.tar.zst` | 0.10 GB |
| materials-devices | `materials-devices.tar.zst` | 0.01 GB |
| synthetic | `synthetic.tar.zst` | 0.11 GB |

## Published records

The seven sector archives are published in Zenodo:

| sector | spectra | DOI |
| --- | ---: | --- |
| batteries | 53 954 | [10.5281/zenodo.23826660](https://doi.org/10.5281/zenodo.23826660) |
| corrosion-coatings | 3 146 | [10.5281/zenodo.23826618](https://doi.org/10.5281/zenodo.23826618) |
| fuel-cells | 138 | [10.5281/zenodo.23826598](https://doi.org/10.5281/zenodo.23826598) |
| biosensors | 1 227 | [10.5281/zenodo.23826592](https://doi.org/10.5281/zenodo.23826592) |
| biointerfaces-tissue | 1 244 | [10.5281/zenodo.23826587](https://doi.org/10.5281/zenodo.23826587) |
| materials-devices | 1 470 | [10.5281/zenodo.23826566](https://doi.org/10.5281/zenodo.23826566) |
| synthetic | 81 512 | [10.5281/zenodo.23826579](https://doi.org/10.5281/zenodo.23826579) |

`corpus/DOIS.md` is generated from `corpus/zenodo/*-deposit.json`. The private
GitHub `corpus-v1` release is retained only as a reviewer mirror.
