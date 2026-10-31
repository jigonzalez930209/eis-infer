#!/usr/bin/env python3
"""I — predictive validation on held-out frequencies.

Each spectrum is split into a training grid and a held-out grid. The engine
sees only the training grid; the selected topology and its parameters are
then used to predict the held-out points. Five schemes cover interpolation,
extrapolation and random missingness.

This is a refit experiment (the engine runs on every train split). The full
data fit is only used as a leakage diagnostic, never as the predictive
result.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import circuits, provenance, reports, run, runner
else:
    from . import circuits, provenance, reports, run, runner

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "robustness" / "frequency_holdout"
RANDOM_REPEATS = 5
RANDOM_SEED = 20261026


def schemes(points: list[tuple[float, complex]]) -> list[tuple[str, list[int], list[int]]]:
    """Train/holdout index pairs for the five schemes."""
    n = len(points)
    if n < 10:
        return []
    indices = list(range(n))
    result = []
    # A — interleaved: every fourth point.
    holdout = [index for index in indices if index % 4 == 0]
    result.append(("interleaved", [index for index in indices if index not in holdout], holdout))
    # B — contiguous block in the middle, 20 % of the points.
    width = max(2, int(round(0.2 * n)))
    start = (n - width) // 2
    holdout = indices[start : start + width]
    result.append(("block", [index for index in indices if index not in holdout], holdout))
    # C — high-frequency tail (indices are sorted low -> high frequency).
    width = max(2, int(round(0.2 * n)))
    holdout = indices[-width:]
    result.append(("high_tail", [index for index in indices if index < n - width], holdout))
    # D — low-frequency tail.
    holdout = indices[:width]
    result.append(("low_tail", [index for index in indices if index >= width], holdout))
    # E — repeated random 20 %.
    import random

    generator = random.Random(RANDOM_SEED)
    for repeat in range(RANDOM_REPEATS):
        holdout = sorted(generator.sample(indices, width))
        result.append(
            (
                f"random-{repeat + 1}",
                [index for index in indices if index not in holdout],
                holdout,
            )
        )
    return result


def predict(
    selected_circuit: str,
    parameters: list[float],
    holdout: list[tuple[float, complex]],
) -> dict:
    """Predict the held-out points and compute the error metrics."""
    if not selected_circuit or not parameters:
        return {"ok": False}
    relative = []
    magnitude = []
    phase = []
    try:
        for frequency, observed in holdout:
            predicted = circuits.impedance(selected_circuit, parameters, frequency)
            relative.append(abs(observed - predicted) / max(abs(observed), 1e-300))
            magnitude.append(abs(abs(observed) - abs(predicted)) / max(abs(observed), 1e-300))
            phase.append(
                abs(
                    math.atan2(observed.imag, observed.real)
                    - math.atan2(predicted.imag, predicted.real)
                )
            )
    except (ZeroDivisionError, ValueError, OverflowError, IndexError) as error:
        return {"ok": False, "error": str(error)}
    relative.sort()
    return {
        "ok": True,
        "relative_rmse": math.sqrt(sum(value * value for value in relative) / len(relative)),
        "median_relative": statistics.median(relative),
        "p90_relative": relative[int(0.9 * (len(relative) - 1))],
        "median_magnitude": statistics.median(magnitude),
        "median_phase_rad": statistics.median(phase),
        "n": len(relative),
    }


def full_data_prediction(
    row: dict,
    holdout: list[tuple[float, complex]],
) -> dict:
    """Leakage diagnostic: the stored full-data model on the held-out points."""
    report_path = ROOT / row["report_path"] / "final_report.json"
    try:
        report = json.loads(report_path.read_text())
    except (OSError, json.JSONDecodeError):
        return {"ok": False}
    decision = report.get("decision") or {}
    if decision.get("abstain") or not decision.get("selected_circuit"):
        return {"ok": False}
    fit = reports.find_fit(report, decision["selected_circuit"])
    if not fit:
        return {"ok": False}
    parameters = [parameter.get("value") for parameter in fit.get("parameters") or []]
    if not all(isinstance(value, (int, float)) for value in parameters):
        return {"ok": False}
    return predict(decision["selected_circuit"], parameters, holdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-split", type=int, default=10)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=ROOT / "target" / "release" / "eis")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    sample = runner.select_split(rows, args.per_split)
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = []
    for row in sample:
        source = runner.spectrum_path(row)
        if source is None:
            continue
        points = runner.read_spectrum(source)
        for scheme, train_indices, holdout_indices in schemes(points):
            tasks.append((row, source, points, scheme, train_indices, holdout_indices))

    def work(task):
        row, source, points, scheme, train_indices, holdout_indices = task
        train = [points[index] for index in train_indices]
        holdout = [points[index] for index in holdout_indices]
        if len(train) < 8 or not holdout:
            return {"status": "too-few-points", "scheme": scheme, **row}
        train_path = OUT / "train" / f"{row['bank']}__{row['spectrum_id']}__{scheme}.csv"
        runner.write_spectrum(train_path, train)
        variant = f"{row['bank']}__{row['spectrum_id']}__{scheme}"
        result = runner.run_engine(
            binary=args.binary,
            row={**row, "spectrum_id": variant},
            output_root=OUT / "runs",
            variant=scheme,
            extra_args=[],
            source=train_path,
        )
        result["scheme"] = scheme
        result["train_points"] = len(train)
        result["holdout_points"] = len(holdout)
        result["split"] = row["split"]
        if result["status"] != "ok":
            return result
        prediction = predict(
            result.get("selected_circuit") or "",
            result.get("parameters") or [],
            holdout,
        )
        result["prediction"] = prediction
        result["full_data_leakage"] = full_data_prediction(row, holdout)
        return result

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(work, tasks))
    with (OUT / "results.jsonl").open("w") as handle:
        for result in results:
            handle.write(json.dumps(result) + "\n")
    summary = summarize(results)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "summary.md").write_text(markdown(summary))
    block = provenance.header(
        ROOT,
        inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
        operation_type="frequency-holdout-refit",
        refit=True,
        rerank=False,
        notes=f"{len(sample)} spectra; {len(results)} runs; schemes A-E",
    )
    provenance.write_json(OUT / "provenance.json", {"summary": summary}, block)
    print(json.dumps(summary["by_scheme"], indent=2))
    return 0


def summarize(results: list[dict]) -> dict:
    by_scheme = defaultdict(list)
    by_split = defaultdict(list)
    for result in results:
        prediction = result.get("prediction") or {}
        if result.get("status") != "ok" or not prediction.get("ok"):
            by_scheme[result.get("scheme", "unknown")].append(None)
            continue
        by_scheme[result.get("scheme", "unknown")].append(result)
        by_split[result.get("split", "unknown")].append(result)
    summary = {}
    for scheme, entries in sorted(by_scheme.items()):
        ok = [entry for entry in entries if entry]
        values = [entry["prediction"]["relative_rmse"] for entry in ok]
        medians = [entry["prediction"]["median_relative"] for entry in ok]
        p90 = [entry["prediction"]["p90_relative"] for entry in ok]
        leakage = [
            entry["full_data_leakage"]["relative_rmse"]
            for entry in ok
            if (entry.get("full_data_leakage") or {}).get("ok")
        ]
        summary[scheme] = {
            "runs": len(entries),
            "successful": len(ok),
            "coverage": len(ok) / len(entries) if entries else None,
            "median_relative_rmse": statistics.median(values) if values else None,
            "median_median_relative": statistics.median(medians) if medians else None,
            "median_p90_relative": statistics.median(p90) if p90 else None,
            "median_leakage_rmse": statistics.median(leakage) if leakage else None,
        }
    split_summary = {}
    for split, entries in sorted(by_split.items()):
        values = [entry["prediction"]["relative_rmse"] for entry in entries]
        split_summary[split] = {
            "runs": len(entries),
            "median_relative_rmse": statistics.median(values) if values else None,
        }
    return {"by_scheme": summary, "by_split": split_summary}


def markdown(summary: dict) -> str:
    lines = [
        "# I — held-frequency prediction",
        "",
        "| scheme | runs | successful | median relative RMSE | median point error | median p90 | leakage diagnostic |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for scheme, entry in summary["by_scheme"].items():
        lines.append(
            f"| {scheme} | {entry['runs']} | {entry['successful']} | "
            f"{_fmt(entry['median_relative_rmse'])} | "
            f"{_fmt(entry['median_median_relative'])} | "
            f"{_fmt(entry['median_p90_relative'])} | "
            f"{_fmt(entry['median_leakage_rmse'])} |"
        )
    lines += [
        "",
        "The leakage column is the full-data model evaluated on the same",
        "held-out frequencies; it is a lower bound and a diagnostic only. The",
        "predictive result is the train-only run. `interleaved` and `block`",
        "test interpolation; `high_tail` and `low_tail` test extrapolation;",
        "`random-*` are five repeated missing-at-random splits.",
        "",
    ]
    return "\n".join(lines)


def _fmt(value) -> str:
    return "NA" if value is None else f"{value:.4g}"


if __name__ == "__main__":
    raise SystemExit(main())
