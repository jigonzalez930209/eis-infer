# Zenodo publication

The corpus is published as **seven sector datasets**, not as one giant record.
The GitHub repository is private; the `corpus-v1` release is only a reviewer
mirror, so **Zenodo is the public route**.

| sector | archive | spectra | source size |
| --- | --- | ---: | ---: |
| batteries | `batteries.tar.zst` | 53 954 | 4.4 GB |
| corrosion-coatings | `corrosion-coatings.tar.zst` | 3 146 | 0.7 GB |
| fuel-cells | `fuel-cells.tar.zst` | 138 | 0.7 GB |
| biosensors | `biosensors.tar.zst` | 1 227 | 0.2 GB |
| biointerfaces-tissue | `biointerfaces-tissue.tar.zst` | 1 244 | 0.3 GB |
| materials-devices | `materials-devices.tar.zst` | 1 470 | 0.02 GB |
| synthetic | `synthetic.tar.zst` | 81 512 | 0.3 GB |

## Published records

All seven records are published and verified (size, MD5 and DOI resolution).
The generated table with links is `corpus/DOIS.md`:

| sector | DOI |
| --- | --- |
| batteries | [10.5281/zenodo.23826660](https://doi.org/10.5281/zenodo.23826660) |
| corrosion-coatings | [10.5281/zenodo.23826618](https://doi.org/10.5281/zenodo.23826618) |
| fuel-cells | [10.5281/zenodo.23826598](https://doi.org/10.5281/zenodo.23826598) |
| biosensors | [10.5281/zenodo.23826592](https://doi.org/10.5281/zenodo.23826592) |
| biointerfaces-tissue | [10.5281/zenodo.23826587](https://doi.org/10.5281/zenodo.23826587) |
| materials-devices | [10.5281/zenodo.23826566](https://doi.org/10.5281/zenodo.23826566) |
| synthetic | [10.5281/zenodo.23826579](https://doi.org/10.5281/zenodo.23826579) |

## Build

```bash
python3 scripts/corpus/build_archives.py --sector all
```

The archives and their `.sha256` companions are written to
`../eis-infer-paper-corpus-release/` by default. `corpus/archives.json` records
the archive hashes.

## Token

Create a Zenodo personal access token with the `deposit:write` and
`deposit:actions` scopes, then store it outside the repository:

```bash
mkdir -p ~/.config/zenodo
printf '%s' 'YOUR_TOKEN' > ~/.config/zenodo/token
chmod 600 ~/.config/zenodo/token
```

`ZENODO_TOKEN` in the environment takes precedence over the file.

## Upload

To publish a new version, upload the seven records as drafts first, review them
in the Zenodo web interface, then publish:

```bash
python3 scripts/corpus/zenodo_upload.py --sector all
# review the seven draft records, then:
python3 scripts/corpus/zenodo_upload.py --sector all --publish
```

The uploader validates each archive against `corpus/archives.json` and its
`.sha256` file before sending it, and checks the size and MD5 returned by
Zenodo. It strips the local `files` field because Zenodo's metadata schema does
not accept it. The resulting record id, DOI and URL are written to
`corpus/zenodo/<sector>-deposit.json`.

If the token is not available, upload the seven archives manually. Use the
metadata JSON as the record description and set the record type to **Dataset**.

## DOI placement

After publication, put the seven DOIs in:

- `paper/submission/data_availability.md`;
- `paper/MANUSCRIPT.md` §Data and code availability;
- `datasets/README.md`;
- `corpus/README.md`;
- `CITATION.cff` (preferred citation for the corpus).

The paper's exact evaluated subset remains `datasets/`; the sector deposits are
the broader corpus.
