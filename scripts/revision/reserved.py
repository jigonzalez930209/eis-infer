#!/usr/bin/env python3
"""Reserved partition for the unsealed revision.

Picks measured spectra of the public corpus that no engine has seen: every
spectrum named in a test manifest, a development bank or a campaign is
excluded. The pick is a deterministic hash order with a fixed salt, so it does
not depend on the engine.

    python3 scripts/revision/reserved.py build --corpus <extracted corpus root>
    python3 scripts/revision/reserved.py check <dir with <bank>__<id>.csv files>

`build` writes paper/protocols/reserved/RESERVED.csv. `check` fails when a
campaign folder contains a reserved spectrum; run it before any engine run
during development.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "paper" / "protocols" / "reserved"
SALT = "eis-infer reserved partition 2026-11-19 plan b375b77"
PER_BANK = 40
MIN_POINTS = 10
SKIP_SECTORS = {"synthetic"}


def key(bank: str, ident: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", f"{bank}|{ident}".lower()).strip("_")


def walk(node, found: set[str]) -> None:
    if isinstance(node, dict):
        bank = node.get("bank")
        ident = node.get("spectrum_id") or node.get("id")
        if isinstance(bank, str) and isinstance(ident, str):
            found.add(key(bank, ident))
        for value in node.values():
            walk(value, found)
    elif isinstance(node, list):
        for value in node:
            walk(value, found)


def used() -> set[str]:
    found: set[str] = set()
    for path in (ROOT / "paper").rglob("*.json"):
        try:
            walk(json.loads(path.read_text(encoding="utf-8")), found)
        except (json.JSONDecodeError, UnicodeDecodeError):
            continue
    for bank_dir in (ROOT / "datasets" / "banks").iterdir():
        spectra = bank_dir / "spectra"
        if spectra.is_dir():
            for path in spectra.glob("*.csv"):
                found.add(key(bank_dir.name, path.stem))
    for path in (ROOT / "datasets" / "campaigns").glob("*/spectra/*.csv"):
        if "__" in path.stem:
            bank, ident = path.stem.split("__", 1)
            found.add(key(bank, ident))
    return found


def build(corpus: Path) -> int:
    seen = used()
    rows = []
    for bank_dir in sorted((corpus / "banks").glob("*/*")):
        sector, bank = bank_dir.parent.name, bank_dir.name
        if sector in SKIP_SECTORS or not (bank_dir / "spectra.csv").is_file():
            continue
        points: dict[str, list[str]] = defaultdict(list)
        with open(bank_dir / "spectra.csv", newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                points[row["id"]].append(f"{row['frequency_hz']},{row['z_re']},{row['z_im']}")
        free = [i for i, p in points.items() if len(p) >= MIN_POINTS and key(bank, i) not in seen]
        free.sort(key=lambda i: hashlib.sha256(f"{SALT}|{bank}|{i}".encode()).hexdigest())
        for ident in free[:PER_BANK]:
            digest = hashlib.sha256("\n".join(points[ident]).encode()).hexdigest()
            rows.append((sector, bank, ident, len(points[ident]), digest))
        print(f"{bank:28} spectra={len(points):6} unseen={len(free):6} reserved={min(len(free), PER_BANK)}")
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "RESERVED.csv", "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["sector", "bank", "spectrum_id", "points", "sha256"])
        writer.writerows(rows)
    print(f"reserved: {len(rows)} spectra from {len({r[1] for r in rows})} banks (excluded {len(seen)} seen keys)")
    return 0


def reserved_keys() -> set[str]:
    with open(OUT / "RESERVED.csv", newline="", encoding="utf-8") as handle:
        return {key(r["bank"], r["spectrum_id"]) for r in csv.DictReader(handle)}


def check(folder: Path) -> int:
    keys = reserved_keys()
    hits = [p.name for p in folder.rglob("*.csv") if "__" in p.stem and key(*p.stem.split("__", 1)) in keys]
    if hits:
        print(f"FAIL: {len(hits)} reserved spectra in {folder}: {hits[:5]}", file=sys.stderr)
        return 1
    print(f"PASS: no reserved spectrum in {folder}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    b = sub.add_parser("build")
    b.add_argument("--corpus", type=Path, required=True)
    c = sub.add_parser("check")
    c.add_argument("folder", type=Path)
    args = parser.parse_args()
    return build(args.corpus) if args.command == "build" else check(args.folder)


if __name__ == "__main__":
    raise SystemExit(main())
