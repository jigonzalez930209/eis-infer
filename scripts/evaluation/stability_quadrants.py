#!/usr/bin/env python3
"""E3 — topology vs parameter stability quadrants.

Reads the seed screen (100 spectra x 11 seeds) and classifies each spectrum
into one of four quadrants:

- topology stable / parameters stable;
- topology stable / parameters unstable;
- topology unstable / parameters stable;
- topology unstable / parameters unstable.

Topology stability means the same selected circuit on every seed run.
Parameter stability is the median coefficient of variation within the
majority circuit's runs, at the 0.5 relative-error threshold used by the
local identifiability warning. The two axes are reported separately because
they answer different questions.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation" / "robustness" / "seeds"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    path = OUT / "results.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines() if line.strip()]
    grouped = defaultdict(list)
    for row in rows:
        if row.get("status") == "ok":
            grouped[(row["bank"], row["spectrum_id"])].append(row)
    details = []
    for key, runs in grouped.items():
        circuits = [run.get("selected_circuit") or "" for run in runs]
        majority, count = Counter(circuits).most_common(1)[0]
        topo_stable = count == len(circuits)
        majority_runs = [run for run in runs if (run.get("selected_circuit") or "") == majority]
        cvs = []
        if len(majority_runs) >= 2:
            for index in range(len(majority_runs[0].get("parameters") or [])):
                values = [
                    run["parameters"][index]
                    for run in majority_runs
                    if len(run.get("parameters") or []) > index
                ]
                if len(values) < 2:
                    continue
                mean = statistics.fmean(values)
                if abs(mean) > 1e-12:
                    cvs.append(statistics.pstdev(values) / abs(mean))
        parameter_cv = statistics.median(cvs) if cvs else None
        param_stable = parameter_cv is not None and parameter_cv <= 0.5
        if topo_stable and param_stable:
            quadrant = "stable/stable"
        elif topo_stable and not param_stable:
            quadrant = "stable/unstable"
        elif not topo_stable and param_stable:
            quadrant = "unstable/stable"
        else:
            quadrant = "unstable/unstable"
        details.append(
            {
                "bank": key[0],
                "spectrum_id": key[1],
                "category": runs[0].get("category"),
                "topology_stable": topo_stable,
                "parameter_cv_median": parameter_cv,
                "parameter_stable": param_stable,
                "quadrant": quadrant,
                "majority_fraction": count / len(circuits),
            }
        )
    overall = Counter(row["quadrant"] for row in details)
    by_category = defaultdict(Counter)
    for row in details:
        by_category[row["category"]][row["quadrant"]] += 1
    summary = {
        "spectra": len(details),
        "overall": dict(overall),
        "by_category": {name: dict(counter) for name, counter in sorted(by_category.items())},
        "criteria": {
            "topology_stable": "same selected circuit on all seed runs",
            "parameter_stable": "median coefficient of variation within the majority circuit <= 0.5",
        },
        "details": details,
    }
    if args.write:
        (OUT / "quadrants.json").write_text(json.dumps(summary, indent=2) + "\n")
        lines = [
            "# E3 — topology vs parameter stability",
            "",
            "100 spectra × 11 seeds. Topology stable = same selected circuit on",
            "all runs. Parameters stable = median coefficient of variation within",
            "the majority circuit ≤ 0.5.",
            "",
            "| quadrant | spectra |",
            "| --- | ---: |",
        ]
        for quadrant in ("stable/stable", "stable/unstable", "unstable/stable", "unstable/unstable"):
            lines.append(f"| {quadrant} | {overall.get(quadrant, 0)} |")
        lines += ["", "| category | stable/stable | stable/unstable | unstable/stable | unstable/unstable |", "| --- | ---: | ---: | ---: | ---: |"]
        for name, counter in sorted(by_category.items()):
            lines.append(
                f"| {name} | {counter.get('stable/stable', 0)} | "
                f"{counter.get('stable/unstable', 0)} | "
                f"{counter.get('unstable/stable', 0)} | "
                f"{counter.get('unstable/unstable', 0)} |"
            )
        lines += [
            "",
            "A stable/unstable answer is a valid topology with an uninformative",
            "parameter vector. An unstable/stable answer is a warning about the",
            "selection, not about the fit. The two axes are never collapsed into",
            "one stability score.",
            "",
        ]
        (OUT / "quadrants.md").write_text("\n".join(lines))
    print(json.dumps({key: summary[key] for key in ("spectra", "overall", "by_category")}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
