#!/usr/bin/env python3
"""Upload one sector archive to Zenodo.

The token is read from ``ZENODO_TOKEN`` or, when that is unset, from
``~/.config/zenodo/token`` (mode 600 recommended).  The metadata are read from
``corpus/zenodo/<sector>.json`` and the archive from ``corpus-release/`` (or
``--archive-dir``).  Before uploading, the archive is checked against
``corpus/archives.json`` and its ``.sha256`` companion; after uploading, the
size and MD5 returned by Zenodo are checked.

Scopes required by the token: ``deposit:write`` and ``deposit:actions``.

Usage:
    python3 scripts/corpus/zenodo_upload.py --sector batteries
    python3 scripts/corpus/zenodo_upload.py --sector all --publish
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "corpus"
API = "https://zenodo.org/api"
TOKEN_FILE = Path.home() / ".config" / "zenodo" / "token"
ATTEMPTS = 3
# Fields that describe the local deposit but are not part of the Zenodo
# metadata schema.  Sending them makes Zenodo reject the request.
LOCAL_FIELDS = {"files"}


def token_from_environment() -> str | None:
    token = os.environ.get("ZENODO_TOKEN")
    if token:
        return token.strip()
    if TOKEN_FILE.is_file():
        return TOKEN_FILE.read_text().strip()
    return None


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def md5(path: Path) -> str:
    digest = hashlib.md5()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def expected_archive(sector: str) -> dict:
    manifest = json.loads((CORPUS / "archives.json").read_text())
    for item in manifest["archives"]:
        if item["sector"] == sector:
            return item
    raise SystemExit(f"no archive recorded for sector {sector}")


def validate_archive(archive: Path, checksum_file: Path, expected: dict) -> None:
    if not archive.is_file():
        raise SystemExit(f"missing archive {archive}")
    if not checksum_file.is_file():
        raise SystemExit(f"missing checksum {checksum_file}")
    recorded = checksum_file.read_text().split()[0]
    if recorded != expected["sha256"]:
        raise SystemExit(
            f"{checksum_file} records {recorded}, archives.json records "
            f"{expected['sha256']}; rebuild the archive before uploading"
        )
    actual = sha256(archive)
    if actual != expected["sha256"]:
        raise SystemExit(
            f"{archive} hashes to {actual}, expected {expected['sha256']}; "
            "rebuild the archive before uploading"
        )


def request_with_retries(
    method: str, url: str, *, timeout: int = 3600, **kwargs
) -> requests.Response:
    last_error: Exception | None = None
    for attempt in range(1, ATTEMPTS + 1):
        try:
            response = requests.request(method, url, timeout=timeout, **kwargs)
            if response.status_code < 500:
                return response
            last_error = RuntimeError(f"HTTP {response.status_code}: {response.text[:300]}")
        except requests.RequestException as error:
            last_error = error
        if attempt < ATTEMPTS:
            time.sleep(5 * attempt)
    raise SystemExit(f"{method} {url} failed after {ATTEMPTS} attempts: {last_error}")


def upload(sector: str, archive_dir: Path, token: str, publish: bool) -> dict:
    metadata = json.loads((CORPUS / "zenodo" / f"{sector}.json").read_text())
    metadata = {key: value for key, value in metadata.items() if key not in LOCAL_FIELDS}
    archive = archive_dir / f"{sector}.tar.zst"
    checksum_file = archive_dir / f"{sector}.sha256"
    expected = expected_archive(sector)
    if archive.stat().st_size != expected["bytes"]:
        raise SystemExit(
            f"{archive} is {archive.stat().st_size} bytes, archives.json records "
            f"{expected['bytes']}; rebuild the archive before uploading"
        )
    validate_archive(archive, checksum_file, expected)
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
    local_md5 = md5(archive)
    for path in (archive, checksum_file):
        response = None
        last_error: Exception | None = None
        for attempt in range(1, ATTEMPTS + 1):
            try:
                with path.open("rb") as handle:
                    response = requests.put(
                        f"{links['bucket']}/{path.name}",
                        data=handle,
                        headers={**headers, "Content-Type": "application/octet-stream"},
                        timeout=3600,
                    )
                if response.status_code < 500:
                    break
                last_error = RuntimeError(
                    f"HTTP {response.status_code}: {response.text[:300]}"
                )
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
        if path == archive:
            remote = uploaded.get("checksum", "").removeprefix("md5:")
            if remote and remote != local_md5:
                raise SystemExit(
                    f"Zenodo checksum {remote} does not match local MD5 {local_md5}"
                )
    if publish:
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
        "sector": sector,
        "record_id": record_id,
        "conceptrecid": record.get("conceptrecid"),
        "doi": record.get("doi"),
        "doi_url": record.get("doi_url"),
        "html": record.get("links", {}).get("html"),
        "published": publish,
        "archive_sha256": expected["sha256"],
        "archive_bytes": expected["bytes"],
    }
    (CORPUS / "zenodo" / f"{sector}-deposit.json").write_text(
        json.dumps(result, indent=2) + "\n"
    )
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sector", default="all")
    parser.add_argument(
        "--archive-dir",
        type=Path,
        default=ROOT.parent / "eis-infer-paper-corpus-release",
    )
    parser.add_argument("--token", default=None)
    parser.add_argument("--publish", action="store_true")
    args = parser.parse_args()
    token = (args.token or token_from_environment() or "").strip()
    if not token:
        print(
            "ZENODO_TOKEN is not set and ~/.config/zenodo/token is missing.\n"
            "Create the file with:\n"
            "  mkdir -p ~/.config/zenodo\n"
            "  printf '%s' 'YOUR_TOKEN' > ~/.config/zenodo/token\n"
            "  chmod 600 ~/.config/zenodo/token",
            file=sys.stderr,
        )
        return 2
    manifest = json.loads((CORPUS / "manifest.json").read_text())
    sectors = list(manifest["sectors"]) if args.sector == "all" else [args.sector]
    if any(sector not in manifest["sectors"] for sector in sectors):
        raise SystemExit(f"unknown sector: {args.sector}")
    results = []
    for sector in sectors:
        print(f"uploading {sector}...", flush=True)
        results.append(upload(sector, args.archive_dir, token, args.publish))
        print(json.dumps(results[-1], indent=2), flush=True)
    print(json.dumps(results, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
