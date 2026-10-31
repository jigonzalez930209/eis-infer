#!/usr/bin/env python3
"""G — AutoEIS same-topology fitting audit.

Runs AutoEIS Bayesian inference on the published circuit of a stratified
sample of `frozen500` (only R/C/CPE families, which AutoEIS can express
without a Warburg convention mismatch). The comparison measures the fitting
engine on the same topology and data; it is not an automated-selection
comparison.

Run with the AutoEIS environment:

    ~/.cache/eis-autoeis-venv/bin/python scripts/evaluation/autoeis_audit.py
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
OUT = ROOT / "paper-evaluation" / "external_tools" / "autoeis_same_topology"
FAMILIES = {"debye", "zarc", "debye2", "zarc2", "mixed", "blocking_c", "blocking_cpe"}
PER_FAMILY = 3
SEED = 42


def translate(expression: str) -> str:
    """Our DSL to AutoEIS CDC syntax (series `-`, parallel `[a,b]`)."""
    def convert(node: str) -> str:
        node = node.strip()
        if node.startswith("p(") and node.endswith(")"):
            inner = node[2:-1]
            parts, depth, current = [], 0, ""
            for character in inner:
                if character == "(":
                    depth += 1
                elif character == ")":
                    depth -= 1
                if character == "," and depth == 0:
                    parts.append(current)
                    current = ""
                else:
                    current += character
            parts.append(current)
            return "[" + ",".join(convert(part) for part in parts) + "]"
        # Split series at top level.
        parts, depth, current = [], 0, ""
        for character in node:
            if character == "(":
                depth += 1
            elif character == ")":
                depth -= 1
            if character == "-" and depth == 0:
                parts.append(current)
                current = ""
            else:
                current += character
        parts.append(current)
        if len(parts) > 1:
            return "-".join(convert(part) for part in parts)
        import re

        kind = re.match(r"[A-Za-z]+", node).group(0)
        name = re.sub(r"[A-Za-z]+", "", node)
        if kind == "CPE":
            return f"P{name}"
        return node

    return convert(expression)


def autoeis_params(expression: str, params: list[float]) -> dict:
    """Map our depth-first parameter list to AutoEIS p0 labels."""
    import re

    result = {}
    cursor = 0
    for token in re.findall(r"[A-Za-z]+\d+", expression):
        kind = re.match(r"[A-Za-z]+", token).group(0)
        name = re.sub(r"[A-Za-z]+", "", token)
        if kind in {"R", "C", "L"}:
            result[token] = params[cursor]
            cursor += 1
        elif kind == "CPE":
            result[f"P{name}w"] = params[cursor]
            result[f"P{name}n"] = params[cursor + 1]
            cursor += 2
        else:
            raise ValueError(f"AutoEIS audit does not translate {kind}")
    return result


def read_spectrum(identifier: str):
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
    frequencies = np.asarray([point[0] for point in points])
    measured = np.asarray([point[1] for point in points])
    return frequencies, measured


def truth_rows():
    rows = {}
    with (BANK / "truth.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            rows[row["id"]] = row
    return rows


def ours_oracle() -> dict:
    path = BANK / "ours.csv"
    rows = {}
    if not path.exists():
        return rows
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            rows[row["id"]] = float(row["rss_relative"])
    return rows


def main() -> int:
    import autoeis
    import numpy as np

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-family", type=int, default=PER_FAMILY)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    truth = truth_rows()
    oracle = ours_oracle()
    selected = []
    per_family: dict[str, int] = {}
    for identifier in sorted(truth):
        family = truth[identifier]["family"]
        if family not in FAMILIES:
            continue
        if per_family.get(family, 0) >= args.per_family:
            continue
        per_family[family] = per_family.get(family, 0) + 1
        selected.append(identifier)
    results = []
    for identifier in selected:
        row = truth[identifier]
        expression = row["expression"]
        params = [float(value) for value in json.loads(row["parameters"])]
        try:
            circuit = translate(expression)
            p0 = autoeis_params(expression, params)
        except (ValueError, IndexError) as error:
            results.append({"id": identifier, "status": f"translate: {error}"})
            continue
        frequencies, measured = read_spectrum(identifier)
        started = time.perf_counter()
        try:
            inference = autoeis.perform_bayesian_inference(
                circuit,
                frequencies,
                measured,
                p0=p0,
                num_warmup=50,
                num_samples=50,
                num_chains=1,
                parallel=False,
                progress_bar=False,
                seed=SEED,
                refine_p0=False,
            )[0]
        except Exception as error:  # noqa: BLE001 - record the tool failure
            results.append(
                {"id": identifier, "status": f"inference: {type(error).__name__}: {error}"}
            )
            continue
        elapsed = time.perf_counter() - started
        auto_params = {
            name: float(np.mean(values))
            for name, values in inference.samples.items()
            if not name.startswith("sigma")
        }
        # `InferenceResult.Z` is the input data, not the posterior prediction.
        # Build the prediction from the posterior mean and the circuit
        # expression, in the parser's own parameter order.
        from autoeis import parser as autoeis_parser
        from autoeis import utils as autoeis_utils

        labels = autoeis_parser.get_parameter_labels(circuit)
        means = [auto_params.get(label, 0.0) for label in labels]
        predicted = autoeis_utils.eval_circuit(
            circuit, frequencies, [np.array([value]) for value in means]
        )
        rss = float(np.mean(np.abs(measured - predicted) ** 2 / np.abs(measured) ** 2))
        # Recovery in the AutoEIS label order; the CPE Q/n map is exact.
        recovery = []
        for name, value in auto_params.items():
            truth_value = p0.get(name)
            if truth_value is None or abs(truth_value) <= 1e-12:
                continue
            recovery.append(abs(value - truth_value) / abs(truth_value))
        results.append(
            {
                "id": identifier,
                "family": row["family"],
                "ours_expression": expression,
                "autoeis_circuit": circuit,
                "status": "ok",
                "converged": bool(inference.converged),
                "divergences": int(inference.num_divergences),
                "relative_rss": rss,
                "auto_relative_rmse": math.sqrt(rss),
                "max_parameter_recovery": max(recovery) if recovery else None,
                "seconds": elapsed,
                # `rss_relative` in ours.csv is the relative RMSE (the
                # preprint tables document this); its square is the mean
                # square. Keep the RMSE for a like-for-like comparison.
                "ours_oracle_relative_rmse": oracle.get(identifier),
            }
        )
    fieldnames = [
        "id",
        "family",
        "ours_expression",
        "autoeis_circuit",
        "status",
        "converged",
        "divergences",
        "relative_rss",
        "auto_relative_rmse",
        "max_parameter_recovery",
        "seconds",
        "ours_oracle_relative_rmse",
    ]
    with (out / "results.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results)
    ok = [row for row in results if row.get("status") == "ok"]
    summary = {
        "attempted": len(results),
        "successful": len(ok),
        "failed": [row for row in results if row.get("status") != "ok"],
        "median_auto_relative_rss": statistics.median(row["relative_rss"] for row in ok)
        if ok
        else None,
        "median_auto_relative_rmse": statistics.median(
            row["auto_relative_rmse"] for row in ok
        )
        if ok
        else None,
        "median_ours_oracle_relative_rmse": statistics.median(
            row["ours_oracle_relative_rmse"]
            for row in ok
            if row.get("ours_oracle_relative_rmse") is not None
        )
        if any(row.get("ours_oracle_relative_rmse") is not None for row in ok)
        else None,
        "median_parameter_recovery": statistics.median(
            row["max_parameter_recovery"]
            for row in ok
            if row.get("max_parameter_recovery") is not None
        )
        if any(row.get("max_parameter_recovery") is not None for row in ok)
        else None,
        "median_seconds": statistics.median(row["seconds"] for row in ok) if ok else None,
        "seed": SEED,
        "warmup": 50,
        "samples": 50,
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    lines = [
        "# AutoEIS same-topology audit",
        "",
        f"Attempted {summary['attempted']}, successful {summary['successful']}.",
        "",
        "| metric | value |",
        "| --- | ---: |",
        f"| median auto relative RSS (mean squared) | {summary['median_auto_relative_rss']} |",
        f"| median auto relative RMSE | {summary['median_auto_relative_rmse']} |",
        f"| median our oracle relative RMSE | {summary['median_ours_oracle_relative_rmse']} |",
        f"| median parameter recovery | {summary['median_parameter_recovery']} |",
        f"| median seconds per inference | {summary['median_seconds']} |",
        "",
        "The circuit is the published truth of each synthetic spectrum, translated",
        "to AutoEIS CDC syntax. Both engines fit the same topology and the same",
        "data; the comparison is a fitting-engine control, not an automated",
        "model-selection comparison. AutoEIS is a Bayesian inference, so its",
        "point estimate is the posterior mean, not a CNLS optimum.",
        "",
    ]
    (out / "comparison.md").write_text("\n".join(lines))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
