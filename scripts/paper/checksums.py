#!/usr/bin/env python3
"""Hash the paper artefacts and write the release checksum record.

Run:
    python3 scripts/paper/checksums.py --write
    python3 scripts/paper/checksums.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PAPER = ROOT / "paper"
OUT = PAPER / "CHECKSUMS.json"
REPRO = ROOT / "reproduction" / "CHECKSUMS.txt"
EXCLUDE = {OUT}
# Gitignored build outputs: the upload folder is rebuilt by `make submission`,
# and two of its files (the Word-converted PDF, Highlights.docx) are not byte-reproducible.
UPLOAD = PAPER / "submission" / "upload"
SUFFIXES = {".md", ".pdf", ".docx", ".json", ".svg", ".png", ".csv", ".txt", ".cff"}


def digest(path: Path) -> str:
    """SHA-256 of one file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect() -> dict[str, str]:
    """Every paper artefact except the checksum record itself."""
    files = {}
    for path in sorted(PAPER.rglob("*")):
        if not path.is_file() or path in EXCLUDE or "runs" in path.parts or UPLOAD in path.parents:  # gitignored
            continue
        if path.suffix.lower() not in SUFFIXES:
            continue
        files[path.relative_to(ROOT).as_posix()] = digest(path)
    return files


def render(files: dict[str, str]) -> str:
    """Deterministic JSON text."""
    payload = {
        "release": "public paper release",
        "files": files,
    }
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def repro_text() -> str:
    """Checksums of the paper record and the capsule inputs."""
    files = [
        "paper/CHECKSUMS.json",
        "paper/MANUSCRIPT.pdf",
        "paper/SUPPLEMENT.pdf",
        "paper/results_registry.json",
        "reproduction/README.md",
        "reproduction/data/spectrum-01.csv",
        "reproduction/data/spectrum-02.csv",
        "reproduction/data/spectrum-03.csv",
    ]
    lines = ["# Reproduction checksums", ""]
    for relative in files:
        path = ROOT / relative
        if path.is_file():
            lines.append(f"{digest(path)}  {relative}")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    text = render(collect())
    if args.check:
        if not OUT.is_file():
            print(f"missing {OUT}", file=sys.stderr)
            return 1
        if OUT.read_text(encoding="utf-8") != text:
            print(f"stale checksums: {OUT}", file=sys.stderr)
            return 1
        if not REPRO.is_file() or REPRO.read_text(encoding="utf-8") != repro_text():
            print(f"stale checksums: {REPRO}", file=sys.stderr)
            return 1
        print(f"current: {OUT}")
        print(f"current: {REPRO}")
        return 0
    if not args.write:
        print("use --write or --check", file=sys.stderr)
        return 2
    OUT.write_text(text, encoding="utf-8")
    REPRO.write_text(repro_text(), encoding="utf-8")
    print(f"wrote {OUT} ({len(json.loads(text)['files'])} files)")
    print(f"wrote {REPRO}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
