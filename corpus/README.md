# EIS corpus — normalized engine-ready spectra

**145 672 spectra · 59 banks · 7 739 200 points (version 2).**

Version 2 holds 145 672 spectra in 59 banks: the 142 691 of version 1, unchanged, plus the laboratory, reference-circuit and synthetic test sets. It is built by
`scripts/corpus/build_corpus_v2.py`; the file list below describes version 1.

This directory documents the single public dataset:

**DOI:** [10.5281/zenodo.25241406](https://doi.org/10.5281/zenodo.25241406)

The dataset contains the **exact normalized output used by the engine**, not a
copy of the raw source archives. Every bank has a tidy `spectra.csv`
(`id,label,frequency_hz,z_re,z_im`), a `truth.csv` with the published circuit
where one exists, optional `params.csv`/`labels.csv`, and a `manifest.json` with
the source DOI/URL, adapter and transformation notes.

`corpus/DATASET-README.md` is the record's own README; this file is the
repository guide.

## Record files

| file | contents |
| --- | --- |
| `eis-corpus-normalized-v1.tar.zst` | the 48 banks grouped by sector, plus format/provenance/licence/tools |
| `CHECKSUMS.txt` | SHA-256 of the archive and every metadata file |
| `manifest.json` | global manifest: banks, sectors, counts, source references, file hashes |
| `FORMAT.md` | column definitions, units, sign convention and quick start |
| `PROVENANCE.md` | source DOI/URL and adapter for every bank, plus the transformation rules |
| `LICENSE-NOTES.md` | compilation licence and source-licence boundary |
| `README.md` | dataset overview |

Inside the archive:

```text
banks/<sector>/<bank>/spectra.csv
banks/<sector>/<bank>/truth.csv
banks/<sector>/<bank>/params.csv        # when available
banks/<sector>/<bank>/labels.csv        # when available
banks/<sector>/<bank>/manifest.json
tools/split_spectra.py
tools/validate_corpus.py
FORMAT.md  PROVENANCE.md  LICENSE-NOTES.md  manifest.json  CHECKSUMS.txt
```

## Why this dataset is the contribution

The raw sources are public but heterogeneous: different column layouts, units,
sign conventions, file formats and metadata. This dataset provides the **final
normalized spectra that the library consumes**, with the source reference and
the exact transformation recorded per bank, so a user does not have to repeat
the ingestion work.

## Build and upload

```bash
python3 scripts/corpus/build_normalized_corpus.py
python3 scripts/corpus/zenodo_upload_normalized.py
```

The build reads the normalized `benchmarks/<bank>/` outputs, validates every
spectrum and point count, writes the global manifest and provenance, and packs
the archive. The uploader validates `CHECKSUMS.txt`, uploads the record and
checks the size and MD5 returned by Zenodo.

## Verify

The archive is not committed; download it from the Zenodo record. With the
record files in one directory:

```bash
sha256sum -c CHECKSUMS.txt
tar --zstd -xf eis-corpus-normalized-v1.tar.zst
cd eis-corpus-normalized-v1
python tools/validate_corpus.py
```

## Licence and provenance

The selection, arrangement, normalization, manifests and checksums are CC BY
4.0. The normalized spectra are derived from the sources; each source retains
its own licence. See `LICENSE-NOTES.md` and `PROVENANCE.md`.

The earlier sector-level records created during preparation are legacy
components and are **not** separate citations; they are recorded under
`corpus/legacy/` only as provenance. Cite the single DOI above.
