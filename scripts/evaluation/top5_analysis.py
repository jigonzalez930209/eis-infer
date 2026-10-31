#!/usr/bin/env python3
"""Top-5 analysis of the existing evaluation campaigns.

The Top-5 is the minimum reporting unit of the V2 contract. This script
reconstructs, without refitting:

- the raw statistical Top-5 and the policy Top-5 of every stored report;
- exact/canonical/class top-1/3/5 recall and MRR on development/held-out;
- Top-5 membership stability and Jaccard across the 11-seed campaign;
- the predictive envelope of the five models in the expanded prediction
  campaign.

It does not invent candidates, does not re-rank using the test, and keeps the
historical top-1 unchanged.

Run:
    python3 scripts/evaluation/top5_analysis.py --write
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation import frequency_holdout, provenance, reports, run, runner  # noqa: E402
from development import common  # noqa: E402

OUT = ROOT / "paper-evaluation" / "top5"
SEED_RESULTS = ROOT / "paper-evaluation" / "robustness" / "seeds" / "results.jsonl"
PREDICTIVE_RESULTS = (
    ROOT / "paper-evaluation" / "development" / "predictive_v2" / "results.jsonl"
)
K = 5


def as_bool(value) -> bool:
    """Parse the CSV/JSON boolean convention."""
    return str(value).strip().lower() == "true"


def class_of(report: dict, circuit: str) -> str:
    """Structural class from the hypothesis table or the circuit itself."""
    for item in (report.get("decision") or {}).get("hypotheses") or []:
        if item.get("circuit") == circuit and item.get("class"):
            return item["class"]
    return reports.structural_class(circuit)


def raw_top5(report: dict) -> list[dict]:
    """Deduplicated raw AICc Top-5 with available fields."""
    models = []
    seen = set()
    leader = None
    for entry in report.get("ranked") or []:
        if entry.get("discarded") is not None:
            continue
        circuit = entry.get("circuit") or ""
        canonical = reports.canonical(circuit)
        if canonical in seen:
            continue
        seen.add(canonical)
        aicc = (entry.get("statistics") or {}).get("aicc")
        if leader is None and isinstance(aicc, (int, float)):
            leader = aicc
        models.append(
            {
                "rank": len(models) + 1,
                "name": entry.get("name") or circuit,
                "circuit": circuit,
                "canonical": canonical,
                "class": reports.class_key(class_of(report, circuit)),
                "parameters": (entry.get("statistics") or {}).get("parameters"),
                "aicc": aicc,
                "bic": (entry.get("statistics") or {}).get("bic"),
                "delta_aicc": aicc - leader
                if isinstance(aicc, (int, float)) and leader is not None
                else None,
                "relative_rmse": entry.get("relative_rmse"),
                "weight": entry.get("weight"),
                "certified": bool(entry.get("converged")),
                "identifiable": bool(entry.get("identifiable")),
            }
        )
        if len(models) == K:
            break
    return models


def policy_top5(report: dict, raw: list[dict]) -> list[dict]:
    """Selected model first, then the raw order; no fabricated candidates."""
    selected = (report.get("decision") or {}).get("selected_circuit") or ""
    selected_canonical = reports.canonical(selected)
    ordered = []
    for model in raw:
        if model["canonical"] == selected_canonical:
            ordered.append({**model, "policy_rank": len(ordered) + 1, "policy_reason": "selected"})
            break
    for model in raw:
        if len(ordered) >= K:
            break
        if model["canonical"] == selected_canonical:
            continue
        ordered.append(
            {**model, "policy_rank": len(ordered) + 1, "policy_reason": "raw_order"}
        )
    return ordered


def write_csv(path: Path, rows: list[dict]) -> None:
    """Write a CSV."""
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def outcome_top5() -> tuple[list[dict], dict]:
    """Top-k recall and MRR on development and held-out reports."""
    rows = run.load_outcomes(reports.discover_banks())
    records = []
    for row in rows:
        if row["split"] not in {"development", "internal_held_out"}:
            continue
        if not as_bool(row["answered"]) or not as_bool(row["label_eligible"]):
            continue
        report_path = ROOT / row["report_path"] / "final_report.json"
        try:
            report = json.loads(report_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        raw = raw_top5(report)
        policy = policy_top5(report, raw)
        all_models = []
        all_seen = set()
        for entry in report.get("ranked") or []:
            if entry.get("discarded") is not None:
                continue
            circuit = entry.get("circuit") or ""
            canonical = reports.canonical(circuit)
            if canonical in all_seen:
                continue
            all_seen.add(canonical)
            all_models.append(
                {
                    "circuit": circuit,
                    "canonical": canonical,
                    "class": reports.class_key(class_of(report, circuit)),
                    "aicc": (entry.get("statistics") or {}).get("aicc"),
                }
            )
        leader = next(
            (
                model["aicc"]
                for model in all_models
                if isinstance(model["aicc"], (int, float))
            ),
            None,
        )
        confidence = {}
        for threshold in (2, 4, 6, 8, 10):
            selected = [
                model
                for model in all_models
                if leader is not None
                and isinstance(model["aicc"], (int, float))
                and model["aicc"] - leader <= threshold
            ]
            confidence[threshold] = selected
        label = row["reference_expression"] or ""
        label_canonical = reports.canonical(label)
        label_class = reports.class_key(class_of(report, label))
        label_class = reports.class_key(reports.structural_class(label)) if not label_class else label_class
        exact_ranks = [
            index + 1
            for index, model in enumerate(raw)
            if model["circuit"] == label
        ]
        canonical_ranks = [
            index + 1
            for index, model in enumerate(raw)
            if model["canonical"] == label_canonical
        ]
        class_ranks = [
            index + 1
            for index, model in enumerate(raw)
            if model["class"] == label_class
        ]
        records.append(
            {
                "split": row["split"],
                "bank": row["bank"],
                "spectrum_id": row["spectrum_id"],
                "label": label,
                "label_canonical": label_canonical,
                "label_class": label_class,
                "top5_size": len(raw),
                "truncated": str(len(raw) < K).lower(),
                "certified_top5": sum(1 for model in raw if model["certified"]),
                "top1": raw[0]["circuit"] if raw else "",
                "top1_exact": str(bool(exact_ranks and exact_ranks[0] == 1)).lower(),
                "top1_canonical": str(bool(canonical_ranks and canonical_ranks[0] == 1)).lower(),
                "top1_class": str(bool(class_ranks and class_ranks[0] == 1)).lower(),
                "top3_exact": str(bool(exact_ranks and exact_ranks[0] <= 3)).lower(),
                "top3_canonical": str(bool(canonical_ranks and canonical_ranks[0] <= 3)).lower(),
                "top3_class": str(bool(class_ranks and class_ranks[0] <= 3)).lower(),
                "top5_exact": str(bool(exact_ranks)).lower(),
                "top5_canonical": str(bool(canonical_ranks)).lower(),
                "top5_class": str(bool(class_ranks)).lower(),
                "mrr_exact": 1.0 / exact_ranks[0] if exact_ranks else 0.0,
                "mrr_canonical": 1.0 / canonical_ranks[0] if canonical_ranks else 0.0,
                "mrr_class": 1.0 / class_ranks[0] if class_ranks else 0.0,
                "policy_top1": policy[0]["circuit"] if policy else "",
                "policy_top1_same_as_raw": str(bool(policy and raw and policy[0]["canonical"] == raw[0]["canonical"])).lower(),
                "confidence_2": len(confidence[2]),
                "confidence_4": len(confidence[4]),
                "confidence_6": len(confidence[6]),
                "confidence_8": len(confidence[8]),
                "confidence_10": len(confidence[10]),
                "confidence_4_classes": len(
                    {model["class"] for model in confidence[4]}
                ),
            }
        )
    summary = {}
    for split in ("development", "internal_held_out"):
        subset = [row for row in records if row["split"] == split]
        if not subset:
            continue

        def rate(key: str) -> float:
            return sum(1 for row in subset if row[key] == "true") / len(subset)

        summary[split] = {
            "spectra": len(subset),
            "exact": {f"top{k}": rate(f"top{k}_exact") for k in (1, 3, 5)},
            "canonical": {f"top{k}": rate(f"top{k}_canonical") for k in (1, 3, 5)},
            "class": {f"top{k}": rate(f"top{k}_class") for k in (1, 3, 5)},
            "mrr_exact": statistics.fmean(row["mrr_exact"] for row in subset),
            "mrr_canonical": statistics.fmean(row["mrr_canonical"] for row in subset),
            "mrr_class": statistics.fmean(row["mrr_class"] for row in subset),
            "truncated": sum(1 for row in subset if row["truncated"] == "true"),
            "certified_top5_median": statistics.median(
                row["certified_top5"] for row in subset
            ),
            "policy_top1_changed": sum(
                1 for row in subset if row["policy_top1_same_as_raw"] == "false"
            ),
            "confidence_sets": {
                f"delta_{threshold}": {
                    "mean_size": statistics.fmean(
                        row[f"confidence_{threshold}"] for row in subset
                    ),
                    "median_size": statistics.median(
                        row[f"confidence_{threshold}"] for row in subset
                    ),
                    "multi_model_fraction": sum(
                        1 for row in subset if row[f"confidence_{threshold}"] > 1
                    )
                    / len(subset),
                }
                for threshold in (2, 4, 6, 8, 10)
            },
            "confidence_4_multi_class_fraction": sum(
                1 for row in subset if row["confidence_4_classes"] > 1
            )
            / len(subset),
        }
    return records, summary


def jaccard(left: set[str], right: set[str]) -> float:
    """Jaccard overlap."""
    return len(left & right) / len(left | right) if left | right else 1.0


def seed_top5() -> tuple[list[dict], list[dict], dict]:
    """Per-spectrum Top-5 stability and aggregated multisemilla Top-5."""
    rows = [
        json.loads(line)
        for line in SEED_RESULTS.read_text().splitlines()
        if line.strip() and json.loads(line).get("status") == "ok"
    ]
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(row["bank"], row["spectrum_id"])].append(row)
    per_spectrum = []
    aggregated = []
    for (bank, spectrum), runs in sorted(grouped.items()):
        sets = []
        model_ranks = defaultdict(list)
        model_classes = {}
        top1 = []
        for run in runs:
            models = []
            seen = set()
            for item in run.get("ranked") or []:
                circuit = item.get("circuit") or ""
                canonical = reports.canonical(circuit)
                if canonical in seen:
                    continue
                seen.add(canonical)
                models.append((canonical, circuit))
                if len(models) == K:
                    break
            sets.append({item[0] for item in models})
            top1.append(reports.canonical(run.get("selected_circuit") or ""))
            for index, (canonical, circuit) in enumerate(models):
                model_ranks[canonical].append(index + 1)
                model_classes[canonical] = reports.class_key(
                    run.get("class") or reports.structural_class(circuit)
                )
        pairwise = [
            jaccard(sets[i], sets[j])
            for i in range(len(sets))
            for j in range(i + 1, len(sets))
        ]
        modal = Counter(tuple(sorted(item)) for item in sets).most_common(1)[0][0]
        per_spectrum.append(
            {
                "bank": bank,
                "spectrum_id": spectrum,
                "runs": len(runs),
                "top1_unique": len(set(top1)),
                "top1_stable": str(len(set(top1)) == 1).lower(),
                "top5_stable": str(all(item == sets[0] for item in sets)).lower(),
                "top5_jaccard_median": statistics.median(pairwise) if pairwise else 1.0,
                "top5_modal_frequency": sum(1 for item in sets if tuple(sorted(item)) == modal) / len(sets),
                "top1_unstable_top5_stable": str(len(set(top1)) > 1 and all(item == sets[0] for item in sets)).lower(),
                "class_diversity": len({model_classes.get(item, "") for item in set().union(*sets)}),
            }
        )
        ranked_models = sorted(
            model_ranks.items(),
            key=lambda item: (-len(item[1]), statistics.mean(item[1]), item[0]),
        )[:K]
        for rank, (canonical, ranks) in enumerate(ranked_models, start=1):
            aggregated.append(
                {
                    "bank": bank,
                    "spectrum_id": spectrum,
                    "rank": rank,
                    "canonical": canonical,
                    "class": model_classes.get(canonical, ""),
                    "frequency": len(ranks) / len(runs),
                    "mean_rank": statistics.mean(ranks),
                    "median_rank": statistics.median(ranks),
                }
            )
    summary = {
        "spectra": len(per_spectrum),
        "runs": sum(row["runs"] for row in per_spectrum),
        "top1_stable": sum(1 for row in per_spectrum if row["top1_stable"] == "true"),
        "top5_stable": sum(1 for row in per_spectrum if row["top5_stable"] == "true"),
        "top1_unstable_top5_stable": sum(
            1 for row in per_spectrum if row["top1_unstable_top5_stable"] == "true"
        ),
        "median_top5_jaccard": statistics.median(
            row["top5_jaccard_median"] for row in per_spectrum
        ),
        "median_modal_frequency": statistics.median(
            row["top5_modal_frequency"] for row in per_spectrum
        ),
        "median_class_diversity": statistics.median(
            row["class_diversity"] for row in per_spectrum
        ),
    }
    return per_spectrum, aggregated, summary


def prediction_top5(
    results_path: Path = PREDICTIVE_RESULTS,
) -> tuple[list[dict], dict]:
    """Predictive envelope of the Top-5 in an expanded campaign.

    ``results_path`` defaults to the 201-spectrum campaign; the large
    campaigns pass their own ``results.jsonl``.
    """
    if not results_path.exists():
        return [], {"available": False}
    results = [
        json.loads(line)
        for line in results_path.read_text().splitlines()
        if line.strip() and json.loads(line).get("status") == "ok"
    ]
    outcomes = {
        (row["bank"], row["spectrum_id"]): row
        for row in run.load_outcomes(reports.discover_banks())
    }
    records = []
    for result in results:
        base = result.get("spectrum_id", "")
        suffix = f"__{result.get('scheme', '')}"
        if suffix and base.endswith(suffix):
            base = base[: -len(suffix)]
        prefix = f"{result.get('bank', '')}__"
        if prefix and base.startswith(prefix):
            base = base[len(prefix) :]
        outcome = outcomes.get((result.get("bank", ""), base))
        if outcome is None:
            continue
        source = runner.spectrum_path(outcome)
        if source is None:
            continue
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
            continue
        holdout = [points[index] for index in scheme[2]]
        errors = []
        try:
            report = json.loads((ROOT / result["report"]).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        for entry in report.get("ranked") or []:
            if entry.get("discarded") is not None:
                continue
            circuit = entry.get("circuit") or ""
            fit = reports.find_fit(report, circuit)
            if not fit:
                continue
            parameters = [
                parameter.get("value") for parameter in fit.get("parameters") or []
            ]
            if not all(isinstance(value, (int, float)) for value in parameters):
                continue
            prediction = frequency_holdout.predict(circuit, parameters, holdout)
            if prediction.get("ok"):
                errors.append(prediction["relative_rmse"])
            if len(errors) == K:
                break
        if not errors:
            continue
        records.append(
            {
                "bank": result.get("bank", ""),
                "split": result.get("split", ""),
                "spectrum_id": base,
                "scheme": result.get("scheme", ""),
                "evaluated": len(errors),
                "top1": errors[0],
                "best": min(errors),
                "median": statistics.median(errors),
                "worst": max(errors),
                "spread": max(errors) - min(errors),
                "top1_is_best": str(errors[0] <= min(errors) + 1e-15).lower(),
            }
        )
    summary = {"available": bool(records)}
    if records:
        summary.update(
            {
                "runs": len(records),
                "median_best": statistics.median(row["best"] for row in records),
                "median_median": statistics.median(row["median"] for row in records),
                "median_worst": statistics.median(row["worst"] for row in records),
                "median_spread": statistics.median(row["spread"] for row in records),
                "top1_is_best": sum(1 for row in records if row["top1_is_best"] == "true"),
                "by_scheme": {
                    scheme: {
                        "runs": sum(1 for row in records if row["scheme"] == scheme),
                        "median_spread": statistics.median(
                            row["spread"] for row in records if row["scheme"] == scheme
                        ),
                    }
                    for scheme in sorted({row["scheme"] for row in records})
                },
            }
        )
    return records, summary


def render(summary: dict) -> str:
    """Human-readable Top-5 report."""
    lines = [
        "# Top-5 campaign analysis",
        "",
        "> Reconstructed from stored reports; no refit. The raw Top-5 is the",
        "> AICc order before policy. The policy Top-5 moves the selected model",
        "> first and keeps the remaining raw order. Candidates are deduplicated",
        "> by canonical signature; no candidate is invented.",
        "",
        "## Development and held-out",
        "",
        "| split | spectra | exact top-1/3/5 | canonical top-1/3/5 | class top-1/3/5 | MRR canonical |",
        "| --- | ---: | --- | --- | --- | ---: |",
    ]
    for split, entry in summary["outcomes"].items():
        exact = "/".join(f"{100 * entry['exact'][f'top{k}']:.1f}" for k in (1, 3, 5))
        canonical = "/".join(
            f"{100 * entry['canonical'][f'top{k}']:.1f}" for k in (1, 3, 5)
        )
        klass = "/".join(f"{100 * entry['class'][f'top{k}']:.1f}" for k in (1, 3, 5))
        lines.append(
            f"| {split} | {entry['spectra']} | {exact} | {canonical} | {klass} | "
            f"{entry['mrr_canonical']:.3f} |"
        )
    lines += [
        "",
        "### AICc confidence set",
        "",
        "| split | mean size Δ2 | multi-model Δ2 | multi-model Δ4 | multi-model Δ8 | multi-class Δ4 |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for split, entry in summary["outcomes"].items():
        confidence = entry["confidence_sets"]
        lines.append(
            f"| {split} | {confidence['delta_2']['mean_size']:.2f} | "
            f"{100 * confidence['delta_2']['multi_model_fraction']:.1f} % | "
            f"{100 * confidence['delta_4']['multi_model_fraction']:.1f} % | "
            f"{100 * confidence['delta_8']['multi_model_fraction']:.1f} % | "
            f"{100 * entry['confidence_4_multi_class_fraction']:.1f} % |"
        )
    lines += [
        "",
        "## Seed stability",
        "",
        f"- spectra: {summary['seeds']['spectra']}",
        f"- runs: {summary['seeds']['runs']}",
        f"- canonical top-1 stable: {summary['seeds']['top1_stable']}/{summary['seeds']['spectra']}",
        f"- Top-5 set stable: {summary['seeds']['top5_stable']}/{summary['seeds']['spectra']}",
        f"- top-1 unstable but Top-5 stable: {summary['seeds']['top1_unstable_top5_stable']}/{summary['seeds']['spectra']}",
        f"- median Top-5 Jaccard: {summary['seeds']['median_top5_jaccard']:.3f}",
        f"- median modal Top-5 frequency: {summary['seeds']['median_modal_frequency']:.3f}",
        "",
        "## Predictive envelope",
        "",
    ]
    if summary["prediction"].get("available"):
        entry = summary["prediction"]
        lines += [
            f"- runs: {entry['runs']}",
            f"- median best/median/worst RMSE: {entry['median_best']:.3e} / "
            f"{entry['median_median']:.3e} / {entry['median_worst']:.3e}",
            f"- median Top-5 spread: {entry['median_spread']:.3e}",
            f"- top-1 is the best of the five: {entry['top1_is_best']}/{entry['runs']}",
        ]
    else:
        lines.append("- not available")
    lines += [
        "",
        "## Reading",
        "",
        "The Top-5 does not turn five models into five truths. It prevents a",
        "small optimization or policy difference from hiding a multimodel",
        "problem. The policy Top-5 is a separate view; the raw Top-5 is never",
        "overwritten.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    outcome_rows, outcome_summary = outcome_top5()
    seed_rows, aggregated, seed_summary = seed_top5()
    prediction_rows, prediction_summary = prediction_top5()
    summary = {
        "outcomes": outcome_summary,
        "seeds": seed_summary,
        "prediction": prediction_summary,
    }
    summary["_provenance"] = provenance.header(
        ROOT,
        inputs=[
            ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv",
            SEED_RESULTS,
            PREDICTIVE_RESULTS,
        ],
        operation_type="top5-reconstruction",
        refit=False,
        rerank=False,
        notes="Raw and policy Top-5 reconstructed from stored reports.",
    )
    if args.write:
        write_csv(OUT / "outcome_top5.csv", outcome_rows)
        write_csv(OUT / "seed_top5_per_spectrum.csv", seed_rows)
        write_csv(OUT / "seed_top5_aggregated.csv", aggregated)
        write_csv(OUT / "prediction_top5_envelope.csv", prediction_rows)
        (OUT / "summary.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8"
        )
        (OUT / "README.md").write_text(render(summary), encoding="utf-8")
        manifest = common.manifest(
            "dev-20261027-top5-001",
            "top5-historical-reconstruction",
            dataset_manifest=ROOT / "paper-evaluation" / "reevaluation" / "summary.json",
            split_id="all-campaigns",
            refit=False,
            rerank=False,
            notes="Raw/policy Top-5, recall, stability and prediction envelope.",
        )
        manifest["summary"] = {
            key: value for key, value in summary.items() if key != "_provenance"
        }
        common.write_manifest(manifest)
        print(f"wrote {len(outcome_rows)} outcomes, {len(seed_rows)} seed spectra, "
              f"{len(aggregated)} aggregated, {len(prediction_rows)} prediction rows")
    else:
        print(json.dumps(summary, indent=2)[:4000])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
