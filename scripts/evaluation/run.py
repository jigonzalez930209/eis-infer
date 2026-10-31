#!/usr/bin/env python3
"""Command-line entry point of the evaluation layer.

Commands:

``outcomes``
    Read every stored report and write ``outcomes.csv`` plus the aggregated
    ``summary.json``. No refit, no rerank.

``diagnostics``
    Write one ``fit_diagnostics.json`` sidecar per stored selected fit.

``all``
    ``outcomes`` plus ``diagnostics``.

The command is deterministic for a fixed report tree. The only timestamps
are the provenance fields.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in {None, ""}:  # executed as `python3 scripts/evaluation/run.py`
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, outcomes, provenance, reports
else:
    from . import metrics, outcomes, provenance, reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation"

FIELDS = [
    "bank",
    "split",
    "domain",
    "role",
    "spectrum_id",
    "report_path",
    "decision_status",
    "answered",
    "candidate_exists",
    "selected_model",
    "raw_aicc_winner",
    "parsimony_moved",
    "reference_available",
    "reference_kind",
    "reference_expression",
    "reference_fit_certified",
    "reference_stalled",
    "reference_iterations",
    "selection_fit_certified",
    "label_eligible",
    "exact_match",
    "canonical_match",
    "class_match",
    "response_equivalent",
    "identity",
    "dominance_claim",
    "historical_clause",
    "certified_reference_dominance",
    "uncertified_reference_comparison",
    "outcome_class",
    "parameter_identifiable",
    "termination_reason",
    "stalled",
    "iteration_cap_reached",
    "gradient_norm",
    "step_norm",
    "objective_change_last_k",
    "bound_active_count",
    "normal_matrix_condition_indicator",
    "selected_relative_rmse",
    "reference_relative_rmse",
    "delta_aicc",
    "reference_delta_aicc",
    "warnings",
]


def load_outcomes(banks: list[reports.Bank]) -> list[dict]:
    """Reads every report of every bank into the C1 schema."""
    rows: list[dict] = []
    for bank in banks:
        for report_dir in bank.report_dirs:
            report_path = report_dir / "final_report.json"
            try:
                report = json.loads(report_path.read_text())
            except (OSError, json.JSONDecodeError) as error:
                print(f"skip {report_path}: {error}", file=sys.stderr)
                continue
            rows.append(outcomes.outcome_for(bank, report_dir, report).as_dict())
    rows.sort(key=lambda row: (row["split"], row["bank"], row["spectrum_id"]))
    return rows


def write_outcomes(banks: list[reports.Bank]) -> list[dict]:
    """Writes the per-spectrum outcomes and the aggregate summary."""
    rows = load_outcomes(banks)
    paths = [bank.directory / "truth.csv" for bank in banks]
    block = provenance.header(
        ROOT,
        inputs=[path for path in paths if path.exists()],
        operation_type="read-stored-reports",
        refit=False,
        rerank=False,
        notes="Outcome schema of roadmap C1; decisions are not changed.",
    )
    provenance.write_csv(OUT / "reevaluation" / "outcomes.csv", FIELDS, rows, block)
    summary = metrics.group(rows)
    summary["_provenance"] = block
    summary["banks_meta"] = {
        bank.name: {
            "split": bank.split,
            "domain": bank.domain,
            "role": bank.role,
            "reports": bank.reports,
            "truth_rows": len(bank.truth),
            "label_eligible": any(row.expression for row in bank.truth.values()),
        }
        for bank in banks
    }
    provenance.write_json(OUT / "reevaluation" / "summary.json", summary, block)
    return rows


def write_diagnostics(rows: list[dict]) -> None:
    """Writes one sidecar per answered spectrum with the available diagnostics."""
    directory = OUT / "reevaluation" / "fit_diagnostics"
    directory.mkdir(parents=True, exist_ok=True)
    paths = []
    count = 0
    for row in rows:
        if not row["answered"]:
            continue
        payload = {
            "bank": row["bank"],
            "spectrum_id": row["spectrum_id"],
            "selected_model": row["selected_model"],
            "termination_reason": row["termination_reason"],
            "stalled": _json_nullable(row["stalled"]),
            "iteration_cap_reached": _json_nullable(row["iteration_cap_reached"]),
            "gradient_norm": _json_nullable(row["gradient_norm"]),
            "step_norm": _json_nullable(row["step_norm"]),
            "objective_change_last_k": _json_nullable(row["objective_change_last_k"]),
            "bound_active_count": _json_nullable(row["bound_active_count"]),
            "normal_matrix_condition_indicator": _json_nullable(
                row["normal_matrix_condition_indicator"]
            ),
            "reference_fit_certified": row["reference_fit_certified"],
            "note": (
                "Fields absent from stored reports are null; the sidecar is "
                "complete for runs that write the full fit diagnostics."
            ),
        }
        path = directory / f"{row['bank']}__{row['spectrum_id']}.json"
        path.write_text(json.dumps(payload, indent=2) + "\n")
        paths.append(path)
        count += 1
    index = {
        "generated": count,
        "directory": str(directory.relative_to(ROOT)),
        "fields_available": [
            "termination_reason",
            "stalled",
            "iteration_cap_reached",
            "bound_active_count",
            "normal_matrix_condition_indicator",
        ],
        "fields_pending_engine_support": [
            "gradient_norm",
            "step_norm",
            "objective_change_last_k",
        ],
    }
    (directory / "index.json").write_text(json.dumps(index, indent=2) + "\n")


def _json_nullable(value):
    return None if value == "" else value


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", choices=["outcomes", "diagnostics", "all"])
    parser.add_argument(
        "--bank",
        action="append",
        default=[],
        help="restrict to a bank name (repeatable)",
    )
    args = parser.parse_args()

    banks = reports.discover_banks()
    if args.bank:
        wanted = set(args.bank)
        banks = [bank for bank in banks if bank.name in wanted]
        missing = wanted - {bank.name for bank in banks}
        if missing:
            parser.error(f"unknown or report-less banks: {sorted(missing)}")
    if not banks:
        parser.error("no stored reports found under benchmarks/")

    rows = write_outcomes(banks)
    if args.command in {"diagnostics", "all"}:
        write_diagnostics(rows)
    total = len(rows)
    answered = sum(1 for row in rows if row["answered"])
    print(
        f"outcomes: {total} reports, {answered} answered "
        f"({100.0 * answered / total:.1f} %), {len(banks)} banks"
    )
    print(f"written to {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
