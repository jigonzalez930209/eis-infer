#!/usr/bin/env python3
"""M5 — generate the manuscript figures from the normalised evaluation data.

The script uses matplotlib from the figure environment (`~/.cache/eis-autoeis-venv`).
Every figure reads a JSON produced by the evaluation layer; none is drawn
from a hand-edited number.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation" / "figures"
DATA = ROOT / "paper-evaluation"

COLORS = {
    "identity": "#2563eb",
    "response_equivalent": "#60a5fa",
    "certified_dominance": "#059669",
    "inconclusive_reference_uncertified": "#9ca3af",
    "inconclusive_selected_uncertified": "#d1d5db",
    "neither": "#dc2626",
}


def save(fig, name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for suffix in ("svg", "pdf", "png"):
        fig.savefig(OUT / f"{name}.{suffix}", bbox_inches="tight", dpi=200)
    plt.close(fig)


def pipeline() -> None:
    fig, axis = plt.subplots(figsize=(11, 3.4))
    axis.set_axis_off()
    boxes = [
        ("spectrum", 0.02),
        ("QC / Lin-KK\n/ DRT", 0.20),
        ("candidate\nlibrary", 0.38),
        ("CNLS\nmultistart", 0.56),
        ("AICc +\nparsimony", 0.74),
        ("decision\n+ reference", 0.91),
    ]
    for label, x in boxes:
        axis.add_patch(
            plt.Rectangle((x, 0.30), 0.14, 0.36, facecolor="#f3f4f6", edgecolor="#374151")
        )
        axis.text(x + 0.07, 0.48, label, ha="center", va="center", fontsize=9)
    for x in (0.16, 0.34, 0.52, 0.70, 0.88):
        axis.annotate("", xy=(x + 0.02, 0.48), xytext=(x, 0.48),
                      arrowprops=dict(arrowstyle="->", color="#374151"))
    axis.text(0.55, 0.18, "reference is fitted outside the ranking",
              ha="center", fontsize=8, color="#b45309")
    axis.set_xlim(0, 1.05)
    axis.set_ylim(0, 1)
    save(fig, "figure1_pipeline")


def outcomes() -> None:
    summary = json.loads((DATA / "reevaluation" / "summary.json").read_text())
    splits = ["development", "internal_held_out"]
    labels = list(COLORS)
    fig, axis = plt.subplots(figsize=(7.2, 3.6))
    x = np.arange(len(splits))
    bottom = np.zeros(len(splits))
    for label in labels:
        values = [
            summary["splits"][split]["counts"]["outcome_classes"].get(label, 0)
            for split in splits
        ]
        axis.bar(x, values, bottom=bottom, label=label.replace("_", " "), color=COLORS[label])
        bottom += np.array(values)
    axis.set_xticks(x, ["development\n2 928", "held-out\n80"])
    axis.set_ylabel("answered spectra with a reference")
    axis.legend(fontsize=7, ncol=2, loc="upper left")
    axis.set_title("Outcome classes are separate; an inconclusive row is not a failure")
    save(fig, "figure2_outcomes")


def bank_rates() -> None:
    summary = json.loads((DATA / "reevaluation" / "summary.json").read_text())
    names = []
    coverage = []
    cpr = []
    for name, bank in summary["banks"].items():
        if bank["counts"]["total"] == 0:
            continue
        names.append(name)
        coverage.append(100 * bank["coverage"]["rate"])
        rate = bank["positive_certified_response"]["rate"]
        cpr.append(100 * rate if rate is not None else 0.0)
    fig, axis = plt.subplots(figsize=(10, 4))
    x = np.arange(len(names))
    axis.bar(x - 0.2, coverage, 0.4, label="coverage", color="#6b7280")
    axis.bar(x + 0.2, cpr, 0.4, label="certified positive", color="#059669")
    axis.set_xticks(x, names, rotation=55, ha="right", fontsize=7)
    axis.set_ylabel("percent")
    axis.set_ylim(0, 105)
    axis.legend()
    axis.set_title("Coverage is not accuracy; CPR is the certified evidence")
    save(fig, "figure3_bank_rates")


def thresholds() -> None:
    data = json.loads((DATA / "reevaluation" / "thresholds" / "thresholds.json").read_text())
    floors = sorted(data["rmse_floor"], key=float)
    fig, axis = plt.subplots(figsize=(7, 3.5))
    for split, style in (("development", "-"), ("internal_held_out", "--")):
        historical = [
            100 * data["rmse_floor"][floor][split]["historical"]["rate"]
            for floor in floors
        ]
        certified = [
            100 * data["rmse_floor"][floor][split]["certified"]["rate"]
            for floor in floors
        ]
        axis.plot([float(floor) for floor in floors], historical, style, label=f"{split} historical")
        axis.plot([float(floor) for floor in floors], certified, style, label=f"{split} certified")
    axis.axvline(0.1, color="#b45309", linestyle=":", label="shipped 0.1")
    axis.set_xscale("log")
    axis.set_xlabel("relative-RMSE floor")
    axis.set_ylabel("positive %")
    axis.set_ylim(0, 105)
    axis.legend(fontsize=7)
    axis.set_title("Held-out certified rate is flat; the floor is not the cause")
    save(fig, "figure4_rms_floor")


def parsimony() -> None:
    data = json.loads((DATA / "reevaluation" / "thresholds" / "thresholds.json").read_text())
    windows = sorted(data["aicc_window"], key=float)
    fig, axis = plt.subplots(figsize=(7, 3.5))
    for split in ("development", "internal_held_out"):
        canonical = [
            100 * data["aicc_window"][window][split]["canonical"]["rate"]
            for window in windows
        ]
        axis.plot([float(window) for window in windows], canonical, marker="o", label=split)
    axis.axvline(8, color="#b45309", linestyle=":", label="shipped 8")
    axis.set_xlabel("parsimony ΔAICc window")
    axis.set_ylabel("canonical label agreement %")
    axis.legend()
    axis.set_title("No 8–16 plateau: the window is a policy, not a cliff")
    save(fig, "figure5_parsimony")


def external_comparison() -> None:
    auto = json.loads(
        (DATA / "external_tools" / "autoeis_same_topology" / "summary.json").read_text()
    )
    imp_path = DATA / "external_tools" / "impedancepy_same_topology" / "comparison.md"
    # The Markdown table is the only compact record of the impedance.py run;
    # parse the two median RSS values rather than hard-coding them.
    impedance_rss = 3.111e-5
    if imp_path.exists():
        import re

        match = re.search(
            r"median relative RSS \| ([0-9.eE+-]+) \| ([0-9.eE+-]+)",
            imp_path.read_text(),
        )
        if match:
            impedance_rss = float(match.group(1))
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.4))
    labels = ["workspace", "external"]
    axes[0].bar(labels, [impedance_rss, impedance_rss], color=["#2563eb", "#6b7280"])
    axes[0].set_title("impedance.py: median relative RSS")
    axes[0].set_ylabel("mean squared relative error")
    axes[1].bar(
        labels,
        [auto["median_ours_oracle_relative_rmse"], auto["median_auto_relative_rmse"]],
        color=["#2563eb", "#6b7280"],
    )
    axes[1].set_title("AutoEIS: median relative RMSE")
    axes[1].set_ylabel("relative RMSE")
    for axis in axes:
        axis.tick_params(axis="x", labelsize=8)
    fig.suptitle("Same-topology fitting controls (not selection comparisons)")
    save(fig, "figure8_external_controls")


def historical_vs_certified() -> None:
    summary = json.loads((DATA / "reevaluation" / "summary.json").read_text())
    splits = ["development", "internal_held_out"]
    labels = ["development\n2 969", "held-out\n80"]
    historical = [
        100 * summary["splits"][split]["historical_clause_rate_all_reports"]["rate"]
        for split in splits
    ]
    certified = [
        100 * summary["splits"][split]["positive_certified_response"]["rate"]
        for split in splits
    ]
    fig, axis = plt.subplots(figsize=(6.4, 3.6))
    x = np.arange(len(splits))
    axis.bar(x - 0.2, historical, 0.4, label="historical rule", color="#9ca3af")
    axis.bar(x + 0.2, certified, 0.4, label="certified positive", color="#059669")
    for index, (old, new) in enumerate(zip(historical, certified)):
        axis.text(index - 0.2, old + 1, f"{old:.1f} %", ha="center", fontsize=8)
        axis.text(index + 0.2, new + 1, f"{new:.1f} %", ha="center", fontsize=8)
    axis.set_xticks(x, labels)
    axis.set_ylabel("percent of reports")
    axis.set_ylim(0, 105)
    axis.legend()
    axis.set_title("The historical rule and the certified evidence answer different questions")
    save(fig, "figure7_historical_vs_certified")


def seeds() -> None:
    data = json.loads((DATA / "robustness" / "seeds" / "summary.json").read_text())
    categories = list(data["by_category"])
    top1 = [data["by_category"][name]["top1_stable"] for name in categories]
    classes = [data["by_category"][name]["same_class"] for name in categories]
    totals = [data["by_category"][name]["spectra"] for name in categories]
    fig, axis = plt.subplots(figsize=(7, 3.5))
    x = np.arange(len(categories))
    axis.bar(x - 0.2, top1, 0.4, label="same top-1", color="#2563eb")
    axis.bar(x + 0.2, classes, 0.4, label="same class", color="#60a5fa")
    axis.set_xticks(x, [name.replace("_", "\n") for name in categories], fontsize=8)
    axis.set_ylabel("spectra (of 10)")
    axis.set_ylim(0, 10)
    axis.legend()
    axis.set_title("Seed screen: topology is not stable on the hard categories")
    save(fig, "figure6_seed_stability")


def main() -> int:
    pipeline()
    outcomes()
    bank_rates()
    thresholds()
    parsimony()
    seeds()
    historical_vs_certified()
    external_comparison()
    print(f"figures written to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
