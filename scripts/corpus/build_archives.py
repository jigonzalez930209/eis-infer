#!/usr/bin/env python3
"""Build the per-sector `.tar.zst` archives from the corpus checksum lists.

The archives are written outside the repository (default ``corpus-release/``)
because the raw corpus does not fit in the GitHub repository. Each archive has
a companion ``.sha256`` file; ``corpus/archives.json`` records the result.

Usage:
    python3 scripts/corpus/build_archives.py --sector all
    python3 scripts/corpus/build_archives.py --sector batteries
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "corpus"


def digest(path: Path) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            hasher.update(block)
    return hasher.hexdigest()


def paths_for_bank(bank: str) -> list[str]:
    path = CORPUS / "checksums" / f"{bank}.sha256"
    files = []
    for line in path.read_text().splitlines():
        if not line.strip():
            continue
        _, relative = line.split("  ", 1)
        files.append(relative)
    return files


def build(sector: str, output: Path, source: Path) -> dict:
    manifest = json.loads((CORPUS / "manifest.json").read_text())
    banks = manifest["sectors"][sector]["banks"]
    files = []
    for bank in banks:
        files.extend(paths_for_bank(bank))
    files = sorted(set(files))
    output.mkdir(parents=True, exist_ok=True)
    archive = output / f"{sector}.tar.zst"
    list_path = output / f".{sector}.files"
    list_path.write_text("\n".join(files) + "\n")
    subprocess.run(
        ["tar", "--zstd", "-cf", str(archive), "-C", str(source), "-T", str(list_path)],
        check=True,
    )
    list_path.unlink()
    checksum = digest(archive)
    (output / f"{sector}.sha256").write_text(f"{checksum}  {archive.name}\n")
    return {
        "sector": sector,
        "archive": archive.name,
        "bytes": archive.stat().st_size,
        "sha256": checksum,
        "files": len(files),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sector", default="all")
    parser.add_argument("--source", type=Path, default=Path("/home/alukard/github/eis-infer-rs-v0.2"))
    parser.add_argument("--output", type=Path, default=ROOT.parent / "eis-infer-paper-corpus-release")
    args = parser.parse_args()
    manifest = json.loads((CORPUS / "manifest.json").read_text())
    sectors = list(manifest["sectors"]) if args.sector == "all" else [args.sector]
    if any(sector not in manifest["sectors"] for sector in sectors):
        raise SystemExit(f"unknown sector: {args.sector}")
    results = []
    for sector in sectors:
        print(f"building {sector}...", flush=True)
        results.append(build(sector, args.output, args.source))
    payload = {"generated_at": manifest["generated_at"], "release_dir": "eis-infer-paper-corpus-release", "archives": results}
    (CORPUS / "archives.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
