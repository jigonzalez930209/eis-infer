#!/usr/bin/env python3
"""Raw and production Top-5 stability of the critical 100 x 20 campaign.

The campaign script writes ``summary.json`` with the production Top-1 and one
Top-5 view. This script adds the two Top-5 views of the published schema from
the stored per-seed reports (``<spectrum>/seed-XX/report.json``):

* raw Top-5: ``ranking.raw_top5`` (AICc order before the parsimony policy);
* production Top-5: ``ranking.policy_top5`` (the frozen window-8 policy).

Sets are compared by canonical topology. Top-1 stays the production selected
circuit of the campaign summary.

Usage:
    python3 scripts/reproduce/stability_100x20_summary.py --campaign <dir> \
        --summary <campaign summary.json> --out paper/evidence/stability_100x20_full/summary.json
"""

from __future__ import annotations

import argparse
import itertools
import json
import statistics
from pathlib import Path

NOTE = ("Top-1 is the production selected circuit. Raw Top-5 is the AICc order before the parsimony "
        "policy; production Top-5 applies the frozen window-8 policy. Sets are compared by canonical topology.")


def jaccard(sets: list[frozenset]) -> float:
    return statistics.mean(len(a & b) / len(a | b) for a, b in itertools.combinations(sets, 2))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--report", default="report.json")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    summary = json.loads(args.summary.read_text(encoding="utf-8"))
    for row in summary["detail"]:
        reports = [json.loads(path.read_text(encoding="utf-8"))
                   for path in sorted((args.campaign / row["spectrum"]).glob(f"seed-*/{args.report}"))]
        raw = [[model["canonical"] for model in report["ranking"]["raw_top5"]["models"]] for report in reports]
        policy = [[model["canonical"] for model in report["ranking"]["policy_top5"]["models"]] for report in reports]
        row["raw_top1_stable"] = len({tuple(models[:1]) for models in raw}) == 1
        row["raw_top5_stable"] = len({frozenset(models) for models in raw}) == 1
        row["production_top5_stable"] = len({frozenset(models) for models in policy}) == 1
        row["mean_jaccard_raw"] = jaccard([frozenset(models) for models in raw])
        row["mean_jaccard_production"] = jaccard([frozenset(models) for models in policy])
        row.pop("top5_stable", None)
        row.pop("mean_jaccard", None)
    detail = summary["detail"]
    n = len(detail)
    aggregate = summary["aggregate"]
    for key in ("top5_stable", "top5_stable_fraction", "mean_jaccard"):
        aggregate.pop(key, None)
    count = lambda key: sum(1 for row in detail if row[key])  # noqa: E731
    raw_j = [row["mean_jaccard_raw"] for row in detail]
    prod_j = [row["mean_jaccard_production"] for row in detail]
    aggregate.update({
        "raw_top1_stable": count("raw_top1_stable"),
        "raw_top1_stable_fraction": count("raw_top1_stable") / n,
        "raw_top5_stable": count("raw_top5_stable"),
        "raw_top5_stable_fraction": count("raw_top5_stable") / n,
        "production_top5_stable": count("production_top5_stable"),
        "production_top5_stable_fraction": count("production_top5_stable") / n,
        "mean_jaccard_raw": statistics.mean(raw_j),
        "median_jaccard_raw": statistics.median(raw_j),
        "mean_jaccard_production": statistics.mean(prod_j),
        "median_jaccard_production": statistics.median(prod_j),
    })
    aggregate["mean_jaccard"] = aggregate["mean_jaccard_raw"]
    aggregate["median_jaccard"] = aggregate["median_jaccard_raw"]
    summary["note"] = NOTE
    args.out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print({key: value for key, value in aggregate.items() if not isinstance(value, (dict, list))})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
