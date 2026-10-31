#!/usr/bin/env python3
"""Validate the public contracts used by the paper release.

Checks the results registry against its schema and verifies that every
decision contract exposes the same eleven descriptive states.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:  # pragma: no cover - dependency is in requirements.txt
    print("FAIL: install jsonschema (python3 -m pip install -r requirements.txt)", file=sys.stderr)
    raise SystemExit(1)

ROOT = Path(__file__).resolve().parent.parent.parent

SNAKE = {
    "stable_selection",
    "ambiguous_selection",
    "no_consensus",
    "library_insufficient",
    "data_invalid",
    "train_subset_insufficient",
    "prediction_unstable",
    "predictively_equivalent",
    "parameters_not_identifiable",
    "topology_dependent",
    "optimization_unresolved",
}
CAMEL = {
    "StableSelection",
    "AmbiguousSelection",
    "NoConsensus",
    "LibraryInsufficient",
    "DataInvalid",
    "TrainSubsetInsufficient",
    "PredictionUnstable",
    "PredictivelyEquivalent",
    "ParametersNotIdentifiable",
    "TopologyDependent",
    "OptimizationUnresolved",
}


def walk_enums(value):
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "enum" and isinstance(child, list):
                yield child
            yield from walk_enums(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_enums(child)


def main() -> int:
    failures = []
    try:
        registry = json.loads((ROOT / "paper/results_registry.json").read_text())
        schema = json.loads((ROOT / "paper/results_registry.schema.json").read_text())
        jsonschema.validate(registry, schema)
    except Exception as error:  # noqa: BLE001 - a contract failure is the report
        failures.append(f"results_registry: {error}")

    for relative, expected, label in (
        ("schemas/result.schema.json", SNAKE, "snake_case"),
        ("schemas/decision-state.schema.json", SNAKE, "snake_case"),
        ("schemas/decision-state-extended.schema.json", SNAKE, "snake_case"),
        ("schemas/model-set-decision.schema.json", CAMEL, "CamelCase"),
    ):
        try:
            payload = json.loads((ROOT / relative).read_text())
            found = set()
            for enum in walk_enums(payload):
                if enum and set(enum) & expected:
                    found |= set(enum)
            missing = expected - found
            if missing:
                failures.append(f"{relative}: missing {label} states {sorted(missing)}")
        except Exception as error:  # noqa: BLE001
            failures.append(f"{relative}: {error}")

    missing_sources = []
    for entry in registry.get("entries", []):
        for relative in entry.get("source", {}).get("files", []):
            if not (ROOT / relative).is_file():
                missing_sources.append(f"{entry['id']}: {relative}")
    if missing_sources:
        failures.append(f"registry sources missing: {missing_sources[:5]}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("schema contracts: PASS (registry sources + 11 decision states)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
