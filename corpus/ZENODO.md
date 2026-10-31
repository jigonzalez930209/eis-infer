# Zenodo publication

The corpus is published as **seven sector datasets**, not as one giant record:

| sector | archive | spectra | source size |
| --- | --- | ---: | ---: |
| batteries | `batteries.tar.zst` | 53 954 | 4.4 GB |
| corrosion-coatings | `corrosion-coatings.tar.zst` | 3 146 | 0.7 GB |
| fuel-cells | `fuel-cells.tar.zst` | 138 | 0.7 GB |
| biosensors | `biosensors.tar.zst` | 1 227 | 0.2 GB |
| biointerfaces-tissue | `biointerfaces-tissue.tar.zst` | 1 244 | 0.3 GB |
| materials-devices | `materials-devices.tar.zst` | 1 470 | 0.02 GB |
| synthetic | `synthetic.tar.zst` | 81 512 | 0.3 GB |

## Build

```bash
python3 scripts/corpus/build_archives.py --sector all
```

The archives and their `.sha256` companions are written to
`../eis-infer-paper-corpus-release/` by default. `corpus/archives.json` records
the archive hashes.

## Upload

```bash
export ZENODO_TOKEN=...
python3 scripts/corpus/zenodo_upload.py --sector all --publish
```

The uploader creates one deposition per sector, sets the metadata from
`corpus/zenodo/<sector>.json`, uploads the archive and the checksum, and
publishes it. The resulting DOI is written to
`corpus/zenodo/<sector>-deposit.json`.

If the token is not available, upload the seven archives manually. Use the
metadata JSON as the record description and set the record type to **Dataset**.

## DOI placement

After publication, put the seven DOIs in:

- `paper/submission/data_availability.md`;
- `paper/MANUSCRIPT.md` §Data and code availability;
- `datasets/README.md`;
- `CITATION.cff` (preferred citation for the corpus).

The paper's exact evaluated subset remains `datasets/`; the sector deposits are
the broader corpus.
