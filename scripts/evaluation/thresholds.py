#!/usr/bin/env python3
"""Threshold, parsimony and indistinguishability sensitivity from stored reports.

Nothing is refitted. The RMSE-floor curve re-evaluates the dominance clause
from the stored relative RMSE and ΔAICc; the AICc-window curve re-ranks the
stored candidates. Both are declared `rerank: false` for the floor and
`rerank: true` for the window in the provenance block, because the window
changes which stored candidate would be selected.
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
    from evaluation import metrics, outcomes, provenance, reports, run
else:
    from . import metrics, outcomes, provenance, reports, run

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "reevaluation" / "thresholds"

FLOORS = (0.005, 0.01, 0.02, 0.03, 0.05, 0.075, 0.1, 0.15, 0.2)
WINDOWS = (0.0, 2.0, 4.0, 6.0, 8.0, 10.0, 16.0)


def load_reports() -> dict[tuple[str, str], dict]:
    """Report payload keyed by (bank, spectrum id)."""
    payload = {}
    for bank in reports.discover_banks():
        for report_dir in bank.report_dirs:
            path = report_dir / "final_report.json"
            try:
                payload[(bank.name, reports.spectrum_id(json.loads(path.read_text()), report_dir))] = (
                    json.loads(path.read_text())
                )
            except (OSError, json.JSONDecodeError):
                continue
    return payload


def diffusion_count(expression: str) -> int:
    """Number of diffusion elements in a circuit expression."""
    import re

    tokens = re.findall(r"[A-Za-z]+", expression)
    return sum(1 for token in tokens if token in {"W", "Wo", "Ws", "G"})


def candidate_rows(report: dict) -> list[dict]:
    rows = []
    for row in report.get("ranked") or []:
        stats = row.get("statistics") or {}
        aicc = stats.get("aicc")
        parameters = stats.get("parameters")
        if not isinstance(aicc, (int, float)) or not isinstance(parameters, int):
            continue
        rows.append(
            {
                "name": row.get("name"),
                "circuit": row.get("circuit") or "",
                "aicc": aicc,
                "parameters": parameters,
                "converged": bool(row.get("converged")),
                "identifiable": bool(row.get("identifiable")),
                "relative_rmse": row.get("relative_rmse"),
                "diffusion": diffusion_count(row.get("circuit") or ""),
                "discarded": row.get("discarded") is not None,
            }
        )
    rows.sort(key=lambda item: (item["discarded"], item["aicc"]))
    return rows


def window_selection(rows: list[dict], window: float) -> dict | None:
    """Reproduce the engine's parsimony pass on a fresh AICc order.

    The engine walks the AICc order and, at each position, promotes the
    simplest candidate inside that position's window, then continues from
    the next position. The pass cascades, so a single global minimum is not
    equivalent. The diffusion count must be preserved relative to the
    candidate being displaced.
    """
    ranked = [
        dict(row)
        for row in rows
        if not row["discarded"]
    ]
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
            if simplest is not None and candidate["parameters"] >= ranked[simplest]["parameters"]:
                continue
            if candidate["diffusion"] != ranked[index]["diffusion"]:
                continue
            simplest = other
        if simplest is not None:
            promoted = ranked.pop(simplest)
            ranked.insert(index, promoted)
    # Collapse commutative spellings: keep the first (best-ranked) one.
    seen = set()
    collapsed = []
    for row in ranked:
        signature = reports.canonical(row["circuit"])
        if signature in seen:
            continue
        seen.add(signature)
        collapsed.append(row)
    return collapsed[0] if collapsed else None


def floor_curve(rows: list[dict]) -> dict:
    """Historical and certified positive rates as a function of the RMSE floor."""
    result = {}
    for floor in FLOORS:
        counters = defaultdict(lambda: {"answered": 0, "historical": 0, "certified": 0})
        for row in rows:
            if not row["answered"] or not row["reference_available"]:
                continue
            selection_rmse = row["selected_relative_rmse"]
            reference_rmse = row["reference_relative_rmse"]
            delta = row["reference_delta_aicc"]
            if selection_rmse is None or reference_rmse is None or delta is None:
                continue
            base = row["response_equivalent"] is True
            dominance = (
                not base
                and selection_rmse <= floor
                and selection_rmse < reference_rmse
                and delta >= 8.0
            )
            historical = base or dominance
            certified = base or (
                dominance
                and row["reference_fit_certified"]
                and row["selection_fit_certified"]
            )
            for key in (row["bank"], row["split"], row["domain"]):
                counters[key]["answered"] += 1
                counters[key]["historical"] += int(historical)
                counters[key]["certified"] += int(certified)
        result[str(floor)] = {
            key: {
                "answered": value["answered"],
                "historical": metrics.rate(value["historical"], value["answered"]),
                "certified": metrics.rate(value["certified"], value["answered"]),
            }
            for key, value in counters.items()
        }
    return result


def window_curve(rows: list[dict], reports_by_key: dict) -> dict:
    """Re-rank stored candidates under each parsimony window."""
    result = {}
    for window in WINDOWS:
        counters = defaultdict(
            lambda: {
                "answered": 0,
                "same": 0,
                "label_eligible": 0,
                "canonical": 0,
                "class": 0,
                "parameters": [],
                "diffusion": 0,
                "identifiable": 0,
            }
        )
        for row in rows:
            if not row["answered"]:
                continue
            report = reports_by_key.get((row["bank"], row["spectrum_id"]))
            if not report:
                continue
            candidates = candidate_rows(report)
            if not candidates:
                continue
            choice = window_selection(candidates, window)
            if choice is None:
                continue
            classes = {
                hypothesis.get("circuit"): hypothesis.get("class")
                for hypothesis in report.get("decision", {}).get("hypotheses", [])
            }
            same = choice["circuit"] == row["selected_model"]
            for key in (row["bank"], row["split"]):
                counters[key]["answered"] += 1
                counters[key]["same"] += int(same)
                counters[key]["parameters"].append(choice["parameters"])
                counters[key]["diffusion"] += int(choice["diffusion"] > 0)
                counters[key]["identifiable"] += int(choice["identifiable"])
                if row["label_eligible"]:
                    counters[key]["label_eligible"] += 1
                    label = row["reference_expression"] or ""
                    if reports.canonical(choice["circuit"]) == reports.canonical(label):
                        counters[key]["canonical"] += 1
                    label_class = classes.get(label) or classes.get(row["selected_model"])
                    if reports.class_key(classes.get(choice["circuit"])) == reports.class_key(
                        label_class
                    ):
                        counters[key]["class"] += 1
        result[str(window)] = {
            key: {
                "answered": value["answered"],
                "same_top1": metrics.rate(value["same"], value["answered"]),
                "canonical": metrics.rate(value["canonical"], value["label_eligible"]),
                "class": metrics.rate(value["class"], value["label_eligible"]),
                "median_parameters": statistics.median(value["parameters"])
                if value["parameters"]
                else None,
                "diffusion_rate": metrics.rate(value["diffusion"], value["answered"]),
                "identifiable_rate": metrics.rate(value["identifiable"], value["answered"]),
            }
            for key, value in counters.items()
        }
    return result


def indistinguishability(rows: list[dict]) -> dict:
    """Stored discrepancy statistics under the historical rule."""
    ratios = []
    discrepancies = []
    for row in rows:
        if not row["answered"] or not row["reference_available"]:
            continue
        if row["selected_relative_rmse"] and row["reference_relative_rmse"]:
            discrepancies.append(
                abs(row["reference_relative_rmse"] - row["selected_relative_rmse"])
            )
    return {
        "note": (
            "The stored report carries max_discrepancy only for the reference "
            "comparison; the reference fitted parameters are not stored, so a "
            "RMS-vs-RMS or predictive alternative cannot be reconstructed "
            "without a refit. This table is diagnostic, not the primary rule."
        ),
        "n": len(discrepancies),
        "median_absolute_rms_difference": statistics.median(discrepancies)
        if discrepancies
        else None,
        "ratios": ratios,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    reports_by_key = load_reports()
    floors = floor_curve(rows)
    windows = window_curve(rows, reports_by_key)
    indist = indistinguishability(rows)
    payload = {
        "rmse_floor": floors,
        "aicc_window": windows,
        "indistinguishability": indist,
    }
    if args.write:
        block = provenance.header(
            ROOT,
            inputs=[OUT.parent / "outcomes.csv"],
            operation_type="threshold-sensitivity-from-stored-reports",
            refit=False,
            rerank=True,
            notes="The AICc window re-ranks stored candidates; nothing is refitted.",
        )
        provenance.write_json(OUT / "thresholds.json", payload, block)
        (OUT / "rmse_floor.md").write_text(render_floor(floors))
        (OUT / "parsimony.md").write_text(render_windows(windows))
        (OUT / "indistinguishability.md").write_text(render_indist(indist))
        print(f"wrote {OUT}")
    else:
        print(json.dumps(payload, indent=2)[:4000])
    return 0


def render_floor(payload: dict) -> str:
    lines = [
        "# D3 — RMSE-floor sensitivity",
        "",
        "| floor | split | historical | certified |",
        "| ---: | --- | --- | --- |",
    ]
    for floor, entries in payload.items():
        for split in ("development", "internal_held_out"):
            entry = entries.get(split)
            if not entry:
                continue
            lines.append(
                f"| {floor} | {split} | {_pct(entry['historical'])} | "
                f"{_pct(entry['certified'])} |"
            )
    lines += [
        "",
        "The dominance clause is re-evaluated from the stored relative RMSE and",
        "ΔAICc with the noise allowance set to zero; the stored decision is not",
        "changed. The identity and equivalence clauses do not depend on the",
        "floor.",
        "",
    ]
    return "\n".join(lines)


def render_windows(payload: dict) -> str:
    lines = [
        "# D4 — Parsimony-window sensitivity",
        "",
        "| window | split | same top-1 | canonical label | class | median parameters | diffusion | identifiable |",
        "| ---: | --- | --- | --- | --- | ---: | --- | --- |",
    ]
    for window, entries in payload.items():
        for split in ("development", "internal_held_out"):
            entry = entries.get(split)
            if not entry:
                continue
            lines.append(
                f"| {window} | {split} | {_pct(entry['same_top1'])} | "
                f"{_pct(entry['canonical'])} | {_pct(entry['class'])} | "
                f"{entry['median_parameters']} | {_pct(entry['diffusion_rate'])} | "
                f"{_pct(entry['identifiable_rate'])} |"
            )
    lines += [
        "",
        "The re-rank uses the stored AICc and parameter counts. The diffusion",
        "protection forbids promoting a candidate with fewer diffusion elements",
        "than the AICc leader, following the shipped rule.",
        "",
    ]
    return "\n".join(lines)


def render_indist(payload: dict) -> str:
    return (
        "# D2 — Indistinguishability alternatives\n\n"
        f"{payload['note']}\n\n"
        f"- spectra with both relative RMSE values: {payload['n']}\n"
        f"- median absolute RMS difference: {payload['median_absolute_rms_difference']}\n"
    )


def _pct(value: dict) -> str:
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


if __name__ == "__main__":
    raise SystemExit(main())
