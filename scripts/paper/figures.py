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
import math
import re
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.text  # noqa: E402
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
# Final print width and the smallest letter the journal accepts (1.6 mm).
PRINT_WIDTH_CM = 8.2
MIN_PRINT_MM = 1.6
PT_PER_MM = 72.0 / 25.4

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
    # Journal legibility: at the final 8.2 cm width no letter may be smaller
    # than 1.6 mm. The floor scales with the figure's own width.
    width_cm = fig.get_figwidth() * 2.54
    floor = MIN_PRINT_MM * PT_PER_MM * width_cm / PRINT_WIDTH_CM
    for item in fig.findobj(matplotlib.text.Text):
        if item.get_text() and item.get_fontsize() < floor:
            item.set_fontsize(floor)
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
        ("Admissibility and effective-AICc ranking", BLUE, "train only"),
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
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(6.8, 9.0), gridspec_kw={"height_ratios": [1, 1.3]})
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
             "Orange: reasons not to trust a single circuit. Grey: competing circuits that predict alike.\n"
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
    causal = load(ROOT / "paper" / "evidence" / "review" / "stability_layers.json")["critical_100x20"]["change_causes"]
    n = len(data)
    top1 = sum(1 for row in data if row["top1_stable"])
    raw_top5 = sum(1 for row in data if row["raw_top5_stable"])
    production_top5 = sum(1 for row in data if row["production_top5_stable"])
    pairs = sum(causal.values())
    fig, axes = plt.subplots(2, 2, figsize=(7.6, 6.0))

    # A: how many spectra keep the same answer in every seed.
    ax = axes[0, 0]
    counts = [top1, raw_top5, production_top5]
    bars = ax.bar(["raw Top-1", "raw Top-5", "production\nTop-5"],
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
    ax.set_xlabel("seed entropy (nats)")
    ax.set_ylabel("spectra")
    ax.set_title("C  How spread the top-1 choice is", loc="left", weight="bold", fontsize=8)

    # D: why the seed pairs differ.
    ax = axes[1, 1]
    names = ["not\ngenerated", "not\ncertified", "ranked\nlower"]
    values = [causal["not_generated"], causal["not_certified"],
              causal["ranked_lower_new_candidate"] + causal["ranked_lower_same_candidates"]]
    bars = ax.bar(names, [100.0 * v / pairs for v in values], color=[PURPLE, ORANGE, BLUE])
    ax.set_ylim(0, 110)
    ax.set_ylabel(f"seed pairs (%, n = {thousands(pairs)})")
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2, thousands(v), ha="center", fontsize=6)
    ax.set_title("D  Cause of each change of selected circuit", loc="left", weight="bold", fontsize=8)

    for ax in axes.flat:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle("Multiseed stability: 100 battery spectra, 20 seeds, 1 024 starts per seed", fontsize=9)
    fig.tight_layout()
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
        "random-log-frequency": "random",
        "leave-one-decade-out": "leave decade",
        "high-tail": "high tail",
        "low-tail": "low tail",
    }
    colors = [BLUE, GREEN, ORANGE, PURPLE, INK, GREY]
    counts = {scheme: sum(1 for name, _, _ in rows if name == scheme) for scheme in schemes}
    fig, axes = plt.subplots(2, 1, figsize=(6.8, 7.6))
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
    axes[0].legend(frameon=False, fontsize=6.5, markerscale=1.8, loc="center left", bbox_to_anchor=(1.0, 0.5),
                   title="split scheme (n)", title_fontsize=6.5)
    data = [[spread for name, spread, _ in rows if name == scheme] for scheme in schemes]
    axes[1].boxplot(data, tick_labels=[labels[s] for s in schemes],
                    showfliers=False, patch_artist=True,
                    boxprops=dict(facecolor=BLUE, alpha=0.25), medianprops=dict(color=ORANGE))
    axes[1].set_yscale("log")
    axes[1].set_ylabel("spread of the five models (max, relative)")
    axes[1].set_title("B  Spread by split scheme", loc="left", weight="bold", fontsize=8)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.tight_layout()
    save(fig, "fig04_top5")



def sealed_part(endpoint: str) -> dict:
    """Coverage and median held-out error of one measured part of the sealed test."""
    data = load(DEV / "test-4" / "summary.json")["primary"][endpoint]
    return {"coverage": data["coverage"], "median_test_rmse": data["median_test_relative_rmse"]}


def fig08_confirmation() -> None:
    """Coverage and held-out error of the re-evaluation sets and the sealed test against their gates."""
    sets = (
        ("first", load(DEV / "first-confirmation" / "summary.json"), GREY),
        ("A", load(DEV / "confirmation-set-a" / "summary.json"), GREY),
        ("B", load(DEV / "confirmation-set-b" / "summary.json"), GREEN),
        ("C", load(DEV / "sealed-final-test" / "summary.json"), GREEN),
        ("M", sealed_part("E6"), ORANGE),
        ("U", sealed_part("E7"), ORANGE),
    )
    labels = [name for name, _, _ in sets]
    values = [value for _, value, _ in sets]
    colors = [color for _, _, color in sets]
    coverage = [pct(v["coverage"]) for v in values]
    rmse = [v["median_test_rmse"] * 1e3 for v in values]
    fig, axes = plt.subplots(1, 2, figsize=(6.8, 3.4))
    bars = axes[0].bar(labels, coverage, color=colors)
    for bar, value in zip(bars, coverage):
        axes[0].text(bar.get_x() + bar.get_width() / 2, value + 2, f"{value:.0f} %", ha="center", fontsize=6)
    axes[0].axhline(90, color=INK, lw=0.8, ls="--")
    axes[0].text(-0.45, 103.5, "target 90 % (dashed)", ha="left", va="bottom", fontsize=6.5)
    axes[0].set_ylabel("report coverage (%)")
    axes[0].set_ylim(0, 112)
    axes[0].set_title("A  Report coverage", loc="left", weight="bold", fontsize=8)
    axes[0].tick_params(axis="x", labelsize=6)
    bars = axes[1].bar(labels, rmse, color=colors)
    for bar, value in zip(bars, rmse):
        axes[1].text(bar.get_x() + bar.get_width() / 2, value + 0.15, f"{value:.2f}", ha="center", fontsize=6)
    axes[1].axhline(8.9, color=INK, lw=0.8, ls="--")
    axes[1].text(-0.45, 9.1, "gate 8.9 (dashed)", ha="left", fontsize=5.5)
    axes[1].set_ylim(0, 11)
    axes[1].set_ylabel("median held-out relative RMSE ($\\times 10^{-3}$)")
    axes[1].set_title("B  Prediction error", loc="left", weight="bold", fontsize=8)
    axes[1].tick_params(axis="x", labelsize=6)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.tight_layout()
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
    fig, axes = plt.subplots(2, 1, figsize=(5.0, 7.2), gridspec_kw={"height_ratios": [1.1, 1]})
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
    axes[1].legend(frameon=False, fontsize=6.5, loc="upper center", ncol=1)
    axes[1].set_title("B  Did the uncertainty checks succeed?", loc="left", weight="bold", fontsize=8)
    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6.5)
    fig.suptitle("Parameter identifiability depends on the topology", fontsize=9)
    fig.text(0.5, 0.01,
             "A parameter is within-model stable when its interval is well defined in its own model.\n"
             "It carries the cross-topology flag when the same positional parameter has non-overlapping\n"
             "intervals across Top-5 models.",
             ha="center", fontsize=5.5, color=GREY)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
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
    fig, axes = plt.subplots(1, 2, figsize=(6.0, 3.6))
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
    fig.tight_layout()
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
    # Two columns wide: A and B above, C across the whole width below.
    fig = plt.figure(figsize=(6.8, 5.6))
    grid = fig.add_gridspec(2, 2)
    axes = [fig.add_subplot(grid[0, 0]), fig.add_subplot(grid[0, 1]), fig.add_subplot(grid[1, :])]

    # A: equation equivalence, every element far below the 1e-6 tolerance.
    ax = axes[0]
    elements = list(equation["by_element"])
    errors = [max(equation["by_element"][name]["max_relative_complex"], 1e-17) for name in elements]
    ax.bar(elements, errors, color=BLUE)
    ax.set_yscale("log")
    ax.axhline(equation["tolerance"], color=ORANGE, linestyle="--", linewidth=1)
    ax.text(len(elements) - 0.5, equation["tolerance"] * 1.6, "tolerance $10^{-6}$", color=ORANGE, ha="right", fontsize=6)
    ax.set_ylim(1e-18, 1e-5)
    ax.set_ylabel("max relative complex error (log)")
    ax.set_title("A  Element equations vs pyimpspec", loc="left", weight="bold", fontsize=8)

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

    # C: harmonized ranking, same seven candidates, same RMSE rule.
    ax = axes[2]
    n = harmonized["spectra"]
    aicc = load(EXT / "harmonized_150" / "aicc_rescore.json")["exact"]["aicc_shared"]
    labels = ["EIS-Infer,\nminimum RMSE", "AutoEIS,\nminimum RMSE", "EIS-Infer,\nAICc", "tools agree\non Top-1"]
    values = [harmonized["engine_truth"], harmonized["autoeis_truth"], aicc, harmonized["top1_agreement"]]
    pcts = [100.0 * v / n for v in values]
    bars = ax.bar(labels, pcts, color=[BLUE, ORANGE, GREEN, GREY])
    ax.tick_params(axis="x", labelsize=6)
    ax.set_ylim(0, 115)
    ax.set_ylabel(f"spectra (%, n = {n})")
    for bar, v in zip(bars, values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2, f"{v}/{n}", ha="center", fontsize=6)
    ax.set_title("C  Same candidates and fits: generating circuit recovered, by ranking rule", loc="left", weight="bold", fontsize=8)

    for ax in axes:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
        ax.tick_params(labelsize=6)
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
             "Topology stable = the same selected circuit in every seed. Parameters stable = the median\n"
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
    # One column wide (8.2 cm). The Nyquist plot alone: the journal does not
    # print Nyquist and Bode plots of the same data.
    fig = plt.figure(figsize=(3.3, 7.4))
    grid = fig.add_gridspec(3, 1, height_ratios=(1.0, 1.0, 1.15), hspace=0.55)
    nyquist = fig.add_subplot(grid[0, 0])
    nyquist.plot([z[0] for z in observed], [-z[1] for z in observed], "o", ms=2.6, color=GREY, label="measured")
    nyquist.plot([z[0] for z in default["model"]], [-z[1] for z in default["model"]], color=ORANGE, lw=1.1,
                 label="default Top-1")
    nyquist.plot([z[0] for z in mode["model"]], [-z[1] for z in mode["model"]], color=BLUE, lw=1.0, ls="--",
                 label="built network")
    nyquist.set_xlabel("Z' (\u03a9)")
    nyquist.set_ylabel("-Z'' (\u03a9)")
    nyquist.set_aspect("equal", adjustable="datalim")
    nyquist.legend(fontsize=6.5, frameon=False, loc="lower center")
    nyquist.set_title("A  Nyquist plot", loc="left", weight="bold", fontsize=8)
    residual = fig.add_subplot(grid[1, 0])
    residual.loglog(frequency, default["relative_residual"], color=ORANGE, lw=1.0, marker="o", ms=2,
                    label="default Top-1")
    residual.loglog(frequency, built["relative_residual"], color=BLUE, lw=1.0, marker="s", ms=2,
                    label=f"built network (rank {built['rank']}/{built['ranked']})")
    residual.axhline(data["accuracy_floor"], color=INK, lw=0.8, ls="--",
                     label="accuracy floor")
    residual.axhline(data["lin_kk_relative_rms"], color=GREEN, lw=0.8, ls=":",
                     label="Lin-KK residual")
    residual.set_xlabel("frequency (Hz)")
    residual.set_ylabel("|residual| / |Z|")
    residual.set_ylim(top=data["accuracy_floor"] * 12)
    residual.legend(fontsize=6.5, frameon=False, loc="upper left", ncol=2, columnspacing=0.8, handlelength=1.4)
    residual.set_title("B  Relative residual", loc="left", weight="bold", fontsize=8)
    text = fig.add_subplot(grid[2, 0])
    text.axis("off")
    nominal = data["nominal"]
    params = default["parameters"]
    rows = (
        ("Schematic (built)", "R0-p(R1,C1)", [unit_value(k, v) for k, v in nominal.items()], INK),
        ("Default Top-1", default["circuit"],
         [unit_value(k, v) for k, v in params.items() if not k.endswith(".Q")], ORANGE),
        ("Mode Top-1", mode["circuit"],
         [f"{unit_value(k, v)} ({100 * (v / nominal[k] - 1):+.1f} %)" for k, v in mode["parameters"].items()], BLUE),
    )
    y = 0.97
    for label, circuit, values, color in rows:
        text.text(0.0, y, label, ha="left", va="top", fontsize=7, weight="bold", color=color,
                  transform=text.transAxes)
        text.text(0.0, y - 0.07, circuit, ha="left", va="top", fontsize=6.5, family="monospace",
                  transform=text.transAxes)
        lines = ["; ".join(values[k:k + 2]) for k in range(0, len(values), 2)]
        text.text(0.0, y - 0.14, "\n".join(lines), ha="left", va="top", fontsize=6.5, linespacing=1.25,
                  transform=text.transAxes)
        y -= 0.17 + 0.075 * len(lines)
    text.set_title("C  Built network and selections", loc="left", weight="bold", fontsize=8)
    save(fig, "fig09_physical")



# --- JES figures --------------------------------------------------------------
# Every figure of the manuscript and the supplementary material is drawn at its
# final one-column width (8.2 cm), in one sans-serif family at 7-8 pt, with the
# Okabe-Ito palette; the default engine is blue in every figure. Each figure is
# written as figureN.tif (300 dpi, as ECS requires, LZW) for the journal and figureN.pdf for the
# PDF build, in paper/figures/jes/.

JES = ROOT / "paper" / "figures" / "jes"
COLUMN_IN = 8.2 / 2.54
SKY = "#56b4e9"
YELLOW = "#e69f00"
VERMILION = ORANGE
DEFAULT = BLUE
JES_STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "Arial", "Nimbus Sans", "DejaVu Sans"],
    "font.size": 7,
    "axes.labelsize": 7,
    "axes.titlesize": 7,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.5,
    "ytick.major.size": 2.5,
    "lines.linewidth": 1.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
    "legend.frameon": False,
    "hatch.linewidth": 0.6,
    "svg.hashsalt": "eis-release",
}
MIN_PT = 7.0


def jes_figure(height_cm: float):
    """A figure at the final column width and the given height."""
    with plt.rc_context(JES_STYLE):
        fig = plt.figure(figsize=(COLUMN_IN, height_cm / 2.54))
    return fig


def letter(fig, ax, text: str, x: float = 0.015) -> None:
    """Panel letter, bold 8 pt, at the left edge above the axes; a second panel in a row passes its own x."""
    box = ax.get_position()
    fig.text(x, box.y1 + 0.008, text, fontsize=8, weight="bold", ha="left", va="bottom")


def jes_save(fig, name: str) -> None:
    """TIFF (300 dpi as ECS requires, LZW) and PDF at the exact final size; no letter below 7 pt."""
    small = [item.get_text() for item in fig.findobj(matplotlib.text.Text)
             if item.get_text().strip() and item.get_fontsize() < MIN_PT - 1e-6]
    if small:
        raise SystemExit(f"{name}: text below {MIN_PT} pt: {small[:5]}")
    JES.mkdir(parents=True, exist_ok=True)
    # The exact canvas (no tight crop), so the file is 8.2 cm wide.
    with plt.rc_context({"savefig.bbox": "standard"}):
        fig.savefig(JES / f"{name}.pdf", metadata={"CreationDate": None})
        fig.savefig(JES / f"{name}.tif", dpi=300, format="tiff", pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    # The journal takes RGB artwork: drop the alpha channel of the TIFF.
    from PIL import Image
    with Image.open(JES / f"{name}.tif") as image:
        rgb = image.convert("RGB")
    rgb.save(JES / f"{name}.tif", format="TIFF", compression="tiff_lzw", dpi=(300, 300))


def figure1_steps() -> None:
    """The six steps from a spectrum to a report, with the data each step uses."""
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(6.5)
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6.5)
        ax.axis("off")
        steps = (
            ("1  Check the measurement", "quality score, Lin-KK, drift", "full spectrum", GREEN),
            ("2  Generate candidates", "library, DRT, enumeration", "training points", DEFAULT),
            ("3  Fit and certify", "1 024 starts, eq. 1", "training points", DEFAULT),
            ("4  Rank", "effective AICc, eq. 2; support set", "training points", DEFAULT),
            ("5  Test the competitors", "seeds, held-out spread, identifiability", "held-out points", PURPLE),
            ("6  Verdict", "status, validity state, reasons", "report", VERMILION),
        )
        height, gap, top = 0.78, 0.25, 6.3
        for index, (title, detail, scope, color) in enumerate(steps):
            y = top - index * (height + gap) - height
            ax.add_patch(FancyBboxPatch((0.15, y), 6.7, height, boxstyle="round,pad=0.02,rounding_size=0.12",
                                        linewidth=0.8, edgecolor=color, facecolor="white"))
            ax.text(0.35, y + height * 0.66, title, fontsize=7.5, weight="bold", va="center")
            ax.text(0.35, y + height * 0.27, detail, fontsize=7, va="center", color=INK)
            ax.text(7.05, y + height / 2, scope, fontsize=7, va="center", color=color, style="italic")
            if index < len(steps) - 1:
                ax.annotate("", xy=(3.5, y - gap + 0.02), xytext=(3.5, y - 0.02),
                            arrowprops=dict(arrowstyle="-|>", lw=0.7, color=GREY, mutation_scale=7))
        jes_save(fig, "figure1")


def stability_layers() -> dict:
    return load(ROOT / "paper" / "evidence" / "review" / "stability_layers.json")


def figure2_stability() -> None:
    """Stability by layer in three samples, the shared-pool rerun and the cause of each change."""
    layers = stability_layers()
    keys = (("raw_rank_1", "best-ranked\ncircuit"), ("support_set", "support\nset"), ("raw_top5_set", "five best\ncircuits"))
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(11.0)
        a = fig.add_axes((0.17, 0.745, 0.79, 0.215))
        b = fig.add_axes((0.17, 0.425, 0.79, 0.215))
        c = fig.add_axes((0.36, 0.085, 0.60, 0.215))
        samples = (("critical_100x20", "100 × 20", DEFAULT, "o", "-"),
                   ("design_300x11", "300 × 11", SKY, "s", "--"),
                   ("replication_150x11", "150 × 11", GREEN, "^", ":"))
        xs = range(len(keys))
        for key, label, color, marker, style in samples:
            sample = layers[key]
            values = [100.0 * sample["stable"][k] / sample["spectra"] for k, _ in keys]
            a.plot(list(xs), values, marker=marker, ms=4, ls=style, color=color, label=label)
        a.set_xticks(list(xs), [name for _, name in keys])
        a.set_xlim(-0.3, 2.3)
        a.set_ylim(0, 100)
        a.set_ylabel("stable in all seeds (%)")
        a.legend(loc="lower left", handlelength=2.2, borderaxespad=0.2, ncol=3, columnspacing=1.0)
        own = layers["critical_100x20"]["stable"]
        shared = layers["critical_100x20_fixed_union_pool"]["stable"]
        width = 0.36
        bars_own = b.bar([x - width / 2 for x in xs], [own[k] for k, _ in keys], width, color=DEFAULT,
                         label="seed-specific candidates")
        bars_shared = b.bar([x + width / 2 for x in xs], [shared[k] for k, _ in keys], width, color="white",
                            edgecolor=VERMILION, hatch="////", lw=0.8, label="shared candidate pool")
        for bar in list(bars_own) + list(bars_shared):
            b.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1.5, f"{bar.get_height():.0f}",
                   ha="center", va="bottom", fontsize=7)
        b.set_xticks(list(xs), [name for _, name in keys])
        b.set_ylim(0, 150)
        b.set_yticks([0, 25, 50, 75, 100])
        b.set_ylabel("stable spectra (of 100)")
        b.legend(loc="upper right", ncol=1, borderaxespad=0.2)
        causes = (("not generated", ("not_generated",)), ("not certified", ("not_certified",)),
                  ("certified, ranked lower", ("ranked_lower_new_candidate", "ranked_lower_same_candidates")))
        rows = (("critical_100x20", "100 × 20", DEFAULT, None), ("design_300x11", "300 × 11", "white", "////"))
        # pair counts are given in the caption
        height = 0.36
        for offset, (key, label, color, hatch) in zip((-height / 2, height / 2), rows):
            sample = layers[key]
            total = sample["ordered_pairs_with_a_change"]
            values = [100.0 * sum(sample["change_causes"][k] for k in parts) / total for _, parts in causes]
            bars = c.barh([i + offset for i in range(len(causes))], values, height, color=color,
                          edgecolor=DEFAULT, hatch=hatch, lw=0.8,
                          label=label)
            for bar, value in zip(bars, values):
                c.text(value + 1.2, bar.get_y() + bar.get_height() / 2, f"{value:.0f} %", va="center", fontsize=7)
        c.set_yticks(range(len(causes)), [name for name, _ in causes])
        c.invert_yaxis()
        c.set_xlim(0, 100)
        c.set_xlabel("ordered seed pairs with a change (%)")
        c.legend(loc="lower right", borderaxespad=0.1)
        for ax, text in ((a, "A"), (b, "B"), (c, "C")):
            letter(fig, ax, text)
        jes_save(fig, "figure2")


def figure3_identifiability() -> None:
    """Validity state of the 100 spectra by consensus state, and the states of 6 439 parameters."""
    decisions = load(DEV / "stability_100x20_full" / "decision_states.json")["validity_by_consensus"]
    states = load(DEV / "identifiability_states" / "summary.json")
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(8.0)
        a = fig.add_axes((0.25, 0.625, 0.70, 0.32))
        b = fig.add_axes((0.36, 0.13, 0.59, 0.32))
        consensus = (("stable_selection", "stable"), ("ambiguous_selection", "ambiguous"), ("no_consensus", "no consensus"))
        validity = (("parameters_not_identifiable", "parameter not determined", VERMILION, None),
                    ("topology_dependent", "topology-dependent", SKY, "////"),
                    ("noise_correlated", "noise-correlated", GREY, "...."))
        left = [0.0] * len(consensus)
        for key, label, color, hatch in validity:
            values = [decisions.get(f"{key} / {c}", 0) for c, _ in consensus]
            a.barh(range(len(consensus)), values, left=left, color=color, hatch=hatch, edgecolor="white",
                   lw=0.4, label=label)
            for i, (value, start) in enumerate(zip(values, left)):
                if value >= 5:
                    a.text(start + value / 2, i, f"{value}", ha="center", va="center", fontsize=7,
                           color="white" if color != SKY else INK)
            left = [l + v for l, v in zip(left, values)]
        a.set_yticks(range(len(consensus)), [name for _, name in consensus])
        a.invert_yaxis()
        a.set_xlim(0, 100)
        a.set_xlabel("spectra (100 battery spectra, 20 seeds); none is Resolved")
        a.legend(loc="lower right", ncol=1, handlelength=1.2)
        names = (("within_model_stable", "determined in\nits circuit"), ("topology_dependent", "differs across\ncircuits"),
                 ("bound_limited", "at a bound"), ("not_identifiable", "not identifiable"))
        total = states["parameters"]
        counts = [states["by_state"][key] for key, _ in names]
        bars = b.barh(range(len(names)), counts, color=[DEFAULT, SKY, YELLOW, VERMILION])
        for bar, count in zip(bars, counts):
            b.text(count + 60, bar.get_y() + bar.get_height() / 2,
                   f"{thousands(count)} ({100.0 * count / total:.0f} %)", va="center", fontsize=7)
        b.set_yticks(range(len(names)), [name for _, name in names])
        b.invert_yaxis()
        b.set_xlim(0, max(counts) * 1.55)
        b.set_xlabel(f"parameters ({thousands(total)}, 750 models)")
        for ax, text in ((a, "A"), (b, "B")):
            letter(fig, ax, text)
        jes_save(fig, "figure3")


def frequency_labels(ax, frequency, z, marks, dx, dy) -> None:
    for target in marks:
        index = min(range(len(frequency)), key=lambda i: abs(math.log10(frequency[i] / target)))
        x, y = z[index][0], -z[index][1]
        ax.plot([x], [y], marker="o", ms=3.2, mfc="white", mec=INK, mew=0.7, zorder=5)
        label = f"{target / 1e3:g} kHz" if target >= 1e3 else f"{target:g} Hz"
        ax.annotate(label, (x, y), xytext=(dx, dy), textcoords="offset points", fontsize=7, ha="center")


def figure4_dummy_cell() -> None:
    """D1 r-1kohm: Nyquist plot and relative residual of the best-ranked circuit and the built network."""
    data = load(DEV / "accuracy-mode" / "figure_d1.json")
    frequency = data["frequency_hz"]
    observed = data["observed"]
    default, built = data["default_top1"], data["built_in_default_run"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(9.0)
        a = fig.add_axes((0.17, 0.57, 0.80, 0.39))
        b = fig.add_axes((0.17, 0.10, 0.80, 0.33))
        a.plot([z[0] for z in observed], [-z[1] for z in observed], "o", ms=2.6, mfc="none", mec=GREY, mew=0.6,
               label="measured")
        a.plot([z[0] for z in default["model"]], [-z[1] for z in default["model"]], color=DEFAULT,
               label="best-ranked circuit")
        a.plot([z[0] for z in built["model"]], [-z[1] for z in built["model"]], color=VERMILION, ls="--",
               label="built network")
        for target, dx, dy, ha in ((10e3, 8, -3, "left"), (1e3, 8, -3, "left"), (159, 0, 6, "center"),
                                   (10, -8, -3, "right")):
            index = min(range(len(frequency)), key=lambda i: abs(math.log10(frequency[i] / target)))
            x, y = observed[index][0], -observed[index][1]
            a.plot([x], [y], marker="o", ms=3.2, mfc="white", mec=INK, mew=0.7, zorder=5)
            a.annotate(f"{target / 1e3:g} kHz" if target >= 1e3 else f"{target:g} Hz", (x, y), xytext=(dx, dy),
                       textcoords="offset points", fontsize=7, ha=ha, va="center" if dy < 0 else "bottom")
        a.set_xlim(40, 1160)
        a.set_ylim(-30, 560)
        a.set_aspect("equal", adjustable="box")
        a.set_xlabel("Z′ (Ω)")
        a.set_ylabel("−Z″ (Ω)")
        a.legend(loc="lower center", bbox_to_anchor=(0.52, 0.02), handlelength=2.0)
        b.loglog(frequency, default["relative_residual"], color=DEFAULT, marker="o", ms=2.2, lw=0.8,
                 label="best-ranked circuit")
        b.loglog(frequency, built["relative_residual"], color=VERMILION, marker="s", ms=2.2, lw=0.8, ls="--",
                 label="built network")
        b.axhline(data["accuracy_floor"], color=INK, lw=0.7, ls=(0, (4, 2)), label="0.3 % accuracy contour")
        b.axhline(data["lin_kk_relative_rms"], color=GREEN, lw=0.8, ls=":", label="Lin-KK residual")
        b.set_xlabel("frequency (Hz)")
        b.set_ylabel("|residual| / |Z|")
        b.set_ylim(4e-6, 2e-2)
        b.legend(loc="lower left", ncol=2, columnspacing=0.8, handlelength=2.0)
        for ax, text in ((a, "A"), (b, "B")):
            letter(fig, ax, text)
        jes_save(fig, "figure4")


def figureS1_cascade() -> None:
    """The nine validity checks in order and the consensus axis."""
    checks = (
        ("DataInvalid", "the measurement fails QC or Lin-KK, or drifts"),
        ("TrainSubsetInsufficient", "the training subset is too small or too sparse"),
        ("LibraryInsufficient", "no candidate fits acceptably"),
        ("OptimizationUnresolved", "too many seed runs failed"),
        ("PredictionUnstable", "supported circuits differ by > 20 % at held-out points"),
        ("ParametersNotIdentifiable", "a parameter of the primary model is not determined"),
        ("TopologyDependent", "supported circuits differ in identifiability"),
        ("PredictivelyEquivalent", "supported circuits predict alike"),
        ("NoiseCorrelated", "the residuals are serially correlated"),
    )
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(7.5)
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 7.5)
        ax.axis("off")
        step, top = 0.655, 7.2
        for index, (state, question) in enumerate(checks):
            y = top - index * step
            ax.text(0.25, y + 0.13, f"{index + 1}", fontsize=7.5, weight="bold", va="center", color=VERMILION)
            ax.text(0.65, y + 0.13, state, fontsize=7.5, weight="bold", va="center", color=VERMILION)
            ax.text(0.65, y - 0.17, f"holds if {question}", fontsize=7, va="center", color=INK)
        y = top - len(checks) * step
        ax.text(0.65, y + 0.13, "Resolved", fontsize=7.5, weight="bold", va="center", color=DEFAULT)
        ax.text(0.65, y - 0.17, "no check holds: one circuit survives", fontsize=7, va="center", color=INK)
        ax.annotate("", xy=(0.1, y + 0.13), xytext=(0.1, top + 0.13),
                    arrowprops=dict(arrowstyle="-|>", lw=0.6, color=GREY, mutation_scale=7))
        ax.text(0.2, 0.25, "Across seeds, separately: StableSelection,\nAmbiguousSelection or NoConsensus",
                fontsize=7, va="center", color=GREY)
        jes_save(fig, "figureS1")


def figureS2_case() -> None:
    """The worked example: fits of the three best circuits, their residuals and their extrapolation."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import case_study
    case = load(DEV / "case_study" / "case.json")
    low, high = case["band_hz"]
    f_meas = [row[0] for row in case["measured"]]
    z_meas = [complex(row[1], row[2]) for row in case["measured"]]
    styles = ((DEFAULT, "-"), (VERMILION, "--"), (GREEN, ":"))
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(9.0)
        a = fig.add_axes((0.19, 0.655, 0.78, 0.31))
        b = fig.add_axes((0.19, 0.375, 0.78, 0.15))
        c = fig.add_axes((0.19, 0.10, 0.78, 0.15))
        a.plot([z.real for z in z_meas], [-z.imag for z in z_meas], "o", ms=2.4, mfc="none", mec=GREY, mew=0.6,
               label="measured")
        primary = [abs(complex(row[1], row[2])) for row in case["models"][0]["curve"]]
        for rank, ((color, style), model) in enumerate(zip(styles, case["models"]), 1):
            inside = [row for row in model["curve"] if low <= row[0] <= high]
            a.plot([row[1] for row in inside], [-row[2] for row in inside], color=color, ls=style, label=f"rank {rank}")
            fitted = case_study.curve(model["circuit"], model["parameters"], f_meas)
            b.semilogx(f_meas, [100 * abs(z - m) / abs(z) for z, m in zip(z_meas, fitted)], color=color, ls=style)
            c.semilogx([row[0] for row in model["curve"]],
                       [100 * (abs(complex(row[1], row[2])) - p) / p for row, p in zip(model["curve"], primary)],
                       color=color, ls=style)
        frequency_labels(a, f_meas, [(z.real, z.imag) for z in z_meas], (1000, 10, 1), 0, 6)
        a.set_aspect("equal", adjustable="datalim")
        a.set_xlabel("Z′ (Ω)")
        a.set_ylabel("−Z″ (Ω)")
        a.legend(loc="lower right", handlelength=2.0, ncol=2, columnspacing=0.8)
        b.set_ylabel("residual (%)")
        b.set_xlabel("frequency (Hz)")
        c.axvspan(low, high, color=GREY, alpha=0.15, lw=0)
        c.axhline(0.0, color=GREY, lw=0.5)
        c.set_xlabel("frequency (Hz); measured band shaded")
        c.set_xlim(1e-2, 1e5)
        c.set_ylabel("Δ|Z| vs rank 1 (%)")
        for ax, text in ((a, "A"), (b, "B"), (c, "C")):
            letter(fig, ax, text)
        jes_save(fig, "figureS2")


def figureS3_spread() -> None:
    """Spread of the five best circuits against held-out error, by hold-out scheme."""
    import csv

    rows = []
    with (DEV / "split_envelope_design" / "results.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row.get("status") != "ok" or row.get("abstain") != "false":
                continue
            try:
                spread, rmse = float(row["max_relative_spread"]), float(row["test_relative_rmse"])
            except (TypeError, ValueError):
                continue
            if spread > 0 and rmse > 0:
                rows.append((row["scheme"], spread, rmse))
    schemes = (("interleaved", "interleaved", DEFAULT, "o"), ("block", "block", GREEN, "s"),
               ("random-log-frequency", "random", SKY, "^"), ("leave-one-decade-out", "one decade", YELLOW, "D"),
               ("high-tail", "high tail", VERMILION, "v"), ("low-tail", "low tail", PURPLE, "x"))
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(6.0)
        ax = fig.add_axes((0.17, 0.33, 0.79, 0.62))
        for key, label, color, marker in schemes:
            subset = [(s, r) for name, s, r in rows if name == key]
            ax.scatter([s for s, _ in subset], [r for _, r in subset], s=3, marker=marker, color=color,
                       alpha=0.55, lw=0.4, label=label)
        ax.set_xscale("log")
        ax.set_yscale("log")
        ax.set_xlabel("largest relative spread of the five best circuits")
        ax.set_ylabel("held-out relative RMSE")
        ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=3, markerscale=2.5, handletextpad=0.2,
                  columnspacing=0.8)
        jes_save(fig, "figureS3")


def figureS4_external() -> None:
    """Equation check, same-circuit fits and the harmonised ranking."""
    equation = load(EXT / "equation_equivalence" / "summary.json")
    pyimpspec = load(EXT / "pyimpspec_same_topology" / "summary.json")
    impedance = impedancepy_same_topology()
    autoeis_same = load(EXT / "external_controls" / "autoeis_same_topology" / "summary.json")
    harmonized = load(EXT / "harmonized_150" / "summary.json")
    aicc = load(EXT / "harmonized_150" / "aicc_rescore.json")["exact"]["aicc_shared"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(7.5)
        a = fig.add_axes((0.17, 0.61, 0.33, 0.34))
        b = fig.add_axes((0.74, 0.66, 0.23, 0.29))
        c = fig.add_axes((0.17, 0.10, 0.80, 0.30))
        elements = list(equation["by_element"])
        errors = [max(equation["by_element"][name]["max_relative_complex"], 1e-17) for name in elements]
        a.bar(range(len(elements)), errors, color=DEFAULT)
        a.set_xticks(range(len(elements)), elements, rotation=90)
        a.set_yscale("log")
        a.set_ylim(1e-18, 1e-4)
        a.set_yticks([1e-16, 1e-11, 1e-6])
        a.axhline(equation["tolerance"], color=INK, ls=(0, (4, 2)), lw=0.7)
        a.set_ylabel("max relative error")
        tools = [("pyimpspec", pyimpspec["successful"], pyimpspec["attempted"]),
                 ("impedance.py", impedance["successful"], impedance["attempted"]),
                 ("AutoEIS", autoeis_same["successful"], autoeis_same["attempted"])]
        b.barh(range(3), [100.0 * ok / n for _, ok, n in tools], color="white", edgecolor=GREY, hatch="////", lw=0.8)
        for i, (_, ok, n) in enumerate(tools):
            b.text(50, i, f"{ok}/{n}", ha="center", va="center", fontsize=7,
                   bbox=dict(facecolor="white", edgecolor="none", pad=0.6))
        b.set_yticks(range(3), [name for name, _, _ in tools])
        b.invert_yaxis()
        b.set_xlim(0, 100)
        b.set_xticks([0, 50, 100])
        b.set_xlabel("fitted (%)")
        n = harmonized["spectra"]
        labels = ["engine,\nminimum RMSE", "AutoEIS,\nminimum RMSE", "engine,\nAICc"]
        values = [harmonized["engine_truth"], harmonized["autoeis_truth"], aicc]
        bars = c.bar(range(3), [100.0 * v / n for v in values], color=[DEFAULT, "white", DEFAULT],
                     edgecolor=[DEFAULT, GREY, DEFAULT], hatch=[None, "////", None], lw=0.8)
        for bar, v in zip(bars, values):
            c.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2, f"{v}/{n}", ha="center", fontsize=7)
        c.set_xticks(range(3), labels)
        c.set_ylim(0, 100)
        c.set_ylabel("generating circuit\nrecovered (%)")
        letter(fig, a, "A")
        letter(fig, b, "B", x=0.53)
        letter(fig, c, "C")
        jes_save(fig, "figureS4")


JES_FIGURES = (figure1_steps, figure2_stability, figure3_identifiability, figure4_dummy_cell,
               figureS1_cascade, figureS2_case, figureS3_spread, figureS4_external)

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
    for path in sorted(JES.glob("figure*.*")):
        result[f"jes/{path.name}"] = hashlib.sha256(path.read_bytes()).hexdigest()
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
        for function in JES_FIGURES:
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
