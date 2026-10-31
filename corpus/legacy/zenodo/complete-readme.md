# EIS corpus — complete dataset (v1)

**142,691 spectra · 48 banks · 7 sectors · 21,607 files · 6.74 GB uncompressed.**

This is the complete electrochemical impedance spectroscopy corpus used in the
paper. It is distributed as seven sector archives inside this single record.

## Files

| archive | spectra | compressed size |
| --- | ---: | ---: |
| `batteries.tar.zst` | 53,954 | 2.89 GB |
| `corrosion-coatings.tar.zst` | 3,146 | 0.58 GB |
| `fuel-cells.tar.zst` | 138 | 0.18 GB |
| `biosensors.tar.zst` | 1,227 | 0.13 GB |
| `biointerfaces-tissue.tar.zst` | 1,244 | 0.10 GB |
| `materials-devices.tar.zst` | 1,470 | 0.01 GB |
| `synthetic.tar.zst` | 81,512 | 0.11 GB |

| file | contents |
| --- | --- |
| `CHECKSUMS.txt` | SHA-256 of every file in this record |
| `LICENSE-NOTES.md` | source and licence boundary |
| `manifest.json` | bank-level manifest: source, spectra, files, bytes, checksums |
| `archives.json` | archive sizes and SHA-256 values |

## Verify

```bash
sha256sum -c CHECKSUMS.txt
```

The archives are `.tar.zst`; extract with `tar --zstd -xf <archive>`.

## Licence

The compilation metadata, manifests, checksums and the selection and
arrangement are released under CC BY 4.0. The normalized spectra are
redistributed under the terms recorded in each source manifest; the original
source data retain their own licences. See `LICENSE-NOTES.md`. This record does
not re-license the original archives.

## Source and code

Source identifiers are in `manifest.json` and in each bank manifest. The paper
repository is `https://github.com/jigonzalez930209/eis-infer` (private during
review; public with the library release).
