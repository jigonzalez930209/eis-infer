#!/usr/bin/env python3
"""Upload one sector archive to Zenodo.

Requires ``ZENODO_TOKEN`` (or ``--token``) with deposit:write permission.
The metadata are read from ``corpus/zenodo/<sector>.json`` and the archive from
``corpus-release/`` (or ``--archive-dir``).

Usage:
    ZENODO_TOKEN=... python3 scripts/corpus/zenodo_upload.py --sector batteries
    ZENODO_TOKEN=... python3 scripts/corpus/zenodo_upload.py --sector all --publish
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "corpus"
API = "https://zenodo.org/api"


def upload(sector: str, archive_dir: Path, token: str, publish: bool) -> dict:
    metadata = json.loads((CORPUS / "zenodo" / f"{sector}.json").read_text())
    archive = archive_dir / f"{sector}.tar.zst"
    checksum = archive_dir / f"{sector}.sha256"
    if not archive.is_file():
        raise SystemExit(f"missing archive {archive}")
    headers = {"Authorization": f"Bearer {token}"}
    deposition = requests.post(
        f"{API}/deposit/depositions", json={}, headers=headers, timeout=120
    )
    deposition.raise_for_status()
    record = deposition.json()
    record_id = record["id"]
    links = record["links"]
    metadata_response = requests.put(
        links["self"],
        json={"metadata": metadata},
        headers=headers,
        timeout=120,
    )
    metadata_response.raise_for_status()
    for path in (archive, checksum):
        with path.open("rb") as handle:
            response = requests.put(
                f"{links['bucket']}/{path.name}",
                data=handle,
                headers=headers,
                timeout=3600,
            )
        response.raise_for_status()
    if publish:
        publish_response = requests.post(
            f"{API}/deposit/depositions/{record_id}/actions/publish",
            headers=headers,
            timeout=300,
        )
        publish_response.raise_for_status()
        record = publish_response.json()
    result = {
        "sector": sector,
        "record_id": record_id,
        "doi": record.get("doi"),
        "html": record.get("links", {}).get("html"),
        "published": publish,
    }
    (CORPUS / "zenodo" / f"{sector}-deposit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sector", default="all")
    parser.add_argument("--archive-dir", type=Path, default=ROOT.parent / "eis-infer-paper-corpus-release")
    parser.add_argument("--token", default=os.environ.get("ZENODO_TOKEN"))
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    if not args.token:
        print("ZENODO_TOKEN is not set; build the archives and upload them manually.", file=sys.stderr)
        return 2
    manifest = json.loads((CORPUS / "manifest.json").read_text())
    sectors = list(manifest["sectors"]) if args.sector == "all" else [args.sector]
    results = [upload(sector, args.archive_dir, args.token, args.publish) for sector in sectors]
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
