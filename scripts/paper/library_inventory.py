#!/usr/bin/env python3
"""Inventory of the declared candidate library from stored runs.

Reads the candidate definitions of the seed-42 reports of stored runs (S3,
ST3 and test 7 by default) and splits the named library entries into those
proposed on every run and those proposed only on some, by the gate that
proposes them. Structural enumeration (`struct_*`), submodels and
neighbourhood circuits (named by their own code or by an edit in brackets)
are counted apart.

    python3 scripts/paper/library_inventory.py --runs ~/eis-dev-work/score/m9d/S3 \
        ~/eis-dev-work/score/sw4/ST3 ~/eis-dev-work/test7-open \
        --out paper/evidence/engine/library.json
"""

from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path


def reports(folder: Path) -> list[Path]:
    flat = list(folder.glob("*/report.json"))
    return flat if flat else [p for p in folder.rglob("seed-42/report.json")]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", nargs="+", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    files = [f for folder in args.runs for f in reports(folder.expanduser())]
    count: collections.Counter = collections.Counter()
    circuits: dict[str, set[str]] = {}
    for path in files:
        for entry in json.loads(path.read_text(encoding="utf-8"))["candidate"]["definitions"]:
            count[entry["name"]] += 1
            circuits.setdefault(entry["name"], set()).add(entry["circuit"])
    # Neighbourhood edits carry their edit in brackets (`zarc2_w[W1->Ws]`).
    named = {n for n in count if not (n.startswith(("struct_", "submodel")) or n in circuits[n] or "[" in n)}
    always = sorted((n for n in named if count[n] == len(files)), key=lambda n: min(circuits[n]))
    gated = sorted((n for n in named if count[n] < len(files)), key=lambda n: -count[n])
    payload = {"runs": len(files),
               "always": {n: sorted(circuits[n]) for n in always},
               "gated": {n: {"circuits": sorted(circuits[n]), "runs": count[n]} for n in gated},
               "structural_names": sorted(n for n in count if n.startswith("struct_")),
               "other_names": len([n for n in count if n not in named and not n.startswith("struct_")])}
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(f"{len(files)} runs: {len(always)} always proposed, {len(gated)} gated, "
          f"{len(payload['structural_names'])} structural families")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
