#!/usr/bin/env python3
"""AutoEIS on the 33 test-7 dummy-cell sweeps, scored against the built networks.

Post hoc: test 7 was opened before this run. AutoEIS 0.0.44 ran in the
documented configuration (`scripts/benchmark/e1_autoeis.py`, seed 42); the
engine column is the primary seed-42 run of the opened test (build
`1dda2ea`, whose reports the paper engine reproduces). Exact match and class
match follow `scripts/benchmark/e1_score.py`.

    python3 scripts/paper/e1_test7.py --e1 ~/eis-dev-work/e1b/test7 \
        --engine ~/eis-dev-work/test7-open --out paper/evidence/test-7/autoeis.json
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "benchmark"))
from e1_score import arc_class, canonical, engine_selected  # noqa: E402

RESULTS = ROOT / "paper/evidence/test-7/results.json"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--e1", type=Path, required=True)
    parser.add_argument("--engine", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    states = {row["id"]: row["state"] for row in json.loads(RESULTS.read_text(encoding="utf-8"))["rows"]}
    with (args.e1.expanduser() / "sample.csv").open(newline="", encoding="utf-8") as handle:
        sample = list(csv.DictReader(handle))
    rows = []
    for item in sample:
        result = json.loads((args.e1.expanduser() / "runs" / item["set"] / f"{item['id']}.json").read_text(encoding="utf-8"))
        engine, engine_seconds = engine_selected(args.engine.expanduser() / item["id"], "seed-42")
        truth, tool = item["truth"], result.get("selected")
        row = {"id": item["id"], "truth": truth, "autoeis": tool, "engine": engine,
               "engine_state": states.get(item["id"]),
               "autoeis_generated": result.get("generated"), "autoeis_plausible": result.get("plausible"),
               "truth_generated": any(canonical(c) == canonical(truth) for c in result.get("generated_circuits") or []),
               "autoeis_seconds": result.get("seconds"), "engine_seconds": engine_seconds}
        for name, chosen in (("autoeis", tool), ("engine", engine)):
            row[f"{name}_exact"] = bool(chosen) and canonical(chosen) == canonical(truth)
            row[f"{name}_class"] = bool(chosen) and arc_class(chosen) == arc_class(truth)
        rows.append(row)
    n = len(rows)

    def count(key: str) -> dict:
        k = sum(bool(row[key]) for row in rows)
        return {"numerator": k, "denominator": n, "rate": k / n}

    summary = {
        "n": n,
        "autoeis_answered": count("autoeis"), "autoeis_exact": count("autoeis_exact"),
        "autoeis_class": count("autoeis_class"), "engine_exact": count("engine_exact"),
        "engine_class": count("engine_class"), "truth_generated": count("truth_generated"),
        "autoeis_median_seconds": statistics.median(r["autoeis_seconds"] for r in rows),
        "autoeis_total_hours": sum(r["autoeis_seconds"] for r in rows) / 3600,
        "engine_median_seconds": statistics.median(r["engine_seconds"] for r in rows if r["engine_seconds"]),
    }
    args.out.write_text(json.dumps({"post_hoc": True, "autoeis": "0.0.44", "summary": summary, "rows": rows},
                                   indent=1) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
