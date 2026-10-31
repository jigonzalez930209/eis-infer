#!/usr/bin/env python3
"""Certified-reference sensitivity (roadmap C2) and denominator audit.

Reads the normalised outcomes and writes the three analyses the roadmap
requires: the historical rule (A), uncertified-as-failure (B) and
uncertified-as-inconclusive (C). The conditional rate C is always printed
with its inconclusive count.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports
else:
    from . import metrics, provenance, reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "reevaluation"


def load_rows() -> list[dict]:
    path = OUT / "outcomes.csv"
    if not path.exists():
        raise SystemExit(f"missing {path}; run scripts/evaluation/run.py all")
    rows = []
    with path.open(newline="") as handle:
        header = next(handle, "")
        if header.startswith("#"):
            # The provenance comment is the first line; the field names are
            # the next one.
            import csv

            reader = csv.DictReader(handle)
        else:
            import csv

            handle.seek(0)
            reader = csv.DictReader(handle)
        for row in reader:
            rows.append(row)
    return rows


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def summarize(rows: list[dict]) -> dict:
    by_bank: dict[str, dict] = defaultdict(
        lambda: {
            "total": 0,
            "answered": 0,
            "reference_available": 0,
            "reference_certified": 0,
            "certified_answered": 0,
            "uncertified_answered": 0,
            "positive_certified": 0,
            "certified_classes": Counter(),
            "uncertified_classes": Counter(),
            "historical_positive": 0,
            "inconclusive": 0,
            "selection_uncertified": 0,
            "reference_not_converged": 0,
            "neither": 0,
        }
    )
    for row in rows:
        bank = by_bank[row["bank"]]
        bank["total"] += 1
        answered = as_bool(row["answered"])
        if answered:
            bank["answered"] += 1
        if not as_bool(row["reference_available"]):
            continue
        bank["reference_available"] += 1
        if as_bool(row["historical_clause"]):
            bank["historical_positive"] += 1
        if not answered:
            continue
        # The primary CPR counts identity, canonical equivalence and
        # indistinguishability whether or not the separate reference fit
        # converged: those clauses do not claim dominance. Certified
        # dominance additionally requires the reference fit.
        if as_bool(row["response_equivalent"]) or as_bool(
            row["certified_reference_dominance"]
        ):
            bank["positive_certified"] += 1
        if as_bool(row["reference_fit_certified"]):
            bank["reference_certified"] += 1
            bank["certified_answered"] += 1
            bank["certified_classes"][row["outcome_class"]] += 1
        else:
            bank["uncertified_answered"] += 1
            bank["uncertified_classes"][row["outcome_class"]] += 1
            if row["outcome_class"] == "inconclusive_reference_uncertified":
                bank["reference_not_converged"] += 1
            if row["outcome_class"] == "inconclusive_selected_uncertified":
                bank["selection_uncertified"] += 1
        if row["outcome_class"] in {
            "inconclusive_reference_uncertified",
            "inconclusive_selected_uncertified",
        }:
            bank["inconclusive"] += 1
        if row["outcome_class"] == "neither":
            bank["neither"] += 1

    result = {}
    for name, bank in sorted(by_bank.items()):
        if not bank["reference_available"]:
            continue
        resolved = max(0, bank["answered"] - bank["inconclusive"])
        result[name] = {
            **{k: v for k, v in bank.items() if not k.endswith("classes")},
            "certified_classes": dict(bank["certified_classes"]),
            "uncertified_classes": dict(bank["uncertified_classes"]),
            "sensitivity_A_historical": metrics.rate(
                bank["historical_positive"], bank["total"]
            ),
            "sensitivity_B_uncertified_failure": metrics.rate(
                bank["positive_certified"], bank["answered"]
            ),
            "sensitivity_C_conclusive_only": metrics.rate(
                bank["positive_certified"], resolved
            ),
            "uncertified_comparison_rate": metrics.rate(
                bank["inconclusive"], bank["answered"]
            ),
            "certified_dominance_among_certified": metrics.rate(
                bank["certified_classes"].get("certified_dominance", 0),
                bank["certified_answered"],
            ),
        }
    return result


def markdown(result: dict) -> str:
    lines = [
        "# Certified-reference reanalysis (C2)",
        "",
        "| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |",
        "| --- | ---: | ---: | ---: | --- | --- | --- | ---: |",
    ]
    for name, entry in result.items():
        a = entry["sensitivity_A_historical"]
        b = entry["sensitivity_B_uncertified_failure"]
        c = entry["sensitivity_C_conclusive_only"]
        lines.append(
            f"| `{name}` | {entry['answered']} | {entry['reference_certified']} | "
            f"{entry['positive_certified']} | {_pct(a)} | {_pct(b)} | "
            f"{_pct(c)} | {entry['inconclusive']} |"
        )
    lines += [
        "",
        "A is the historical rule and reproduces the published per-bank",
        "number. B is the primary analysis: an uncertified reference is not",
        "evidence and counts as a failure. C is conditional on the comparison",
        "being conclusive; it must never be quoted without the inconclusive",
        "count. The certified classes are the exclusive partition inside the",
        "certified subset.",
        "",
    ]
    return "\n".join(lines)


def _pct(value: dict) -> str:
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = load_rows()
    result = summarize(rows)
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[OUT / "outcomes.csv"],
            operation_type="certified-reference-reanalysis",
            refit=False,
            rerank=False,
        )
        provenance.write_json(OUT / "certified_references.json", {"banks": result}, block)
        (OUT / "certified_references.md").write_text(markdown(result))
        print(f"wrote {OUT / 'certified_references.json'}")
    else:
        print(markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
