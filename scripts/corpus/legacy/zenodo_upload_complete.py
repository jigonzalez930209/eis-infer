#!/usr/bin/env python3
"""Upload the single canonical complete-corpus record to Zenodo.

The record metadata and the combined ``CHECKSUMS.txt`` are built by
``scripts/corpus/build_complete_record.py``.  This script validates every file
against that checksum list, creates one deposition, uploads the seven sector
archives plus the metadata files, checks the size and MD5 returned by Zenodo,
and publishes the record.

Usage:
    python3 scripts/corpus/zenodo_upload_complete.py
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
from zenodo_upload import (  # noqa: E402
    API,
    ATTEMPTS,
    md5,
    request_with_retries,
    sha256,
    token_from_environment,
)

CORPUS = ROOT / "corpus"
RELEASE = ROOT.parent / "eis-infer-corpus-release"
STAGE = RELEASE / "complete"


def path_for(name: str) -> Path:
    return (RELEASE / name) if name.endswith(".tar.zst") else (STAGE / name)


def validate(files: list[str]) -> None:
    checksums = {}
    for line in (STAGE / "CHECKSUMS.txt").read_text().splitlines():
        if line.strip():
            digest, name = line.split("  ", 1)
            checksums[name] = digest
    for name in files:
        if name == "CHECKSUMS.txt":
            continue
        path = path_for(name)
        if not path.is_file():
            raise SystemExit(f"missing {path}")
        if name not in checksums:
            raise SystemExit(f"{name} is not in CHECKSUMS.txt")
        actual = sha256(path)
        if actual != checksums[name]:
            raise SystemExit(f"{name} hashes to {actual}, CHECKSUMS.txt says {checksums[name]}")


def upload_file(url: str, path: Path, headers: dict) -> dict:
    response = None
    last_error: Exception | None = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            with path.open("rb") as handle:
                response = requests.put(
                    url,
                    data=handle,
                    headers={**headers, "Content-Type": "application/octet-stream"},
                    timeout=3600,
                )
            if response.status_code < 500:
                break
            last_error = RuntimeError(f"HTTP {response.status_code}: {response.text[:300]}")
        except requests.RequestException as error:
            last_error = error
        if attempt < ATTEMPTS:
            time.sleep(5 * attempt)
    if response is None:
        raise SystemExit(f"upload of {path.name} failed: {last_error}")
    if response.status_code >= 400:
        raise SystemExit(f"Zenodo rejected {path.name}: {response.text}")
    uploaded = response.json()
    if uploaded.get("size") != path.stat().st_size:
        raise SystemExit(
            f"Zenodo stored {uploaded.get('size')} bytes for {path.name}, "
            f"expected {path.stat().st_size}"
        )
    local_md5 = md5(path)
    remote = uploaded.get("checksum", "").removeprefix("md5:")
    if remote and remote != local_md5:
        raise SystemExit(f"Zenodo checksum {remote} does not match local MD5 {local_md5}")
    return uploaded


def main() -> int:
    token = (token_from_environment() or "").strip()
    if not token:
        raise SystemExit("ZENODO_TOKEN or ~/.config/zenodo/token is required")
    metadata = json.loads((CORPUS / "zenodo" / "complete.json").read_text())
    files = metadata.pop("files")
    validate(files)
    headers = {"Authorization": f"Bearer {token}"}
    deposition = request_with_retries(
        "POST",
        f"{API}/deposit/depositions",
        json={},
        headers={**headers, "Content-Type": "application/json"},
        timeout=120,
    )
    if deposition.status_code >= 400:
        raise SystemExit(f"Zenodo rejected the deposition: {deposition.text}")
    record = deposition.json()
    record_id = record["id"]
    links = record["links"]
    metadata_response = request_with_retries(
        "PUT",
        links["self"],
        json={"metadata": metadata},
        headers=headers,
        timeout=120,
    )
    if metadata_response.status_code >= 400:
        raise SystemExit(f"Zenodo rejected the metadata: {metadata_response.text}")
    for name in files:
        path = path_for(name)
        print(f"uploading {name} ({path.stat().st_size / 1024**3:.2f} GB)...", flush=True)
        upload_file(f"{links['bucket']}/{name}", path, headers)
    publish_response = request_with_retries(
        "POST",
        links.get("publish", f"{API}/deposit/depositions/{record_id}/actions/publish"),
        headers=headers,
        timeout=300,
    )
    if publish_response.status_code >= 400:
        raise SystemExit(f"Zenodo could not publish the record: {publish_response.text}")
    record = publish_response.json()
    result = {
        "record_id": record_id,
        "conceptrecid": record.get("conceptrecid"),
        "doi": record.get("doi"),
        "doi_url": record.get("doi_url"),
        "html": record.get("links", {}).get("html"),
        "published": True,
        "files": len(files),
        "bytes": sum(path_for(name).stat().st_size for name in files),
    }
    (CORPUS / "zenodo" / "complete-deposit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
