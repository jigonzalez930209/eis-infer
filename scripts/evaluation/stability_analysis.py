#!/usr/bin/env python3
"""Per-spectrum stability, consensus and transition analysis.

Reads the 100-spectrum × 11-seed campaign and derives:

- per-spectrum topology/class entropy, modal frequencies, margin and Jaccard;
- parameter variation inside the modal topology;
- a dominant transition cause;
- four diagnostic consensus selectors and their agreement with seed 42.

The consensus is diagnostic: it does not replace the frozen seed-42 decision.

Run:
    python3 scripts/evaluation/stability_analysis.py --write
    python3 scripts/evaluation/stability_analysis.py --check
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import reports  # noqa: E402

OUT = ROOT / "paper-evaluation" / "stability"
INPUT = ROOT / "paper-evaluation" / "robustness" / "seeds" / "results.jsonl"
SUMMARY = ROOT / "paper-evaluation" / "robustness" / "seeds" / "summary.json"


def load_rows() -> list[dict]:
    """Read the seed campaign, keeping successful answered runs."""
    rows = [json.loads(line) for line in INPUT.read_text().splitlines() if line.strip()]
    return [
        row
        for row in rows
        if row.get("status") == "ok" and not row.get("abstain", False)
    ]


def grouped(rows: list[dict]) -> dict[tuple[str, str, str], list[dict]]:
    """Group runs by bank, spectrum and difficulty category."""
    groups: dict[tuple[str, str, str], list[dict]] = defaultdict(list)
    for row in rows:
        groups[(row["bank"], row["spectrum_id"], row.get("category", "unknown"))].append(row)
    for values in groups.values():
        values.sort(key=lambda item: item["seed"])
    return groups


def entropy(counter: Counter) -> tuple[float, float]:
    """Shannon entropy and its normalization by log(k)."""
    total = sum(counter.values())
    if total == 0 or len(counter) <= 1:
        return 0.0, 0.0
    value = -sum((count / total) * math.log(count / total) for count in counter.values())
    return value, value / math.log(len(counter))


def jaccard_mean(runs: list[dict]) -> float:
    """Mean Jaccard overlap of the top-3 circuits across seed pairs."""
    sets = [
        {item["circuit"] for item in run.get("ranked", [])[:3]}
        for run in runs
    ]
    values = []
    for left in range(len(sets)):
        for right in range(left + 1, len(sets)):
            union = sets[left] | sets[right]
            if union:
                values.append(len(sets[left] & sets[right]) / len(union))
    return statistics.fmean(values) if values else 0.0


def parameter_cv(runs: list[dict], circuit: str) -> float | None:
    """Median coefficient of variation inside one topology."""
    selected = [run for run in runs if run["selected_circuit"] == circuit]
    if len(selected) < 2:
        return None
    count = min(len(run.get("parameters", [])) for run in selected)
    values = []
    for index in range(count):
        samples = [run["parameters"][index] for run in selected]
        mean = statistics.fmean(samples)
        if abs(mean) > 1e-12:
            values.append(statistics.pstdev(samples) / abs(mean))
    return statistics.median(values) if values else None


def complexity(circuit: str) -> int:
    """Approximate element count from the circuit code."""
    return len(re.findall(r"[A-Z]+\d*", circuit))


def modal(counter: Counter, runs: list[dict]) -> str | None:
    """Most frequent circuit, deterministically tie-broken by name."""
    if not counter:
        return None
    return sorted(counter.items(), key=lambda item: (-item[1], item[0]))[0][0]


def median_aicc_by_topology(runs: list[dict]) -> str | None:
    """Topology with the smallest median AICc across seeds."""
    values: dict[str, list[float]] = defaultdict(list)
    for run in runs:
        if run.get("aicc") is not None:
            values[run["selected_circuit"]].append(float(run["aicc"]))
    if not values:
        return None
    return min(
        values,
        key=lambda circuit: (statistics.median(values[circuit]), circuit),
    )


def best_objective(runs: list[dict]) -> str | None:
    """Topology of the best observed relative RMSE."""
    finite = [run for run in runs if run.get("relative_rmse") is not None]
    if not finite:
        return None
    return min(finite, key=lambda run: (run["relative_rmse"], run["selected_circuit"]))[
        "selected_circuit"
    ]


def frequency_prediction(runs: list[dict]) -> str | None:
    """Modal topology, tie-broken by the best relative RMSE."""
    counter = Counter(run["selected_circuit"] for run in runs)
    if not counter:
        return None
    best_rmse: dict[str, float] = {}
    for run in runs:
        value = run.get("relative_rmse")
        if value is not None:
            best_rmse[run["selected_circuit"]] = min(
                best_rmse.get(run["selected_circuit"], float("inf")), value
            )
    return min(
        counter,
        key=lambda circuit: (-counter[circuit], best_rmse.get(circuit, float("inf")), circuit),
    )


def seed42(runs: list[dict]) -> dict | None:
    """The frozen production seed row."""
    return next((run for run in runs if run["seed"] == 42), None)


def per_spectrum(groups: dict) -> list[dict]:
    """Compute one stability row per spectrum."""
    result = []
    for (bank, spectrum, category), runs in sorted(groups.items()):
        topologies = Counter(run["selected_circuit"] for run in runs)
        classes = Counter(reports.class_key(run.get("class")) or reports.structural_class(run["selected_circuit"]) for run in runs)
        top1 = modal(topologies, runs)
        top_class = modal(classes, runs)
        entropy_value, normalized = entropy(topologies)
        margin = (
            (sorted(topologies.values(), reverse=True)[0] - sorted(topologies.values(), reverse=True)[1])
            / len(runs)
            if len(topologies) > 1
            else 1.0
        )
        baseline = seed42(runs)
        best = min((run["relative_rmse"] for run in runs if run.get("relative_rmse") is not None), default=None)
        seed42_rmse = baseline.get("relative_rmse") if baseline else None
        regret = (
            (seed42_rmse - best) / best
            if best and seed42_rmse is not None and best > 0
            else None
        )
        parameter = parameter_cv(runs, top1) if top1 else None
        if len(topologies) == 1:
            cause = "stable"
        elif len(classes) == 1:
            cause = "same_class_topology_shift"
        elif parameter is not None and parameter > 0.5:
            cause = "same_topology_parameter_shift"
        elif len({run["candidates"] for run in runs}) > 1:
            cause = "candidate_pool_change"
        else:
            cause = "topology_change"
        result.append(
            {
                "bank": bank,
                "spectrum_id": spectrum,
                "category": category,
                "runs": len(runs),
                "unique_topologies": len(topologies),
                "unique_classes": len(classes),
                "modal_top1": top1,
                "modal_top1_frequency": topologies[top1] / len(runs) if top1 else 0.0,
                "modal_class": top_class,
                "modal_class_frequency": classes[top_class] / len(runs) if top_class else 0.0,
                "topology_entropy": entropy_value,
                "normalized_entropy": normalized,
                "modal_margin": margin,
                "jaccard_top3": jaccard_mean(runs),
                "seed42_matches_modal": bool(baseline and baseline["selected_circuit"] == top1),
                "seed42_regret": regret,
                "parameter_cv_median": parameter,
                "transition_cause": cause,
            }
        )
    return result


def consensus_rows(groups: dict) -> list[dict]:
    """Compare four diagnostic consensus selectors with seed 42."""
    result = []
    for (bank, spectrum, category), runs in sorted(groups.items()):
        baseline = seed42(runs)
        if baseline is None:
            continue
        class42 = reports.class_key(baseline.get("class")) or reports.structural_class(baseline["selected_circuit"])
        selectors = {
            "modal": modal(Counter(run["selected_circuit"] for run in runs), runs),
            "best_objective": best_objective(runs),
            "median_aicc": median_aicc_by_topology(runs),
            "frequency_prediction": frequency_prediction(runs),
        }
        for name, circuit in selectors.items():
            if circuit is None:
                continue
            selected = next(
                run for run in runs if run["selected_circuit"] == circuit
            )
            selected_class = reports.class_key(selected.get("class")) or reports.structural_class(circuit)
            positive = bool(
                selected.get("reference_dominates") or selected.get("reference_indistinguishable")
            )
            result.append(
                {
                    "bank": bank,
                    "spectrum_id": spectrum,
                    "category": category,
                    "selector": name,
                    "circuit": circuit,
                    "exact_agreement_seed42": circuit == baseline["selected_circuit"],
                    "class_agreement_seed42": selected_class == class42,
                    "relative_rmse": selected.get("relative_rmse"),
                    "complexity": complexity(circuit),
                    "positive_relation": positive,
                }
            )
    return result


def render_summary(metrics: list[dict], comparisons: list[dict]) -> str:
    """Render the human-readable stability report."""
    causes = Counter(row["transition_cause"] for row in metrics)
    selectors = defaultdict(list)
    for row in comparisons:
        selectors[row["selector"]].append(row)

    def rate(rows: list[dict], key: str) -> str:
        value = sum(1 for row in rows if row[key])
        return f"{value}/{len(rows)}"

    lines = [
        "# Seed stability and diagnostic consensus",
        "",
        "> Generated by `scripts/evaluation/stability_analysis.py` from the",
        "> 100-spectrum × 11-seed campaign. The consensus is diagnostic; it does",
        "> not replace the frozen seed-42 decision.",
        "",
        f"**Spectra:** {len(metrics)}  ",
        f"**Runs:** {sum(row['runs'] for row in metrics)}",
        "",
        "## Transition causes",
        "",
        "| cause | spectra |",
        "| --- | ---: |",
    ]
    for cause, count in sorted(causes.items()):
        lines.append(f"| {cause} | {count} |")
    lines += [
        "",
        "## Consensus comparison",
        "",
        "| selector | exact vs seed 42 | class vs seed 42 | median relative RMSE | median complexity |",
        "| --- | --- | --- | ---: | ---: |",
    ]
    for name in ("modal", "best_objective", "median_aicc", "frequency_prediction"):
        rows = selectors[name]
        rmse = [row["relative_rmse"] for row in rows if row["relative_rmse"] is not None]
        complexity_values = [row["complexity"] for row in rows]
        lines.append(
            f"| {name} | {rate(rows, 'exact_agreement_seed42')} | "
            f"{rate(rows, 'class_agreement_seed42')} | "
            f"{statistics.median(rmse):.3e} | {statistics.median(complexity_values):.1f} |"
        )
    lines += [
        "",
        "## Reading",
        "",
        "`same_class_topology_shift` means the selection changed to another",
        "spelling or member of the same physical class. `same_topology_parameter_shift`",
        "means the topology was stable but the parameter vector was not. The two",
        "are different failures and are never collapsed into one stability score.",
        "",
        "The independent confirmation set is not part of this campaign; the",
        "consensus thresholds are diagnostic until that set exists.",
        "",
    ]
    return "\n".join(lines)


def _csv_text(rows: list[dict], fields: list[str]) -> str:
    import io

    buffer = io.StringIO()
    buffer.write(
        "# provenance: generated by scripts/evaluation/stability_analysis.py"
        " from paper-evaluation/robustness/seeds/results.jsonl\n"
    )
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    rows = load_rows()
    groups = grouped(rows)
    metrics = per_spectrum(groups)
    comparisons = consensus_rows(groups)
    outputs = {
        OUT / "per_spectrum_metrics.csv": _csv_text(
            metrics,
            [
                "bank",
                "spectrum_id",
                "category",
                "runs",
                "unique_topologies",
                "unique_classes",
                "modal_top1",
                "modal_top1_frequency",
                "modal_class",
                "modal_class_frequency",
                "topology_entropy",
                "normalized_entropy",
                "modal_margin",
                "jaccard_top3",
                "seed42_matches_modal",
                "seed42_regret",
                "parameter_cv_median",
                "transition_cause",
            ],
        ),
        OUT / "consensus_comparison.csv": _csv_text(
            comparisons,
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
        ),
        OUT / "README.md": render_summary(metrics, comparisons),
        OUT / "summary.json": json.dumps(
            {
                "spectra": len(metrics),
                "runs": len(rows),
                "causes": dict(Counter(row["transition_cause"] for row in metrics)),
                "seed42_modal_match": sum(1 for row in metrics if row["seed42_matches_modal"]),
                "median_topology_entropy": statistics.median(
                    row["topology_entropy"] for row in metrics
                ),
                "median_modal_margin": statistics.median(
                    row["modal_margin"] for row in metrics
                ),
            },
            indent=2,
        )
        + "\n",
    }
    if args.check:
        stale = [
            str(path)
            for path, expected in outputs.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != expected
        ]
        if stale:
            print("stale stability files: " + ", ".join(stale), file=sys.stderr)
            return 1
    elif args.write:
        for path, content in outputs.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        print(f"wrote {len(outputs)} stability files")
    print(f"spectra={len(metrics)} runs={len(rows)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
