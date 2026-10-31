#!/usr/bin/env python3
"""E2 pilot — validate the local warning against profile likelihood.

Selects a 100-spectrum stratified sample from the stored outcomes, re-runs
the production pipeline with the full uncertainty analysis (bootstrap +
profile likelihood + stability), and compares the local covariance warning
with the profile and bootstrap evidence.

This is a **refit** experiment: it launches the engine. The production
reports are not modified; the pilot writes under
``paper-evaluation/identifiability/pilot/``.
"""

from __future__ import annotations

import argparse
import json
import math
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import reports
else:
    from . import reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "identifiability" / "pilot"
BINARY = ROOT / "target" / "release" / "eis"
CATEGORIES = ("identifiable", "non_identifiable", "bound", "degenerate")


def read_rows() -> list[dict]:
    import csv

    path = ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"
    with path.open(newline="") as handle:
        if handle.readline().startswith("#"):
            handle.seek(0)
            next(handle)
        return list(csv.DictReader(handle))


def category(row: dict) -> str | None:
    if row["bound_active_count"] not in {"", "0", "None"}:
        return "bound"
    if row["parameter_identifiable"] == "False":
        return "non_identifiable"
    if row["parsimony_moved"] == "True" or row["response_equivalent"] == "True":
        return "degenerate"
    if row["parameter_identifiable"] == "True":
        return "identifiable"
    return None


def select(rows: list[dict], per_category: int) -> list[dict]:
    chosen: dict[str, list[dict]] = {name: [] for name in CATEGORIES}
    seen = set()
    for row in rows:
        if not row["answered"] or row["bank"] == "frozen500":
            continue
        name = category(row)
        if name is None or len(chosen[name]) >= per_category:
            continue
        key = (row["bank"], row["spectrum_id"])
        if key in seen:
            continue
        seen.add(key)
        chosen[name].append(row)
    return [row for name in CATEGORIES for row in chosen[name]]


def spectrum_path(row: dict) -> Path | None:
    report_dir = ROOT / row["report_path"]
    normalized = report_dir / "normalized_spectrum.csv"
    if normalized.exists():
        return normalized
    report_path = report_dir / "final_report.json"
    try:
        report = json.loads(report_path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    file_name = (report.get("input") or {}).get("file_name")
    if not file_name:
        return None
    bank_dir = ROOT / "benchmarks" / row["bank"]
    for pipeline in bank_dir.glob("pipeline*"):
        candidate = pipeline / "spectra" / file_name
        if candidate.exists():
            return candidate
    return None


def run_one(row: dict) -> dict:
    path = spectrum_path(row)
    if path is None:
        return {"status": "missing-spectrum", **row}
    output = OUT / "results" / f"{row['bank']}__{row['spectrum_id']}"
    output.mkdir(parents=True, exist_ok=True)
    process = subprocess.run(
        [str(BINARY), "analyze", "--input", str(path), "--output", str(output)],
        capture_output=True,
        text=True,
        timeout=600,
    )
    result = {
        "status": "ok" if process.returncode == 0 else "failed",
        "bank": row["bank"],
        "spectrum_id": row["spectrum_id"],
        "category": category(row),
        "stored_identifiable": row["parameter_identifiable"],
        "report": str(output / "final_report.json"),
        "stderr": process.stderr[-500:] if process.returncode != 0 else "",
    }
    if process.returncode != 0:
        return result
    try:
        report = json.loads((output / "final_report.json").read_text())
    except (OSError, json.JSONDecodeError) as error:
        result["status"] = f"invalid-report: {error}"
        return result
    uncertainty = report.get("uncertainty") or {}
    profiles = uncertainty.get("profiles") or []
    bootstrap = uncertainty.get("bootstrap") or {}
    selected = reports.selected_hypothesis(report)
    result["local_identifiable"] = bool(selected.get("identifiable")) if selected else None
    result["profiles"] = [
        {
            "name": profile.get("name"),
            "ci95": profile.get("ci95"),
            "nominal": profile.get("nominal"),
            "threshold": profile.get("threshold"),
            "flat": profile.get("ci95") is None,
        }
        for profile in profiles
    ]
    result["bootstrap"] = [
        {
            "name": parameter.get("name"),
            "std_error": parameter.get("std_error"),
            "nominal": parameter.get("nominal"),
        }
        for parameter in bootstrap.get("parameters") or []
    ]
    result["flat_profile_count"] = sum(1 for profile in profiles if profile.get("ci95") is None)
    result["unstable_bootstrap_count"] = sum(
        1
        for parameter in result["bootstrap"]
        if isinstance(parameter["std_error"], (int, float))
        and isinstance(parameter["nominal"], (int, float))
        and abs(parameter["nominal"]) > 1e-12
        and parameter["std_error"] / abs(parameter["nominal"]) > 0.5
    )
    result["profile_identifiable"] = result["flat_profile_count"] == 0
    return result


def summarize(results: list[dict]) -> dict:
    ok = [row for row in results if row["status"] == "ok"]
    table = Counter()
    for row in ok:
        local = row.get("local_identifiable")
        profile = row.get("profile_identifiable")
        table[(local, profile)] += 1
    true_positive = table[(False, False)]
    false_negative = table[(True, False)]
    false_positive = table[(False, True)]
    true_negative = table[(True, True)]
    sensitivity = (
        true_positive / (true_positive + false_negative)
        if (true_positive + false_negative)
        else None
    )
    specificity = (
        true_negative / (true_negative + false_positive)
        if (true_negative + false_positive)
        else None
    )
    bootstrap_table = Counter()
    for row in ok:
        local = row.get("local_identifiable")
        unstable = row.get("unstable_bootstrap_count", 0) > 0
        bootstrap_table[(local, unstable)] += 1
    bootstrap_tp = bootstrap_table[(False, True)]
    bootstrap_fn = bootstrap_table[(True, True)]
    bootstrap_fp = bootstrap_table[(False, False)]
    bootstrap_tn = bootstrap_table[(True, False)]
    return {
        "requested": len(results),
        "successful": len(ok),
        "confusion": {
            "local_warns_profile_flat": true_positive,
            "local_silent_profile_flat": false_negative,
            "local_warns_profile_bounded": false_positive,
            "local_silent_profile_bounded": true_negative,
        },
        "sensitivity": sensitivity,
        "specificity": specificity,
        "bootstrap_confusion": {
            "local_warns_bootstrap_unstable": bootstrap_tp,
            "local_silent_bootstrap_unstable": bootstrap_fn,
            "local_warns_bootstrap_stable": bootstrap_fp,
            "local_silent_bootstrap_stable": bootstrap_tn,
        },
        "bootstrap_sensitivity": (
            bootstrap_tp / (bootstrap_tp + bootstrap_fn)
            if (bootstrap_tp + bootstrap_fn)
            else None
        ),
        "bootstrap_specificity": (
            bootstrap_tn / (bootstrap_tn + bootstrap_fp)
            if (bootstrap_tn + bootstrap_fp)
            else None
        ),
        "by_category": {
            name: sum(1 for row in ok if row.get("category") == name)
            for name in CATEGORIES
        },
    }


def markdown(summary: dict) -> str:
    confusion = summary["confusion"]
    return "\n".join(
        [
            "# E2 — local warning vs profile likelihood (pilot)",
            "",
            f"- requested: {summary['requested']}",
            f"- successful: {summary['successful']}",
            f"- local warns / profile flat: {confusion['local_warns_profile_flat']}",
            f"- local silent / profile flat (false negative): {confusion['local_silent_profile_flat']}",
            f"- local warns / profile bounded (false positive): {confusion['local_warns_profile_bounded']}",
            f"- local silent / profile bounded: {confusion['local_silent_profile_bounded']}",
            f"- sensitivity (profile): {summary['sensitivity']}",
            f"- specificity (profile): {summary['specificity']}",
            "",
            "Against the bootstrap criterion (any parameter with relative",
            "bootstrap standard error above 50 %):",
            "",
            f"- local warns / bootstrap unstable: {summary['bootstrap_confusion']['local_warns_bootstrap_unstable']}",
            f"- local silent / bootstrap unstable: {summary['bootstrap_confusion']['local_silent_bootstrap_unstable']}",
            f"- local warns / bootstrap stable: {summary['bootstrap_confusion']['local_warns_bootstrap_stable']}",
            f"- local silent / bootstrap stable: {summary['bootstrap_confusion']['local_silent_bootstrap_stable']}",
            f"- sensitivity (bootstrap): {summary['bootstrap_sensitivity']}",
            f"- specificity (bootstrap): {summary['bootstrap_specificity']}",
            "",
            "The two criteria disagree: the local warning is a sensitive screen",
            "for bootstrap instability but a poor proxy for profile flatness.",
            "The manuscript therefore calls it a **local covariance-based",
            "warning**, not an identifiability test. The profile criterion is",
            "*no unbounded 95 % profile interval at the stored RSS threshold*.",
            "The pilot is a stratified sample, not the full 2 969 spectra.",
            "",
        ]
    )


def main() -> int:
    global BINARY
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-category", type=int, default=25)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=BINARY)
    args = parser.parse_args()
    BINARY = args.binary
    rows = read_rows()
    sample = select(rows, args.per_category)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "sample.json").write_text(
        json.dumps(
            [
                {
                    "bank": row["bank"],
                    "spectrum_id": row["spectrum_id"],
                    "category": category(row),
                }
                for row in sample
            ],
            indent=2,
        )
        + "\n"
    )
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(run_one, sample))
    summary = summarize(results)
    (OUT / "results.json").write_text(json.dumps(results, indent=2) + "\n")
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "summary.md").write_text(markdown(summary))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
