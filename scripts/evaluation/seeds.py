#!/usr/bin/env python3
"""H1 — seed stability of the production multistart.

Runs a stratified sample under ten explicit seeds and reports the same
top-1/class frequency, the top-3 Jaccard, the objective spread and the
parameter spread. This is a refit experiment; every run is labelled
``refit: true`` in its provenance.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import baselines, provenance, reports, run, runner
else:
    from . import baselines, provenance, reports, run, runner

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "robustness" / "seeds"
SEEDS = (42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)


def jaccard(left: list[str], right: list[str]) -> float:
    a = set(left)
    b = set(right)
    return len(a & b) / len(a | b) if a | b else 1.0


def summarize(rows: list[dict], sample: list[dict]) -> dict:
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        if row["status"] == "ok":
            grouped[(row["category"], row["spectrum_id"])].append(row)
    per_category = defaultdict(list)
    details = []
    for (category, spectrum_id), runs in sorted(grouped.items()):
        if len(runs) < 2:
            continue
        top1 = [run["selected_circuit"] or "" for run in runs]
        classes = [reports.class_key(run["class"]) for run in runs]
        top3 = [
            [candidate["circuit"] or "" for candidate in run["ranked"][:3]]
            for run in runs
        ]
        objectives = [
            run["relative_rmse"]
            for run in runs
            if isinstance(run["relative_rmse"], (int, float))
        ]
        pairwise = [
            jaccard(top3[i], top3[j])
            for i in range(len(top3))
            for j in range(i + 1, len(top3))
        ]
        same_circuit = len(set(top1)) == 1
        parameter_cv = []
        if same_circuit:
            for index in range(len(runs[0]["parameters"])):
                values = [
                    run["parameters"][index]
                    for run in runs
                    if len(run["parameters"]) > index
                ]
                if len(values) < 2:
                    continue
                mean = statistics.fmean(values)
                if abs(mean) > 1e-12:
                    parameter_cv.append(statistics.pstdev(values) / abs(mean))
        production = next((run for run in runs if run.get("seed") == 42), None)
        seed42_rank = None
        if production and isinstance(production.get("relative_rmse"), (int, float)):
            better = sum(
                1
                for run in runs
                if isinstance(run.get("relative_rmse"), (int, float))
                and run["relative_rmse"] < production["relative_rmse"]
            )
            seed42_rank = better + 1
        detail = {
            "category": category,
            "spectrum_id": spectrum_id,
            "runs": len(runs),
            "seed42_rank": seed42_rank,
            "top1": Counter(top1).most_common(1)[0][0],
            "top1_fraction": Counter(top1).most_common(1)[0][1] / len(top1),
            "class_fraction": Counter(classes).most_common(1)[0][1] / len(classes),
            "jaccard_top3": statistics.fmean(pairwise) if pairwise else 1.0,
            "objective_relative_spread": (
                (max(objectives) - min(objectives)) / statistics.median(objectives)
                if objectives and statistics.median(objectives) > 0
                else None
            ),
            "parameter_cv_median": statistics.median(parameter_cv) if parameter_cv else None,
            "status": dict(Counter(run["decision_status"] for run in runs)),
        }
        details.append(detail)
        per_category[category].append(detail)
    summary = {}
    for category, entries in per_category.items():
        summary[category] = {
            "spectra": len(entries),
            "top1_stable": sum(1 for entry in entries if entry["top1_fraction"] == 1.0),
            "same_class": sum(1 for entry in entries if entry["class_fraction"] == 1.0),
            "median_jaccard_top3": statistics.median(
                entry["jaccard_top3"] for entry in entries
            ),
            "median_objective_relative_spread": statistics.median(
                entry["objective_relative_spread"]
                for entry in entries
                if entry["objective_relative_spread"] is not None
            )
            if any(entry["objective_relative_spread"] is not None for entry in entries)
            else None,
            "median_parameter_cv": statistics.median(
                entry["parameter_cv_median"]
                for entry in entries
                if entry["parameter_cv_median"] is not None
            )
            if any(entry["parameter_cv_median"] is not None for entry in entries)
            else None,
            "seed42_best": sum(1 for entry in entries if entry["seed42_rank"] == 1),
            "median_seed42_rank": statistics.median(
                entry["seed42_rank"]
                for entry in entries
                if entry["seed42_rank"] is not None
            )
            if any(entry["seed42_rank"] is not None for entry in entries)
            else None,
        }
    return {"seeds": list(SEEDS), "by_category": summary, "details": details}


def markdown(summary: dict) -> str:
    lines = [
        "# H1 — seed stability",
        "",
        f"Seeds: {summary['seeds']}. Sample: stratified by stored category.",
        "",
        "| category | spectra | same top-1 | same class | median top-3 Jaccard | median objective spread | median parameter CV | seed 42 best | median seed-42 rank |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for category, entry in summary["by_category"].items():
        lines.append(
            f"| {category} | {entry['spectra']} | {entry['top1_stable']} | "
            f"{entry['same_class']} | {entry['median_jaccard_top3']:.3f} | "
            f"{_fmt(entry['median_objective_relative_spread'])} | "
            f"{_fmt(entry['median_parameter_cv'])} | {entry['seed42_best']} | "
            f"{_fmt(entry['median_seed42_rank'])} |"
        )
    lines += [
        "",
        "A same top-1 count is over the spectra that converged under at least",
        "two seeds. The small sample is a screen, not the 100-spectrum design;",
        "the latter is the confirmation run if the screen shows instability.",
        "",
    ]
    return "\n".join(lines)


def _fmt(value) -> str:
    return "NA" if value is None else f"{value:.3g}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-category", type=int, default=10)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=ROOT / "target" / "release" / "eis")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    sample = runner.select_categories(rows, args.per_category)
    indexed = {(row["bank"], row["spectrum_id"]): row for row in sample}
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [
        (row, seed)
        for row in sample
        for seed in SEEDS
    ]

    def work(task):
        row, seed = task
        result = runner.run_engine(
            binary=args.binary,
            row=row,
            output_root=OUT / "runs",
            variant=f"seed-{seed}",
            extra_args=["--seed", str(seed)],
        )
        result["seed"] = seed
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
        operation_type="seed-stability-refit",
        refit=True,
        rerank=False,
        notes=f"seeds {list(SEEDS)}; {len(sample)} spectra; {len(results)} runs",
    )
    provenance.write_json(OUT / "provenance.json", {"summary": summary}, block)
    print(json.dumps(summary["by_category"], indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
