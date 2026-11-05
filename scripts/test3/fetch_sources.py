#!/usr/bin/env python3
"""Download the new measured sources of sealed test 3 into `data/real/<slug>/`.

Every source is a public record of a group and an instrument that no bank of
the corpus uses. Each download is checked against the checksum the
repository publishes (Zenodo md5) when one exists, and its SHA-256 is written
to `data/real/<slug>/manifest.json`, the same contract as the corpus
downloader (`scripts/adapters/common.py::source_hashes`).

Sources (all CC BY 4.0):

* `soec-graz-stack` - Mendeley Data 10.17632/n78tkm784n.1 (Königshofer et al.,
  Graz; one cell of a ten-layer SOEC stack under 100 operating conditions).
* `pouch-wind-64ah` - Zenodo 10.5281/zenodo.17746533 (J. Wind et al.; 64 Ah
  NMC/graphite pouch cell, EIS at 0-45 degC).
* `metsupercap-edlc` - the MetSuperCap Zenodo records (INRIM and WE; EDLC
  supercapacitors of several sizes, temperatures and ageing stages). The file
  list is frozen in `paper/protocols/test-3/sources/metsupercap_files.json`.
* `perovskite-urjc` - Zenodo 10.5281/zenodo.17358727 (Balaguera et al.;
  perovskite solar cell impedance in the dark at six biases).

Nothing here runs the engine. Run from the repository root:

    python3 scripts/test3/fetch_sources.py
"""

from __future__ import annotations

import hashlib
import http.client
import json
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "real"
METSUPERCAP_LIST = ROOT / "paper" / "protocols" / "test-3" / "sources" / "metsupercap_files.json"

MENDELEY = "https://data.mendeley.com/public-files/datasets/n78tkm784n/files"
SOURCES: dict[str, dict] = {
    "soec-graz-stack": {
        "notes": "Mendeley Data 10.17632/n78tkm784n.1, CC BY 4.0",
        "files": [
            ("Impedance_data.csv", f"{MENDELEY}/5ced6225-4089-4fad-856e-735794d095db/file_downloaded", None),
            ("Operating_conditions.csv", f"{MENDELEY}/9457b2d0-99d2-44ec-b4d0-a8d26d184d9d/file_downloaded", None),
        ],
    },
    "pouch-wind-64ah": {
        "notes": "Zenodo 10.5281/zenodo.17746533, CC BY 4.0",
        "files": [("EIS.zip", "https://zenodo.org/records/17746533/files/EIS.zip?download=1", None)],
    },
    "perovskite-urjc": {
        "notes": "Zenodo 10.5281/zenodo.17358727, CC BY 4.0",
        "files": [("Dataset.zip", "https://zenodo.org/records/17358727/files/Dataset.zip?download=1", None)],
    },
}


def metsupercap_files() -> list[tuple[str, str, str]]:
    listing = json.loads(METSUPERCAP_LIST.read_text(encoding="utf-8"))
    return [
        (f"{item['record']}/{item['key']}",
         f"https://zenodo.org/records/{item['record']}/files/{urllib.parse.quote(item['key'])}?download=1",
         item["checksum"])
        for item in listing["files"]
    ]


def download(url: str) -> bytes:
    for attempt in range(4):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "eis-infer-fetch/1.0"})
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except (OSError, http.client.IncompleteRead):
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))
    raise AssertionError("unreachable")


def fetch(slug: str, files: list[tuple[str, str, str | None]], notes: str) -> None:
    target = DATA / slug
    manifest_path = target / "manifest.json"
    if manifest_path.exists():
        print(f"{slug}: already fetched ({manifest_path})")
        return
    entries = []
    for name, url, checksum in files:
        payload = download(url)
        if checksum is not None:
            algorithm, expected = checksum.split(":", 1)
            actual = hashlib.new(algorithm, payload).hexdigest()
            if actual != expected:
                raise SystemExit(f"{slug}/{name}: {algorithm} {actual} != published {expected}")
        path = target / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        entry = {"name": name, "size": len(payload), "sha256": hashlib.sha256(payload).hexdigest()}
        if checksum is not None:
            entry["expected_checksum"] = checksum
        entries.append(entry)
    manifest = {
        "slug": slug,
        "kind": "direct",
        "notes": notes,
        "fetched_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "files": entries,
    }
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"{slug}: {len(entries)} files")


def main() -> int:
    for slug, source in SOURCES.items():
        fetch(slug, source["files"], source["notes"])
    fetch("metsupercap-edlc", metsupercap_files(),
          "MetSuperCap Zenodo records (INRIM, WE), CC BY 4.0; list frozen in "
          "paper/protocols/test-3/sources/metsupercap_files.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
