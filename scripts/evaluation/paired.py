#!/usr/bin/env python3
"""L4 — paired method comparisons on the stored reports.

Compares the production selection with the fixed-model, pure-AICc and
no-abstention baselines on the same spectra. The outcome is the canonical
label match (1/0); the interval is a paired bootstrap over spectra and the
discordant counts are reported for a McNemar-style reading.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports, run, thresholds
else:
    from . import metrics, provenance, reports, run, thresholds

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "statistics"


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def canonical(value: str | None) -> str:
    return reports.canonical(value or "")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--seed", type=int, default=20261026)
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    label = [
        row
        for row in rows
        if as_bool(row["answered"]) and as_bool(row["label_eligible"])
    ]
    reports_by_key = thresholds.load_reports()
    fixed = "R0-p(R1,CPE1)"
    pairs = {"B8_vs_B7": ([], []), "B8_vs_B6": ([], []), "B8_vs_B0": ([], [])}
    for row in label:
        truth = row["reference_expression"] or ""
        production = int(canonical(row["selected_model"]) == canonical(truth))
        no_abstention = int(
            canonical(row["selected_model"] or row["raw_aicc_winner"]) == canonical(truth)
        )
        report = reports_by_key.get((row["bank"], row["spectrum_id"]))
        if report:
            choice = thresholds.window_selection(thresholds.candidate_rows(report), 0.0)
            pure_aicc = int(
                choice is not None and canonical(choice["circuit"]) == canonical(truth)
            )
        else:
            pure_aicc = production
        fixed_match = int(canonical(fixed) == canonical(truth))
        pairs["B8_vs_B7"][0].append(production)
        pairs["B8_vs_B7"][1].append(no_abstention)
        pairs["B8_vs_B6"][0].append(production)
        pairs["B8_vs_B6"][1].append(pure_aicc)
        pairs["B8_vs_B0"][0].append(production)
        pairs["B8_vs_B0"][1].append(fixed_match)
    result = {}
    for name, (left, right) in pairs.items():
        if not left:
            continue
        difference = metrics.paired_mean_bootstrap(
            [float(value) for value in left],
            [float(value) for value in right],
            seed=args.seed,
            replicates=4000,
        )
        discordant_a = sum(1 for a, b in zip(left, right) if a and not b)
        discordant_b = sum(1 for a, b in zip(left, right) if b and not a)
        result[name] = {
            "n": len(left),
            "production_rate": sum(left) / len(left),
            "baseline_rate": sum(right) / len(right),
            "difference": difference,
            "discordant_production_only": discordant_a,
            "discordant_baseline_only": discordant_b,
        }
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
            operation_type="paired-bootstrap-stored",
            refit=False,
            rerank=True,
        )
        provenance.write_json(OUT / "paired.json", {"pairs": result}, block)
        (OUT / "paired.md").write_text(render(result))
        print(f"wrote {OUT / 'paired.json'}")
    else:
        print(json.dumps(result, indent=2))
    return 0


def render(result: dict) -> str:
    lines = [
        "# L4 — paired method comparisons",
        "",
        "| comparison | n | production | baseline | difference | 95 % interval | discordant (prod/baseline) |",
        "| --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for name, entry in result.items():
        interval = (
            f"[{entry['difference']['ci95_low']:.3f}, "
            f"{entry['difference']['ci95_high']:.3f}]"
        )
        lines.append(
            f"| {name} | {entry['n']} | {entry['production_rate']:.3f} | "
            f"{entry['baseline_rate']:.3f} | {entry['difference']['mean_difference']:.3f} | "
            f"{interval} | {entry['discordant_production_only']}/"
            f"{entry['discordant_baseline_only']} |"
        )
    lines += [
        "",
        "The outcome is the canonical label match on the answered, label-eligible",
        "spectra. The interval is a paired bootstrap over spectra; the discordant",
        "counts are the McNemar-style raw material. A paired interval is not a",
        "p-value and is not promoted to one.",
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())
