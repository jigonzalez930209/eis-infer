#!/usr/bin/env python3
"""H2 — multistart budget curve.

Runs the same spectra at 16, 32, 64, 128, 256, 512 and 1 024 starts and
reports the best-so-far objective, the probability of reaching the best
basin observed, the top-1 agreement with 1 024 and the runtime.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import baselines, provenance, reports, run, runner
else:
    from . import baselines, provenance, reports, run, runner

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "robustness" / "multistart"
BUDGETS = (16, 32, 64, 128, 256, 512, 1024)


def summarize(results: list[dict], sample: list[dict]) -> dict:
    by_spectrum = defaultdict(dict)
    for result in results:
        if result["status"] == "ok":
            by_spectrum[(result["bank"], result["spectrum_id"])][result["budget"]] = result
    summary = {}
    for budget in BUDGETS:
        objectives = []
        gaps = []
        top1 = []
        runtimes = []
        reached = 0
        total = 0
        for key, variants in by_spectrum.items():
            entry = variants.get(budget)
            if not entry or not isinstance(entry["relative_rmse"], (int, float)):
                continue
            best = min(
                variant["relative_rmse"]
                for variant in variants.values()
                if isinstance(variant["relative_rmse"], (int, float))
            )
            total += 1
            objectives.append(entry["relative_rmse"])
            gaps.append((entry["relative_rmse"] - best) / best if best > 0 else 0.0)
            reached += int(entry["relative_rmse"] <= 1.01 * best)
            reference = variants.get(1024)
            if reference:
                top1.append(int(entry["selected_circuit"] == reference["selected_circuit"]))
            if isinstance(entry["runtime_ms"], (int, float)):
                runtimes.append(entry["runtime_ms"])
        summary[str(budget)] = {
            "spectra": total,
            "reaches_within_1pct_of_best": reached,
            "probability": reached / total if total else None,
            "median_objective": statistics.median(objectives) if objectives else None,
            "median_gap": statistics.median(gaps) if gaps else None,
            "same_top1_as_1024": sum(top1),
            "top1_denominator": len(top1),
            "median_runtime_ms": statistics.median(runtimes) if runtimes else None,
        }
    return {"budgets": list(BUDGETS), "summary": summary}


def markdown(payload: dict) -> str:
    lines = [
        "# H2 — multistart budget",
        "",
        "| starts | spectra | reach within 1 % of best | median objective | median gap | same top-1 as 1024 | median runtime (ms) |",
        "| ---: | ---: | --- | ---: | ---: | --- | ---: |",
    ]
    for budget, entry in payload["summary"].items():
        lines.append(
            f"| {budget} | {entry['spectra']} | "
            f"{entry['reaches_within_1pct_of_best']}/{entry['spectra']} | "
            f"{_fmt(entry['median_objective'])} | {_fmt(entry['median_gap'])} | "
            f"{entry['same_top1_as_1024']}/{entry['top1_denominator']} | "
            f"{_fmt(entry['median_runtime_ms'])} |"
        )
    lines += [
        "",
        "The best basin is the best objective observed across the seven budgets",
        "for that spectrum. The curve is a screen: a production budget is kept",
        "if a lower budget loses top-1 or objective, not merely if it is faster.",
        "",
    ]
    return "\n".join(lines)


def _fmt(value) -> str:
    return "NA" if value is None else f"{value:.4g}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-category", type=int, default=5)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=ROOT / "target" / "release" / "eis")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    sample = runner.select_categories(rows, args.per_category)
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [(row, budget) for row in sample for budget in BUDGETS]

    def work(task):
        row, budget = task
        result = runner.run_engine(
            binary=args.binary,
            row=row,
            output_root=OUT / "runs",
            variant=f"starts-{budget}",
            extra_args=["--multistarts", str(budget), "--seed", "42"],
        )
        result["budget"] = budget
        result["category"] = baselines.category(row)
        return result

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(work, tasks))
    with (OUT / "results.jsonl").open("w") as handle:
        for result in results:
            handle.write(json.dumps(result) + "\n")
    summary = summarize(results, sample)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "summary.md").write_text(markdown(summary))
    block = provenance.header(
        ROOT,
        inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
        operation_type="multistart-budget-refit",
        refit=True,
        rerank=False,
        notes=f"budgets {list(BUDGETS)}; {len(sample)} spectra; {len(results)} runs",
    )
    provenance.write_json(OUT / "provenance.json", {"summary": summary}, block)
    print(json.dumps(summary["summary"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
