#!/usr/bin/env python3
"""G2 Track 2 — harmonized candidate set against AutoEIS.

For a stratified `frozen500` sample, both tools fit the **same** candidate
circuits to the **same** data. The workspace parameters come from the stored
production report; AutoEIS runs Bayesian inference from the same starting
point. The comparison asks whether the two engines rank the shared
candidate set the same way, not whether one selector is better.

Run with the AutoEIS environment:

    .venv/autoeis/bin/python scripts/evaluation/harmonized.py

The default budget is 30 warmup + 30 samples and the default output tag is
`harmonized` (the Track 2 reference). `--warmup`, `--samples`, `--tag` and
`--limit` are the budget-curve controls; see `docs/EXTERNAL_TRACK_E_BUDGET.md`.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BANK = ROOT / "benchmarks" / "frozen500"
SHARED = [
    "R0-C1",
    "R0-CPE1",
    "R0-p(R1,C1)",
    "R0-p(R1,CPE1)",
    "R0-p(R1,C1)-p(R2,C2)",
    "R0-p(R1,CPE1)-p(R2,CPE2)",
    "R0-p(R1,CPE1)-p(R2,C2)",
]
FAMILIES = {"debye", "zarc", "debye2", "zarc2", "mixed", "blocking_c", "blocking_cpe"}
PER_FAMILY = 3
SEED = 42


def load():
    sys.path.insert(0, str(ROOT / "scripts"))
    from evaluation import autoeis_audit

    truth = autoeis_audit.truth_rows()
    return autoeis_audit, truth


def spectrum(identifier: str):
    import numpy as np

    points = []
    with (BANK / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["id"] == identifier:
                points.append(
                    (
                        float(row["frequency_hz"]),
                        complex(float(row["z_re"]), float(row["z_im"])),
                    )
                )
    points.sort(key=lambda item: item[0])
    return (
        np.asarray([point[0] for point in points]),
        np.asarray([point[1] for point in points]),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-family", type=int, default=PER_FAMILY)
    parser.add_argument("--warmup", type=int, default=30)
    parser.add_argument("--samples", type=int, default=30)
    parser.add_argument("--tag", default="harmonized")
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument("--pipeline", default="pipeline",
                        help="folder under benchmarks/frozen500 that holds the engine reports")
    args = parser.parse_args()
    out = ROOT / "paper-evaluation" / "external_tools" / args.tag
    import autoeis
    import numpy as np
    from autoeis import parser as autoeis_parser
    from autoeis import utils as autoeis_utils

    audit, truth = load()
    from evaluation import metrics
    selected = []
    counts: dict[str, int] = {}
    for identifier in sorted(truth):
        family = truth[identifier]["family"]
        if family not in FAMILIES:
            continue
        if counts.get(family, 0) >= args.per_family:
            continue
        counts[family] = counts.get(family, 0) + 1
        selected.append(identifier)
    if args.limit:
        selected = selected[: args.limit]
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for identifier in selected:
        truth_row = truth[identifier]
        frequencies, measured = spectrum(identifier)
        report_path = BANK / args.pipeline / "results" / identifier / "final_report.json"
        try:
            report = json.loads(report_path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        fits = {}
        for fit in report.get("fits") or []:
            fits.setdefault(fit.get("circuit"), fit)
        shared = [code for code in SHARED if code in fits]
        if len(shared) < 3:
            continue
        engine_rows = []
        auto_rows = []
        for code in shared:
            fit = fits[code]
            parameters = [parameter.get("value") for parameter in fit.get("parameters") or []]
            if not all(isinstance(value, (int, float)) for value in parameters):
                continue
            engine_rmse = fit.get("relative_rmse")
            if not isinstance(engine_rmse, (int, float)):
                continue
            engine_rows.append(
                {"circuit": code, "rmse": float(engine_rmse), "parameters": parameters}
            )
            try:
                circuit = audit.translate(code)
                p0 = audit.autoeis_params(code, parameters)
                started = time.perf_counter()
                inference = autoeis.perform_bayesian_inference(
                    circuit,
                    frequencies,
                    measured,
                    p0=p0,
                    num_warmup=args.warmup,
                    num_samples=args.samples,
                    num_chains=1,
                    parallel=False,
                    progress_bar=False,
                    seed=SEED,
                    refine_p0=False,
                )[0]
                elapsed = time.perf_counter() - started
                labels = autoeis_parser.get_parameter_labels(circuit)
                means = [
                    float(np.mean(inference.samples[label]))
                    for label in labels
                ]
                predicted = autoeis_utils.eval_circuit(
                    circuit, frequencies, [np.array([value]) for value in means]
                )
                auto_rmse = math.sqrt(
                    float(np.mean(np.abs(measured - predicted) ** 2 / np.abs(measured) ** 2))
                )
                auto_rows.append(
                    {
                        "circuit": code,
                        "rmse": auto_rmse,
                        "seconds": elapsed,
                        "converged": bool(inference.converged),
                    }
                )
            except Exception as error:  # noqa: BLE001 - record the tool failure
                auto_rows.append(
                    {"circuit": code, "status": f"{type(error).__name__}: {error}"}
                )
        ok_auto = [row for row in auto_rows if "rmse" in row]
        if len(ok_auto) < 3:
            continue
        engine_best = min(engine_rows, key=lambda row: row["rmse"])["circuit"]
        auto_best = min(ok_auto, key=lambda row: row["rmse"])["circuit"]
        truth_circuit = truth_row["expression"]
        rows.append(
            {
                "id": identifier,
                "family": truth_row["family"],
                "truth": truth_circuit,
                "n_shared": len(shared),
                "engine_best": engine_best,
                "autoeis_best": auto_best,
                "top1_agree": engine_best == auto_best,
                "engine_truth": engine_best == truth_circuit,
                "autoeis_truth": auto_best == truth_circuit,
                "engine_rmse": min(row["rmse"] for row in engine_rows),
                "autoeis_rmse": min(row["rmse"] for row in ok_auto),
                "engine_rows": engine_rows,
                "auto_rows": auto_rows,
            }
        )
    fieldnames = [
        "id",
        "family",
        "truth",
        "n_shared",
        "engine_best",
        "autoeis_best",
        "top1_agree",
        "engine_truth",
        "autoeis_truth",
        "engine_rmse",
        "autoeis_rmse",
    ]
    with (out / "results.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "spectra": len(rows),
        "top1_agreement": sum(1 for row in rows if row["top1_agree"]),
        "engine_truth": sum(1 for row in rows if row["engine_truth"]),
        "autoeis_truth": sum(1 for row in rows if row["autoeis_truth"]),
        "paired_engine_vs_autoeis_truth": metrics.paired_mean_bootstrap(
            [float(row["engine_truth"]) for row in rows],
            [float(row["autoeis_truth"]) for row in rows],
            seed=SEED,
        )
        if rows
        else None,
        "discordant_engine_only": sum(
            1 for row in rows if row["engine_truth"] and not row["autoeis_truth"]
        ),
        "discordant_autoeis_only": sum(
            1 for row in rows if row["autoeis_truth"] and not row["engine_truth"]
        ),
        "median_engine_rmse": statistics.median(row["engine_rmse"] for row in rows)
        if rows
        else None,
        "median_autoeis_rmse": statistics.median(row["autoeis_rmse"] for row in rows)
        if rows
        else None,
        "median_autoeis_seconds": statistics.median(
            entry["seconds"]
            for row in rows
            for entry in row.get("auto_rows", [])
            if isinstance(entry.get("seconds"), (int, float))
        )
        if any(
            isinstance(entry.get("seconds"), (int, float))
            for row in rows
            for entry in row.get("auto_rows", [])
        )
        else None,
        "total_autoeis_seconds": sum(
            entry["seconds"]
            for row in rows
            for entry in row.get("auto_rows", [])
            if isinstance(entry.get("seconds"), (int, float))
        ),
        "seed": SEED,
        "warmup": args.warmup,
        "samples": args.samples,
        "shared_circuits": SHARED,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = [
        "# Harmonized candidate set — workspace vs AutoEIS",
        "",
        f"Spectra: {summary['spectra']}.",
        f"Shared circuits: {', '.join(f'`{code}`' for code in SHARED)}.",
        "",
        "| metric | value |",
        "| --- | ---: |",
        f"| top-1 agreement | {summary['top1_agreement']}/{summary['spectra']} |",
        f"| engine top-1 = truth | {summary['engine_truth']}/{summary['spectra']} |",
        f"| AutoEIS top-1 = truth | {summary['autoeis_truth']}/{summary['spectra']} |",
        f"| median engine RMSE | {summary['median_engine_rmse']} |",
        f"| median AutoEIS RMSE | {summary['median_autoeis_rmse']} |",
        "",
        "Both tools fit the same candidate circuits to the same data. The",
        "workspace parameters come from the stored production report; AutoEIS",
        "starts from the same parameters and runs Bayesian inference. This is",
        "a ranking comparison on a shared set, not a native-workflow or a",
        "leaderboard comparison.",
        "",
    ]
    (out / "comparison.md").write_text("\n".join(lines))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
