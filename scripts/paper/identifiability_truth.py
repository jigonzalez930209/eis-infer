#!/usr/bin/env python3
"""Do the parameter states agree with the generating parameters?

The identifiability campaign includes synthetic `frozen500` spectra, whose
generating circuit and parameters are known (``datasets/banks/frozen500/
truth.csv``). For every Top-5 model whose canonical topology equals the
generating circuit, this script compares each estimated parameter with its true
value and summarises the relative error by diagnostic state. A useful screen
should give small errors for ``within_model_stable`` parameters and large or
erratic errors for ``not_identifiable`` ones. Writes
``paper/evidence/identifiability_truth.json``.

Usage:
    python3 scripts/paper/identifiability_truth.py
"""

from __future__ import annotations

import csv
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import reports  # noqa: E402

STATES = ROOT / "paper" / "evidence" / "identifiability_states" / "per_parameter.csv"
TRUTH = ROOT / "datasets" / "banks" / "frozen500" / "truth.csv"
OUT = ROOT / "paper" / "evidence" / "identifiability_truth.json"
SUFFIX = {"R": [""], "C": [""], "L": [""], "W": [""], "CPE": ["Q", "n"],
          "Wo": ["R", "tau"], "Ws": ["R", "tau"], "G": ["R", "tau"]}


def names(expression: str) -> list[str]:
    """Parameter names in the depth-first order of the expression."""
    out = []
    for element in re.findall(r"[A-Za-z]+\d+", expression):
        kind = re.match(r"[A-Za-z]+", element).group(0)
        out += [element if suffix == "" else f"{element}.{suffix}" for suffix in SUFFIX[kind]]
    return out


def main() -> int:
    with TRUTH.open(newline="") as handle:
        truth = {row["id"]: row for row in csv.DictReader(handle)}
    errors: dict[str, list[float]] = defaultdict(list)
    spectra = set()
    with STATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            bank, identifier = row["spectrum_id"].split("__", 1)
            if bank != "frozen500" or identifier not in truth:
                continue
            expression = truth[identifier]["expression"]
            if reports.canonical(row["circuit"]) != reports.canonical(expression):
                continue
            if row["circuit"] != expression:
                continue  # positional names are only comparable for the same spelling
            values = dict(zip(names(expression), json.loads(truth[identifier]["parameters"])))
            if row["parameter"] not in values or not row["value"]:
                continue
            true_value = values[row["parameter"]]
            if true_value == 0:
                continue
            errors[row["state"]].append(abs(float(row["value"]) - true_value) / abs(true_value))
            spectra.add(identifier)
    summary = {"spectra": len(spectra), "by_state": {}}
    for state, values in sorted(errors.items()):
        values.sort()
        summary["by_state"][state] = {
            "parameters": len(values),
            "median_relative_error": statistics.median(values),
            "p90_relative_error": values[int(0.9 * (len(values) - 1))],
            "within_10_percent": sum(1 for value in values if value <= 0.1),
        }
    summary["notes"] = ("Top-5 models whose circuit equals the generating expression; relative error "
                        "of each estimated parameter against the generating value.")
    OUT.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
