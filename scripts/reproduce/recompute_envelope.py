#!/usr/bin/env python3
"""Recompute the raw-AICc Top-5 prediction envelope from stored reports.

The stored ``report_v2.json`` carries the AICc ranking and the split plan;
``final_report.json`` carries the fitted parameters. This script rebuilds the
envelope for the *raw AICc* Top-5 (before the parsimony policy) without
refitting. The selected-model prediction metrics are unchanged.

Usage:
    python3 scripts/reproduce/recompute_envelope.py \
        --runs /path/to/split_envelope_design/runs \
        --spectra datasets/campaigns/design_300/spectra \
        --output paper/evidence/split_envelope_design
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

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import circuits, reports  # noqa: E402

SCHEMES = (
    "interleaved",
    "block",
    "high-tail",
    "low-tail",
    "random-log-frequency",
    "leave-one-decade-out",
)


def load_spectrum(path: Path) -> tuple[list[float], list[complex]]:
    frequencies = []
    impedances = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            frequencies.append(float(row["frequency_hz"]))
            impedances.append(complex(float(row["z_re"]), float(row["z_im"])))
    return frequencies, impedances


def fit_for(fits: list[dict], circuit: str) -> dict | None:
    exact = [fit for fit in fits if (fit.get("circuit") or "").strip() == circuit.strip()]
    if exact:
        return exact[0]
    target = reports.canonical(circuit)
    expected = reports.parameter_count(circuit)
    same = [
        fit
        for fit in fits
        if reports.canonical(fit.get("circuit") or "") == target
        and len(fit.get("parameters") or []) == expected
    ]
    return same[0] if same else None


def raw_top5(entries: list[dict]) -> list[str]:
    rows = []
    for entry in entries:
        if entry.get("discarded") or not entry.get("converged"):
            continue
        aicc = entry.get("aicc")
        if aicc is not None:
            rows.append((float(aicc), entry.get("circuit") or "", entry.get("name") or ""))
    rows.sort(key=lambda item: (item[0], item[1]))
    models = []
    seen = set()
    for _, circuit, _ in rows:
        signature = reports.canonical(circuit)
        if signature in seen:
            continue
        seen.add(signature)
        models.append(circuit)
        if len(models) == 5:
            break
    return models


def envelope(models: list[str], fits: list[dict], frequencies: list[float], test_indices: list[int]):
    series = []
    for circuit in models:
        fit = fit_for(fits, circuit)
        if fit is None:
            continue
        parameters = [float(parameter["value"]) for parameter in fit.get("parameters") or []]
        series.append([circuits.impedance(circuit, parameters, frequencies[index]) for index in test_indices])
        if len(series) == 5:
            break
    if len(series) < 2:
        return None
    relative = []
    absolute = []
    for index in range(len(test_indices)):
        real = [model[index].real for model in series]
        imag = [model[index].imag for model in series]
        real_median = statistics.median(real)
        imag_median = statistics.median(imag)
        real_spread = max(real) - min(real)
        imag_spread = max(imag) - min(imag)
        absolute.extend([real_spread, imag_spread])
        relative.extend(
            [
                real_spread / max(abs(real_median), 1e-12),
                imag_spread / max(abs(imag_median), 1e-12),
            ]
        )
    return {
        "models": len(series),
        "median_relative_spread": statistics.median(relative) if relative else None,
        "max_relative_spread": max(relative) if relative else None,
        "median_absolute_spread": statistics.median(absolute) if absolute else None,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--spectra", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "paper" / "evidence" / "split_envelope_design")
    args = parser.parse_args()
    rows = []
    for scheme in SCHEMES:
        scheme_dir = args.runs / f"{scheme}-20"
        if not scheme_dir.is_dir():
            continue
        for report_path in sorted(scheme_dir.glob("*/report_v2.json")):
            spectrum_id = report_path.parent.name
            spectrum_path = args.spectra / f"{spectrum_id}.csv"
            if not spectrum_path.is_file():
                rows.append({"scheme": scheme, "spectrum_id": spectrum_id, "status": "no-spectrum"})
                continue
            frequencies, _ = load_spectrum(spectrum_path)
            report = json.loads(report_path.read_text())
            final = json.loads((report_path.parent / "final_report.json").read_text())
            split = report.get("split") or {}
            final_split = final.get("split") or {}
            test_indices = (split.get("plan") or {}).get("test_indices") or []
            models = raw_top5((report.get("ranking") or {}).get("entries") or [])
            metrics = envelope(models, final.get("fits") or [], frequencies, test_indices)
            decision = final.get("decision") or {}
            rows.append(
                {
                    "bank": spectrum_id.split("__", 1)[0],
                    "spectrum_id": spectrum_id,
                    "scheme": scheme,
                    "status": "ok" if metrics else "no-envelope",
                    "selected": decision.get("selected"),
                    "selected_circuit": decision.get("selected_circuit"),
                    "models": metrics["models"] if metrics else 0,
                    "test_points": final_split.get("test_points"),
                    "train_points": final_split.get("train_points"),
                    "strict_train_only": str(final_split.get("strict_train_only")).lower(),
                    "test_relative_rmse": final_split.get("test_relative_rmse"),
                    "median_relative_spread": metrics["median_relative_spread"] if metrics else None,
                    "max_relative_spread": metrics["max_relative_spread"] if metrics else None,
                    "median_absolute_spread": metrics["median_absolute_spread"] if metrics else None,
                    "decision_status": decision.get("status"),
                    "abstain": str(decision.get("abstain", False)).lower(),
                }
            )
    args.output.mkdir(parents=True, exist_ok=True)
    with (args.output / "results.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    ok = [row for row in rows if row["status"] == "ok"]
    by_scheme = defaultdict(list)
    for row in rows:
        by_scheme[row["scheme"]].append(row)
    summary = {
        "campaign": "native-top5-envelope",
        "role": "design",
        "sample": len({row["spectrum_id"] for row in rows}),
        "schemes": list(SCHEMES),
        "fraction": 0.2,
        "starts": 1024,
        "mode": "full",
        "runs": len(rows),
        "successful": len(ok),
        "status": {"ok": len(ok)},
        "notes": "1024 starts, full candidate mode, 300 design spectra, raw AICc Top-5 envelope on 20 % held-out points.",
        "by_scheme": {},
    }
    for scheme in SCHEMES:
        values = by_scheme.get(scheme, [])
        if not values:
            continue
        evaluated = [row for row in values if row["status"] == "ok"]
        def median(key):
            finite = [row[key] for row in evaluated if row[key] is not None]
            return statistics.median(finite) if finite else None
        summary["by_scheme"][scheme] = {
            "runs": len(values),
            "median_test_relative_rmse": median("test_relative_rmse"),
            "median_relative_spread": median("median_relative_spread"),
            "median_max_relative_spread": median("max_relative_spread"),
            "median_models": median("models"),
            "abstentions": sum(1 for row in values if row["abstain"] == "true"),
            "envelope_fraction": sum(
                1 for row in values if row["abstain"] == "false" and row["models"] >= 2
            )
            / len(values),
        }
    (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
