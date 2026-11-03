#!/usr/bin/env python3
"""Post-hoc AICc re-scoring of the harmonised track (Results 3.6).

The harmonised track ranks the shared candidate circuits of 147 `frozen500`
spectra by minimum relative RMSE. This script re-scores the same stored
EIS-Infer production reports, without refitting, and decomposes the gap
between the shared-candidate AICc rule and the production answer:

* ``rmse_shared``   minimum relative RMSE among the shared circuits (the
  registered harmonised rule; must reproduce the stored engine column);
* ``aicc_shared``   minimum AICc among the shared circuits;
* ``aicc_full``     minimum AICc over the full stored candidate pool;
* ``production``    the selected circuit (AICc plus the parsimony window).

``aicc_full - aicc_shared`` is the contribution of candidates outside the
shared set, and ``production - aicc_full`` the contribution of the parsimony
window. Truth is compared both as the exact expression (the harmonised rule)
and canonically (the native track).

Usage:
    python3 scripts/evaluation/harmonized_aicc.py --reports <frozen500 pipeline results> --write
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import reports  # noqa: E402
from evaluation.harmonized import SHARED  # noqa: E402

EVIDENCE = ROOT / "paper" / "evidence" / "harmonized_150"
RULES = ("rmse_shared", "aicc_shared", "aicc_full", "production")


def answers(report: dict) -> dict[str, str | None]:
    ranked = [
        row for row in report.get("ranked") or []
        if isinstance((row.get("statistics") or {}).get("aicc"), (int, float))
    ]
    shared = [row for row in ranked if row["circuit"] in SHARED]
    shared_rmse = [row for row in shared if isinstance(row.get("relative_rmse"), (int, float))]
    best = lambda rows, key: min(rows, key=key)["circuit"] if rows else None  # noqa: E731
    return {
        "rmse_shared": best(shared_rmse, lambda row: row["relative_rmse"]),
        "aicc_shared": best(shared, lambda row: row["statistics"]["aicc"]),
        "aicc_full": best(ranked, lambda row: row["statistics"]["aicc"]),
        "production": (report.get("decision") or {}).get("selected_circuit"),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reports", type=Path, required=True,
                        help="frozen500 pipeline results: <id>/final_report.json")
    parser.add_argument("--rows", type=Path, default=EVIDENCE / "results.csv",
                        help="the harmonised rows (id, truth, engine_best)")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    with args.rows.open(newline="") as handle:
        harmonised = list(csv.DictReader(handle))
    rows = []
    for item in harmonised:
        report = json.loads((args.reports / item["id"] / "final_report.json").read_text())
        picked = answers(report)
        truth = item["truth"]
        row = {"id": item["id"], "family": item["family"], "truth": truth}
        for rule in RULES:
            circuit = picked[rule]
            row[rule] = circuit
            row[f"{rule}_exact"] = circuit == truth
            row[f"{rule}_canonical"] = circuit is not None and reports.canonical(circuit) == reports.canonical(truth)
        row["stored_engine_best_reproduced"] = picked["rmse_shared"] == item["engine_best"]
        rows.append(row)

    n = len(rows)
    count = lambda key: sum(1 for row in rows if row[key])  # noqa: E731
    summary = {
        "spectra": n,
        "stored_engine_best_reproduced": count("stored_engine_best_reproduced"),
        "exact": {rule: count(f"{rule}_exact") for rule in RULES},
        "canonical": {rule: count(f"{rule}_canonical") for rule in RULES},
    }
    for scale in ("exact", "canonical"):
        values = summary[scale]
        summary[f"gap_{scale}"] = {
            "candidates_outside_shared": values["aicc_full"] - values["aicc_shared"],
            "parsimony_window": values["production"] - values["aicc_full"],
            "total": values["production"] - values["aicc_shared"],
        }
    summary["notes"] = (
        "Post-hoc re-scoring of the stored v0.2 production reports; no refit. "
        "The registered harmonised endpoint stays the minimum-RMSE rule."
    )
    print(json.dumps(summary, indent=2))
    if args.write:
        (EVIDENCE / "aicc_rescore.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        with (EVIDENCE / "aicc_rescore.csv").open("w", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(f"wrote {EVIDENCE.relative_to(ROOT)}/aicc_rescore.{{json,csv}}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
