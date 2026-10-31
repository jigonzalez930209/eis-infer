#!/usr/bin/env python3
"""D2 — alternative indistinguishability rules from stored fits.

Compares the selected fit with the next distinct topology the engine fitted
for the same spectrum. Both parameter vectors are stored, so the comparison
is a read-only recomputation; no refit is involved. The predictive
alternative (fit on a reduced grid, predict the rest) is implemented in the
frequency-holdout experiment, not here.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import circuits, metrics, provenance, reports
else:
    from . import circuits, metrics, provenance, reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "reevaluation" / "thresholds"
TAUS = (0.01, 0.02, 0.05, 0.1, 0.15)


def read_spectrum(report_dir: Path) -> tuple[list[float], list[complex]]:
    """Normalised spectrum stored next to the report."""
    path = report_dir / "normalized_spectrum.csv"
    if not path.exists():
        return [], []
    frequencies = []
    measured = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            frequencies.append(float(row["frequency_hz"]))
            measured.append(complex(float(row["z_re"]), float(row["z_im"])))
    return frequencies, measured


def selected_and_second(report: dict) -> tuple[dict | None, dict | None]:
    """Selected fit and the next fit with a different canonical topology."""
    decision = report.get("decision") or {}
    if decision.get("abstain") or not decision.get("selected"):
        return None, None
    selected_circuit = decision.get("selected_circuit")
    selected = reports.find_fit(report, selected_circuit)
    if selected is None:
        return None, None
    target = reports.canonical(selected_circuit)
    for row in report.get("ranked") or []:
        if row.get("discarded") or reports.canonical(row.get("circuit") or "") == target:
            continue
        alternative = reports.find_fit(report, row.get("circuit"))
        if alternative is not None:
            return selected, alternative
    return selected, None


def analyze() -> dict:
    historical = defaultdict(lambda: {"n": 0, "equivalent": 0})
    noise_rules = {
        c: defaultdict(lambda: {"n": 0, "equivalent": 0}) for c in (1.0, 2.0, 3.0)
    }
    rms_rules = {
        tau: defaultdict(lambda: {"n": 0, "equivalent": 0}) for tau in TAUS
    }
    differences = defaultdict(list)
    for bank in reports.discover_banks():
        if not bank.reports:
            continue
        for report_dir in bank.report_dirs:
            path = report_dir / "final_report.json"
            try:
                report = json.loads(path.read_text())
            except (OSError, json.JSONDecodeError):
                continue
            selected, alternative = selected_and_second(report)
            if selected is None or alternative is None:
                continue
            frequencies, measured = read_spectrum(report_dir)
            if not frequencies:
                continue
            params_selected = [item.get("value") for item in selected.get("parameters") or []]
            params_alternative = [
                item.get("value") for item in alternative.get("parameters") or []
            ]
            if not all(isinstance(value, (int, float)) for value in params_selected + params_alternative):
                continue
            result = circuits.response_difference(
                selected.get("circuit") or "",
                params_selected,
                alternative.get("circuit") or "",
                params_alternative,
                frequencies,
                measured,
            )
            selected_rmse = selected.get("relative_rmse")
            if not isinstance(selected_rmse, (int, float)):
                continue
            key = bank.split
            historical[key]["n"] += 1
            historical[key]["equivalent"] += int(result["max_absolute"] <= selected_rmse)
            differences[key].append(result["max_relative"])
            noise = ((report.get("quality") or {}).get("estimated_noise"))
            if isinstance(noise, (int, float)) and noise > 0:
                for c, table in noise_rules.items():
                    table[key]["n"] += 1
                    table[key]["equivalent"] += int(result["max_relative"] <= c * noise)
            for tau, table in rms_rules.items():
                table[key]["n"] += 1
                table[key]["equivalent"] += int(result["rms_relative"] <= tau)

    def collapse(table: dict) -> dict:
        return {
            name: {
                "n": value["n"],
                "equivalent": value["equivalent"],
                "rate": value["equivalent"] / value["n"] if value["n"] else None,
            }
            for name, value in table.items()
        }

    return {
        "historical_max_vs_selected_rms": collapse(historical),
        "noise_normalized": {str(c): collapse(table) for c, table in noise_rules.items()},
        "rms_vs_rms": {str(tau): collapse(table) for tau, table in rms_rules.items()},
        "median_max_relative": {
            str(key): statistics.median(values) for key, values in differences.items() if values
        },
        "note": (
            "The comparison is selected vs next distinct topology from the "
            "same stored report. The predictive alternative is the frequency-"
            "holdout experiment, not this table."
        ),
    }


def markdown(payload: dict) -> str:
    lines = [
        "# D2 — Indistinguishability rules",
        "",
        "Selected fit versus the next distinct topology, from stored parameters.",
        "",
        "| split | n | historical max <= selected RMS | RMS <= 1 % | RMS <= 2 % | RMS <= 5 % |",
        "| --- | ---: | --- | --- | --- | --- |",
    ]
    splits = sorted(payload["historical_max_vs_selected_rms"])
    for split in splits:
        row = payload["historical_max_vs_selected_rms"].get(split)
        if not row:
            continue
        def cell(table, label):
            entry = table.get(split)
            if not entry or not entry["n"]:
                return "NA"
            return f"{100.0 * entry['rate']:.1f} % ({entry['equivalent']}/{entry['n']})"
        lines.append(
            f"| {split} | {row['n']} | {cell(payload['historical_max_vs_selected_rms'], split)} | "
            f"{cell(payload['rms_vs_rms']['0.01'], split)} | "
            f"{cell(payload['rms_vs_rms']['0.02'], split)} | "
            f"{cell(payload['rms_vs_rms']['0.05'], split)} |"
        )
    lines += [
        "",
        "The historical rule compares a maximum absolute difference with a",
        "root-mean-square residual; it has no noise model and no uncertainty.",
        "The RMS-vs-RMS columns are the homogeneous alternative. The",
        "noise-normalized columns depend on the QC noise estimate and are in",
        "the JSON companion.",
        "",
        payload["note"],
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()
    payload = analyze()
    if args.out:
        args.out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
            operation_type="indistinguishability-recompute",
            refit=False,
            rerank=False,
        )
        provenance.write_json(OUT / "indistinguishability.json", payload, block)
        (OUT / "indistinguishability.md").write_text(markdown(payload))
        print(f"wrote {OUT / 'indistinguishability.md'}")
    else:
        print(json.dumps(payload, indent=2)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
