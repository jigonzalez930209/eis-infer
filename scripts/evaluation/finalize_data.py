#!/usr/bin/env python3
"""Build the final roadmap artifacts from the canonical evaluation data.

The script reads the stored outcomes, the seed campaign, the frequency
holdout, the baseline tables and the external-tool summaries. It never
refits or changes a stored decision. Every output carries the provenance
header written by :mod:`evaluation.provenance`.

Run:
    python3 scripts/evaluation/finalize_data.py --write
    python3 scripts/evaluation/finalize_data.py --check
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation import (  # noqa: E402
    audit_consistency,
    frequency_holdout,
    provenance,
    reports,
    run,
    runner,
    stability_analysis,
    thresholds,
)

OUT = ROOT / "paper-evaluation"
OUTCOMES = OUT / "reevaluation" / "outcomes.csv"
SEED_RESULTS = OUT / "robustness" / "seeds" / "results.jsonl"
HOLDOUT_RESULTS = OUT / "robustness" / "frequency_holdout" / "results.jsonl"


def as_bool(value) -> bool:
    """Parse the CSV/JSON boolean convention used by the evaluation layer."""
    return str(value).strip().lower() == "true"


def write_csv(path: Path, fields: list[str], rows: list[dict], block: dict) -> None:
    """Write a provenance-prefixed CSV."""
    provenance.write_csv(path, fields, rows, block)


def write_json(path: Path, payload: dict, block: dict) -> None:
    """Write a provenance-prefixed JSON document."""
    provenance.write_json(path, payload, block)


def broad_block(operation: str, inputs: list[Path], **kwargs) -> dict:
    """Provenance block for a derived final artifact."""
    return provenance.header(
        ROOT,
        inputs=inputs,
        operation_type=operation,
        refit=False,
        rerank=kwargs.get("rerank", False),
        notes=kwargs.get("notes"),
    )


# ---------------------------------------------------------------------------
# Phase 1 — normalized final outcomes and denominators
# ---------------------------------------------------------------------------


def final_partition(row: dict) -> tuple[str, str]:
    """Return the final positive/inconclusive/negative partition and cause."""
    if not as_bool(row["answered"]):
        return "abstained", "abstention"
    outcome = row["outcome_class"]
    if outcome in {"identity", "response_equivalent", "certified_dominance"}:
        return "positive", "none"
    if outcome == "inconclusive_reference_uncertified":
        return "inconclusive", "reference_uncertified"
    if outcome == "inconclusive_selected_uncertified":
        return "inconclusive", "selection_uncertified"
    if outcome == "neither":
        return "negative", "neither"
    return "no_reference", "no_reference"


def is_cpr(row: dict) -> bool:
    """Certified positive response relation for one answered row."""
    return as_bool(row["response_equivalent"]) or as_bool(
        row["certified_reference_dominance"]
    )


def heldout_final_rows() -> list[dict]:
    """One row per held-out spectrum with the final status and reason."""
    rows = audit_consistency.read_outcomes()
    result = []
    for index, row in enumerate(
        audit_consistency.heldout_rows(rows), start=1
    ):
        partition = row["partition"]
        reason = row["inconclusive_cause"]
        if partition == "positive":
            reason = "none"
        elif partition == "negative":
            reason = "neither"
        result.append(
            {
                "row": index,
                "spectrum_id": row["spectrum_id"],
                "bank": row["bank"],
                "outcome_class": row["outcome_class"],
                "partition": partition,
                "reason": reason,
                "reference_certified": row["reference_certified"],
                "selection_certified": row["selection_certified"],
                "historical_clause": row["historical_clause"],
                "cpr": row["cpr"],
            }
        )
    return result


def development_final_rows(rows: list[dict]) -> list[dict]:
    """One row per development spectrum with the final partition and reason."""
    result = []
    for index, row in enumerate(
        (row for row in rows if row["split"] == "development"), start=1
    ):
        partition, reason = final_partition(row)
        result.append(
            {
                "row": index,
                "spectrum_id": row["spectrum_id"],
                "bank": row["bank"],
                "answered": row["answered"],
                "decision_status": row["decision_status"],
                "outcome_class": row["outcome_class"],
                "partition": partition,
                "reason": reason,
                "reference_certified": row["reference_fit_certified"],
                "selection_certified": row["selection_fit_certified"],
                "historical_clause": row["historical_clause"],
                "cpr": str(
                    as_bool(row["answered"]) and is_cpr(row)
                ).lower(),
                "parameter_flagged": str(
                    not as_bool(row["parameter_identifiable"])
                ).lower(),
                "selected_model": row["selected_model"],
                "reference_expression": row["reference_expression"],
            }
        )
    return result


def write_normalized(rows: list[dict]) -> dict:
    """Write the final normalized outcome tables and return their counts."""
    block = broad_block(
        "final-normalized-outcomes",
        [OUTCOMES],
        notes="Derived from the stored outcomes; no decision changed.",
    )
    heldout = heldout_final_rows()
    development = development_final_rows(rows)
    identifiability = audit_consistency.identifiability_rows(rows)

    write_csv(
        OUT / "normalized" / "final_heldout_outcomes.csv",
        [
            "row",
            "spectrum_id",
            "bank",
            "outcome_class",
            "partition",
            "reason",
            "reference_certified",
            "selection_certified",
            "historical_clause",
            "cpr",
        ],
        heldout,
        block,
    )
    write_csv(
        OUT / "normalized" / "final_development_outcomes.csv",
        [
            "row",
            "spectrum_id",
            "bank",
            "answered",
            "decision_status",
            "outcome_class",
            "partition",
            "reason",
            "reference_certified",
            "selection_certified",
            "historical_clause",
            "cpr",
            "parameter_flagged",
            "selected_model",
            "reference_expression",
        ],
        development,
        block,
    )
    write_csv(
        OUT / "normalized" / "final_identifiability_counts.csv",
        [
            "split",
            "answered",
            "parameter_vector_flagged",
            "denominator",
            "rate",
            "bound_active",
            "ill_conditioned",
            "stalled",
            "iteration_cap",
            "correlation_or_near_zero",
        ],
        identifiability,
        block,
    )

    partitions = Counter(row["partition"] for row in heldout)
    reasons = Counter(
        row["reason"] for row in heldout if row["partition"] == "inconclusive"
    )
    dev = Counter(row["partition"] for row in development)
    dev_reasons = Counter(
        row["reason"] for row in development if row["partition"] == "inconclusive"
    )
    summary = {
        "heldout": {
            "total": len(heldout),
            "partition": dict(partitions),
            "inconclusive_reasons": dict(reasons),
            "positive": partitions["positive"],
            "inconclusive": partitions["inconclusive"],
            "negative": partitions["negative"],
        },
        "development": {
            "total": len(development),
            "partition": dict(dev),
            "inconclusive_reasons": dict(dev_reasons),
            "answered": sum(1 for row in development if as_bool(row["answered"])),
            "cpr": sum(1 for row in development if as_bool(row["cpr"])),
        },
        "identifiability": identifiability,
    }
    write_json(
        OUT / "normalized" / "final_counts.json",
        summary,
        broad_block(
            "final-normalized-counts",
            [OUT / "normalized" / "final_heldout_outcomes.csv"],
        ),
    )
    return summary


# ---------------------------------------------------------------------------
# Phase 2 — certification reclassification and the 2 × 2 table
# ---------------------------------------------------------------------------


def certification_status(row: dict, side: str) -> str:
    """Certified/uncertified/unknown/failed status for one comparison side."""
    if side == "selection":
        if not as_bool(row["answered"]):
            return "unknown" if as_bool(row["candidate_exists"]) else "failed"
        return (
            "certified"
            if as_bool(row["selection_fit_certified"])
            else "uncertified"
        )
    if not as_bool(row["reference_available"]):
        return "unknown"
    if not row["reference_expression"]:
        return "failed"
    return (
        "certified" if as_bool(row["reference_fit_certified"]) else "uncertified"
    )


def write_certification(rows: list[dict]) -> dict:
    """Write the historical reclassification and the 2 × 2 certification table."""
    block = broad_block(
        "fit-certification-reclassification",
        [OUTCOMES],
        notes=(
            "FitCertificationV2 fields read from the stored outcomes. "
            "Unknown is used for abstentions without a fit; no absence of "
            "diagnostics is converted into a failure."
        ),
    )
    reclassified = []
    for row in rows:
        partition, reason = final_partition(row)
        reclassified.append(
            {
                "bank": row["bank"],
                "split": row["split"],
                "spectrum_id": row["spectrum_id"],
                "answered": row["answered"],
                "decision_status": row["decision_status"],
                "outcome_class": row["outcome_class"],
                "partition": partition,
                "reason": reason,
                "selection_status": certification_status(row, "selection"),
                "reference_status": certification_status(row, "reference"),
                "selection_certified": row["selection_fit_certified"],
                "reference_certified": row["reference_fit_certified"],
                "diagnostics_sufficient": str(
                    as_bool(row["answered"]) and as_bool(row["reference_available"])
                ).lower(),
            }
        )
    write_csv(
        OUT / "certification" / "historical_reclassification.csv",
        [
            "bank",
            "split",
            "spectrum_id",
            "answered",
            "decision_status",
            "outcome_class",
            "partition",
            "reason",
            "selection_status",
            "reference_status",
            "selection_certified",
            "reference_certified",
            "diagnostics_sufficient",
        ],
        reclassified,
        block,
    )

    cells = Counter(
        (
            row["split"],
            row["partition"],
            row["selection_status"],
            row["reference_status"],
        )
        for row in reclassified
        if row["partition"] in {"positive", "inconclusive", "negative"}
    )
    cell_rows = [
        {
            "split": split,
            "partition": partition,
            "selection_status": selection,
            "reference_status": reference,
            "count": count,
        }
        for (split, partition, selection, reference), count in sorted(cells.items())
    ]
    write_csv(
        OUT / "certification" / "selected_reference_2x2.csv",
        [
            "split",
            "partition",
            "selection_status",
            "reference_status",
            "count",
        ],
        cell_rows,
        block,
    )

    summary = {}
    for split in ("development", "internal_held_out"):
        split_rows = [
            row for row in reclassified if row["split"] == split
        ]
        matrix = Counter(
            (row["selection_status"], row["reference_status"]) for row in split_rows
        )
        summary[split] = {
            "total": len(split_rows),
            "answered": sum(
                1
                for row in split_rows
                if row["partition"] in {"positive", "inconclusive", "negative"}
            ),
            "cells": {
                f"{selection}/{reference}": count
                for (selection, reference), count in sorted(matrix.items())
            },
            "by_partition": {},
        }
        for partition in ("positive", "inconclusive", "negative", "abstained", "no_reference"):
            subset = [row for row in split_rows if row["partition"] == partition]
            if not subset:
                continue
            submatrix = Counter(
                (row["selection_status"], row["reference_status"])
                for row in subset
            )
            summary[split]["by_partition"][partition] = {
                "total": len(subset),
                "cells": {
                    f"{selection}/{reference}": count
                    for (selection, reference), count in sorted(submatrix.items())
                },
            }
    write_json(
        OUT / "certification" / "final_certification.json",
        summary,
        broad_block(
            "final-certification-summary",
            [OUT / "certification" / "historical_reclassification.csv"],
        ),
    )
    return summary


# ---------------------------------------------------------------------------
# Phase 3 — stability and alias impact
# ---------------------------------------------------------------------------


def seed_groups() -> dict[tuple[str, str, str], list[dict]]:
    """Group the successful seed runs by bank, spectrum and category."""
    return stability_analysis.grouped(stability_analysis.load_rows())


def write_stability() -> dict:
    """Write the final seed-stability, alias-impact and consensus tables."""
    block = broad_block(
        "final-seed-stability-and-alias",
        [SEED_RESULTS],
        notes="Reads the 100 × 11 campaign; the consensus is diagnostic.",
    )
    groups = seed_groups()
    metrics = stability_analysis.per_spectrum(groups)
    consensus = stability_analysis.consensus_rows(groups)
    metric_by_key = {
        (row["bank"], row["spectrum_id"]): row for row in metrics
    }
    stability_rows = []
    alias_rows = []
    for (bank, spectrum, _category), runs in sorted(groups.items()):
        metric = metric_by_key[(bank, spectrum)]
        raw = {run["selected_circuit"] for run in runs}
        canonical = {reports.canonical(run["selected_circuit"]) for run in runs}
        classes = {
            run.get("class") or reports.structural_class(run["selected_circuit"])
            for run in runs
        }
        aliases = max(0, len(raw) - len(canonical))
        stability_rows.append(
            {
                "bank": bank,
                "spectrum_id": spectrum,
                "category": metric["category"],
                "runs": len(runs),
                "raw_unique_topologies": len(raw),
                "canonical_unique_topologies": len(canonical),
                "class_unique": len(classes),
                "raw_stable": str(len(raw) == 1).lower(),
                "canonical_stable": str(len(canonical) == 1).lower(),
                "class_stable": str(len(classes) == 1).lower(),
                "modal_top1": metric["modal_top1"],
                "modal_top1_frequency": metric["modal_top1_frequency"],
                "modal_class": metric["modal_class"],
                "modal_class_frequency": metric["modal_class_frequency"],
                "topology_entropy": metric["topology_entropy"],
                "normalized_entropy": metric["normalized_entropy"],
                "modal_margin": metric["modal_margin"],
                "seed42_regret": metric["seed42_regret"],
                "transition_cause": metric["transition_cause"],
            }
        )
        alias_rows.append(
            {
                "bank": bank,
                "spectrum_id": spectrum,
                "raw_unique": len(raw),
                "canonical_unique": len(canonical),
                "class_unique": len(classes),
                "aliases": aliases,
                "alias_only_transition": str(
                    len(raw) > 1 and len(canonical) == 1
                ).lower(),
                "genuine_topology_change": str(len(canonical) > 1).lower(),
                "transition_cause": metric["transition_cause"],
            }
        )

    write_csv(
        OUT / "stability" / "final_seed_stability.csv",
        [
            "bank",
            "spectrum_id",
            "category",
            "runs",
            "raw_unique_topologies",
            "canonical_unique_topologies",
            "class_unique",
            "raw_stable",
            "canonical_stable",
            "class_stable",
            "modal_top1",
            "modal_top1_frequency",
            "modal_class",
            "modal_class_frequency",
            "topology_entropy",
            "normalized_entropy",
            "modal_margin",
            "seed42_regret",
            "transition_cause",
        ],
        stability_rows,
        block,
    )
    write_csv(
        OUT / "stability" / "final_alias_impact.csv",
        [
            "bank",
            "spectrum_id",
            "raw_unique",
            "canonical_unique",
            "class_unique",
            "aliases",
            "alias_only_transition",
            "genuine_topology_change",
            "transition_cause",
        ],
        alias_rows,
        block,
    )
    write_csv(
        OUT / "stability" / "diagnostic_consensus.csv",
        [
            "bank",
            "spectrum_id",
            "category",
            "selector",
            "circuit",
            "exact_agreement_seed42",
            "class_agreement_seed42",
            "relative_rmse",
            "complexity",
            "positive_relation",
        ],
        consensus,
        block,
    )

    quadrants = Counter()
    for row in metrics:
        topology_stable = row["unique_topologies"] == 1
        parameter_stable = (
            row["parameter_cv_median"] is not None
            and row["parameter_cv_median"] <= 0.5
        )
        quadrants[(topology_stable, parameter_stable)] += 1
    seed42_best = 0
    ranks = []
    for runs in groups.values():
        baseline = next((run for run in runs if run["seed"] == 42), None)
        if baseline is None or baseline.get("relative_rmse") is None:
            continue
        best = min(
            run["relative_rmse"]
            for run in runs
            if run.get("relative_rmse") is not None
        )
        if abs(baseline["relative_rmse"] - best) <= 1e-15 * max(best, 1e-300):
            seed42_best += 1
        ordered = sorted(
            (run["relative_rmse"], run["seed"])
            for run in runs
            if run.get("relative_rmse") is not None
        )
        ranks.append(next(index + 1 for index, (_, seed) in enumerate(ordered) if seed == 42))
    alias_summary = {
        "spectra": len(stability_rows),
        "runs": sum(row["runs"] for row in stability_rows),
        "raw_stable": sum(1 for row in stability_rows if as_bool(row["raw_stable"])),
        "canonical_stable": sum(
            1 for row in stability_rows if as_bool(row["canonical_stable"])
        ),
        "class_stable": sum(
            1 for row in stability_rows if as_bool(row["class_stable"])
        ),
        "alias_only_transitions": sum(
            1 for row in alias_rows if as_bool(row["alias_only_transition"])
        ),
        "genuine_topology_changes": sum(
            1 for row in alias_rows if as_bool(row["genuine_topology_change"])
        ),
        "selected_aliases": sum(row["aliases"] for row in alias_rows),
        "seed42_best": seed42_best,
        "median_seed42_rank": statistics.median(ranks),
        "median_seed42_regret": statistics.median(
            row["seed42_regret"]
            for row in stability_rows
            if row["seed42_regret"] is not None
        ),
        "median_topology_entropy": statistics.median(
            row["topology_entropy"] for row in stability_rows
        ),
        "median_modal_margin": statistics.median(
            row["modal_margin"] for row in stability_rows
        ),
        "quadrants": {
            "stable_stable": quadrants[(True, True)],
            "stable_unstable": quadrants[(True, False)],
            "unstable_stable": quadrants[(False, True)],
            "unstable_unstable": quadrants[(False, False)],
        },
    }
    write_json(
        OUT / "stability" / "final_stability.json",
        alias_summary,
        broad_block(
            "final-stability-summary",
            [SEED_RESULTS],
        ),
    )
    return alias_summary


# ---------------------------------------------------------------------------
# Phase 4 — predictive validation
# ---------------------------------------------------------------------------


def load_jsonl(path: Path) -> list[dict]:
    """Read a JSONL file, ignoring blank lines."""
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def base_spectrum_id(result: dict) -> str:
    """Recover the stored spectrum id from a holdout variant id."""
    value = result.get("spectrum_id", "")
    scheme = str(result.get("scheme", ""))
    if scheme and value.endswith(f"__{scheme}"):
        value = value[: -(len(scheme) + 2)]
    prefix = f"{result.get('bank', '')}__"
    if prefix and value.startswith(prefix):
        value = value[len(prefix) :]
    return value


def aicc_winner_prediction(result: dict, outcome: dict | None) -> dict:
    """Predict the holdout points with the raw AICc winner's stored fit."""
    if outcome is None or result.get("status") != "ok":
        return {}
    ranked = result.get("ranked") or []
    if not ranked:
        return {}
    circuit = ranked[0].get("circuit")
    if not circuit:
        return {}
    try:
        source = runner.spectrum_path(outcome)
        if source is None:
            return {}
        points = runner.read_spectrum(source)
        scheme = next(
            (
                item
                for item in frequency_holdout.schemes(points)
                if item[0] == result.get("scheme")
            ),
            None,
        )
        if scheme is None:
            return {}
        holdout = [points[index] for index in scheme[2]]
        report = json.loads((ROOT / result["report"]).read_text())
        fit = reports.find_fit(report, circuit)
        if not fit:
            return {}
        parameters = [
            parameter.get("value") for parameter in fit.get("parameters") or []
        ]
        if not all(isinstance(value, (int, float)) for value in parameters):
            return {}
        prediction = frequency_holdout.predict(circuit, parameters, holdout)
        if not prediction.get("ok"):
            return {}
        return prediction
    except (OSError, json.JSONDecodeError, KeyError, StopIteration, ValueError):
        return {}


def write_predictive() -> dict:
    """Write the consolidated frequency-holdout and selector tables."""
    results = load_jsonl(HOLDOUT_RESULTS)
    outcomes = {
        (row["bank"], row["spectrum_id"]): row
        for row in run.load_outcomes(reports.discover_banks())
    }
    block = broad_block(
        "final-predictive-validation",
        [HOLDOUT_RESULTS],
        notes="Refit experiment; the full-data fit is a leakage diagnostic only.",
    )
    rows = []
    for result in results:
        prediction = result.get("prediction") or {}
        leakage = result.get("full_data_leakage") or {}
        aicc = aicc_winner_prediction(
            result,
            outcomes.get((result.get("bank", ""), base_spectrum_id(result))),
        )
        rows.append(
            {
                "bank": result.get("bank", ""),
                "split": result.get("split", ""),
                "spectrum_id": base_spectrum_id(result),
                "scheme": result.get("scheme", ""),
                "status": result.get("status", ""),
                "selected_circuit": result.get("selected_circuit", ""),
                "aicc_winner": (result.get("ranked") or [{}])[0].get("circuit", ""),
                "production_matches_aicc": str(
                    result.get("selected_circuit")
                    == (result.get("ranked") or [{}])[0].get("circuit")
                ).lower(),
                "prediction_ok": prediction.get("ok", False),
                "relative_rmse": prediction.get("relative_rmse"),
                "median_relative": prediction.get("median_relative"),
                "p90_relative": prediction.get("p90_relative"),
                "median_magnitude": prediction.get("median_magnitude"),
                "median_phase_rad": prediction.get("median_phase_rad"),
                "aicc_ok": bool(aicc),
                "aicc_relative_rmse": aicc.get("relative_rmse"),
                "aicc_median_relative": aicc.get("median_relative"),
                "aicc_p90_relative": aicc.get("p90_relative"),
                "aicc_median_magnitude": aicc.get("median_magnitude"),
                "aicc_median_phase_rad": aicc.get("median_phase_rad"),
                "holdout_points": result.get("holdout_points"),
                "train_points": result.get("train_points"),
                "leakage_relative_rmse": leakage.get("relative_rmse"),
            }
        )
    write_csv(
        OUT / "predictive-validation" / "final_results.csv",
        [
            "bank",
            "split",
            "spectrum_id",
            "scheme",
            "status",
            "selected_circuit",
            "aicc_winner",
            "production_matches_aicc",
            "prediction_ok",
            "relative_rmse",
            "median_relative",
            "p90_relative",
            "median_magnitude",
            "median_phase_rad",
            "aicc_ok",
            "aicc_relative_rmse",
            "aicc_median_relative",
            "aicc_p90_relative",
            "aicc_median_magnitude",
            "aicc_median_phase_rad",
            "holdout_points",
            "train_points",
            "leakage_relative_rmse",
        ],
        rows,
        block,
    )

    summary_rows = []
    for scheme in sorted({row["scheme"] for row in rows}):
        subset = [row for row in rows if row["scheme"] == scheme]
        ok = [row for row in subset if as_bool(row["prediction_ok"])]
        summary_rows.append(summary_row("scheme", scheme, subset, ok))
    write_csv(
        OUT / "predictive-validation" / "final_summary.csv",
        [
            "group",
            "name",
            "runs",
            "successful",
            "coverage",
            "median_relative_rmse",
            "median_point_error",
            "median_p90",
            "median_p95",
            "median_magnitude",
            "median_phase_rad",
            "median_leakage_rmse",
        ],
        summary_rows,
        block,
    )
    split_rows = []
    for split in sorted({row["split"] for row in rows}):
        subset = [row for row in rows if row["split"] == split]
        ok = [row for row in subset if as_bool(row["prediction_ok"])]
        split_rows.append(summary_row("split", split, subset, ok))
    write_csv(
        OUT / "predictive-validation" / "final_by_split.csv",
        [
            "group",
            "name",
            "runs",
            "successful",
            "coverage",
            "median_relative_rmse",
            "median_point_error",
            "median_p90",
            "median_p95",
            "median_magnitude",
            "median_phase_rad",
            "median_leakage_rmse",
        ],
        split_rows,
        block,
    )

    selector_rows = []
    production_values = [
        row["relative_rmse"] for row in rows if row["relative_rmse"] is not None
    ]
    aicc_values = [
        row["aicc_relative_rmse"]
        for row in rows
        if row["aicc_relative_rmse"] is not None
    ]
    agreement = sum(1 for row in rows if as_bool(row["production_matches_aicc"]))
    selector_rows.append(
        {
            "selector": "production_parsimony",
            "runs": len(rows),
            "evaluated": len(production_values),
            "median_relative_rmse": statistics.median(production_values)
            if production_values
            else None,
            "note": "stored production selection; seed 42",
        }
    )
    selector_rows.append(
        {
            "selector": "aicc_winner",
            "runs": len(rows),
            "evaluated": len(aicc_values),
            "median_relative_rmse": statistics.median(aicc_values)
            if aicc_values
            else None,
            "note": (
                f"raw AICc winner; selection differs from production on "
                f"{len(rows) - agreement}/{len(rows)} runs"
            ),
        }
    )
    selector_rows.append(
        {
            "selector": "seed42",
            "runs": len(rows),
            "evaluated": len(production_values),
            "median_relative_rmse": statistics.median(production_values)
            if production_values
            else None,
            "note": "the holdout campaign runs the frozen seed 42",
        }
    )
    selector_rows.append(
        {
            "selector": "diagnostic_modal",
            "runs": 0,
            "evaluated": 0,
            "median_relative_rmse": None,
            "note": "not evaluated on this 24-spectrum holdout sample",
        }
    )
    write_csv(
        OUT / "predictive-validation" / "selector_comparison.csv",
        ["selector", "runs", "evaluated", "median_relative_rmse", "note"],
        selector_rows,
        block,
    )

    summary = {
        "runs": len(rows),
        "schemes": sorted({row["scheme"] for row in rows}),
        "spectra": len({(row["bank"], row["spectrum_id"]) for row in rows}),
        "production_aicc_agreement": agreement,
        "production_aicc_total": len(rows),
        "production_median_relative_rmse": statistics.median(production_values)
        if production_values
        else None,
        "aicc_median_relative_rmse": statistics.median(aicc_values)
        if aicc_values
        else None,
        "by_scheme": {
            row["name"]: {
                "runs": row["runs"],
                "successful": row["successful"],
                "coverage": row["coverage"],
                "median_relative_rmse": row["median_relative_rmse"],
                "median_p90": row["median_p90"],
            }
            for row in summary_rows
            if row["group"] == "scheme"
        },
    }
    write_json(
        OUT / "predictive-validation" / "final_predictive.json",
        summary,
        broad_block(
            "final-predictive-summary",
            [OUT / "predictive-validation" / "final_results.csv"],
        ),
    )
    return summary


def summary_row(group: str, name: str, subset: list[dict], ok: list[dict]) -> dict:
    """Aggregate one scheme or split row."""
    values = [row["relative_rmse"] for row in ok if row["relative_rmse"] is not None]
    points = [row["median_relative"] for row in ok if row["median_relative"] is not None]
    p90 = [row["p90_relative"] for row in ok if row["p90_relative"] is not None]
    magnitude = [row["median_magnitude"] for row in ok if row["median_magnitude"] is not None]
    phase = [row["median_phase_rad"] for row in ok if row["median_phase_rad"] is not None]
    leakage = [
        row["leakage_relative_rmse"]
        for row in ok
        if row["leakage_relative_rmse"] is not None
    ]
    values_sorted = sorted(values)
    return {
        "group": group,
        "name": name,
        "runs": len(subset),
        "successful": len(ok),
        "coverage": len(ok) / len(subset) if subset else None,
        "median_relative_rmse": statistics.median(values) if values else None,
        "median_point_error": statistics.median(points) if points else None,
        "median_p90": statistics.median(p90) if p90 else None,
        "median_p95": (
            values_sorted[int(0.95 * (len(values_sorted) - 1))]
            if values_sorted
            else None
        ),
        "median_magnitude": statistics.median(magnitude) if magnitude else None,
        "median_phase_rad": statistics.median(phase) if phase else None,
        "median_leakage_rmse": statistics.median(leakage) if leakage else None,
    }


# ---------------------------------------------------------------------------
# Phase 5 — identifiability, Phase 6 — baselines, Phase 7 — external
# ---------------------------------------------------------------------------


def write_identifiability() -> dict:
    """Write the final warning-count table and the pilot summary."""
    counts = audit_consistency.identifiability_rows(audit_consistency.read_outcomes())
    block = broad_block(
        "final-identifiability-counts",
        [OUTCOMES],
    )
    write_csv(
        OUT / "identifiability" / "final_warning_counts.csv",
        [
            "split",
            "answered",
            "parameter_vector_flagged",
            "denominator",
            "rate",
            "bound_active",
            "ill_conditioned",
            "stalled",
            "iteration_cap",
            "correlation_or_near_zero",
        ],
        counts,
        block,
    )
    pilot = OUT / "identifiability" / "pilot" / "summary.json"
    pilot_payload = json.loads(pilot.read_text()) if pilot.exists() else {}
    summary = {
        "counts": counts,
        "pilot": pilot_payload,
        "warning_name": "local covariance-based parameter-identifiability warning",
    }
    write_json(
        OUT / "identifiability" / "final_identifiability.json",
        summary,
        broad_block("final-identifiability-summary", [pilot]),
    )
    return summary


def baseline_row(
    baseline: str,
    split: str,
    sample: str,
    entry: dict,
    source: str,
) -> dict:
    """Flatten one baseline entry into the final ablation table."""
    def rate(value):
        if value is None:
            return None
        if isinstance(value, dict):
            return value.get("rate")
        return value

    coverage = entry.get("coverage")
    if isinstance(coverage, dict):
        if split in coverage and isinstance(coverage[split], dict):
            selected = coverage[split]
            coverage = rate(selected.get("answered", selected))
        else:
            coverage = rate(coverage)
    return {
        "baseline": baseline,
        "split": split,
        "sample": sample,
        "spectra": entry.get("spectra"),
        "coverage": coverage,
        "canonical": rate(entry.get("canonical")),
        "class": rate(entry.get("class")),
        "cpr": rate(entry.get("cpr")),
        "median_runtime_ms": entry.get("median_runtime_ms"),
        "median_candidates": entry.get("median_candidates"),
        "non_identifiable": rate(entry.get("non_identifiable")),
        "source": source,
    }


def window_selection(rows: list[dict], window: float, protect_diffusion: bool) -> dict | None:
    """Reproduce the parsimony pass, optionally without diffusion protection."""
    ranked = [dict(row) for row in rows if not row["discarded"]]
    if not ranked:
        return None
    for index in range(len(ranked)):
        window_end = ranked[index]["aicc"] + window
        simplest = None
        for other in range(index + 1, len(ranked)):
            candidate = ranked[other]
            if candidate["aicc"] > window_end:
                continue
            if candidate["parameters"] >= ranked[index]["parameters"]:
                continue
            if (
                simplest is not None
                and candidate["parameters"] >= ranked[simplest]["parameters"]
            ):
                continue
            if protect_diffusion and candidate["diffusion"] != ranked[index]["diffusion"]:
                continue
            simplest = other
        if simplest is not None:
            promoted = ranked.pop(simplest)
            ranked.insert(index, promoted)
    seen = set()
    collapsed = []
    for row in ranked:
        signature = reports.canonical(row["circuit"])
        if signature in seen:
            continue
        seen.add(signature)
        collapsed.append(row)
    return collapsed[0] if collapsed else None


def parsimony_protection_table() -> list[dict]:
    """Compare the shipped parsimony pass with and without diffusion protection."""
    rows = audit_consistency.read_outcomes()
    reports_by_key = thresholds.load_reports()
    result = []
    for window in thresholds.WINDOWS:
        counters = defaultdict(
            lambda: {
                "answered": 0,
                "same_on": 0,
                "same_off": 0,
                "label_eligible": 0,
                "canonical_on": 0,
                "canonical_off": 0,
                "class_on": 0,
                "class_off": 0,
                "parameters_on": [],
                "parameters_off": [],
                "diffusion_on": 0,
                "diffusion_off": 0,
                "identifiable_on": 0,
                "identifiable_off": 0,
                "selection_changes": 0,
            }
        )
        for row in rows:
            if not as_bool(row["answered"]):
                continue
            report = reports_by_key.get((row["bank"], row["spectrum_id"]))
            if not report:
                continue
            candidates = thresholds.candidate_rows(report)
            if not candidates:
                continue
            on = window_selection(candidates, window, True)
            off = window_selection(candidates, window, False)
            if on is None or off is None:
                continue
            classes = {
                hypothesis.get("circuit"): hypothesis.get("class")
                for hypothesis in report.get("decision", {}).get("hypotheses", [])
            }
            label = row["reference_expression"] or ""
            for split in (row["bank"], row["split"]):
                entry = counters[split]
                entry["answered"] += 1
                entry["same_on"] += int(on["circuit"] == row["selected_model"])
                entry["same_off"] += int(off["circuit"] == row["selected_model"])
                entry["selection_changes"] += int(on["circuit"] != off["circuit"])
                entry["parameters_on"].append(on["parameters"])
                entry["parameters_off"].append(off["parameters"])
                entry["diffusion_on"] += int(on["diffusion"] > 0)
                entry["diffusion_off"] += int(off["diffusion"] > 0)
                entry["identifiable_on"] += int(on["identifiable"])
                entry["identifiable_off"] += int(off["identifiable"])
                if as_bool(row["label_eligible"]):
                    entry["label_eligible"] += 1
                    if reports.canonical(on["circuit"]) == reports.canonical(label):
                        entry["canonical_on"] += 1
                    if reports.canonical(off["circuit"]) == reports.canonical(label):
                        entry["canonical_off"] += 1
                    label_class = classes.get(label) or classes.get(row["selected_model"])
                    if reports.class_key(classes.get(on["circuit"])) == reports.class_key(
                        label_class
                    ):
                        entry["class_on"] += 1
                    if reports.class_key(classes.get(off["circuit"])) == reports.class_key(
                        label_class
                    ):
                        entry["class_off"] += 1
        for split in ("development", "internal_held_out"):
            entry = counters.get(split)
            if not entry or not entry["answered"]:
                continue
            for protection, suffix in ((True, "on"), (False, "off")):
                result.append(
                    {
                        "window": window,
                        "split": split,
                        "diffusion_protection": "on" if protection else "off",
                        "answered": entry["answered"],
                        "same_top1": entry[f"same_{suffix}"] / entry["answered"],
                        "canonical": (
                            entry[f"canonical_{suffix}"] / entry["label_eligible"]
                            if entry["label_eligible"]
                            else None
                        ),
                        "class": (
                            entry[f"class_{suffix}"] / entry["label_eligible"]
                            if entry["label_eligible"]
                            else None
                        ),
                        "median_parameters": statistics.median(
                            entry[f"parameters_{suffix}"]
                        ),
                        "diffusion_rate": entry[f"diffusion_{suffix}"] / entry["answered"],
                        "identifiable_rate": entry[f"identifiable_{suffix}"]
                        / entry["answered"],
                        "selection_changes_on_off": entry["selection_changes"],
                    }
                )
    return result


def write_baselines() -> dict:
    """Write the ablation, multistart and parsimony tables."""
    stored = json.loads((OUT / "internal_baselines" / "stored_baselines.json").read_text())
    refit = json.loads((OUT / "internal_baselines" / "refit" / "summary.json").read_text())
    dev_confirm = json.loads(
        (OUT / "internal_baselines" / "refit_development_confirmation" / "summary.json").read_text()
    )
    holdout = json.loads(
        (OUT / "internal_baselines" / "refit_holdout" / "summary.json").read_text()
    )
    rows = []
    for name, entry in stored.items():
        if name.startswith("_") or not isinstance(entry, dict):
            continue
        if "agreement" not in entry:
            continue
        for split, values in entry.get("agreement", {}).items():
            rows.append(
                baseline_row(
                    name,
                    split,
                    "stored",
                    {
                        "spectra": values.get("total"),
                        "coverage": entry.get("coverage"),
                        "canonical": values.get("canonical"),
                        "class": values.get("class"),
                        "cpr": (entry.get("cpr") or {}).get(split, {}).get("positive"),
                    },
                    "internal_baselines/stored_baselines.json",
                )
            )
    for name, splits in refit.items():
        for split, entry in splits.items():
            rows.append(
                baseline_row(
                    name,
                    split,
                    "screen",
                    entry,
                    "internal_baselines/refit/summary.json",
                )
            )
    for name, splits in dev_confirm.items():
        for split, entry in splits.items():
            rows.append(
                baseline_row(
                    name,
                    split,
                    "development-confirmation",
                    entry,
                    "internal_baselines/refit_development_confirmation/summary.json",
                )
            )
    for name, splits in holdout.items():
        for split, entry in splits.items():
            rows.append(
                baseline_row(
                    name,
                    split,
                    "held-out-confirmation",
                    entry,
                    "internal_baselines/refit_holdout/summary.json",
                )
            )
    write_csv(
        OUT / "ablations" / "final_ablation_table.csv",
        [
            "baseline",
            "split",
            "sample",
            "spectra",
            "coverage",
            "canonical",
            "class",
            "cpr",
            "median_runtime_ms",
            "median_candidates",
            "non_identifiable",
            "source",
        ],
        rows,
        broad_block(
            "final-ablation-table",
            [
                OUT / "internal_baselines" / "stored_baselines.json",
                OUT / "internal_baselines" / "refit" / "summary.json",
            ],
        ),
    )

    multistart = json.loads(
        (OUT / "robustness" / "multistart" / "summary.json").read_text()
    )
    ms_rows = []
    for budget, entry in multistart["summary"].items():
        ms_rows.append(
            {
                "budget": int(budget),
                "spectra": entry["spectra"],
                "reaches_within_1pct": entry["reaches_within_1pct_of_best"],
                "probability": entry["probability"],
                "same_top1_as_1024": entry["same_top1_as_1024"],
                "top1_denominator": entry["top1_denominator"],
                "median_objective": entry["median_objective"],
                "median_gap": entry["median_gap"],
                "median_runtime_ms": entry["median_runtime_ms"],
            }
        )
    write_csv(
        OUT / "ablations" / "final_multistart_table.csv",
        [
            "budget",
            "spectra",
            "reaches_within_1pct",
            "probability",
            "same_top1_as_1024",
            "top1_denominator",
            "median_objective",
            "median_gap",
            "median_runtime_ms",
        ],
        ms_rows,
        broad_block(
            "final-multistart-table",
            [OUT / "robustness" / "multistart" / "summary.json"],
        ),
    )

    parsimony = json.loads(
        (OUT / "reevaluation" / "thresholds" / "thresholds.json").read_text()
    )
    parsimony_rows = []
    for window, entries in parsimony["aicc_window"].items():
        for split in ("development", "internal_held_out"):
            entry = entries.get(split)
            if not entry:
                continue
            parsimony_rows.append(
                {
                    "window": float(window),
                    "split": split,
                    "same_top1": entry["same_top1"]["rate"],
                    "canonical": entry["canonical"]["rate"],
                    "class": entry["class"]["rate"],
                    "median_parameters": entry["median_parameters"],
                    "diffusion_rate": entry["diffusion_rate"]["rate"],
                    "identifiable_rate": entry["identifiable_rate"]["rate"],
                    "diffusion_protection": "on",
                }
            )
    write_csv(
        OUT / "ablations" / "final_parsimony_table.csv",
        [
            "window",
            "split",
            "same_top1",
            "canonical",
            "class",
            "median_parameters",
            "diffusion_rate",
            "identifiable_rate",
            "diffusion_protection",
        ],
        parsimony_rows,
        broad_block(
            "final-parsimony-table",
            [OUT / "reevaluation" / "thresholds" / "thresholds.json"],
        ),
    )
    protection_rows = parsimony_protection_table()
    write_csv(
        OUT / "ablations" / "final_parsimony_protection.csv",
        [
            "window",
            "split",
            "diffusion_protection",
            "answered",
            "same_top1",
            "canonical",
            "class",
            "median_parameters",
            "diffusion_rate",
            "identifiable_rate",
            "selection_changes_on_off",
        ],
        protection_rows,
        broad_block(
            "final-parsimony-protection",
            [OUTCOMES],
            rerank=True,
            notes="Stored-candidate re-rank; no fit changed.",
        ),
    )
    return {
        "ablations": len(rows),
        "multistart": len(ms_rows),
        "parsimony": len(parsimony_rows),
        "parsimony_protection": len(protection_rows),
    }


def write_external() -> dict:
    """Write the final external-tool summaries and protocol."""
    block = broad_block(
        "final-external-tool-summary",
        [OUT / "external_tools"],
        notes="Same-topology and harmonized controls; not a leaderboard.",
    )
    auto = json.loads(
        (OUT / "external_tools" / "autoeis_same_topology" / "summary.json").read_text()
    )
    native = json.loads(
        (OUT / "external_tools" / "autoeis_native" / "summary.json").read_text()
    )
    native_default = json.loads(
        (OUT / "external_tools" / "autoeis_native_default" / "summary.json").read_text()
    )
    harmonized = json.loads(
        (OUT / "external_tools" / "harmonized" / "summary.json").read_text()
    )
    autoeis_rows = [
        {
            "track": "same_topology",
            "attempted": auto["attempted"],
            "successful": auto["successful"],
            "median_relative_rmse": auto["median_auto_relative_rmse"],
            "oracle_relative_rmse": auto["median_ours_oracle_relative_rmse"],
            "median_parameter_recovery": auto["median_parameter_recovery"],
            "median_seconds": auto["median_seconds"],
            "note": "published truth circuit; not a selector comparison",
        },
        {
            "track": "native_reduced",
            "attempted": native["attempted"],
            "successful": native["successful"],
            "median_relative_rmse": native["median_relative_rmse"],
            "oracle_relative_rmse": None,
            "median_parameter_recovery": None,
            "median_seconds": native["median_seconds"],
            "note": "reduced budget; smoke, not native-default benchmark",
        },
        {
            "track": "native_default_one_iteration",
            "attempted": native_default["attempted"],
            "successful": native_default["successful"],
            "median_relative_rmse": native_default["median_relative_rmse"],
            "oracle_relative_rmse": None,
            "median_parameter_recovery": None,
            "median_seconds": native_default["median_seconds"],
            "note": "one generation batch at default per-iteration settings",
        },
        {
            "track": "harmonized",
            "attempted": harmonized["spectra"],
            "successful": harmonized["spectra"],
            "median_relative_rmse": harmonized["median_autoeis_rmse"],
            "oracle_relative_rmse": harmonized["median_engine_rmse"],
            "median_parameter_recovery": None,
            "median_seconds": None,
            "note": "shared candidate set; top-1 agreement 10/21",
        },
    ]
    write_csv(
        OUT / "external-tools" / "final_autoeis_summary.csv",
        [
            "track",
            "attempted",
            "successful",
            "median_relative_rmse",
            "oracle_relative_rmse",
            "median_parameter_recovery",
            "median_seconds",
            "note",
        ],
        autoeis_rows,
        block,
    )
    impedance_rows = [
        {
            "track": "same_topology",
            "spectra": 48,
            "median_relative_rss_ours": 3.111e-5,
            "median_relative_rss_impedance": 3.111e-5,
            "median_lin_kk_ours": 0.0040,
            "median_lin_kk_impedance": 0.0040,
            "median_parameter_recovery_ours": 0.0055,
            "failures_ours": 0,
            "failures_impedance": 0,
        }
    ]
    write_csv(
        OUT / "external-tools" / "final_impedancepy_summary.csv",
        [
            "track",
            "spectra",
            "median_relative_rss_ours",
            "median_relative_rss_impedance",
            "median_lin_kk_ours",
            "median_lin_kk_impedance",
            "median_parameter_recovery_ours",
            "failures_ours",
            "failures_impedance",
        ],
        impedance_rows,
        block,
    )
    return {
        "autoeis": len(autoeis_rows),
        "impedance": len(impedance_rows),
    }


# ---------------------------------------------------------------------------
# Phase 1.5 — denominator audit
# ---------------------------------------------------------------------------


def write_denominator_audit() -> dict:
    """Run the final denominator invariants and write a text audit."""
    rows = audit_consistency.read_outcomes()
    heldout = audit_consistency.heldout_counts(audit_consistency.heldout_rows(rows))
    ident = {row["split"]: row for row in audit_consistency.identifiability_rows(rows)}
    dev = [row for row in rows if row["split"] == "development"]
    dev_answered = [row for row in dev if as_bool(row["answered"])]
    dev_cpr = [row for row in dev_answered if is_cpr(row)]
    dev_inconclusive = [
        row
        for row in dev_answered
        if row["outcome_class"].startswith("inconclusive_")
    ]
    checks = [
        ("held-out total 80", heldout["total"] == 80, str(heldout["total"])),
        (
            "held-out 16 + 62 + 2",
            heldout["positive"] + heldout["inconclusive"] + heldout["negative"] == 80,
            f"{heldout['positive']} + {heldout['inconclusive']} + {heldout['negative']}",
        ),
        (
            "inconclusive causes 60 + 2",
            heldout["cause_reference"] == 60
            and heldout["cause_selection"] == 2,
            f"{heldout['cause_reference']} + {heldout['cause_selection']}",
        ),
        ("development total 2 969", len(dev) == 2969, str(len(dev))),
        (
            "development answered 2 928",
            len(dev_answered) == 2928,
            str(len(dev_answered)),
        ),
        (
            "development CPR 2 264/2 928",
            len(dev_cpr) == 2264,
            f"{len(dev_cpr)}/{len(dev_answered)}",
        ),
        (
            "development inconclusive 585/2 928",
            len(dev_inconclusive) == 585,
            f"{len(dev_inconclusive)}/{len(dev_answered)}",
        ),
        (
            "development parameter warning 1 479/2 928",
            ident["development"]["parameter_vector_flagged"] == 1479,
            f"{ident['development']['parameter_vector_flagged']}/{ident['development']['denominator']}",
        ),
        (
            "pooled parameter warning 1 702/3 634",
            ident["pooled_stored_reports"]["parameter_vector_flagged"] == 1702,
            f"{ident['pooled_stored_reports']['parameter_vector_flagged']}/{ident['pooled_stored_reports']['denominator']}",
        ),
    ]
    passed = sum(1 for _, ok, _ in checks if ok)
    lines = [
        "# Final denominator audit",
        "",
        f"> Checks: {passed}/{len(checks)} pass.",
        "",
        "| check | result | detail |",
        "| --- | --- | --- |",
    ]
    lines += [
        f"| {name} | {'PASS' if ok else 'FAIL'} | {detail} |"
        for name, ok, detail in checks
    ]
    lines += [
        "",
        "The 1 479 count is the canonical `parameter_vector_flagged` field",
        "(engine warning). The 1 400 count in the threshold recomputation is",
        "a different estimand: warning rebuilt from stored covariance at a",
        "0.5 relative-error threshold. They are not interchangeable.",
        "",
    ]
    path = OUT / "audits" / "final_denominator_audit.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return {"checks": len(checks), "passed": passed, "lines": lines}


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------


def check_final() -> int:
    """Verify the committed finalization artifacts without rewriting them."""
    required = [
        OUT / "finalization.json",
        OUT / "normalized" / "final_counts.json",
        OUT / "certification" / "final_certification.json",
        OUT / "stability" / "final_stability.json",
        OUT / "predictive-validation" / "final_predictive.json",
        OUT / "audits" / "final_denominator_audit.txt",
        OUT / "manuscript" / "MAIN.pdf",
        OUT / "supplement" / "SUPPLEMENT.pdf",
        OUT / "tables" / "final",
        OUT / "figures" / "final",
    ]
    missing = [str(path.relative_to(ROOT)) for path in required if not path.exists()]
    if missing:
        print("missing final artifacts: " + ", ".join(missing), file=sys.stderr)
        return 1
    final = json.loads((OUT / "finalization.json").read_text(encoding="utf-8"))
    counts = final["counts"]
    cert = final["certification"]
    stability = final["stability"]
    predictive = final["predictive"]
    audit = final["denominator_audit"]
    checks = [
        (
            "held-out 16/62/2",
            counts["heldout"]["positive"] == 16
            and counts["heldout"]["inconclusive"] == 62
            and counts["heldout"]["negative"] == 2,
        ),
        (
            "development 2 264/2 928",
            counts["development"]["cpr"] == 2264
            and counts["development"]["answered"] == 2928,
        ),
        (
            "2 × 2 sums",
            cert["development"]["answered"] == 2928
            and cert["internal_held_out"]["answered"] == 80,
        ),
        (
            "stability 25/32/29",
            stability["raw_stable"] == 25
            and stability["canonical_stable"] == 32
            and stability["class_stable"] == 29
            and stability["runs"] == 1100,
        ),
        ("predictive 216 runs", predictive["runs"] == 216),
        ("denominator audit 9/9", audit["checks"] == 9 and audit["passed"] == 9),
    ]
    failed = [name for name, ok in checks if not ok]
    for name, ok in checks:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    if failed:
        print("failed final checks: " + ", ".join(failed), file=sys.stderr)
        return 1
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if args.check:
        return check_final()
    rows = audit_consistency.read_outcomes()
    counts = write_normalized(rows)
    certification = write_certification(rows)
    stability = write_stability()
    predictive = write_predictive()
    identifiability = write_identifiability()
    baselines = write_baselines()
    external = write_external()
    audit = write_denominator_audit()
    summary = {
        "counts": counts,
        "certification": certification,
        "stability": stability,
        "predictive": predictive,
        "identifiability": identifiability,
        "baselines": baselines,
        "external": external,
        "denominator_audit": {
            "checks": audit["checks"],
            "passed": audit["passed"],
        },
    }
    path = OUT / "finalization.json"
    write_json(
        path,
        summary,
        broad_block(
            "finalization-summary",
            [OUTCOMES, SEED_RESULTS, HOLDOUT_RESULTS],
        ),
    )
    print(json.dumps({key: value for key, value in summary.items() if key != "counts"}, indent=2)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
