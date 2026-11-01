#!/usr/bin/env python3
"""Class-level agreement recomputed from the committed per-run rows.

Two published counts used a class that was not nested in the canonical
topology:

* seed stability (``paper/evidence/robustness/seeds/results.jsonl``): the
  engine class token was compared as emitted, so the additive series resistance
  made two canonically equal circuits differ;
* DRT ablation (``paper/evidence/drt_ablation_frozen500_300/results.csv``): the
  ``selected_class`` column holds the circuit expression, so "same class" was
  the same as "same selection".

This script recomputes both with the alias-normalised class token
(``reports.class_key``) and the order-invariant structural class
(``reports.structural_class``), and writes one JSON per source.

    python3 scripts/reproduce/class_agreement.py
"""

from __future__ import annotations

import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from scripts.evaluation import reports  # noqa: E402

SEEDS = ROOT / "paper" / "evidence" / "robustness" / "seeds"
ABLATION = ROOT / "paper" / "evidence" / "drt_ablation_frozen500_300"


def seed_stability() -> dict:
    groups = defaultdict(list)
    for line in (SEEDS / "results.jsonl").read_text().splitlines():
        row = json.loads(line)
        if row["status"] == "ok" and not row.get("abstain", False):
            groups[(row["bank"], row["spectrum_id"])].append(row)
    count = Counter()
    for runs in groups.values():
        circuits = [run["selected_circuit"] or "" for run in runs]
        count["spectra"] += 1
        count["exact"] += len(set(circuits)) == 1
        count["canonical"] += len({reports.canonical(c) for c in circuits}) == 1
        count["class_token_as_emitted"] += len({run["class"] or "" for run in runs}) == 1
        count["class_token_normalised"] += len({reports.class_key(run["class"]) for run in runs}) == 1
        count["structural_class"] += len({reports.structural_class(c) for c in circuits}) == 1
    return dict(count) | {"runs_per_spectrum": 11}


def drt_ablation() -> dict:
    per = defaultdict(dict)
    with (ABLATION / "results.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["status"] == "ok":
                per[row["spectrum_id"]][row["arm"]] = row
    count = Counter()
    for arms in per.values():
        if "default" not in arms or "no-drt" not in arms:
            continue
        a, b = arms["default"], arms["no-drt"]
        count["runs"] += 1
        count["same_selected"] += a["selected_circuit"] == b["selected_circuit"]
        count["same_canonical"] += reports.canonical(a["selected_circuit"]) == reports.canonical(b["selected_circuit"])
        count["same_structural_class"] += reports.structural_class(a["selected_circuit"]) == reports.structural_class(b["selected_circuit"])
    return dict(count)


def main() -> int:
    seeds, ablation = seed_stability(), drt_ablation()
    (SEEDS / "class_stability.json").write_text(json.dumps(seeds, indent=2) + "\n")
    (ABLATION / "class_agreement.json").write_text(json.dumps(ablation, indent=2) + "\n")
    print(json.dumps({"seeds": seeds, "drt_ablation": ablation}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
