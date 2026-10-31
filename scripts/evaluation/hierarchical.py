#!/usr/bin/env python3
"""L3 — hierarchical bootstrap by bank and spectrum.

The development population has seven banks; resampling spectra alone
ignores the dependence inside a bank. This script resamples banks with
replacement, then spectra within each selected bank, for the development
rate. The held-out population has one bank, so its interval is the ordinary
per-spectrum bootstrap and is labelled as such.
"""

from __future__ import annotations

import argparse
import json
import random
import statistics
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation" / "statistics"
REPLICATES = 4000
SEED = 20261026


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def metric(rows: list[dict], name: str) -> tuple[int, int]:
    """Numerator/denominator of one metric on a row sample."""
    if name == "coverage":
        return sum(1 for row in rows if as_bool(row["answered"])), len(rows)
    if name == "canonical":
        eligible = [row for row in rows if as_bool(row["label_eligible"]) and as_bool(row["answered"])]
        return sum(1 for row in eligible if as_bool(row["canonical_match"])), len(eligible)
    if name == "cpr":
        reference = [row for row in rows if as_bool(row["reference_available"]) and as_bool(row["answered"])]
        positive = sum(
            1
            for row in reference
            if as_bool(row["response_equivalent"]) or as_bool(row["certified_reference_dominance"])
        )
        return positive, len(reference)
    if name == "non_identifiable":
        answered = [row for row in rows if as_bool(row["answered"])]
        return sum(
            1
            for row in answered
            if str(row["parameter_identifiable"]).strip().lower() == "false"
        ), len(answered)
    raise ValueError(name)


def hierarchical(rows: list[dict], name: str, generator: random.Random) -> dict:
    banks = defaultdict(list)
    for row in rows:
        banks[row["bank"]].append(row)
    names = sorted(banks)
    ratios = []
    for _ in range(REPLICATES):
        selected = [generator.choice(names) for _ in names]
        sample = []
        for bank in selected:
            pool = banks[bank]
            sample.extend(generator.choice(pool) for _ in range(len(pool)))
        numerator, denominator = metric(sample, name)
        if denominator:
            ratios.append(numerator / denominator)
    ratios.sort()
    numerator, denominator = metric(rows, name)
    return {
        "numerator": numerator,
        "denominator": denominator,
        "point": numerator / denominator if denominator else None,
        "ci95_low": ratios[int(0.025 * (len(ratios) - 1))] if ratios else None,
        "ci95_high": ratios[int(0.975 * (len(ratios) - 1))] if ratios else None,
        "banks": len(names),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    import csv

    path = ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"
    with path.open(newline="") as handle:
        if handle.readline().startswith("#"):
            handle.seek(0)
            next(handle)
        rows = list(csv.DictReader(handle))
    development = [row for row in rows if row["split"] == "development"]
    held = [row for row in rows if row["split"] == "internal_held_out"]
    generator = random.Random(SEED)
    names = ("coverage", "canonical", "cpr", "non_identifiable")
    payload = {
        "development_hierarchical": {
            name: hierarchical(development, name, generator) for name in names
        },
        "held_out_per_spectrum": {
            name: hierarchical(held, name, generator) for name in names
        },
        "note": (
            "Development resamples banks then spectra; with seven banks the "
            "bank-level interval is coarse. Held-out has one bank, so its "
            "interval is per-spectrum and optimistic under family dependence."
        ),
    }
    if args.write:
        (OUT / "hierarchical.json").write_text(json.dumps(payload, indent=2) + "\n")
        lines = [
            "# L3 — hierarchical bootstrap",
            "",
            "| population | metric | point | 95 % interval |",
            "| --- | --- | ---: | --- |",
        ]
        for population, key in (
            ("development (bank → spectra)", "development_hierarchical"),
            ("held-out (spectra)", "held_out_per_spectrum"),
        ):
            for name, entry in payload[key].items():
                interval = f"[{entry['ci95_low']:.3f}, {entry['ci95_high']:.3f}]"
                lines.append(
                    f"| {population} | {name} | {entry['point']:.3f} | {interval} |"
                )
        lines += ["", payload["note"], ""]
        (OUT / "hierarchical.md").write_text("\n".join(lines))
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
