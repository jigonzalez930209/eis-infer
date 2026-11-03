#!/usr/bin/env python3
"""Multiseed decision states of the critical 100 x 20 campaign (Results 3.9).

`eis aggregate-top5` groups stored reports by the name of their parent
directory, while the campaign stores them as `<spectrum>/seed-XX/<report>`.
This script copies each report to `<work>/seed-XX/<spectrum>/<report>` so the
20 seeds of a spectrum form one group, runs the aggregator (offline, no refit)
and counts the decision states and the spectra that reach the last check
(`StableSelection`).

Usage:
    python3 scripts/evaluation/aggregate_decisions.py --campaign <stability_100x20_full> \
        --binary <eis> --report report_v2.json --work <scratch dir> --out <summary.json>
"""

from __future__ import annotations

import argparse
import collections
import json
import shutil
import subprocess
from pathlib import Path

def consensus(stability: dict) -> str:
    """Multiseed consensus axis, evaluated apart from the validity cascade."""
    modal = stability.get("modal_top1_frequency") or 0.0
    if modal < 0.5:
        return "no_consensus"
    if (modal >= 0.8 and (stability.get("modal_class_frequency") or 0.0) >= 0.8
            and (stability.get("mean_jaccard") or 0.0) >= 0.8):
        return "stable_selection"
    return "ambiguous_selection"


EARLIER = {"data_invalid", "train_subset_insufficient", "library_insufficient",
           "optimization_unresolved", "prediction_unstable",
           "parameters_not_identifiable", "topology_dependent"}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", type=Path, required=True)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--report", default="report.json")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    layout = args.work / "reports"
    if layout.exists():
        shutil.rmtree(layout)
    runs = 0
    for path in sorted(args.campaign.glob(f"*/seed-*/{args.report}")):
        target = layout / path.parent.name / path.parent.parent.name / args.report
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        runs += 1
    aggregated = args.work / "aggregate"
    subprocess.run([str(args.binary), "aggregate-top5", "--input", str(layout),
                    "--output", str(aggregated)], check=True)
    document = json.loads((aggregated / "top5_analysis.json").read_text())
    states = collections.Counter(item["model_set_decision"]["state"] for item in document["decisions"])
    validity = {item["spectrum_id"]: item["model_set_decision"]["state"] for item in document["decisions"]}
    axis = {spectrum["spectrum_id"]: consensus(spectrum["stability"]) for spectrum in document["spectra"]}
    crossed = collections.Counter(f"{validity[key]} / {axis[key]}" for key in axis)
    stability = [spectrum["stability"] for spectrum in document["spectra"]]
    summary = {
        "spectra": len(document["decisions"]),
        "runs": runs,
        "states": dict(states.most_common()),
        "reach_last_check": sum(count for state, count in states.items() if state not in EARLIER),
        "stable_selection": states.get("stable_selection", 0),
        "modal_top1_at_least_0_8": sum(1 for item in stability if (item.get("modal_top1_frequency") or 0) >= 0.8),
        "consensus_axis": dict(collections.Counter(axis.values()).most_common()),
        "consensus_rule": ("stable_selection: modal Top-1 frequency >= 0.80, modal structural class "
                           "frequency >= 0.80 and mean Top-5 Jaccard >= 0.80; no_consensus: modal "
                           "Top-1 frequency < 0.50; otherwise ambiguous_selection"),
        "validity_by_consensus": dict(sorted(crossed.items())),
        "unique_classes_in_aggregate": dict(sorted(collections.Counter(item["unique_classes"] for item in stability).items())),
        "notes": ("Offline aggregation of the stored reports with `eis aggregate-top5`; no refit. "
                  "`unique_classes` counts the structural classes of every model in the aggregated "
                  "Top-5, and StableSelection requires it to be 1."),
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
