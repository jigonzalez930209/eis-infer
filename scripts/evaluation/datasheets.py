#!/usr/bin/env python3
"""Create one datasheet per evaluated bank (roadmap K1).

The datasheet combines the bank manifest, the truth table, the stored
reports and the documented role of the bank. Fields the source record does
not declare are written as ``unknown`` rather than guessed.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from . import provenance, reports

OUT = reports.ROOT / "paper-evaluation" / "manifests" / "datasets"


def load_manifest(bank: reports.Bank) -> dict:
    path = bank.directory / "manifest.json"
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text())
    except json.JSONDecodeError:
        return {}


def frequency_range(bank: reports.Bank) -> tuple[float, float] | None:
    """Min/max frequency observed in the stored reports."""
    low = None
    high = None
    for report_dir in bank.report_dirs:
        path = report_dir / "final_report.json"
        try:
            report = json.loads(path.read_text())
        except (OSError, json.JSONDecodeError):
            continue
        summary = report.get("input") or {}
        minimum = summary.get("frequency_min_hz")
        maximum = summary.get("frequency_max_hz")
        if isinstance(minimum, (int, float)):
            low = minimum if low is None else min(low, minimum)
        if isinstance(maximum, (int, float)):
            high = maximum if high is None else max(high, maximum)
    return (low, high) if low is not None and high is not None else None


def doi_from(text: str) -> str | None:
    match = re.search(r"10\.\d{4,9}/[^\s)+,;]+", text)
    return match.group(0) if match else None


def truth_summary(bank: reports.Bank) -> dict:
    labels = Counter(row.label for row in bank.truth.values() if row.label)
    expressions = Counter(row.expression for row in bank.truth.values() if row.expression)
    return {
        "rows": len(bank.truth),
        "with_label": sum(1 for row in bank.truth.values() if row.label),
        "with_circuit": sum(1 for row in bank.truth.values() if row.expression),
        "distinct_labels": len(labels),
        "distinct_circuits": len(expressions),
        "circuits": dict(expressions.most_common(20)),
    }


def datasheet(bank: reports.Bank) -> dict:
    manifest = load_manifest(bank)
    source = manifest.get("source") or manifest.get("generator") or "unknown"
    adapter = reports.ROOT / "scripts" / "adapters" / f"{bank.name.replace('-', '_')}.py"
    low, high = frequency_range(bank) or (None, None)
    role = bank.role
    development = bank.split in {"development"}
    metadata = {
        "bank": bank.name,
        "origin": source,
        "doi": doi_from(source),
        "license": manifest.get("license", "unknown (see source record)"),
        "spectra_in_bank": manifest.get("spectra", len(bank.truth)),
        "spectra_with_reports": bank.reports,
        "points_in_bank": manifest.get("points", "unknown"),
        "frequency_min_hz": low,
        "frequency_max_hz": high,
        "domain": bank.domain,
        "conditions": {
            "labels": list(manifest.get("labels", {}))[:20],
            "note": "condition labels from the source; not circuit truth"
            if not any(row.expression for row in bank.truth.values())
            else "condition labels plus published circuit expressions",
        },
        "preprocessing": {
            "adapter": str(adapter.relative_to(reports.ROOT)) if adapter.exists() else "not documented",
            "sign_convention": "Z'' < 0 for capacitive arcs",
            "frequency_units": "Hz",
        },
        "label": truth_summary(bank),
        "label_provenance": (
            "published circuit expression in truth.csv"
            if any(row.expression for row in bank.truth.values())
            else "condition label only; no circuit truth"
        ),
        "in_library": development,
        "contributed_to_heuristics": development,
        "contributed_to_thresholds": development,
        "evaluative_role": role,
        "split": bank.split,
        "checksums": {
            "spectra_sha256": manifest.get("spectra_sha256"),
            "truth_sha256": manifest.get("truth_sha256"),
            "source_sha256": manifest.get("source_sha256"),
        },
        "permitted_claims": (
            "development/canonical agreement and response adequacy"
            if development
            else "held-out response adequacy and coverage"
            if bank.split == "internal_held_out"
            else "coverage and predictive residuals only"
        ),
    }
    return metadata


def write_index(sheets: list[dict]) -> None:
    lines = [
        "# Dataset datasheets",
        "",
        "| bank | split | n | reports | circuit truth | frequency band (Hz) | source |",
        "| --- | --- | ---: | ---: | --- | --- | --- |",
    ]
    for sheet in sheets:
        band = (
            f"{sheet['frequency_min_hz']:.3g} – {sheet['frequency_max_hz']:.3g}"
            if sheet["frequency_min_hz"] is not None
            else "unknown"
        )
        lines.append(
            f"| `{sheet['bank']}` | {sheet['split']} | {sheet['spectra_in_bank']} | "
            f"{sheet['spectra_with_reports']} | "
            f"{'yes' if sheet['label']['with_circuit'] else 'no'} | {band} | "
            f"{sheet['origin'][:80]} |"
        )
    lines += [
        "",
        "The JSON file of each bank is the full datasheet. 'Contributed to",
        "heuristics/thresholds' is a design-history statement, not a",
        "statistical one; the held-out and external banks are never used to",
        "choose a rule.",
        "",
    ]
    (OUT / "INDEX.md").write_text("\n".join(lines))


def main() -> int:
    banks = [bank for bank in reports.discover_banks() if bank.reports]
    OUT.mkdir(parents=True, exist_ok=True)
    sheets = []
    block = provenance.header(
        reports.ROOT,
        inputs=[bank.directory / "manifest.json" for bank in banks],
        operation_type="dataset-datasheet",
        refit=False,
        rerank=False,
    )
    for bank in banks:
        sheet = datasheet(bank)
        provenance.write_json(OUT / f"{bank.name}.json", sheet, block)
        sheets.append(sheet)
    write_index(sheets)
    print(f"wrote {len(sheets)} datasheets to {OUT.relative_to(reports.ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
