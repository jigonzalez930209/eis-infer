#!/usr/bin/env python3
"""Build the paper tables from the normalised outcomes.

The tables are separate questions, not one blended score (roadmap C3, U).
Every cell carries its numerator and denominator in the JSON companion; the
Markdown renders counts next to the percentage so a reader can recompute it.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports
else:
    from . import metrics, provenance, reports

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation"


def pct(value: dict) -> str:
    """A rate as `num/den (xx.x %)`, or `NA` with its denominator."""
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


def load_summary() -> dict:
    path = OUT / "reevaluation" / "summary.json"
    if not path.exists():
        raise SystemExit(f"missing {path.relative_to(ROOT)}; run scripts/evaluation/run.py")
    return json.loads(path.read_text())


def table_datasets(summary: dict) -> str:
    lines = [
        "# Table 1 — Datasets and evaluative role",
        "",
        "| bank | split | domain | reports | published label | reference | permitted claims |",
        "| --- | --- | --- | ---: | --- | --- | --- |",
    ]
    for name, meta in summary["banks_meta"].items():
        permitted = {
            "development-in-library": "development; canonical and class agreement",
            "synthetic-truth": "synthetic truth; canonical and class agreement",
            "internal-held-out-family": "held-out family; canonical/class, no tuning",
            "external-unlabeled": "coverage and predictive residuals only",
        }.get(meta["role"], "coverage only")
        lines.append(
            f"| `{name}` | {meta['split']} | {meta['domain']} | {meta['reports']} | "
            f"{'yes' if meta['label_eligible'] else 'label only (no circuit)'} | "
            f"{'fitted outside ranking' if meta['role'] != 'external-unlabeled' else 'none'} | "
            f"{permitted} |"
        )
    lines += [
        "",
        "A published label is an expression in `truth.csv`. Banks whose truth",
        "carries a condition label but no circuit are *external unlabeled*: no",
        "topological claim is made there. The four development banks with a",
        "circuit in the library (`batterydev500`, `corrosion-bayesian-sets`,",
        "`frozen500`) carry the canonical-agreement denominators; the",
        "literature-reference banks (`galeotti-lipo`, `leonardi-18650q`,",
        "`nrel-capacity-eis`, `single-dispersion`) only support reference-relative",
        "response claims.",
        "",
    ]
    return "\n".join(lines)


def table_decision(summary: dict) -> str:
    lines = [
        "# Table 2 — Decision state and coverage",
        "",
        "| bank | n | answered | Qualified | Rejected | coverage | non-identifiable among answered |",
        "| --- | ---: | ---: | ---: | ---: | --- | --- |",
    ]
    for name, bank in summary["banks"].items():
        counts = bank["counts"]
        lines.append(
            f"| `{name}` | {counts['total']} | {counts['answered']} | "
            f"{counts['qualified']} | {counts['rejected']} | "
            f"{pct(bank['coverage'])} | {pct(bank['non_identifiable_rate_answered'])} |"
        )
    pooled = summary["pooled"]["counts"]
    lines.append(
        f"| **all stored reports** | {pooled['total']} | {pooled['answered']} | "
        f"{pooled['qualified']} | {pooled['rejected']} | "
        f"{pct(summary['pooled']['coverage'])} | "
        f"{pct(summary['pooled']['non_identifiable_rate_answered'])} |"
    )
    lines += [
        "",
        "`Rejected` is the legacy abstention; it is never counted as a successful",
        "selection. `Qualified` is an answer with warnings, not an abstention.",
        "",
    ]
    return "\n".join(lines)


def table_agreement(summary: dict) -> str:
    lines = [
        "# Table 3 — Hierarchical agreement",
        "",
        "| split | answerable n | exact label | canonical label | class | "
        "response-equivalent | certified dominance | inconclusive |",
        "| --- | ---: | --- | --- | --- | --- | --- | ---: |",
    ]
    for split, bank in summary["splits"].items():
        counts = bank["counts"]
        inconclusive = counts["inconclusive_reference"] + counts["inconclusive_selected"]
        lines.append(
            f"| {split} | {counts['answered']} | {pct(bank['exact_label_agreement'])} | "
            f"{pct(bank['conditional_canonical_agreement'])} | "
            f"{pct(bank['conditional_class_agreement'])} | "
            f"{pct(bank['conditional_response_equivalence'])} | "
            f"{pct(bank['certified_reference_dominance'])} | {inconclusive} |"
        )
    lines += [
        "",
        "The first three columns are label questions and use only the spectra",
        "whose bank publishes a circuit. Response equivalence and certified",
        "dominance are reference-relative questions and use the spectra with a",
        "reference. `inconclusive` counts comparisons whose reference or selected",
        "fit is not certified; it is not a failure and it is not a success.",
        "",
    ]
    return "\n".join(lines)


def table_certified(summary: dict) -> str:
    lines = [
        "# Table 4 — Certified versus historical reference comparison (C2)",
        "",
        "| bank | n | certified refs | uncertified refs | historical A (all reports) | "
        "certified B (uncertified = failure) | conclusive-only C | inconclusive |",
        "| --- | ---: | ---: | ---: | --- | --- | --- | ---: |",
    ]
    for name, bank in summary["banks"].items():
        counts = bank["counts"]
        if not counts["reference_available"]:
            continue
        certified = counts["reference_certified"]
        uncertified = counts["reference_available"] - certified
        inconclusive = counts["inconclusive_reference"] + counts["inconclusive_selected"]
        answered = counts["answered"]
        resolved = max(0, answered - inconclusive)
        positive = counts["positive_certified"]
        c_rate = (
            f"{100.0 * positive / resolved:.1f} % ({positive}/{resolved})"
            if resolved
            else "NA (0/0)"
        )
        lines.append(
            f"| `{name}` | {counts['total']} | {certified} | {uncertified} | "
            f"{pct(bank['historical_clause_rate_all_reports'])} | "
            f"{pct(bank['positive_certified_response'])} | {c_rate} | {inconclusive} |"
        )
    lines += [
        "",
        "A) The historical rule, reproducing the published per-bank number:",
        "identity, indistinguishability or dominance over every report, with no",
        "convergence filter. B) The primary analysis: the same positive clauses,",
        "but an uncertified reference is not evidence and counts as a failure.",
        "C) The same analysis restricted to the answered spectra whose comparison",
        "is conclusive. Column C must never be quoted without the inconclusive",
        "count next to it: it is a conditional rate on a selected subset.",
        "",
    ]
    return "\n".join(lines)


def table_identifiability(summary: dict) -> str:
    lines = [
        "# Table 5 — Local covariance-based parameter-identifiability warning (E1)",
        "",
        "| bank | answered | non-identifiable | stalled | iteration cap | bound active | "
        "median condition indicator |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, bank in summary["banks"].items():
        counts = bank["counts"]
        lines.append(
            f"| `{name}` | {counts['answered']} | "
            f"{pct(bank['non_identifiable_rate_answered'])} | "
            f"{pct(bank['stalled_rate_answered'])} | "
            f"{pct(bank['iteration_cap_rate_answered'])} | "
            f"{pct(bank['bound_active_rate_answered'])} | - |"
        )
    lines += [
        "",
        "The warning is a local covariance-based heuristic, not a proof of",
        "structural identifiability (E1/E2). `stalled` and `iteration cap` are",
        "properties of the selected fit, not of the parameter covariance.",
        "",
    ]
    return "\n".join(lines)


def table_sensitivity(summary: dict) -> str:
    lines = [
        "# Table 6 — Denominator sensitivity",
        "",
        "| split | answered / total | historical (all reports) | historical (answered) | "
        "certified positive (answered) | inconclusive comparisons |",
        "| --- | --- | --- | --- | --- | ---: |",
    ]
    for split, bank in summary["splits"].items():
        counts = bank["counts"]
        inconclusive = counts["inconclusive_reference"] + counts["inconclusive_selected"]
        lines.append(
            f"| {split} | {counts['answered']}/{counts['total']} | "
            f"{pct(bank['historical_clause_rate_all_reports'])} | "
            f"{pct(bank['historical_clause_rate'])} | "
            f"{pct(bank['positive_certified_response'])} | {inconclusive} |"
        )
    lines += [
        "",
        "The difference between the first and second historical columns is the",
        "abstention policy of the old metric: the published rate divided by every",
        "report, so a Rejected spectrum could sit in the numerator. The primary",
        "analysis removes it.",
        "",
    ]
    return "\n".join(lines)


def write(output: Path, payload: dict) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(payload)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the Markdown files")
    args = parser.parse_args()
    summary = load_summary()
    tables = {
        "table1_datasets.md": table_datasets(summary),
        "table2_decision_coverage.md": table_decision(summary),
        "table3_hierarchical_agreement.md": table_agreement(summary),
        "table4_certified_references.md": table_certified(summary),
        "table5_identifiability.md": table_identifiability(summary),
        "table6_denominators.md": table_sensitivity(summary),
    }
    if args.write:
        for name, text in tables.items():
            write(OUT / "tables" / name, text)
        block = provenance.header(
            ROOT,
            inputs=[OUT / "reevaluation" / "summary.json"],
            operation_type="derive-tables-from-normalised-outcomes",
            refit=False,
            rerank=False,
        )
        provenance.write_json(
            OUT / "statistics" / "tables_manifest.json",
            {"tables": sorted(tables), "source": "reevaluation/summary.json"},
            block,
        )
        print(f"wrote {len(tables)} tables to paper-evaluation/tables")
    else:
        for name, text in tables.items():
            print(f"===== {name} =====\n{text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
