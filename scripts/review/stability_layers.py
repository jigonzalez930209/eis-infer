#!/usr/bin/env python3
"""Seed stability by layer, and the cause of each change of answer between seeds.

Reads stored single-seed reports (no refit) of the critical 100 x 20 campaign,
the 300 x 11 design campaign and, when present, the fixed-pool rerun
(`scripts/review/union_rerun.py`), and writes `paper/evidence/review/stability_layers.json`.

Layers, each "stable" when identical in every seed of a spectrum:
* the selected circuit (canonical topology);
* the raw Top-5 by rank: the canonical topology at rank k, k = 1..5;
* the raw Top-5 as a set;
* the support set: the canonical topologies within ΔAICc 8 (the confidence set).

Cause of a change of selected topology between two seeds a and b (both ways):
* `not_generated`: a's winner was never fitted in b;
* `not_certified`: it was fitted in b but not certified there (optimisation);
* `ranked_lower`: it was fitted and certified in b but b ranked another higher.

    EIS_MIRROR=<mirror> python3 scripts/review/stability_layers.py
"""

from __future__ import annotations

import collections
import itertools
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper" / "evidence" / "review" / "stability_layers.json"


def summary(report: dict) -> dict:
    ranking = report["ranking"]
    raw = [m["canonical"] for m in ranking["raw_top5"]["models"]]
    selected = report["decision"].get("selected_circuit")
    canon = {m["circuit"]: m.get("canonical") for m in ranking["raw_top5"]["models"]}
    for member in report["confidence_set"]["members"]:
        canon.setdefault(member["circuit"], member["canonical"])
    certified = {a["circuit"]: a.get("fit_certified", False) for a in report["fit"]["attempts"]}
    fitted = {m["circuit"] for m in report["fit"]["fitted"]}
    return {
        "selected": canon.get(selected, selected),
        "selected_circuit": selected,
        "raw": raw,
        "support": sorted({m["canonical"] for m in report["confidence_set"]["members"]}),
        "fitted": fitted,
        "certified": {c for c, ok in certified.items() if ok},
    }


def analyse(groups: dict[str, list[dict]]) -> dict:
    n = len(groups)
    stable = collections.Counter()
    causes = collections.Counter()
    for runs in groups.values():
        same = lambda key: len({json.dumps(key(r)) for r in runs}) == 1
        stable["selected"] += same(lambda r: r["selected"])
        stable["raw_top5_set"] += same(lambda r: sorted(r["raw"]))
        stable["support_set"] += same(lambda r: r["support"])
        for k in range(5):
            stable[f"raw_rank_{k + 1}"] += same(lambda r, k=k: r["raw"][k] if len(r["raw"]) > k else None)
        for a, b in itertools.permutations(runs, 2):
            if a["selected"] == b["selected"]:
                continue
            winner = a["selected_circuit"]
            if winner not in b["fitted"]:
                causes["not_generated"] += 1
            elif winner not in b["certified"]:
                causes["not_certified"] += 1
            else:
                causes["ranked_lower"] += 1
    total = sum(causes.values())
    return {
        "spectra": n,
        "stable": dict(stable),
        "ordered_pairs_with_a_change": total,
        "change_causes": dict(causes),
    }


def load(paths: dict[str, list[Path]]) -> dict[str, list[dict]]:
    return {name: [summary(json.loads(p.read_text())) for p in sorted(files)] for name, files in paths.items()}


def main() -> int:
    dev = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development"
    result = {}
    critical = dev / "stability_100x20_full"
    result["critical_100x20"] = analyse(load({d.name: list(d.glob("seed-*/report.json"))
                                              for d in critical.iterdir() if d.is_dir()}))
    design: dict[str, list[Path]] = collections.defaultdict(list)
    for path in (dev / "representative300" / "runs").glob("seed-*/*/report.json"):
        design[path.parent.name].append(path)
    result["design_300x11"] = analyse(load(design))
    union = dev / "stability_100x20_union"
    if union.is_dir():
        result["critical_100x20_fixed_union_pool"] = analyse(load({d.name: list(d.glob("seed-*/report.json"))
                                                                   for d in union.iterdir() if d.is_dir()}))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
