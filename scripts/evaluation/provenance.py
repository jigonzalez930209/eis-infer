"""Provenance headers for every evaluation artefact.

The roadmap (A2) requires every generated CSV/JSON to say whether it was
obtained by reading reports, recomputing a stored metric, reranking
candidates or refitting models. This module is the single writer of that
header.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path


def _git(root: Path, *args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args],
            cwd=root,
            check=True,
            capture_output=True,
            text=True,
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def source_commit(root: Path) -> str:
    """Commit of the production engine that wrote the stored reports."""
    return _git(root, "rev-parse", "HEAD")


def evaluation_commit(root: Path) -> str:
    """Commit of the evaluation layer that produced an artefact."""
    return _git(root, "rev-parse", "HEAD")


def input_manifest_hash(paths: list[Path]) -> str:
    """SHA-256 over the sorted relative paths and file hashes of the inputs."""
    digest = hashlib.sha256()
    for path in sorted(paths):
        try:
            data = path.read_bytes()
        except OSError:
            continue
        digest.update(str(path).encode("utf-8"))
        digest.update(b"\0")
        digest.update(hashlib.sha256(data).digest())
    return digest.hexdigest()


def header(
    root: Path,
    *,
    inputs: list[Path],
    operation_type: str,
    refit: bool = False,
    rerank: bool = False,
    notes: str | None = None,
) -> dict:
    """Provenance block embedded in JSON and prepended to CSV."""
    block = {
        "source_commit": source_commit(root),
        "evaluation_commit": evaluation_commit(root),
        "input_manifest_hash": input_manifest_hash(inputs),
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "operation_type": operation_type,
        "refit": refit,
        "rerank": rerank,
        "evaluation_version": "1.0.0",
    }
    if notes:
        block["notes"] = notes
    return block


def write_json(path: Path, payload: dict, provenance: dict) -> None:
    """Writes JSON with the provenance block under ``_provenance``."""
    path.parent.mkdir(parents=True, exist_ok=True)
    document = {"_provenance": provenance, **payload}
    path.write_text(json.dumps(document, indent=2, sort_keys=False) + "\n")


def write_csv(path: Path, fieldnames: list[str], rows: list[dict], provenance: dict) -> None:
    """Writes CSV with a leading ``# provenance`` comment line.

    Consumers in this repository skip lines that start with ``#``; the
    comment keeps the artefact self-describing when it is opened by hand.
    """
    import csv

    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        handle.write("# provenance: " + json.dumps(provenance, sort_keys=True) + "\n")
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
