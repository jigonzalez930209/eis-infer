#!/usr/bin/env python3
"""Which parameters leave a selected circuit undetermined.

For every seed-42 report in `ParametersNotIdentifiable` of the stored runs
(S3, ST3 and test 7), reads the parameters of the selected circuit that the
profile check did not determine and asks whether a constant-phase exponent
at 0.95 or above, the one whose upper profile point is clipped at the box
edge n = 1, is the only one, one of several, or absent.

    python3 scripts/paper/pni_causes.py --runs S3=~/eis-dev-work/score/m9d/S3 \
        ST3=~/eis-dev-work/score/sw4/ST3 T7=~/eis-dev-work/test7-open \
        --out paper/evidence/engine/pni-causes.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

NEAR_ONE = 0.95


def reports(folder: Path) -> list[Path]:
    flat = list(folder.glob("*/final_report.json"))
    return flat if flat else list(folder.rglob("seed-42/final_report.json"))


def cause(final: dict) -> str:
    selected = final["decision"].get("selected_circuit")
    fit = next((f for f in final["fits"] if f["circuit"] == selected), None)
    if fit is None:
        return "no_fit"
    undetermined = [p for p in fit["parameters"] if not p["identifiable"]]
    near_one = [p for p in undetermined if p["name"].endswith(".n") and p["value"] >= NEAR_ONE]
    if near_one and len(near_one) == len(undetermined):
        return "only_exponent_near_one"
    return "exponent_near_one_among_others" if near_one else "no_exponent_near_one"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", nargs="+", required=True, help="SET=DIR")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload: dict = {"near_one": NEAR_ONE, "sets": {}}
    totals = {"n": 0, "only_exponent_near_one": 0, "exponent_near_one_among_others": 0}
    for item in args.runs:
        name, folder = item.split("=", 1)
        counts: dict[str, int] = {}
        for path in reports(Path(folder).expanduser()):
            state = json.loads(path.with_name("report.json").read_text(encoding="utf-8"))["model_set_decision"]["state"]
            if state != "parameters_not_identifiable":
                continue
            found = cause(json.loads(path.read_text(encoding="utf-8")))
            counts[found] = counts.get(found, 0) + 1
        n = sum(counts.values())
        payload["sets"][name] = {"n": n, **counts}
        totals["n"] += n
        for key in ("only_exponent_near_one", "exponent_near_one_among_others"):
            totals[key] += counts.get(key, 0)
    for key in ("only_exponent_near_one", "exponent_near_one_among_others"):
        payload[key] = {"numerator": totals[key], "denominator": totals["n"], "rate": totals[key] / totals["n"]}
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
