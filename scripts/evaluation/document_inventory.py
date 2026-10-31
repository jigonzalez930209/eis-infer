#!/usr/bin/env python3
"""Inventory the curated Markdown corpus and report exact duplicates.

The corpus is the same one used by ``consolidate_docs.py``: every tracked or
untracked curated document, excluding generated consolidations and artifact
trees. The inventory is reproducible and is checked in CI-style documentation
gates.

Run:
    python3 scripts/evaluation/document_inventory.py --write
    python3 scripts/evaluation/document_inventory.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation import consolidate_docs  # noqa: E402

OUT_CSV = ROOT / "audits" / "DOCUMENT_INVENTORY.csv"
OUT_DUPLICATES = ROOT / "audits" / "DOCUMENT_DUPLICATES.md"


def render() -> tuple[str, str]:
    """Return the CSV and duplicate report as text."""
    paths = consolidate_docs.collect_paths(
        "", set(consolidate_docs.EXCLUDED_DOCUMENTS), "all"
    )
    documents = [consolidate_docs.load_document(relative) for relative in paths]
    rows = [
        {
            "path": document.relative,
            "sha256": document.digest,
            "bytes": document.size,
            "lines": document.lines,
        }
        for document in documents
    ]
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=("path", "sha256", "bytes", "lines"),
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)

    grouped: dict[str, list[str]] = defaultdict(list)
    for row in rows:
        grouped[row["sha256"]].append(row["path"])
    duplicates = [
        (digest, sorted(paths))
        for digest, paths in grouped.items()
        if len(paths) > 1
    ]
    lines = [
        "# Exact duplicate documents",
        "",
        f"**Curated documents:** {len(rows)}  ",
        f"**Duplicate groups:** {len(duplicates)}",
        "",
        "A duplicate group is reported, not deleted automatically. The deletion",
        "log records why each group is retained.",
        "",
    ]
    if not duplicates:
        lines.append("No exact duplicates in the curated corpus.")
    for digest, paths in sorted(duplicates, key=lambda item: (-len(item[1]), item[1])):
        lines.append(f"## `{digest[:16]}…` ({len(paths)} files)")
        lines.append("")
        lines.extend(f"- `{path}`" for path in paths)
        lines.append("")
    return buffer.getvalue(), "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    csv_text, duplicate_text = render()
    if args.check:
        current_csv = OUT_CSV.read_text(encoding="utf-8") if OUT_CSV.is_file() else ""
        current_duplicates = (
            OUT_DUPLICATES.read_text(encoding="utf-8")
            if OUT_DUPLICATES.is_file()
            else ""
        )
        if current_csv != csv_text:
            print(f"stale inventory: {OUT_CSV}", file=sys.stderr)
            return 1
        if current_duplicates != duplicate_text:
            print(f"stale duplicate report: {OUT_DUPLICATES}", file=sys.stderr)
            return 1
        print(f"current: {OUT_CSV}")
        print(f"current: {OUT_DUPLICATES}")
        return 0
    if not args.write:
        print("use --write or --check", file=sys.stderr)
        return 2
    OUT_CSV.write_text(csv_text, encoding="utf-8")
    OUT_DUPLICATES.write_text(duplicate_text, encoding="utf-8")
    print(f"wrote {OUT_CSV}")
    print(f"wrote {OUT_DUPLICATES}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
