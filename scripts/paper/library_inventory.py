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
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "crates/eis-pipeline/src/candidates.rs"
# Entries proposed only under the `ideal_variants` option (on by default):
# the ideal-capacitor forms of shapes whose CPE form is in another tier.
IDEAL = {"rc2_parallel", "rc_blocking", "rc_inductive", "rc2"}
# The gate of each conditionally proposed family, as `generate_candidates` reads it.
GATES = {
    "parallel": "parallel-first shape",
    "inductive": "inductive high-frequency end (DRT)",
    "adsorption": "inductive low-frequency end",
    "lc_resonant": "resonance or inductive low-frequency end",
    "denso_inductive": "inductive high-frequency end (DRT)",
}


def tiers() -> dict[str, str]:
    """Tier of every named entry, read from the candidate generator."""
    text = SOURCE.read_text(encoding="utf-8")
    found: dict[str, str] = {}
    for name, tier in re.findall(r'\(\s*"(\w+)"\.to_string\(\),\s*"[^"]+"\.to_string\(\),\s*"(\w+)"\.to_string\(\)', text):
        found[name] = tier
    # Entries pushed from arrays of (name, code) pairs are literature-tagged.
    for name in re.findall(r'\(\s*"(\w+)",\s*"[^"]+",?\s*\)', text):
        found.setdefault(name, "literature")
    block = re.search(r"const DIFFUSION_TIER[^=]*=\s*\[(.*?)\];", text, re.S).group(1)
    for name in re.findall(r'\(\s*"(\w+)",', block):
        found[name] = "diffusion"
    for name in IDEAL:
        found[name] = "ideal capacitor"
    return found


def gate(name: str) -> str:
    for key, text in GATES.items():
        if key in name:
            return text
    return "evidence-gated"


def reports(folder: Path) -> list[Path]:
    flat = list(folder.glob("*/report.json"))
    return flat if flat else [p for p in folder.rglob("seed-42/report.json")]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", nargs="+", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    files = [f for folder in args.runs for f in reports(folder.expanduser())]
    names: collections.Counter = collections.Counter()
    circuits: dict[str, set[str]] = {}
    pools = []
    for path in files:
        definitions = json.loads(path.read_text(encoding="utf-8"))["candidate"]["definitions"]
        pools.append({entry["circuit"] for entry in definitions})
        for entry in definitions:
            names[entry["name"]] += 1
            circuits.setdefault(entry["name"], set()).add(entry["circuit"])
    # Neighbourhood edits carry their edit in brackets (`zarc2_w[W1->Ws]`).
    named = {n for n in names if not (n.startswith(("struct_", "submodel")) or n in circuits[n] or "[" in n)}
    # A pool keeps one name per circuit, so a library circuit that the
    # structural enumeration also produced is listed under the structural
    # name: count each library entry by its circuit, not by its name.
    count = {n: sum(bool(circuits[n] & pool) for pool in pools) for n in named}
    always = sorted((n for n in named if count[n] == len(files)), key=lambda n: min(circuits[n]))
    gated = sorted((n for n in named if count[n] < len(files)), key=lambda n: -count[n])
    tier = tiers()
    payload = {"runs": len(files),
               "tiers": {n: tier.get(n, "unknown") for n in sorted(named)},
               "gates": {n: gate(n) for n in gated},
               "always": {n: sorted(circuits[n]) for n in always},
               "gated": {n: {"circuits": sorted(circuits[n]), "runs": count[n]} for n in gated},
               "structural_names": sorted(n for n in names if n.startswith("struct_")),
               "other_names": len([n for n in names if n not in named and not n.startswith("struct_")])}
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(f"{len(files)} runs: {len(always)} always proposed, {len(gated)} gated, "
          f"{len(payload['structural_names'])} structural families")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
