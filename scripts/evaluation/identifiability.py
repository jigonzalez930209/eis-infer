#!/usr/bin/env python3
"""Local covariance-based identifiability sensitivity (roadmap E1).

The engine stores each selected fit's parameter values, standard errors,
bound flags, correlations and the normal-matrix condition indicator. This
script recomputes the vector-level warning at several relative-error
thresholds and counts the failure reasons. It does not refit and it does not
claim structural identifiability.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import provenance, reports
else:
    from . import provenance, reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "identifiability"
RATIOS = (0.2, 0.3, 0.5, 1.0)


def selected_fit(report: dict) -> dict | None:
    decision = report.get("decision") or {}
    if decision.get("abstain") or not decision.get("selected"):
        return None
    return reports.find_fit(
        report,
        decision.get("selected_circuit"),
        converged=None,
    )


def parameter_reasons(parameter: dict) -> list[str]:
    """Failure reasons of one parameter at the shipped ratio."""
    reasons = []
    value = parameter.get("value")
    error = parameter.get("std_error")
    if parameter.get("at_bound"):
        reasons.append("bound")
    if error is None:
        reasons.append("covariance_unavailable")
    else:
        try:
            error = float(error)
        except (TypeError, ValueError):
            reasons.append("non_numeric_error")
            return reasons
        if not math.isfinite(error):
            reasons.append("non_finite_error")
        elif not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            reasons.append("invalid_value")
        elif abs(float(value)) <= 1e-12:
            reasons.append("value_near_zero")
        elif error / abs(float(value)) > 0.5:
            reasons.append("relative_error_above_threshold")
    if parameter.get("identifiable") is False and not reasons:
        reasons.append("stored_flag_false")
    return reasons


def vector_identifiable(fit: dict, ratio: float) -> bool:
    for parameter in fit.get("parameters") or []:
        if parameter.get("at_bound"):
            return False
        error = parameter.get("std_error")
        value = parameter.get("value")
        if error is None or not isinstance(value, (int, float)):
            return False
        try:
            error = float(error)
        except (TypeError, ValueError):
            return False
        if not math.isfinite(error) or not math.isfinite(float(value)):
            return False
        if abs(float(value)) <= 1e-12:
            return False
        if error / abs(float(value)) > ratio:
            return False
    return True


def analyze() -> dict:
    ratios = {
        str(ratio): defaultdict(lambda: {"answered": 0, "identifiable": 0})
        for ratio in RATIOS
    }
    reasons = Counter()
    conditions = []
    per_bank = defaultdict(lambda: {"answered": 0, "parameters": 0, "flagged": 0})
    for bank in reports.discover_banks():
        if not bank.reports:
            continue
        for report_dir in bank.report_dirs:
            path = report_dir / "final_report.json"
            try:
                report = json.loads(path.read_text())
            except (OSError, json.JSONDecodeError):
                continue
            fit = selected_fit(report)
            if fit is None:
                continue
            for ratio, table in ratios.items():
                for key in (bank.name, bank.split):
                    table[key]["answered"] += 1
                    table[key]["identifiable"] += int(vector_identifiable(fit, float(ratio)))
            parameters = fit.get("parameters") or []
            per_bank[bank.name]["answered"] += 1
            per_bank[bank.name]["parameters"] += len(parameters)
            flagged = 0
            for parameter in parameters:
                parameter_flags = parameter_reasons(parameter)
                reasons.update(parameter_flags)
                if parameter_flags:
                    flagged += 1
            per_bank[bank.name]["flagged"] += flagged
            condition = fit.get("condition_estimate")
            if isinstance(condition, (int, float)) and math.isfinite(condition):
                conditions.append(float(condition))
    conditions.sort()
    return {
        "ratios": {
            ratio: {
                key: {
                    "answered": value["answered"],
                    "identifiable": value["identifiable"],
                    "rate": (
                        value["identifiable"] / value["answered"]
                        if value["answered"]
                        else None
                    ),
                }
                for key, value in table.items()
            }
            for ratio, table in ratios.items()
        },
        "parameter_failure_reasons": dict(reasons),
        "per_bank": dict(per_bank),
        "condition_indicator": {
            "n": len(conditions),
            "median": conditions[len(conditions) // 2] if conditions else None,
            "p95": conditions[int(0.95 * (len(conditions) - 1))] if conditions else None,
            "max": conditions[-1] if conditions else None,
        },
        "note": (
            "The warning is a local covariance heuristic. Bound flags, missing "
            "covariance, non-finite errors and values near zero are counted "
            "separately. Structural identifiability is not claimed."
        ),
    }


def markdown(payload: dict) -> str:
    lines = [
        "# E1 — Local identifiability threshold sensitivity",
        "",
        "| ratio | split | vector identifiable |",
        "| ---: | --- | --- |",
    ]
    for ratio, table in payload["ratios"].items():
        for split in ("development", "internal_held_out", "external_unlabeled"):
            entry = table.get(split)
            if not entry or not entry["answered"]:
                continue
            lines.append(
                f"| {ratio} | {split} | {100.0 * entry['rate']:.1f} % "
                f"({entry['identifiable']}/{entry['answered']}) |"
            )
    lines += [
        "",
        "## Parameter-level failure reasons",
        "",
        "| reason | count |",
        "| --- | ---: |",
    ]
    for reason, count in sorted(payload["parameter_failure_reasons"].items()):
        lines.append(f"| {reason} | {count} |")
    condition = payload["condition_indicator"]
    lines += [
        "",
        "## Normal-matrix condition indicator",
        "",
        f"- spectra with an indicator: {condition['n']}",
        f"- median: {condition['median']}",
        f"- p95: {condition['p95']}",
        f"- max: {condition['max']}",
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
        OUT.mkdir(parents=True, exist_ok=True)
        block = provenance.header(
            ROOT,
            inputs=[path / "final_report.json" for path in []],
            operation_type="identifiability-threshold-recompute",
            refit=False,
            rerank=False,
        )
        provenance.write_json(OUT / "identifiability.json", payload, block)
        (OUT / "identifiability.md").write_text(markdown(payload))
        print(f"wrote {OUT}")
    else:
        print(json.dumps(payload, indent=2)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
