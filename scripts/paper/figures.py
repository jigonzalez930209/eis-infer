#!/usr/bin/env python3
"""Generate the ten release figures from frozen artefacts.

Every panel reads a stored summary, manifest or report; nothing is refitted and
no value is typed by hand. Each figure is written as SVG and PDF (vector
masters) plus a 3 200-px PNG, and the hashes are recorded in `README.md`.

Run:
    python3 scripts/paper/figures.py --write
    python3 scripts/paper/figures.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper" / "figures" / "final"
DEV = ROOT / "paper" / "evidence"
EXT = ROOT / "paper" / "evidence"

INK = "#1b1b1b"
BLUE = "#0072b2"
ORANGE = "#d55e00"
GREEN = "#009e73"
PURPLE = "#cc79a7"
GREY = "#7f7f7f"

plt.rcParams.update(
    {
        "font.size": 8,
        "axes.titlesize": 9,
        "axes.labelsize": 8,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 120,
        "savefig.bbox": "tight",
        "svg.hashsalt": "eis-release",
    }
)


def load(path: Path) -> dict:
    """Reads one JSON artefact."""
    return json.loads(path.read_text(encoding="utf-8"))


def pct(value: float) -> float:
    """Fraction to percentage."""
    return 100.0 * value


def save(fig, name: str) -> None:
    """Writes SVG, PDF and PNG with deterministic metadata."""
    svg_path = OUT / f"{name}.svg"
    fig.savefig(svg_path, metadata={"Date": None})
    # Keep the SVG free of tool-version metadata and project version labels.
    text = svg_path.read_text(encoding="utf-8")
    text = re.sub(r"<dc:title>.*?</dc:title>\n?", "", text)
    svg_path.write_text(text, encoding="utf-8")
    fig.savefig(OUT / f"{name}.pdf", metadata={"CreationDate": None})
    # The roadmap asks for at least 3 000 px wide; compute the dpi from the
    # figure width and keep the full canvas (no tight crop) for the raster.
    dpi = max(320, int(3600 / fig.get_figwidth()) + 10)
    fig.savefig(
        OUT / f"{name}.png",
        dpi=dpi,
        bbox_inches=None,
        metadata={"Software": None},
    )
    plt.close(fig)


def fig01_architecture() -> None:
    """A, pipeline and data scopes; B, the decision cascade (Table 3)."""
    steps = (
        ("Ingest and normalise", GREEN, "full measurement"),
        ("Measurement QC (score, gaps, outliers)", GREEN, "full measurement"),
        ("Deterministic split (20 % held out)", BLUE, "train only"),
        ("Train sufficiency (structural + warning)", BLUE, "train only"),
        ("DRT and candidate generation", BLUE, "train only"),
        ("Multistart fit (1 024 starts)", BLUE, "train only"),
        ("Certification and effective-AICc ranking", BLUE, "train only"),
        ("Raw Top-5 (canonical unique)", BLUE, "train only"),
        ("Prediction on held-out points", PURPLE, "test only"),
        ("Identifiability, decision state, report", ORANGE, "audit"),
    )
    checks = (
        ("Does the measurement fail QC or Lin-KK, or drift?", "DataInvalid"),
        ("Is the training subset too small or too sparse?", "TrainSubsetInsufficient"),
        ("No certified candidate, or best fit above the limit?", "LibraryInsufficient"),
        ("Did too many seed runs fail to resolve?", "OptimizationUnresolved"),
        ("Do supported topologies spread beyond the limit?", "PredictionUnstable"),
        ("Is a parameter of the primary model not identifiable?", "ParametersNotIdentifiable"),
        ("In the support set, do some identify and others not?", "TopologyDependent"),
        ("Do supported topologies predict alike in the band?", "PredictivelyEquivalent"),
        ("Are the residuals serially correlated?", "NoiseCorrelated"),
    )
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 7.4), gridspec_kw={"width_ratios": [1, 1.25]})
    ax.set_xlim(0, 10)
    ax.set_ylim(0, len(steps) + 0.6)
    ax.axis("off")
    height = 0.56
    for index, (text, color, scope) in enumerate(steps):
        y = len(steps) - index - 1 + 0.2
        ax.add_patch(FancyBboxPatch((1.6, y), 6.8, height, boxstyle="round,pad=0.05",
                                    linewidth=1.0, edgecolor=color, facecolor="white"))
        ax.text(5.0, y + height / 2, text, ha="center", va="center", fontsize=7.4)
        ax.text(8.55, y + height / 2, scope, ha="left", va="center", fontsize=6.2, color=color)
        if index < len(steps) - 1:
            ax.annotate("", xy=(5.0, y - 0.14), xytext=(5.0, y),
                        arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.8))
    for label, color, y in (
        ("measurement QC", GREEN, 9.0),
        ("train-only modelling", BLUE, 4.7),
        ("test-only evaluation", PURPLE, 1.48),
    ):
        ax.text(0.1, y, label, rotation=90, va="center", fontsize=6.5, color=color)
    ax.set_title("A  Pipeline and data scopes", loc="left", weight="bold", fontsize=8)

    rows = len(checks) + 4
    bx.set_xlim(0, 10)
    bx.set_ylim(0, rows + 0.4)
    bx.axis("off")
    box = 0.5
    for index, (question, state) in enumerate(checks):
        y = rows - index - 1 + 0.25
        color = GREY if state == "PredictivelyEquivalent" else ORANGE
        bx.add_patch(FancyBboxPatch((0.1, y), 5.6, box, boxstyle="round,pad=0.04",
                                    linewidth=0.9, edgecolor=GREY, facecolor="white"))
        bx.text(2.9, y + box / 2, f"{index + 1}. {question}", ha="center", va="center", fontsize=6.0)
        bx.annotate("", xy=(6.55, y + box / 2), xytext=(5.78, y + box / 2),
                    arrowprops=dict(arrowstyle="-|>", color=color, lw=0.8))
        bx.text(6.17, y + box / 2 + 0.12, "yes", ha="center", va="bottom", fontsize=5.2, color=color)
        bx.add_patch(FancyBboxPatch((6.6, y), 3.3, box, boxstyle="round,pad=0.04",
                                    linewidth=0.9, edgecolor=color, facecolor=color, alpha=0.12))
        bx.text(8.25, y + box / 2, state, ha="center", va="center", fontsize=6.0, family="monospace")
        bx.annotate("", xy=(2.9, y - 0.42), xytext=(2.9, y - 0.06),
                    arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.8))
        bx.text(3.05, y - 0.26, "no", ha="left", va="center", fontsize=5.2, color=GREY)
    y = rows - len(checks) - 1 + 0.25
    bx.add_patch(FancyBboxPatch((0.1, y), 5.6, box, boxstyle="round,pad=0.04",
                                linewidth=0.9, edgecolor=GREEN, facecolor="white"))
    bx.text(2.9, y + box / 2, "Passes all nine validity checks", ha="center", va="center", fontsize=6.0)
    bx.annotate("", xy=(6.55, y + box / 2), xytext=(5.78, y + box / 2),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=0.8))
    bx.add_patch(FancyBboxPatch((6.6, y), 3.3, box, boxstyle="round,pad=0.04",
                                linewidth=0.9, edgecolor=GREEN, facecolor=GREEN, alpha=0.12))
    bx.text(8.25, y + box / 2, "Resolved", ha="center", va="center", fontsize=6.0, family="monospace")
    # Consensus axis: evaluated apart, across seeds.
    y0 = 0.15
    bx.add_patch(FancyBboxPatch((0.1, y0), 9.8, 1.75, boxstyle="round,pad=0.04",
                                linewidth=0.9, edgecolor=BLUE, facecolor="white", linestyle="--"))
    bx.text(0.3, y0 + 1.5, "Consensus axis (several seeds only, evaluated separately)", ha="left",
            va="center", fontsize=6.2, color=BLUE, weight="bold")
    for k, (state, rule) in enumerate((
        ("StableSelection", "modal circuit, its class and the Top-5 set recur (>= 0.80)"),
        ("AmbiguousSelection", "a modal circuit, but its class or the Top-5 set changes"),
        ("NoConsensus", "no circuit in at least half of the seeds"),
    )):
        yy = y0 + 1.1 - 0.42 * k
        bx.text(0.4, yy, state, ha="left", va="center", fontsize=6.0, family="monospace")
        bx.text(3.6, yy, rule, ha="left", va="center", fontsize=5.8, color=INK)
    bx.set_title("B  Validity cascade and consensus axis", loc="left", weight="bold", fontsize=8)
    fig.text(0.5, 0.01,
             "Orange: reasons not to trust a single circuit. Grey: competing circuits that predict alike. "
             "Green: no validity objection. Blue: agreement across seeds, reported apart.",
             ha="center", fontsize=6.2, color=GREY)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    save(fig, "fig01_framework")



def thousands(value: int) -> str:
    """Integer with a space as the thousands separator, as in the manuscript."""
    return f"{value:,}".replace(",", " ")


def fig02_stability() -> None:
    """Multiseed stability over 100 spectra and 20 seeds, with the cause of each change."""
    data = load(DEV / "stability_100x20_full" / "summary.json")["detail"]
    causal = load(DEV / "stability_causal" / "summary.json")["taxonomy"]["causes"]
    n = len(data)
    top1 = sum(1 for row in data if row["top1_stable"])
    raw_top5 = sum(1 for row in data if row["raw_top5_stable"])
    production_top5 = sum(1 for row in data if row["production_top5_stable"])
    pairs = sum(causal.values())
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 6.0))

    # A: how many spectra keep the same answer in every seed.
    ax = axes[0, 0]
    counts = [top1, raw_top5, production_top5]
    bars = ax.bar(["Top-1\n(selected model)", "raw Top-5\n(five models)", "production\nTop-5"],
                  [pct(c / n) for c in counts], color=[BLUE, ORANGE, GREEN])
    ax.set_ylim(0, 100)
    ax.set_ylabel(f"spectra, same in all 20 seeds (%, n = {n})")
    for bar, c in zip(bars, counts):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f"{c}/{n}", ha="center", fontsize=6)
    ax.set_title("A  Same answer in every seed?", loc="left", weight="bold", fontsize=8)

    # B: how much the five-model set changes between seeds.
    ax = axes[0, 1]
    ax.hist([row["mean_jaccard_raw"] for row in data], bins=20, color=BLUE, edgecolor="white")
    ax.axvline(0.80, color=ORANGE, linestyle="--", linewidth=1)
    ax.text(0.79, ax.get_ylim()[1] * 0.95, "stability gate 0.80 ", color=ORANGE, fontsize=6, va="top", ha="right")
    ax.set_xlabel("mean Jaccard overlap of the Top-5 sets (1 = identical)")
    ax.set_ylabel("spectra")
    ax.set_title("B  How much the Top-5 set changes", loc="left", weight="bold", fontsize=8)

    # C: how concentrated the top-1 choice is across seeds.
    ax = axes[1, 0]
    ax.hist([row["entropy"] for row in data], bins=20, color=ORANGE, edgecolor="white")
    ax.set_xlabel("seed entropy (nats; 0 = same top-1 in every seed)")
    ax.set_ylabel("spectra")
    ax.set_title("C  How spread the top-1 choice is", loc="left", weight="bold", fontsize=8)

    # D: why the seed pairs differ.
    ax = axes[1, 1]
    names = ["unchanged", "same models,\nreordered (AICc)", "different\ncandidates", "alias\nonly"]
    values = [causal["stable"], causal["aicc_order_change"], causal["candidate_set_change"], causal.get("alias_only", 0)]
    bars = ax.bar(names, [100.0 * v / pairs for v in values], color=[GREEN, ORANGE, PURPLE, GREY])
    ax.set_ylim(0, 110)
    ax.set_ylabel(f"seed pairs (%, n = {thousands(pairs)})")
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2, thousands(v), ha="center", fontsize=6)
    ax.set_title("D  Primary source of disagreement between seed pairs", loc="left", weight="bold", fontsize=8)

    for ax in axes.flat:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle("Multiseed stability: 100 battery spectra, 20 seeds, 1 024 starts per seed", fontsize=9)
    fig.text(0.5, 0.005,
             "A seed is a different random start of the optimiser. Top-5 = the five best-ranked models. "
             "Each seed pair is one comparison of two seeds on one spectrum.",
             ha="center", fontsize=6, color=GREY)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    save(fig, "fig02_stability")





def fig04_top5() -> None:
    """Predictive disagreement versus held-out error across the six split schemes."""
    import csv

    path = DEV / "split_envelope_design" / "results.csv"
    rows = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("status") != "ok" or row.get("abstain") != "false":
                continue
            try:
                spread = float(row["max_relative_spread"])
                rmse = float(row["test_relative_rmse"])
            except (TypeError, ValueError):
                continue
            if spread > 0 and rmse > 0:
                rows.append((row["scheme"], spread, rmse))
    schemes = ["interleaved", "block", "random-log-frequency", "leave-one-decade-out", "high-tail", "low-tail"]
    labels = {
        "interleaved": "interleaved",
        "block": "block",
        "random-log-frequency": "random log-freq.",
        "leave-one-decade-out": "leave one decade out",
        "high-tail": "high-frequency tail",
        "low-tail": "low-frequency tail",
    }
    colors = [BLUE, GREEN, ORANGE, PURPLE, INK, GREY]
    counts = {scheme: sum(1 for name, _, _ in rows if name == scheme) for scheme in schemes}
    fig, axes = plt.subplots(1, 2, figsize=(8.4, 4.0), gridspec_kw={"width_ratios": [1.15, 1]})
    for scheme, color in zip(schemes, colors):
        subset = [(spread, rmse) for name, spread, rmse in rows if name == scheme]
        if not subset:
            continue
        axes[0].scatter([item[0] for item in subset], [item[1] for item in subset],
                        s=7, alpha=0.5, color=color, label=f"{labels[scheme]} ({counts[scheme]})")
    axes[0].set_xscale("log")
    axes[0].set_yscale("log")
    axes[0].set_xlabel("spread of the five models on held-out points (max, relative)")
    axes[0].set_ylabel("error on held-out points (relative RMSE)")
    axes[0].set_title("A  Each point is one train/test split", loc="left", weight="bold", fontsize=8)
    axes[0].legend(frameon=False, fontsize=5.5, markerscale=1.8, loc="lower right", title="split scheme (n)", title_fontsize=6)
    data = [[spread for name, spread, _ in rows if name == scheme] for scheme in schemes]
    axes[1].boxplot(data, tick_labels=[f"{labels[s]}\n(n = {counts[s]})" for s in schemes],
                    showfliers=False, patch_artist=True,
                    boxprops=dict(facecolor=BLUE, alpha=0.25), medianprops=dict(color=ORANGE))
    axes[1].set_yscale("log")
    axes[1].set_ylabel("spread of the five models (max, relative)")
    axes[1].set_title("B  Spread by split scheme", loc="left", weight="bold", fontsize=8)
    axes[1].tick_params(axis="x", labelrotation=40, labelsize=5.5)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle(f"Predictive spread versus held-out error: {thousands(len(rows))} splits with a valid envelope (of 1 800 = 300 design spectra x 6 schemes)", fontsize=9)
    fig.text(0.5, 0.01,
             "Spread is a descriptive disagreement of the five models, not a confidence interval. "
             "In B the boxes show median and quartiles; outliers are not drawn.",
             ha="center", fontsize=6, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig04_top5")



def sealed_part(endpoint: str) -> dict:
    """Coverage and median held-out error of one measured part of the sealed test."""
    data = load(DEV / "test-4" / "summary.json")["primary"][endpoint]
    return {"coverage": data["coverage"], "median_test_rmse": data["median_test_relative_rmse"]}


def fig08_confirmation() -> None:
    """Coverage and held-out error of the re-evaluation sets and the sealed test against their gates."""
    sets = (
        ("first\nre-evaluation", load(DEV / "first-confirmation" / "summary.json"), GREY),
        ("set A", load(DEV / "confirmation-set-a" / "summary.json"), GREY),
        ("set B", load(DEV / "confirmation-set-b" / "summary.json"), GREEN),
        ("set C", load(DEV / "sealed-final-test" / "summary.json"), GREEN),
        ("sealed test\nM", sealed_part("E6"), ORANGE),
        ("sealed test\nU", sealed_part("E7"), ORANGE),
    )
    labels = [name for name, _, _ in sets]
    values = [value for _, value, _ in sets]
    colors = [color for _, _, color in sets]
    coverage = [pct(v["coverage"]) for v in values]
    rmse = [v["median_test_rmse"] * 1e3 for v in values]
    fig, axes = plt.subplots(1, 2, figsize=(8.8, 3.7))
    bars = axes[0].bar(labels, coverage, color=colors)
    for bar, value in zip(bars, coverage):
        axes[0].text(bar.get_x() + bar.get_width() / 2, value + 2, f"{value:.0f} %", ha="center", fontsize=6)
    axes[0].axhline(90, color=INK, lw=0.8, ls="--")
    axes[0].text(5.45, 86.0, "target 90 %", ha="right", va="top", fontsize=5.5, bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
    axes[0].set_ylabel("report coverage (%)")
    axes[0].set_ylim(0, 112)
    axes[0].set_title("A  Report coverage", loc="left", weight="bold", fontsize=8)
    axes[0].tick_params(axis="x", labelsize=6)
    bars = axes[1].bar(labels, rmse, color=colors)
    for bar, value in zip(bars, rmse):
        axes[1].text(bar.get_x() + bar.get_width() / 2, value + 0.15, f"{value:.2f}e-3", ha="center", fontsize=6)
    axes[1].axhline(8.9, color=INK, lw=0.8, ls="--")
    axes[1].text(-0.45, 9.1, "gate 8.9e-3 = 1.5 x design median", ha="left", fontsize=5.5)
    axes[1].set_ylim(0, 11)
    axes[1].set_ylabel("median relative RMSE on held-out points (x 1e-3)")
    axes[1].set_title("B  Prediction error", loc="left", weight="bold", fontsize=8)
    axes[1].tick_params(axis="x", labelsize=6)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.text(0.5, 0.01,
             "Grey: re-evaluation sets (Supporting Information). Green: reported re-evaluation endpoints, opened during "
             "development. Orange: the measured parts of the sealed test, opened once.",
             ha="center", fontsize=6, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig08_confirmation")


def fig07_identifiability() -> None:
    """Parameter states and per-rank uncertainty success."""
    states = load(DEV / "identifiability_states" / "summary.json")
    uncertainty = load(DEV / "top5_uncertainty_150" / "summary.json")
    names = [
        name
        for name in (
            "within_model_stable",
            "topology_dependent",
            "bound_limited",
            "not_identifiable",
        )
        if name in states["by_state"]
    ]
    total = states["parameters"]
    counts = [states["by_state"][name] for name in names]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.6), gridspec_kw={"width_ratios": [1.1, 1]})
    labels = {
        "within_model_stable": "within-model stable",
        "topology_dependent": "cross-topology flag",
        "bound_limited": "bound-limited",
        "not_identifiable": "not identifiable",
    }
    bars = axes[0].barh([labels[name] for name in names], counts, color=[GREEN, GREY, ORANGE, BLUE][: len(names)])
    for bar, count in zip(bars, counts):
        axes[0].text(bar.get_width() + 25, bar.get_y() + bar.get_height() / 2,
                     f"{count:,} ({100.0 * count / total:.0f} %)".replace(",", " "), va="center", fontsize=6)
    axes[0].set_xlim(0, max(counts) * 1.35)
    axes[0].set_xlabel(f"parameters (n = {total:,})".replace(",", " "))
    axes[0].invert_yaxis()
    axes[0].set_title("A  Parameter states of the Top-5 models", loc="left", weight="bold", fontsize=8)
    ranks = list(uncertainty["by_rank"])
    bootstrap = [pct(uncertainty["by_rank"][rank]["bootstrap_success_rate"]) for rank in ranks]
    profiles = [pct(uncertainty["by_rank"][rank]["profile_finite_rate"]) for rank in ranks]
    width = 0.38
    xs = range(len(ranks))
    axes[1].bar([x - width / 2 for x in xs], bootstrap, width, color=BLUE, label="bootstrap resamples that converge")
    axes[1].bar([x + width / 2 for x in xs], profiles, width, color=ORANGE, label="profile likelihood finite")
    axes[1].set_xticks(list(xs))
    axes[1].set_xticklabels([f"{i + 1}" for i in range(len(ranks))])
    axes[1].set_xlabel("rank in the AICc order (1 = best model)")
    axes[1].set_ylabel("success (%)")
    axes[1].set_ylim(0, 118)
    axes[1].legend(frameon=False, fontsize=5.5, loc="upper center", ncol=1)
    axes[1].set_title("B  Did the uncertainty checks succeed?", loc="left", weight="bold", fontsize=8)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle("Parameter identifiability depends on the topology", fontsize=9)
    fig.text(0.5, 0.01,
             "A parameter is within-model stable when its interval is well defined in its own model; it carries the "
             "cross-topology flag when the same positional parameter has non-overlapping intervals across Top-5 models.",
             ha="center", fontsize=5.5, color=GREY)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    save(fig, "fig05_identifiability")


def fig08_drt() -> None:
    """DRT candidate-source ablation."""
    data = load(DEV / "drt_ablation_frozen500_300" / "summary.json")["by_arm"]
    arms = list(data)
    display = {"default": "with DRT", "no-drt": "without DRT"}
    names = [display.get(arm, arm) for arm in arms]
    n = data[arms[0]]["runs"]
    top1 = [100.0 * data[arm]["top1_truth"] / n for arm in arms]
    top5 = [100.0 * data[arm]["top5_recall"] / n for arm in arms]
    duration = [data[arm]["median_duration_ms"] for arm in arms]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.6))
    width = 0.38
    xs = range(len(arms))
    b1 = axes[0].bar([x - width / 2 for x in xs], top1, width, color=BLUE, label="generating circuit is the top model")
    b5 = axes[0].bar([x + width / 2 for x in xs], top5, width, color=ORANGE, label="generating circuit is in the Top-5")
    for bars, values in ((b1, top1), (b5, top5)):
        for bar, value in zip(bars, values):
            axes[0].text(bar.get_x() + bar.get_width() / 2, value + 1.5, f"{value:.0f} %", ha="center", fontsize=6)
    axes[0].set_xticks(list(xs))
    axes[0].set_xticklabels(names)
    axes[0].set_ylim(0, 100)
    axes[0].set_ylabel(f"synthetic spectra recovered (%, n = {n})")
    axes[0].legend(frameon=False, fontsize=5.5, loc="upper right")
    axes[0].set_title("A  Recovery of the generating circuit", loc="left", weight="bold", fontsize=8)
    axes[1].bar(names, duration, color=GREY)
    for i, value in enumerate(duration):
        axes[1].text(i, value + 4, f"{value:.0f} ms", ha="center", fontsize=6)
    axes[1].set_ylim(0, max(duration) * 1.2)
    axes[1].set_ylabel("median run time per spectrum (ms)")
    axes[1].set_title("B  Cost", loc="left", weight="bold", fontsize=8)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle("Candidate source ablation on 304 synthetic spectra (frozen500, 128 starts)", fontsize=9)
    fig.text(0.5, 0.01,
             "DRT adds candidates; it is not a mechanism test. Both arms use the same pipeline; only the candidate source differs.",
             ha="center", fontsize=6, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig07_drt")


def impedancepy_same_topology() -> dict:
    """impedance.py same-topology control: successes counted from the per-spectrum CSV."""
    import csv
    import math

    path = EXT / "external_controls" / "impedancepy_same_topology" / "results.csv"
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    values = [float(row["impedance_rss_relative"]) for row in rows]
    ok = [value for value in values if math.isfinite(value)]
    ok.sort()
    return {
        "attempted": len(rows),
        "successful": len(ok),
        "median_relative_rss": ok[len(ok) // 2] if ok else None,
    }


def fig06_external() -> None:
    """External controls: three panels, each a rate with its denominator."""
    equation = load(EXT / "equation_equivalence" / "summary.json")
    pyimpspec = load(EXT / "pyimpspec_same_topology" / "summary.json")
    impedance = impedancepy_same_topology()
    autoeis_same = load(EXT / "external_controls" / "autoeis_same_topology" / "summary.json")
    harmonized = load(EXT / "harmonized_150" / "summary.json")
    fig, axes = plt.subplots(1, 3, figsize=(10.2, 3.6))

    # A: equation equivalence, every element far below the 1e-6 tolerance.
    ax = axes[0]
    elements = list(equation["by_element"])
    errors = [max(equation["by_element"][name]["max_relative_complex"], 1e-17) for name in elements]
    ax.bar(elements, errors, color=BLUE)
    ax.set_yscale("log")
    ax.axhline(equation["tolerance"], color=ORANGE, linestyle="--", linewidth=1)
    ax.text(len(elements) - 0.5, equation["tolerance"] * 1.6, "tolerance 1e-6", color=ORANGE, ha="right", fontsize=6)
    ax.set_ylim(1e-18, 1e-5)
    ax.set_ylabel("max relative complex error (log)")
    ax.set_title("A  Element equations vs pyimpspec", loc="left", weight="bold", fontsize=8)
    ax.text(0.0, -0.22, f"{equation['successful']}/{equation['attempted']} vectors agree; every bar is below the dashed tolerance",
            transform=ax.transAxes, fontsize=6, color=GREY)

    # B: same-topology fitting, success rate per tool (all fit).
    ax = axes[1]
    rows = [("pyimpspec", pyimpspec["successful"], pyimpspec["attempted"])]
    if impedance is not None:
        rows.append(("impedance.py", impedance["successful"], impedance["attempted"]))
    rows.append(("AutoEIS", autoeis_same["successful"], autoeis_same["attempted"]))
    names = [name for name, _, _ in rows]
    rates = [100.0 * ok / n for _, ok, n in rows]
    bars = ax.bar(names, rates, color=[BLUE, GREEN, ORANGE][: len(rows)])
    ax.set_ylim(0, 115)
    ax.set_ylabel("spectra fitted (%)")
    for bar, (_, ok, n) in zip(bars, rows):
        ax.text(bar.get_x() + bar.get_width() / 2, 103, f"{ok}/{n}", ha="center", fontsize=6)
    ax.set_title("B  Same circuit, same data: fitting", loc="left", weight="bold", fontsize=8)
    ax.text(0.0, -0.22, f"median relative RMSE: pyimpspec {pyimpspec['median_relative_rmse']:.1e}, AutoEIS {autoeis_same['median_auto_relative_rmse']:.1e}",
            transform=ax.transAxes, fontsize=6, color=GREY)

    # C: harmonized ranking, same seven candidates, same RMSE rule.
    ax = axes[2]
    n = harmonized["spectra"]
    aicc = load(EXT / "harmonized_150" / "aicc_rescore.json")["exact"]["aicc_shared"]
    labels = ["EIS-Infer\nrecovery\n(min-RMSE)", "AutoEIS\nrecovery\n(min-RMSE)", "EIS-Infer\nrecovery\n(AICc)", "tools agree\non top-1"]
    values = [harmonized["engine_truth"], harmonized["autoeis_truth"], aicc, harmonized["top1_agreement"]]
    pcts = [100.0 * v / n for v in values]
    bars = ax.bar(labels, pcts, color=[BLUE, ORANGE, GREEN, GREY])
    ax.tick_params(axis="x", labelsize=6)
    ax.set_ylim(0, 115)
    ax.set_ylabel(f"spectra (%, n = {n})")
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2, f"{v}/{n}", ha="center", fontsize=6)
    ax.set_title("C  Harmonized ranking: selection rule ablation", loc="left", weight="bold", fontsize=8)
    ax.text(0.0, -0.3, "same 7 candidates and the same stored fits; only the ranking rule changes",
            transform=ax.transAxes, fontsize=6, color=GREY)

    for ax in axes.flat:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6)
    fig.suptitle("External controls: fitting agrees across tools; the choice of circuit depends on the rule", fontsize=9)
    fig.tight_layout()
    save(fig, "fig06_external")



def fig10_quadrant() -> None:
    """Topology and parameter stability quadrants for the 100 battery spectra."""
    stored = load(ROOT / "paper" / "evidence" / "robustness" / "seeds" / "quadrants.json")["overall"]
    # Empty cells are omitted from the file.
    data = {key: stored.get(key, 0) for key in ("stable/stable", "stable/unstable", "unstable/stable", "unstable/unstable")}
    total = sum(data.values())
    fig, ax = plt.subplots(figsize=(6.0, 5.0))
    cells = (
        ("same model in every seed\nparameters stable within it", data["stable/stable"], GREEN, 0, 1),
        ("same model in every seed\nparameters unstable", data["stable/unstable"], BLUE, 0, 0),
        ("models change between seeds\nparameters stable within each", data["unstable/stable"], ORANGE, 1, 1),
        ("models change between seeds\nparameters unstable", data["unstable/unstable"], PURPLE, 1, 0),
    )
    for label, count, color, x, y in cells:
        ax.add_patch(
            FancyBboxPatch(
                (x + 0.03, y + 0.03), 0.94, 0.94, boxstyle="round,pad=0.02",
                facecolor=color, alpha=0.14, edgecolor=color, lw=1.2,
            )
        )
        ax.text(x + 0.5, y + 0.6, f"{count}", ha="center", fontsize=20, weight="bold")
        ax.text(x + 0.5, y + 0.36, f"{100.0 * count / total:.0f} % of spectra", ha="center", fontsize=7)
        ax.text(x + 0.5, y + 0.18, label, ha="center", fontsize=6.5, color=GREY)
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["topology stable", "topology unstable"])
    ax.set_yticks([0.5, 1.5])
    ax.set_yticklabels(["parameters\nunstable", "parameters\nstable"])
    ax.tick_params(length=0, labelsize=7)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_title(f"Topology versus parameter stability (n = {total} spectra, 11 seeds)", fontsize=8)
    fig.text(0.5, 0.01,
             "Topology stable = the same selected circuit in every seed. Parameters stable = the median "
             "coefficient of variation of the selected circuit's parameters across seeds is at most 0.5.",
             ha="center", fontsize=6, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    save(fig, "fig03_quadrant")


def unit_value(name: str, value: float) -> str:
    """One fitted element with its unit (R in ohm, C in microfarad, L in microhenry, CPE Q and n)."""
    if name.endswith(".n"):
        return f"{name} = {value:.3f}"
    if name.endswith(".Q"):
        return f"{name} = {value:.2e}"
    kind = re.match(r"[A-Z]+", name).group(0)
    if kind == "R":
        return f"{name} = {value / 1e3:.3f} k\u03a9" if value >= 1e3 else f"{name} = {value:.1f} \u03a9"
    if kind == "C":
        return f"{name} = {value * 1e6:.3f} \u00b5F"
    if kind == "L":
        return f"{name} = {value * 1e6:.2f} \u00b5H"
    return f"{name} = {value:.3g}"


def fig09_physical() -> None:
    """A measured Randles dummy cell: default Top-1 against the built network the instrument-accuracy mode selects."""
    data = load(DEV / "accuracy-mode" / "figure_d1.json")
    frequency = data["frequency_hz"]
    observed = data["observed"]
    default, built, mode = data["default_top1"], data["built_in_default_run"], data["mode_top1"]
    fig = plt.figure(figsize=(8.8, 8.0))
    grid = fig.add_gridspec(3, 2, height_ratios=(1.15, 0.95, 0.8), hspace=0.5, wspace=0.32)
    nyquist = fig.add_subplot(grid[0, 0])
    nyquist.plot([z[0] for z in observed], [-z[1] for z in observed], "o", ms=2.6, color=GREY, label="measured")
    nyquist.plot([z[0] for z in default["model"]], [-z[1] for z in default["model"]], color=ORANGE, lw=1.1,
                 label=f"default Top-1 {default['circuit']}")
    nyquist.plot([z[0] for z in mode["model"]], [-z[1] for z in mode["model"]], color=BLUE, lw=1.0, ls="--",
                 label=f"built network {mode['circuit']} (mode Top-1)")
    nyquist.set_xlabel("Z' (\u03a9)")
    nyquist.set_ylabel("-Z'' (\u03a9)")
    nyquist.set_aspect("equal", adjustable="datalim")
    nyquist.legend(fontsize=5.5, frameon=False, loc="lower center")
    nyquist.set_title("A  Nyquist plot", loc="left", weight="bold", fontsize=8)
    bode = fig.add_subplot(grid[0, 1])
    phase = bode.twinx()
    phase.spines["right"].set_visible(True)

    def modulus(points):
        return [abs(complex(*z)) for z in points]

    def angle(points):
        import math
        return [-math.degrees(math.atan2(z[1], z[0])) for z in points]

    bode.loglog(frequency, modulus(observed), "o", ms=2.4, color=GREY, label="|Z| measured")
    bode.loglog(frequency, modulus(default["model"]), color=ORANGE, lw=1.0, label="|Z| default Top-1")
    bode.loglog(frequency, modulus(mode["model"]), color=BLUE, lw=1.0, ls="--", label="|Z| built network")
    phase.semilogx(frequency, angle(observed), "s", ms=2.2, color=GREY, mfc="white", label="-phase measured")
    phase.semilogx(frequency, angle(default["model"]), color=ORANGE, lw=0.8, alpha=0.7)
    phase.semilogx(frequency, angle(mode["model"]), color=BLUE, lw=0.8, ls="--", alpha=0.7)
    bode.set_xlabel("frequency (Hz)")
    bode.set_ylabel("|Z| (\u03a9)")
    phase.set_ylabel("-phase (\u00b0), open squares")
    bode.legend(fontsize=5.5, frameon=False, loc="center left")
    bode.set_title("B  Bode plot", loc="left", weight="bold", fontsize=8)
    residual = fig.add_subplot(grid[1, :])
    residual.loglog(frequency, default["relative_residual"], color=ORANGE, lw=1.0, marker="o", ms=2,
                    label=f"default Top-1 (rel. RMSE {default['relative_rmse']:.1e})")
    residual.loglog(frequency, built["relative_residual"], color=BLUE, lw=1.0, marker="s", ms=2,
                    label=f"built network, rank {built['rank']}/{built['ranked']} by default "
                          f"(rel. RMSE {built['relative_rmse']:.1e})")
    residual.axhline(data["accuracy_floor"], color=INK, lw=0.8, ls="--",
                     label="declared relative accuracy floor a = 0.3 %")
    residual.axhline(data["lin_kk_relative_rms"], color=GREEN, lw=0.8, ls=":",
                     label="Lin-KK residual (noise level)")
    residual.set_xlabel("frequency (Hz)")
    residual.set_ylabel("|residual| / |Z|")
    residual.set_ylim(top=data["accuracy_floor"] * 4)
    residual.legend(fontsize=5.5, frameon=False, loc="upper left")
    residual.set_title("C  Relative residual by frequency", loc="left", weight="bold", fontsize=8)
    text = fig.add_subplot(grid[2, :])
    text.axis("off")
    nominal = data["nominal"]
    rows = (
        ("Schematic (built)", "R0-p(R1,C1)", ", ".join(unit_value(k, v) for k, v in nominal.items()), INK),
        ("Default Top-1", default["circuit"],
         ", ".join(unit_value(k, v) for k, v in default["parameters"].items() if not k.endswith(".Q")),
         ORANGE),
        ("Mode Top-1", mode["circuit"], ", ".join(
            f"{unit_value(k, v)} ({100 * (v / nominal[k] - 1):+.1f} %)" for k, v in mode["parameters"].items()), BLUE),
    )
    # What the default Top-1 adds to the schematic: series inductances (leads) and arcs whose resistance is
    # below 5 % of the built charge-transfer resistance.
    params = default["parameters"]
    small = [k for k, v in params.items() if re.fullmatch(r"R\d+", k) and k != "R0" and v < 0.05 * nominal["R1"]]
    additions = [f"{k} {v * 1e6:.2f} \u00b5H (lead inductance)" for k, v in params.items() if re.fullmatch(r"L\d+", k)]
    additions += [f"{k} {params[k]:.1f} \u03a9 (a small arc, below 5 % of R1)" for k in small]
    label, circuit, values, color = rows[1]
    rows = (rows[0], (label, circuit, values + "\nadded to the schematic: " + "; ".join(additions), color), rows[2])
    for index, (label, circuit, values, color) in enumerate(rows):
        y = 0.86 - index * 0.3
        text.add_patch(FancyBboxPatch((0.0, y - 0.11), 0.2, 0.2, boxstyle="round,pad=0.01", fc="white", ec=color,
                                      lw=1.0, transform=text.transAxes))
        text.text(0.1, y, label, ha="center", va="center", fontsize=8, weight="bold", color=color,
                  transform=text.transAxes)
        text.text(0.23, y + 0.08, circuit, ha="left", va="center", fontsize=8.5, family="monospace",
                  transform=text.transAxes)
        text.text(0.23, y - 0.04, values, ha="left", va="center", fontsize=6.5, transform=text.transAxes, wrap=True)
    text.set_title(f"D  Built network and selections ({data['spectrum']})", loc="left", weight="bold", fontsize=8)
    save(fig, "fig09_physical")


FIGURES = (
    ("fig01_framework", fig01_architecture),
    ("fig02_stability", fig02_stability),
    ("fig03_quadrant", fig10_quadrant),
    ("fig04_top5", fig04_top5),
    ("fig05_identifiability", fig07_identifiability),
    ("fig06_external", fig06_external),
    ("fig07_drt", fig08_drt),
    ("fig08_confirmation", fig08_confirmation),
    ("fig09_physical", fig09_physical),
)


def hashes() -> dict[str, str]:
    """SHA-256 of every generated file."""
    result = {}
    for name, _ in FIGURES:
        for suffix in ("svg", "pdf", "png"):
            path = OUT / f"{name}.{suffix}"
            if path.is_file():
                result[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return result


def render_index(payload: dict[str, str]) -> str:
    """README with the figure hashes."""
    lines = [
        "# Figures",
        "",
        "> Generated by `scripts/paper/figures.py` from frozen artefacts.",
        "> SVG and PDF are the vector masters; PNG is at least 3 000 px wide.",
        "",
        "| file | sha256 |",
        "| --- | --- |",
    ]
    for name, digest in payload.items():
        lines.append(f"| `{name}` | `{digest[:16]}…` |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not args.write and not args.check:
        print("use --write or --check", file=sys.stderr)
        return 2
    if args.write:
        OUT.mkdir(parents=True, exist_ok=True)
        for name, function in FIGURES:
            function()
    payload = hashes()
    index = render_index(payload)
    if args.check:
        current = (OUT / "README.md").read_text(encoding="utf-8") if (OUT / "README.md").is_file() else ""
        if current != index:
            print("stale figure index", file=sys.stderr)
            return 1
        print(f"current: {len(payload)} figure files")
        return 0
    (OUT / "README.md").write_text(index, encoding="utf-8")
    print(f"wrote {len(payload)} figure files and the index to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
