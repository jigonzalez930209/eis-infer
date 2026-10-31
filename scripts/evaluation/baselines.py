#!/usr/bin/env python3
"""B0, B6, B7 and B8 baselines from the stored reports.

- B0: always return the most frequent development model.
- B6: pure AICc, no parsimony window (re-rank of stored candidates).
- B7: no abstention; a Rejected spectrum is answered with its AICc winner.
- B8: the stored production selection.

The remaining F2 baselines (B1/B2/B5) need refits and live in
``baseline_runner.py``; B4 (no heuristics) and B3 (no DRT) need engine hooks
that do not exist, and are reported as blocked rather than approximated.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports, run, thresholds
else:
    from . import metrics, provenance, reports, run, thresholds

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "internal_baselines"


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def category(row: dict) -> str | None:
    """Stored difficulty category of one outcome row.

    Order matters: a bound parameter is the most specific category, then a
    non-identifiable vector, then a tie/degenerate selection.
    """
    bound = row["bound_active_count"]
    if bound not in (None, "", 0, "0", "None"):
        return "bound"
    identifiable = row["parameter_identifiable"]
    if identifiable is False or str(identifiable).strip().lower() == "false":
        return "non_identifiable"
    if as_bool(row["parsimony_moved"]) or as_bool(row["response_equivalent"]):
        return "degenerate"
    if as_bool(identifiable):
        return "identifiable"
    return None


def label_eligible(rows: list[dict]) -> list[dict]:
    return [row for row in rows if as_bool(row["label_eligible"])]


def most_frequent_model(rows: list[dict]) -> str:
    counts = Counter(
        row["selected_model"]
        for row in label_eligible(rows)
        if row["split"] == "development" and as_bool(row["answered"])
    )
    return counts.most_common(1)[0][0]


def agreement(rows: list[dict], model_for) -> dict:
    """Canonical agreement and class agreement for a model selector."""
    counters = defaultdict(lambda: {"total": 0, "canonical": 0, "class": 0})
    for row in rows:
        if not as_bool(row["label_eligible"]):
            continue
        model = model_for(row)
        if not model:
            continue
        label = row["reference_expression"] or ""
        counters[row["split"]]["total"] += 1
        if reports.canonical(model) == reports.canonical(label):
            counters[row["split"]]["canonical"] += 1
            counters[row["split"]]["class"] += 1
    return {
        split: {
            "total": value["total"],
            "canonical": metrics.rate(value["canonical"], value["total"]),
            "class": metrics.rate(value["class"], value["total"]),
        }
        for split, value in counters.items()
    }


def cpr(rows: list[dict], *, include_rejected: bool) -> dict:
    counters = defaultdict(lambda: {"total": 0, "positive": 0})
    for row in rows:
        if not as_bool(row["reference_available"]):
            continue
        if not include_rejected and not as_bool(row["answered"]):
            continue
        counters[row["split"]]["total"] += 1
        positive = as_bool(row["response_equivalent"]) or as_bool(
            row["certified_reference_dominance"]
        )
        if positive:
            counters[row["split"]]["positive"] += 1
    return {
        split: {
            "total": value["total"],
            "positive": metrics.rate(value["positive"], value["total"]),
        }
        for split, value in counters.items()
    }


def stored_aicc_winner(row: dict, reports_by_key: dict) -> str | None:
    report = reports_by_key.get((row["bank"], row["spectrum_id"]))
    if not report:
        return row["selected_model"] or row["raw_aicc_winner"] or None
    candidates = thresholds.candidate_rows(report)
    if not candidates:
        return None
    return candidates[0]["circuit"]


def window0_model(row: dict, reports_by_key: dict) -> str | None:
    report = reports_by_key.get((row["bank"], row["spectrum_id"]))
    if not report:
        return row["selected_model"] or None
    choice = thresholds.window_selection(thresholds.candidate_rows(report), 0.0)
    return choice["circuit"] if choice else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    reports_by_key = thresholds.load_reports()
    fixed = most_frequent_model(rows)

    b0 = {
        split: {**value, "class": None}
        for split, value in agreement(rows, lambda row: fixed).items()
    }
    b6_models = {
        (row["bank"], row["spectrum_id"]): window0_model(row, reports_by_key)
        for row in rows
    }
    b6 = agreement(rows, lambda row: b6_models.get((row["bank"], row["spectrum_id"])))
    b8 = agreement(rows, lambda row: row["selected_model"])
    b7 = agreement(
        rows,
        lambda row: row["selected_model"] or row["raw_aicc_winner"],
    )
    payload = {
        "B0_fixed_model": {"model": fixed, "agreement": b0, "coverage": 1.0},
        "B6_pure_aicc": {"agreement": b6, "coverage": _coverage(rows)},
        "B7_no_abstention": {
            "agreement": b7,
            "coverage": 1.0,
            "cpr": cpr(rows, include_rejected=True),
        },
        "B8_production": {
            "agreement": b8,
            "coverage": _coverage(rows),
            "cpr": cpr(rows, include_rejected=False),
        },
        "blocked": {
            "B1_single_start": "needs a refit sweep (baseline_runner.py)",
            "B2_multistart_no_structural": "needs a refit sweep (baseline_runner.py)",
            "B3_no_drt_candidates": "no engine switch for DRT-only candidates",
            "B4_no_heuristics": "no engine switch for the heuristic block",
            "B5_no_structural": "needs a refit sweep (baseline_runner.py)",
        },
    }
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
            operation_type="stored-baselines-and-rerank",
            refit=False,
            rerank=True,
        )
        provenance.write_json(OUT / "stored_baselines.json", payload, block)
        (OUT / "stored_baselines.md").write_text(render(payload))
        print(f"wrote {OUT}")
    else:
        print(json.dumps(payload, indent=2))
    return 0


def _coverage(rows: list[dict]) -> dict:
    counts = defaultdict(lambda: {"total": 0, "answered": 0})
    for row in rows:
        counts[row["split"]]["total"] += 1
        counts[row["split"]]["answered"] += int(as_bool(row["answered"]))
    return {
        split: {"total": value["total"], "answered": metrics.rate(value["answered"], value["total"])}
        for split, value in counts.items()
    }


def render(payload: dict) -> str:
    lines = [
        "# F2 — internal baselines (stored)",
        "",
        f"B0 fixed model: `{payload['B0_fixed_model']['model']}`",
        "",
        "| baseline | split | coverage | canonical label | class | CPR |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for name in ("B0_fixed_model", "B6_pure_aicc", "B7_no_abstention", "B8_production"):
        entry = payload[name]
        coverage = entry.get("coverage")
        cpr_entry = entry.get("cpr", {})
        for split in ("development", "internal_held_out"):
            agreement = entry["agreement"].get(split)
            if not agreement:
                continue
            if isinstance(coverage, dict):
                coverage_text = _pct(coverage[split]["answered"]) if split in coverage else "-"
            else:
                coverage_text = "100.0 %" if coverage == 1.0 else "-"
            cpr_text = _pct(cpr_entry[split]["positive"]) if split in cpr_entry else "-"
            class_text = _pct(agreement["class"]) if agreement.get("class") else "-"
            lines.append(
                f"| {name} | {split} | {coverage_text} | "
                f"{_pct(agreement['canonical'])} | {class_text} | {cpr_text} |"
            )
    lines += [
        "",
        "B0 is a context baseline, not a method. B6 re-ranks stored candidates",
        "with a zero parsimony window. B7 answers every spectrum with the stored",
        "selection or, on an abstention, the AICc winner; its coverage is 100 %",
        "by construction and its risk is the point. B8 is the stored production",
        "answer. B1/B2/B5 need refits and are in `baseline_runner.py`; B3/B4",
        "have no engine switch and are reported as blocked.",
        "",
    ]
    return "\n".join(lines)


def _pct(value: dict) -> str:
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


if __name__ == "__main__":
    raise SystemExit(main())
