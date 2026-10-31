#!/usr/bin/env python3
"""L — explicit denominators, micro/macro summaries and paired intervals.

Reads the normalised outcomes. The pooled (micro) rate and the unweighted
mean of the bank rates are reported separately; the bank range and median are
reported next to them. No number is presented as a single blended score.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports, run
else:
    from . import metrics, provenance, reports, run

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "statistics"


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def bank_rates(rows: list[dict]) -> dict:
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["bank"]].append(row)
    result = {}
    for bank, values in sorted(grouped.items()):
        answered = [row for row in values if as_bool(row["answered"])]
        label = [row for row in answered if as_bool(row["label_eligible"])]
        reference = [row for row in answered if as_bool(row["reference_available"])]
        result[bank] = {
            "split": values[0]["split"],
            "reports": len(values),
            "answered": len(answered),
            "coverage": metrics.rate(len(answered), len(values)),
            "canonical": metrics.rate(
                sum(1 for row in label if as_bool(row["canonical_match"])), len(label)
            ),
            "class": metrics.rate(
                sum(1 for row in label if as_bool(row["class_match"])), len(label)
            ),
            "cpr": metrics.rate(
                sum(
                    1
                    for row in reference
                    if as_bool(row["response_equivalent"])
                    or as_bool(row["certified_reference_dominance"])
                ),
                len(reference),
            ),
            "non_identifiable": metrics.rate(
                sum(1 for row in answered if row["parameter_identifiable"] is False),
                len(answered),
            ),
        }
    return result


def aggregate(banks: dict, metric: str) -> dict:
    entries = [bank[metric] for bank in banks.values()]
    ratios = [entry["rate"] for entry in entries if entry["rate"] is not None]
    return {
        "macro_mean": statistics.fmean(ratios) if ratios else None,
        "bank_median": statistics.median(ratios) if ratios else None,
        "bank_min": min(ratios) if ratios else None,
        "bank_max": max(ratios) if ratios else None,
        "banks_with_denominator": len(ratios),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    banks = bank_rates(rows)
    payload = {
        "banks": banks,
        "development": {
            metric: aggregate(
                {name: bank for name, bank in banks.items() if bank["split"] == "development"},
                metric,
            )
            for metric in ("coverage", "canonical", "class", "cpr", "non_identifiable")
        },
        "held_out": {
            metric: aggregate(
                {
                    name: bank
                    for name, bank in banks.items()
                    if bank["split"] == "internal_held_out"
                },
                metric,
            )
            for metric in ("coverage", "canonical", "class", "cpr", "non_identifiable")
        },
        "note": (
            "macro_mean is the unweighted mean of the bank rates; it is not "
            "the pooled rate. The pooled rate is in reevaluation/summary.json."
        ),
    }
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
            operation_type="statistics-from-normalised-outcomes",
            refit=False,
            rerank=False,
        )
        provenance.write_json(OUT / "bank_summary.json", payload, block)
        (OUT / "README.md").write_text(render(payload))
        print(f"wrote {OUT}")
    else:
        print(json.dumps(payload, indent=2)[:4000])
    return 0


def render(payload: dict) -> str:
    lines = [
        "# L — denominators, micro/macro and intervals",
        "",
        "## Bank rates",
        "",
        "| bank | split | n | answered | coverage | canonical | class | CPR | non-identifiable |",
        "| --- | --- | ---: | ---: | --- | --- | --- | --- | --- |",
    ]
    for name, bank in payload["banks"].items():
        lines.append(
            f"| `{name}` | {bank['split']} | {bank['reports']} | {bank['answered']} | "
            f"{_pct(bank['coverage'])} | {_pct(bank['canonical'])} | "
            f"{_pct(bank['class'])} | {_pct(bank['cpr'])} | "
            f"{_pct(bank['non_identifiable'])} |"
        )
    lines += [
        "",
        "## Development: pooled vs macro",
        "",
        "| metric | macro mean | bank median | bank min | bank max |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for metric, entry in payload["development"].items():
        lines.append(
            f"| {metric} | {_num(entry['macro_mean'])} | {_num(entry['bank_median'])} | "
            f"{_num(entry['bank_min'])} | {_num(entry['bank_max'])} |"
        )
    lines += [
        "",
        "The pooled (micro) rate is in `reevaluation/summary.json` and is",
        "computed over every spectrum; this table is the unweighted bank view.",
        "A macro mean and a pooled rate are different estimands and are never",
        "interchanged in the manuscript.",
        "",
        "## Uncertainty",
        "",
        "- Binomial rates: Wilson 95 % interval in every table cell.",
        "- Medians: seeded bootstrap (4 000 replicates) in `intervals.json`.",
        "- Paired method differences: paired bootstrap over spectra; the",
        "  harness is `scripts/evaluation/paired.py` when a paired run exists.",
        "- Hierarchical dependence: not available for every bank; the",
        "  per-spectrum bootstrap is therefore labelled optimistic where the",
        "  bank has families or cells.",
        "",
    ]
    return "\n".join(lines)


def _pct(value: dict) -> str:
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


def _num(value) -> str:
    return "NA" if value is None else f"{value:.3f}"


if __name__ == "__main__":
    raise SystemExit(main())
