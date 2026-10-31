#!/usr/bin/env python3
"""Shared Zenodo helper functions.

Used by the normalized-corpus uploader. The legacy sector uploader lives in
``scripts/corpus/legacy/`` and is not part of the current pipeline.
"""

from __future__ import annotations

import hashlib
import os
import time
from pathlib import Path

import requests

API = "https://zenodo.org/api"
TOKEN_FILE = Path.home() / ".config" / "zenodo" / "token"
ATTEMPTS = 3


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
