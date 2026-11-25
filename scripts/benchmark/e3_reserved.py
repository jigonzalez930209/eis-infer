#!/usr/bin/env python3
"""E3 on the reserved partition: the endpoints of `paper/protocols/reserved/EVALUATION.md`.

    python3 scripts/benchmark/e3_reserved.py --reserved <corpus_run out> --control <corpus_run out> [--json out.json]

R1 coverage (a selected circuit, not rejected), R2 selection states, R3 Lin-KK
`fail` and `DataInvalid`, R4 median run time; per run and for measured vs
model-generated banks, and the shift reserved minus control on the banks
present in both with Newcombe 95 % intervals.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
from pathlib import Path

RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
MODEL_GENERATED = {"batterydev-all", "batterydev-unlabeled", "batterydev500"}
Z = 1.959963984540054


def rows(folder: Path) -> list[dict]:
    out = []
    for path in sorted((folder / "rows").glob("*.csv")):
        with path.open(newline="", encoding="utf-8") as handle:
            out.extend(csv.DictReader(handle))
    return out


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    centre = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
    return centre - half, centre + half


def newcombe(k1: int, n1: int, k2: int, n2: int) -> tuple[float, float, float]:
    """Difference p1 - p2 of independent proportions and its 95 % interval (Newcombe 10)."""
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    d = p1 - p2
    return d, d - math.sqrt((p1 - l1) ** 2 + (u2 - p2) ** 2), d + math.sqrt((u1 - p1) ** 2 + (p2 - l2) ** 2)


ENDPOINTS = {
    "R1_coverage": lambda r: r["status"] not in ("Rejected", "") and bool(r["selected"]),
    "R2_selection_state": lambda r: r["state"] in RESOLVED,
    "R3_kk_fail": lambda r: r["kk_status"] == "fail",
    "R3_data_invalid": lambda r: r["state"] == "data_invalid",
}


def summarise(members: list[dict]) -> dict:
    out = {"n": len(members)}
    for name, test in ENDPOINTS.items():
        k = sum(bool(test(r)) for r in members)
        out[name] = {"k": k, "share": round(k / len(members), 4) if members else None}
    seconds = [float(r["seconds"]) for r in members if r.get("seconds")]
    out["R4_median_seconds"] = round(statistics.median(seconds), 2) if seconds else None
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--reserved", type=Path, required=True)
    parser.add_argument("--control", type=Path, required=True)
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()
    reserved, control = rows(args.reserved), rows(args.control)
    shared = {r["bank"] for r in reserved} & {r["bank"] for r in control}
    result = {}
    for label, pick in (("measured", lambda r: r["bank"] not in MODEL_GENERATED),
                        ("model_generated", lambda r: r["bank"] in MODEL_GENERATED)):
        res = [r for r in reserved if pick(r) and r["bank"] in shared]
        con = [r for r in control if pick(r) and r["bank"] in shared]
        entry = {"reserved": summarise(res), "control": summarise(con), "shift": {}}
        for name, test in ENDPOINTS.items():
            k1, k2 = sum(bool(test(r)) for r in res), sum(bool(test(r)) for r in con)
            if res and con:
                d, lo, hi = newcombe(k1, len(res), k2, len(con))
                entry["shift"][name] = {"difference": round(d, 4), "ci95": [round(lo, 4), round(hi, 4)]}
        result[label] = entry
    result["all_reserved"] = summarise(reserved)
    result["by_bank"] = {bank: {"reserved": summarise([r for r in reserved if r["bank"] == bank]),
                                "control": summarise([r for r in control if r["bank"] == bank])}
                         for bank in sorted(shared)}
    result["banks_reserved_only"] = sorted({r["bank"] for r in reserved} - shared)
    for label in ("measured", "model_generated"):
        e = result[label]
        print(f"{label}: reserved n={e['reserved']['n']} control n={e['control']['n']}")
        for name in ENDPOINTS:
            if name in e["shift"]:
                s = e["shift"][name]
                print(f"  {name:20s} reserved {e['reserved'][name]['share']:.3f}  control {e['control'][name]['share']:.3f}"
                      f"  shift {s['difference']:+.3f} [{s['ci95'][0]:+.3f}, {s['ci95'][1]:+.3f}]")
        print(f"  median seconds reserved {e['reserved']['R4_median_seconds']} control {e['control']['R4_median_seconds']}")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
