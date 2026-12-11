#!/usr/bin/env python3
"""Selected circuits whose constant-phase exponent leaves the physical range.

A constant-phase exponent n is physical in [0, 1]. The engine's box is
[0.4, 1], but a widened box (Section S3 of the supplement) lets a fitted
exponent exceed 1. Such a fit is certified by the engine (no parameter at a
bound) but is not a physical constant-phase element. For every stored report
this counts the selected circuits with an exponent above 1 and, among them,
those that ended in a commitment (stable or ambiguous selection), i.e. the
cases a reader would act on.

    python3 scripts/paper/cpe_exponent_audit.py \
        --runs S3=~/eis-dev-work/score/sw4/S3 ST3=~/eis-dev-work/score/sw4/ST3 \
               M3=~/eis-dev-work/score/sw4/M3 U3=~/eis-dev-work/score/sw4/U3 \
               M9A=~/eis-dev-work/m9/runs-1dda2ea M9B=~/eis-dev-work/m9/runs-b-1dda2ea \
               T7=~/eis-dev-work/test7-open \
        --out paper/evidence/engine/cpe-exponent.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

COMMITMENTS = {"stable_selection", "ambiguous_selection"}
LIMIT = 1.0 + 1e-9


def reports(folder: Path) -> list[Path]:
    """Seed-42 reports when the set was run with several seeds, else every report."""
    seeded = list(folder.rglob("seed-42/report.json"))
    return seeded if seeded else list(folder.rglob("report.json"))


def audit(path: Path) -> dict | None:
    final_path = path.with_name("final_report.json")
    if not final_path.exists():
        return None
    final = json.loads(final_path.read_text(encoding="utf-8"))
    state = json.loads(path.read_text(encoding="utf-8"))["model_set_decision"]["state"]
    selected = final["decision"].get("selected_circuit")
    fit = next((f for f in final.get("fits", []) if f["circuit"] == selected), None)
    if fit is None:
        return {"state": state, "selected": selected, "max_n": None}
    exponents = [p["value"] for p in fit["parameters"] if p["name"].endswith(".n")]
    return {"state": state, "selected": selected, "max_n": max(exponents) if exponents else None}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", nargs="+", required=True, help="SET=DIR")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload: dict = {"limit": 1.0, "sets": {}}
    total = {"reports": 0, "with_cpe": 0, "above_one": 0, "above_one_committed": 0}
    for item in args.runs:
        name, folder = item.split("=", 1)
        rows = [r for r in (audit(p) for p in reports(Path(folder).expanduser())) if r is not None]
        with_cpe = [r for r in rows if r["max_n"] is not None]
        above = [r for r in with_cpe if r["max_n"] > LIMIT]
        committed = [r for r in above if r["state"] in COMMITMENTS]
        entry = {
            "reports": len(rows),
            "with_cpe": len(with_cpe),
            "above_one": len(above),
            "above_one_committed": len(committed),
            "max_n": max((r["max_n"] for r in with_cpe), default=None),
            "committed_cases": [{"selected": r["selected"], "n": r["max_n"], "state": r["state"]} for r in committed],
        }
        payload["sets"][name] = entry
        for key in total:
            total[key] += entry[key]
    payload["total"] = total
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: {kk: v[kk] for kk in ("reports", "with_cpe", "above_one", "above_one_committed", "max_n")} for k, v in payload["sets"].items()}, indent=1))
    print(json.dumps(total))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
