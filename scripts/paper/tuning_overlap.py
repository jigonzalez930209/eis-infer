#!/usr/bin/env python3
"""Frozen-set endpoints with and without the spectra inspected during tuning.

The 172 development spectra used while the final engine was tuned
(``evidence/v0.3/real_truth.csv``) overlap the four frozen sets. This script
counts the overlap per set and recomputes coverage and the median held-out
relative RMSE of every set without those spectra, so the reported endpoints
can be read both ways. Writes ``paper/evidence/tuning_overlap.json``.

Usage:
    python3 scripts/paper/tuning_overlap.py
"""

from __future__ import annotations

import csv
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TUNING = ROOT / "evidence" / "v0.3" / "real_truth.csv"
SETS = {
    "first_confirmation": "first-confirmation",
    "set_a": "confirmation-set-a",
    "set_b": "confirmation-set-b",
    "set_c": "sealed-final-test",
}
OUT = ROOT / "paper" / "evidence" / "tuning_overlap.json"


def endpoints(rows: list[dict]) -> dict:
    answered = [row for row in rows if row["answered"] == "True"]
    rmse = [float(row["test_relative_rmse"]) for row in rows if row.get("test_relative_rmse")]
    return {
        "spectra": len(rows),
        "answered": len(answered),
        "coverage": len(answered) / len(rows),
        "median_test_relative_rmse": statistics.median(rmse) if rmse else None,
    }


def main() -> int:
    with TUNING.open(newline="") as handle:
        tuning = {row["id"] for row in csv.DictReader(handle)}
    result = {"tuning_spectra": len(tuning), "sets": {}}
    for key, folder in SETS.items():
        with (ROOT / "paper" / "evidence" / folder / "per_spectrum.csv").open(newline="") as handle:
            rows = list(csv.DictReader(handle))
        inspected = [row for row in rows if f"{row['bank']}__{row['spectrum_id']}" in tuning]
        clean = [row for row in rows if f"{row['bank']}__{row['spectrum_id']}" not in tuning]
        result["sets"][key] = {
            "overlap": len(inspected),
            "overlap_ids": sorted(f"{row['bank']}/{row['spectrum_id']}" for row in inspected),
            "all": endpoints(rows),
            "without_overlap": endpoints(clean),
        }
    result["overlap_total"] = sum(entry["overlap"] for entry in result["sets"].values())
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    for key, entry in result["sets"].items():
        a, c = entry["all"], entry["without_overlap"]
        print(f"{key:20} overlap {entry['overlap']:2}  all {a['answered']}/{a['spectra']} "
              f"rmse {a['median_test_relative_rmse']:.3e}  clean {c['answered']}/{c['spectra']} "
              f"rmse {c['median_test_relative_rmse']:.3e}")
    print("total overlap", result["overlap_total"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
