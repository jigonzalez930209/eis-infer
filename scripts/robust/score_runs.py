#!/usr/bin/env python3
"""Scores a directory of `eis analyze` runs against the test-7 truth.

    python3 scripts/robust/score_runs.py --runs /tmp/test7-stdcal/runs \
        --bank datasets/banks/dummy-lab-test7 --out /tmp/score.json

The scorer uses the same class definition as the paper:
`physical_set.matches(selected, constructed, True, lossy=True)`.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import physical_set  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--bank", type=Path, default=ROOT / "datasets/banks/dummy-lab-test7")
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    truth = {row["id"]: row for row in csv.DictReader((args.bank / "truth.csv").open())}
    rows = []
    by_network: dict[str, list[dict]] = defaultdict(list)
    for identifier, record in truth.items():
        report = args.runs / identifier / "final_report.json"
        if not report.is_file():
            rows.append({"id": identifier, "status": "missing"})
            continue
        payload = json.loads(report.read_text())
        selected = payload.get("decision", {}).get("selected_circuit") or ""
        top5 = [entry.get("circuit", "") for entry in payload.get("ranked", [])[:5]]
        class_match = physical_set.matches(selected, record["expression"], True, lossy=True)
        canonical = physical_set.matches(selected, record["expression"], False)
        top5_match = any(
            physical_set.matches(candidate, record["expression"], True, lossy=True)
            for candidate in top5
        )
        row = {
            "id": identifier,
            "network": record["population"],
            "replicate": record["replicate"],
            "constructed": record["expression"],
            "selected": selected,
            "class_match": bool(class_match),
            "canonical": bool(canonical),
            "top5_match": bool(top5_match),
        }
        rows.append(row)
        by_network[record["population"]].append(row)
    total = {
        "n": len([row for row in rows if "class_match" in row]),
        "class_match": sum(row["class_match"] for row in rows if "class_match" in row),
        "canonical": sum(row["canonical"] for row in rows if "canonical" in row),
        "top5_match": sum(row["top5_match"] for row in rows if "top5_match" in row),
    }
    total["class_rate"] = total["class_match"] / total["n"] if total["n"] else None
    total["top5_rate"] = total["top5_match"] / total["n"] if total["n"] else None
    networks = {
        network: {
            "n": len(items),
            "class_match": sum(row["class_match"] for row in items),
            "top5_match": sum(row["top5_match"] for row in items),
        }
        for network, items in sorted(by_network.items())
    }
    payload = {"total": total, "networks": networks, "rows": rows}
    text = json.dumps(payload, indent=2) + "\n"
    if args.out:
        args.out.write_text(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
