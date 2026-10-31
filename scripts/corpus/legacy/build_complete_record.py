#!/usr/bin/env python3
"""Build the single canonical Zenodo record for the complete corpus.

The seven sector archives stay as separate files inside one record.  This
script writes the record metadata, a user-facing README, the combined
``CHECKSUMS.txt`` and a staging directory with the small metadata files.
The archives themselves stay in the release directory.

Usage:
    python3 scripts/corpus/build_complete_record.py
"""

from __future__ import annotations

import hashlib
import json
import shutil
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "corpus"
RELEASE = ROOT.parent / "eis-infer-corpus-release"
STAGE = RELEASE / "complete"
SECTORS = (
    "batteries",
    "corrosion-coatings",
    "fuel-cells",
    "biosensors",
    "biointerfaces-tissue",
    "materials-devices",
    "synthetic",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    manifest = json.loads((CORPUS / "manifest.json").read_text())
    archives = {item["sector"]: item for item in json.loads((CORPUS / "archives.json").read_text())["archives"]}
    totals = manifest["totals"]
    rows = []
    for sector in SECTORS:
        entry = archives[sector]
        rows.append(
            f"| `{sector}.tar.zst` | {manifest['sectors'][sector]['spectra']:,} | "
            f"{entry['bytes'] / 1024**3:.2f} GB |"
        )
    readme = f"""# EIS corpus — complete dataset (v1)

**{totals['spectra']:,} spectra · {totals['banks']} banks · {totals['sectors']} sectors · {totals['files']:,} files · {totals['bytes'] / 1024**3:.2f} GB uncompressed.**

This is the complete electrochemical impedance spectroscopy corpus used in the
paper. It is distributed as seven sector archives inside this single record.

## Files

| archive | spectra | compressed size |
| --- | ---: | ---: |
{chr(10).join(rows)}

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
"""
    (CORPUS / "zenodo" / "complete-readme.md").write_text(readme)
    metadata = {
        "title": "EIS corpus — complete 142,691-spectrum dataset (v1)",
        "upload_type": "dataset",
        "publication_date": str(date.today()),
        "description": (
            f"Complete electrochemical impedance spectroscopy corpus: {totals['spectra']:,} "
            f"spectra in {totals['banks']} banks, distributed as seven sector archives "
            "(batteries, corrosion and coatings, fuel cells, biosensors, biointerfaces "
            "and tissue, materials and devices, synthetic). Each archive contains the "
            "normalized spectra, labels, source manifests and bank-level checksums. The "
            "record also includes a combined CHECKSUMS.txt, the corpus manifest, the "
            "archive manifest and the licence notes. The compilation "
            "metadata, manifests, checksums and the selection and arrangement are CC BY "
            "4.0; the normalized spectra are redistributed under the terms recorded in "
            "each source manifest, and the original source data retain their own "
            "licences. See LICENSE-NOTES.md."
        ),
        "creators": [
            {
                "name": "González, José Iván",
                "affiliation": "Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires",
            }
        ],
        "keywords": [
            "electrochemical impedance spectroscopy",
            "EIS",
            "equivalent circuit",
            "batteries",
            "corrosion",
            "fuel cells",
            "biosensors",
            "biointerfaces",
            "materials",
            "synthetic",
        ],
        "license": "cc-by-4.0",
        "access_right": "open",
        "version": "1.0.0",
        "language": "eng",
        "related_identifiers": [
            {
                "identifier": "https://github.com/jigonzalez930209/eis-infer",
                "relation": "isSupplementTo",
                "resource_type": "software",
            }
        ],
        "notes": (
            "One complete-corpus record with seven sector archives. The earlier "
            "sector-level deposits are component records created during preparation; "
            "cite this record for the complete corpus."
        ),
        "files": [
            *(f"{sector}.tar.zst" for sector in SECTORS),
            "CHECKSUMS.txt",
            "LICENSE-NOTES.md",
            "manifest.json",
            "archives.json",
        ],
    }
    (CORPUS / "zenodo" / "complete.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False) + "\n"
    )
    STAGE.mkdir(parents=True, exist_ok=True)
    shutil.copy2(CORPUS / "zenodo" / "complete-readme.md", STAGE / "README.md")
    shutil.copy2(CORPUS / "LICENSE-NOTES.md", STAGE / "LICENSE-NOTES.md")
    shutil.copy2(CORPUS / "manifest.json", STAGE / "manifest.json")
    shutil.copy2(CORPUS / "archives.json", STAGE / "archives.json")
    files = [*(f"{sector}.tar.zst" for sector in SECTORS), "README.md", "LICENSE-NOTES.md", "manifest.json", "archives.json"]
    lines = []
    for name in files:
        path = (RELEASE / name) if name.endswith(".tar.zst") else (STAGE / name)
        if not path.is_file():
            raise SystemExit(f"missing {path}")
        lines.append(f"{sha256(path)}  {name}")
    (STAGE / "CHECKSUMS.txt").write_text("\n".join(lines) + "\n")
    print(json.dumps({"stage": str(STAGE), "files": files, "total_bytes": sum(((RELEASE / n) if n.endswith('.tar.zst') else (STAGE / n)).stat().st_size for n in files)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
