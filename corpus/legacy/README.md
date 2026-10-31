# Legacy raw/sector bundle

This directory preserves the earlier publication attempt. It mixed the raw
source archives with the normalized outputs and split the corpus into seven
sector-level Zenodo records. It is **superseded** by the single normalized
record:

**DOI:** [10.5281/zenodo.23835930](https://doi.org/10.5281/zenodo.23835930)

The legacy files are **not cited** in the paper or in the dataset documentation.

| path | contents |
| --- | --- |
| `checksums/` | per-bank checksums of the raw+normalized bundle |
| `sectors/` | raw sector inventories |
| `archives-raw.json` | hashes of the seven raw sector archives |
| `manifest-raw.json` | inventory of the raw+normalized 7.2 GB bundle |
| `DOIS-raw.md` | the seven component DOIs created during preparation |
| `zenodo/` | metadata and deposit records of the seven components |
| `COMPONENTS.md` | generated component table (when `collect_doi.py` runs) |
| `DELETION-REQUEST.md` | draft request to Zenodo support to remove the components |

The canonical dataset contains the normalized engine-ready spectra, the source
references, the transformation notes, one `CHECKSUMS.txt` and the licence
notes. It does not redistribute the raw source archives.
