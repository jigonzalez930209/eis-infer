#!/usr/bin/env python3
"""Generate the final stability, prediction and quadrant figures.

The figures read the finalization JSON/CSV artifacts; no number is typed by
hand. The script uses the matplotlib environment documented in the README:

    ~/.cache/eis-autoeis-venv/bin/python scripts/evaluation/finalize_figures.py
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation"
FIGURES = OUT / "figures"


def load(path: Path) -> dict:
    """Read a JSON document."""
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path: Path) -> list[dict]:
    """Read a provenance-prefixed CSV."""
    with path.open() as handle:
        first = handle.readline()
        if not first.startswith("#"):
            handle.seek(0)
        return list(csv.DictReader(handle))


def save(fig, name: str) -> None:
    """Save SVG, PDF and PNG masters."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    for suffix in ("svg", "pdf", "png"):
        fig.savefig(FIGURES / f"{name}.{suffix}", bbox_inches="tight", dpi=200)
    plt.close(fig)


def stability_alias() -> None:
    """Exact/canonical/class stability and the alias-only transition."""
    data = load(OUT / "stability" / "final_stability.json")
    labels = ["exact circuit", "canonical topology", "class"]
    values = [
        data["raw_stable"],
        data["canonical_stable"],
        data["class_stable"],
    ]
    fig, axis = plt.subplots(figsize=(7.2, 3.6))
    bars = axis.bar(labels, values, color=["#2563eb", "#059669", "#6b7280"])
    axis.set_ylim(0, 100)
    axis.set_ylabel("stable spectra / 100")
    axis.set_title("Stability depends on the equivalence relation")
    for bar, value in zip(bars, values):
        axis.text(bar.get_x() + bar.get_width() / 2, value + 1, str(value), ha="center")
    axis.text(
        0.5,
        0.92,
        f"alias-only transitions: {data['alias_only_transitions']}/100; "
        f"genuine topology changes: {data['genuine_topology_changes']}/100",
        transform=axis.transAxes,
        ha="center",
        fontsize=8,
        color="#b45309",
    )
    save(fig, "figure9_stability_alias")


def predictive() -> None:
    """Median relative RMSE by holdout scheme, interpolation vs extrapolation."""
    rows = read_csv(OUT / "predictive-validation" / "final_summary.csv")
    order = [
        "interleaved",
        "block",
        "random-1",
        "random-2",
        "random-3",
        "random-4",
        "random-5",
        "high_tail",
        "low_tail",
    ]
    labels = {
        "interleaved": "interleaved",
        "block": "block",
        "random-1": "random 1",
        "random-2": "random 2",
        "random-3": "random 3",
        "random-4": "random 4",
        "random-5": "random 5",
        "high_tail": "HF tail",
        "low_tail": "LF tail",
    }
    values = []
    colors = []
    coverage = []
    for name in order:
        row = next(item for item in rows if item["name"] == name)
        values.append(float(row["median_relative_rmse"]))
        coverage.append(float(row["coverage"]))
        colors.append("#dc2626" if name in {"high_tail", "low_tail"} else "#2563eb")
    fig, axis = plt.subplots(figsize=(8.4, 3.8))
    x = np.arange(len(order))
    axis.bar(x, values, color=colors)
    axis.set_yscale("log")
    axis.set_xticks(x, [labels[name] for name in order], rotation=30, ha="right")
    axis.set_ylabel("median relative RMSE")
    axis.set_title("Interpolation is low 10⁻³; extrapolation is 2–4 × 10⁻²")
    for index, (value, cov) in enumerate(zip(values, coverage)):
        axis.text(index, value * 1.15, f"{100 * cov:.0f}%", ha="center", fontsize=7)
    save(fig, "figure10_predictive_validation")


def quadrants() -> None:
    """Topology/parameter stability quadrants."""
    data = load(OUT / "stability" / "final_stability.json")["quadrants"]
    matrix = np.array(
        [
            [data["stable_stable"], data["stable_unstable"]],
            [data["unstable_stable"], data["unstable_unstable"]],
        ]
    )
    fig, axis = plt.subplots(figsize=(5.2, 4.0))
    image = axis.imshow(matrix, cmap="Blues", vmin=0, vmax=70)
    axis.set_xticks([0, 1], ["parameters stable", "parameters unstable"])
    axis.set_yticks([0, 1], ["topology stable", "topology unstable"])
    for row in range(2):
        for column in range(2):
            axis.text(
                column,
                row,
                str(matrix[row, column]),
                ha="center",
                va="center",
                fontsize=16,
                color="#111827" if matrix[row, column] < 40 else "white",
            )
    axis.set_title("Topology instability dominates")
    fig.colorbar(image, ax=axis, shrink=0.8, label="spectra / 100")
    save(fig, "figure11_stability_quadrants")


def main() -> int:
    stability_alias()
    predictive()
    quadrants()
    print("wrote figure9, figure10 and figure11")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
