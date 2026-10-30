# Expected outputs

| path | content |
| --- | --- |
| `reproduction/manifest.json` | binary hash and three-spectrum artefact hashes |
| `reproduction/smoke/<name>/` | twelve artefacts plus `report.json` |
| `paper/tables/final/table01…table12.md` | final tables |
| `paper/figures/final/fig01…fig10.{svg,pdf,png}` | final figures |
| `paper/MANUSCRIPT.pdf` | compiled manuscript |
| `paper/SUPPLEMENT.pdf` | compiled supplement |
| `paper/CHECKSUMS.json` | SHA-256 of every paper artefact |

The commands are in `reproduction/README.md`; the full verification is
`make check`.
