#!/usr/bin/env python3
"""E1 scored on the reduced form of each selected circuit.

AutoEIS can return circuits with redundant structure, such as
`R1-p(R2,p(CPE3,R4))`, whose impedance is that of `R-p(R,CPE)`: two
resistors in parallel are one resistor, and a parallel group nested directly
in a parallel group is one group. The exact-topology score of the paper
counts such a circuit as a miss. This script reduces every selected circuit,
of both tools, before scoring:

* nested series in series and parallel in parallel are flattened;
* resistors, capacitors or inductors directly in series are merged, and so
  are resistors, capacitors or inductors directly in parallel;
* a group left with one member is replaced by it.

It then scores the reduced form three ways: exact topology, the same up to a
response-equivalent form (`physical_set.matches(..., True)`, the Foster and
Cauer two-arc forms), and the same with a constant-phase element read as a
capacitor in both
the selected and the generating circuit.

    python3 scripts/paper/e1_reduced.py --out paper/evidence/engine/e1_reduced.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from itertools import count
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))

import physical_set  # noqa: E402
import reports  # noqa: E402

MERGEABLE = {"R", "C", "L"}
FILES = {"documented": "e1_rows.json", "no_filter": "e1_rows_nofilter.json", "iters100": "e1_rows_iters100.json"}


def parse(text: str):
    text = text.strip()
    if reports.is_parallel_group(text):
        return ("p", [parse(part) for part in reports.split_top(text[2:-1], ",")])
    parts = reports.split_top(text, "-")
    if len(parts) > 1:
        return ("s", [parse(part) for part in parts])
    return ("e", re.sub(r"\d+$", "", text))


def reduce(node):
    if node[0] == "e":
        return node
    kind, children = node
    flat = []
    for child in (reduce(c) for c in children):
        flat.extend(child[1] if child[0] == kind else [child])
    merged, seen = [], set()
    for child in flat:
        if child[0] == "e" and child[1] in MERGEABLE:
            if child[1] in seen:
                continue
            seen.add(child[1])
        merged.append(child)
    return merged[0] if len(merged) == 1 else (kind, merged)


def render(node, counter) -> str:
    if node[0] == "e":
        return f"{node[1]}{next(counter)}"
    inner = [render(c, counter) for c in node[1]]
    return f"p({','.join(inner)})" if node[0] == "p" else "-".join(inner)


def reduced(expression: str | None) -> str | None:
    if not expression:
        return None
    return render(reduce(parse(expression)), count())


def score(selected: str | None, truth: str) -> dict:
    form = reduced(selected)
    return {
        "exact": bool(selected) and reports.canonical(selected) == reports.canonical(truth),
        "reduced_exact": bool(form) and reports.canonical(form) == reports.canonical(truth),
        "reduced_equivalent": bool(form) and physical_set.matches(form, truth, True),
        "reduced_cpe_as_c": bool(form) and physical_set.matches(physical_set.as_capacitors(form),
                                                                physical_set.as_capacitors(truth), True),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--evidence", type=Path, default=ROOT / "paper/evidence/engine")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload: dict = {"n": 0, "tools": {}, "changed": []}
    for config, name in FILES.items():
        rows = json.loads((args.evidence / name).read_text(encoding="utf-8"))
        payload["n"] = len(rows)
        tools = {f"autoeis_{config}": "autoeis"}
        if config == "documented":
            tools = {"engine": "engine", **tools}
        for label, field in tools.items():
            scores = [score(r[field], r["truth"]) for r in rows]
            payload["tools"][label] = {k: sum(s[k] for s in scores) for k in scores[0]}
            payload["changed"] += [{"tool": label, "id": r["id"], "truth": r["truth"], "selected": r[field],
                                    "reduced": reduced(r[field])}
                                   for r, s in zip(rows, scores) if s["reduced_equivalent"] and not s["exact"]]
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(payload["tools"], indent=1))
    for c in payload["changed"]:
        print(c["tool"], c["truth"], "<-", c["selected"], "->", c["reduced"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
