# Legacy corpus scripts

These scripts built the earlier raw+normalized bundle and the seven sector-level
Zenodo records. They are kept for provenance and are not part of the current
pipeline.

The current pipeline is:

| script | purpose |
| --- | --- |
| `../build_normalized_corpus.py` | build the single normalized archive, manifest, provenance and checksums |
| `../zenodo_upload_normalized.py` | upload the normalized record to Zenodo |
| `../collect_doi.py` | write `corpus/DOI.md` and the component table |
| `../zenodo_common.py` | shared Zenodo helpers |

The legacy uploaders still work for the old component metadata, but they are not
used by the paper release.
