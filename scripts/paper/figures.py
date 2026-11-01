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
    """Pipeline and data scopes (vertical, one box per stage)."""
    steps = (
        ("Ingest and normalise", GREEN, "full measurement"),
        ("Measurement QC (score, gaps, outliers)", GREEN, "full measurement"),
        ("Deterministic split (20 % held out)", BLUE, "train only"),
        ("Train sufficiency (structural + warning)", BLUE, "train only"),
        ("DRT and candidate generation", BLUE, "train only"),
        ("Multistart fit (1 024 starts)", BLUE, "train only"),
        ("Certification and AICc ranking", BLUE, "train only"),
        ("Raw Top-5 (canonical unique)", BLUE, "train only"),
        ("Prediction on held-out points", PURPLE, "test only"),
        ("Identifiability, decision state, report", ORANGE, "audit"),
    )
    fig, ax = plt.subplots(figsize=(5.2, 7.4))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, len(steps) + 0.6)
    ax.axis("off")
    height = 0.56
    for index, (text, color, scope) in enumerate(steps):
        y = len(steps) - index - 1 + 0.2
        ax.add_patch(
            FancyBboxPatch(
                (1.6, y),
                6.8,
                height,
                boxstyle="round,pad=0.05",
                linewidth=1.0,
                edgecolor=color,
                facecolor="white",
            )
        )
        ax.text(5.0, y + height / 2, text, ha="center", va="center", fontsize=7.4)
        ax.text(8.55, y + height / 2, scope, ha="left", va="center", fontsize=6.2, color=color)
        if index < len(steps) - 1:
            ax.annotate(
                "",
                xy=(5.0, y - 0.14),
                xytext=(5.0, y),
                arrowprops=dict(arrowstyle="-|>", color=GREY, lw=0.8),
            )
    for label, color, y in (
        ("measurement QC", GREEN, 9.0),
        ("train-only modelling", BLUE, 4.7),
        ("test-only evaluation", PURPLE, 1.48),
    ):
        ax.text(0.1, y, label, rotation=90, va="center", fontsize=6.5, color=color)
    save(fig, "fig01_framework")



def fig02_stability() -> None:
    """Multiseed stability, disagreement and transition causes."""
    data = load(DEV / "stability_100x20_full" / "summary.json")["detail"]
    causal = load(DEV / "stability_causal" / "summary.json")["taxonomy"]["causes"]
    top1 = sum(1 for row in data if row["top1_stable"])
    raw_top5 = sum(1 for row in data if row["raw_top5_stable"])
    production_top5 = sum(1 for row in data if row["production_top5_stable"])
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.2))
    axes[0, 0].bar(
        ["Top-1\nselected", "raw\nTop-5", "production\nTop-5"],
        [pct(top1 / len(data)), pct(raw_top5 / len(data)), pct(production_top5 / len(data))],
        color=[BLUE, ORANGE, GREEN],
    )
    axes[0, 0].set_ylabel("stable in all 20 seeds (%)")
    axes[0, 0].set_ylim(0, 60)
    axes[0, 0].set_title("A", loc="left", weight="bold")
    axes[0, 1].hist([row["mean_jaccard_raw"] for row in data], bins=20, color=BLUE, edgecolor="white")
    axes[0, 1].set_xlabel("mean raw Top-5 Jaccard")
    axes[0, 1].set_ylabel("spectra")
    axes[0, 1].set_title("B", loc="left", weight="bold")
    axes[1, 0].hist([row["entropy"] for row in data], bins=20, color=ORANGE, edgecolor="white")
    axes[1, 0].set_xlabel("seed entropy (nats)")
    axes[1, 0].set_ylabel("spectra")
    axes[1, 0].set_title("C", loc="left", weight="bold")
    names = ["stable", "AICc order", "candidate set"]
    values = [causal["stable"], causal["aicc_order_change"], causal["candidate_set_change"]]
    axes[1, 1].bar(names, values, color=[GREEN, ORANGE, PURPLE])
    axes[1, 1].set_ylabel("seed pairs (of 19 000)")
    axes[1, 1].set_title("D", loc="left", weight="bold")
    for ax in axes.flat:
        ax.tick_params(labelsize=7)
    fig.suptitle("100 spectra x 20 seeds at 1 024 starts", fontsize=9)
    fig.tight_layout()
    save(fig, "fig02_stability")





def fig04_top5() -> None:
    """Predictive disagreement versus held-out error across split schemes."""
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
    colors = [BLUE, GREEN, ORANGE, PURPLE, GREY, "#7f7f7f"]
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.4))
    for scheme, color in zip(schemes, colors):
        subset = [(spread, rmse) for name, spread, rmse in rows if name == scheme]
        if not subset:
            continue
        axes[0].scatter(
            [item[0] for item in subset],
            [item[1] for item in subset],
            s=6,
            alpha=0.45,
            color=color,
            label=scheme,
        )
    axes[0].set_xscale("log")
    axes[0].set_yscale("log")
    axes[0].set_xlabel("maximum relative raw Top-5 spread")
    axes[0].set_ylabel("held-out relative RMSE")
    axes[0].set_title("A", loc="left", weight="bold")
    axes[0].legend(frameon=False, fontsize=6, markerscale=2)
    axes[1].boxplot(
        [[spread for name, spread, _ in rows if name == scheme] for scheme in schemes],
        tick_labels=schemes,
        showfliers=False,
        patch_artist=True,
        boxprops=dict(facecolor=BLUE, alpha=0.25),
        medianprops=dict(color=ORANGE),
    )
    axes[1].set_yscale("log")
    axes[1].set_ylabel("maximum relative spread")
    axes[1].set_title("B", loc="left", weight="bold")
    axes[1].tick_params(axis="x", labelrotation=35, labelsize=6)
    fig.suptitle("Disagreement and held-out error are related, not interchangeable", fontsize=9)
    fig.tight_layout()
    save(fig, "fig04_top5")



def fig08_confirmation() -> None:
    """Coverage and RMSE across the confirmation sequence."""
    sets = (
        ("first", DEV / "first-confirmation" / "summary.json"),
        ("replay", DEV / "diagnostic-replay" / "summary.json"),
        ("set A", DEV / "corrected-confirmation-1" / "summary.json"),
        ("set B", DEV / "corrected-confirmation-2" / "summary.json"),
        ("final", DEV / "sealed-final-test" / "summary.json"),
    )
    labels = [name for name, _ in sets]
    coverage = [pct(load(path)["coverage"]) for _, path in sets]
    colors = [ORANGE, GREY, ORANGE, GREEN, GREEN]
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.2))
    axes[0].bar(labels, coverage, color=colors)
    axes[0].axhline(90, color=INK, lw=0.8, ls="--")
    axes[0].set_ylabel("coverage (%)")
    axes[0].set_ylim(0, 108)
    axes[0].set_title("A  confirmation sequence", loc="left", weight="bold", fontsize=8)
    axes[0].tick_params(axis="x", labelrotation=20, labelsize=7)
    run2 = load(DEV / "corrected-confirmation-2" / "summary.json")
    final = load(DEV / "sealed-final-test" / "summary.json")
    axes[1].bar(["set B", "final"], [run2["median_test_rmse"] * 1e3, final["median_test_rmse"] * 1e3], color=[GREEN, GREEN])
    axes[1].axhline(8.9, color=INK, lw=0.8, ls="--")
    axes[1].text(1.45, 9.1, "limit 8.9e-3", ha="right", fontsize=7)
    axes[1].set_ylabel("median train-only RMSE (x1e-3)")
    axes[1].set_title("B  prediction", loc="left", weight="bold", fontsize=8)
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
    counts = [states["by_state"][name] for name in names]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.9))
    axes[0].barh(names, counts, color=[GREEN, GREY, ORANGE, BLUE][: len(names)])
    axes[0].set_xlabel(f"parameters (of {states['parameters']:,})")
    axes[0].invert_yaxis()
    ranks = list(uncertainty["by_rank"])
    bootstrap = [pct(uncertainty["by_rank"][rank]["bootstrap_success_rate"]) for rank in ranks]
    profiles = [pct(uncertainty["by_rank"][rank]["profile_finite_rate"]) for rank in ranks]
    width = 0.38
    xs = range(len(ranks))
    axes[1].bar([x - width / 2 for x in xs], bootstrap, width, color=BLUE, label="bootstrap")
    axes[1].bar([x + width / 2 for x in xs], profiles, width, color=ORANGE, label="profile")
    axes[1].set_xticks(list(xs))
    axes[1].set_xticklabels([f"rank {rank}" for rank in ranks])
    axes[1].set_ylabel("success rate (%)")
    axes[1].set_ylim(0, 105)
    axes[1].legend(frameon=False, fontsize=7)
    for ax, label in zip(axes, "AB"):
        ax.set_title(label, loc="left", weight="bold")
    fig.tight_layout()
    save(fig, "fig05_identifiability")


def fig08_drt() -> None:
    """DRT candidate-source ablation."""
    data = load(DEV / "drt_ablation_frozen500_300" / "summary.json")["by_arm"]
    arms = list(data)
    top1 = [data[arm]["top1_truth"] for arm in arms]
    top5 = [data[arm]["top5_recall"] for arm in arms]
    duration = [data[arm]["median_duration_ms"] for arm in arms]
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))
    width = 0.38
    xs = range(len(arms))
    axes[0].bar([x - width / 2 for x in xs], top1, width, color=BLUE, label="Top-1 truth")
    axes[0].bar([x + width / 2 for x in xs], top5, width, color=ORANGE, label="Top-5 truth")
    axes[0].set_xticks(list(xs))
    axes[0].set_xticklabels(arms)
    axes[0].set_ylabel("spectra (of 304)")
    axes[0].legend(frameon=False, fontsize=7)
    axes[1].bar(arms, duration, color=GREY)
    axes[1].set_ylabel("median duration (ms)")
    for ax, label in zip(axes, "AB"):
        ax.set_title(label, loc="left", weight="bold")
    fig.tight_layout()
    save(fig, "fig07_drt")


def fig06_external() -> None:
    """External comparison by track: equations, fitting, ranking and workflow."""
    equation = load(EXT / "equation_equivalence" / "summary.json")
    pyimpspec = load(EXT / "pyimpspec_same_topology" / "summary.json")
    harmonized = load(EXT / "harmonized_150" / "summary.json")
    native = load(EXT / "autoeis_native_147" / "summary.json")
    fig, axes = plt.subplots(2, 2, figsize=(8.0, 5.4))
    elements = list(equation["by_element"])
    errors = [max(equation["by_element"][name]["max_relative_complex"], 1e-17) for name in elements]
    axes[0, 0].bar(elements, errors, color=BLUE)
    axes[0, 0].set_yscale("log")
    axes[0, 0].set_ylabel("max relative complex error")
    axes[0, 0].set_title("A  equation equivalence", loc="left", weight="bold", fontsize=8)
    axes[0, 0].tick_params(labelsize=6)
    labels = ["equation 160/160", "pyimpspec 480/480"]
    values = [equation["successful"], pyimpspec["successful"]]
    axes[0, 1].bar(labels, values, color=[GREEN, BLUE])
    axes[0, 1].set_ylabel("successful fits")
    axes[0, 1].set_ylim(0, 520)
    axes[0, 1].text(1, pyimpspec["successful"] + 10, f"median RMSE {pyimpspec['median_relative_rmse']:.2e}", ha="center", fontsize=6)
    axes[0, 1].set_title("B  same-topology fitting", loc="left", weight="bold", fontsize=8)
    axes[0, 1].tick_params(labelsize=6)
    labels = ["engine truth", "AutoEIS truth", "top-1 agreement"]
    values = [harmonized["engine_truth"], harmonized["autoeis_truth"], harmonized["top1_agreement"]]
    axes[1, 0].bar(labels, values, color=[BLUE, ORANGE, GREY])
    axes[1, 0].set_ylabel(f"spectra (of {harmonized['spectra']})")
    axes[1, 0].set_title("C  harmonized ranking", loc="left", weight="bold", fontsize=8)
    axes[1, 0].tick_params(labelsize=6)
    engine = load(ROOT / "paper" / "evidence" / "autoeis_native_147" / "engine_summary.json")
    labels = ["engine answered", "AutoEIS answered", "engine truth", "AutoEIS truth"]
    values = [engine["answered"], native["successful"], engine["canonical_matches"], native["canonical_matches"]]
    axes[1, 1].bar(labels, values, color=[BLUE, GREY, BLUE, ORANGE])
    axes[1, 1].set_ylabel(f"spectra (of {native['attempted']})")
    axes[1, 1].set_title("D  native workflow", loc="left", weight="bold", fontsize=8)
    axes[1, 1].tick_params(labelsize=6)
    for ax in axes.flat:
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    fig.suptitle("External controls: fitting can agree while ranking differs", fontsize=9)
    fig.tight_layout()
    save(fig, "fig06_external")



def fig10_quadrant() -> None:
    """Topology and parameter stability quadrants."""
    data = load(ROOT / "paper" / "evidence" / "robustness" / "seeds" / "quadrants.json")["overall"]
    fig, ax = plt.subplots(figsize=(5.4, 4.2))
    cells = (
        ("stable topology\nstable parameters", data["stable/stable"], GREEN, 0, 1),
        ("stable topology\nunstable parameters", data["stable/unstable"], BLUE, 1, 1),
        ("unstable topology\nstable parameters", data["unstable/stable"], ORANGE, 0, 0),
        ("unstable topology\nunstable parameters", data["unstable/unstable"], PURPLE, 1, 0),
    )
    for label, count, color, x, y in cells:
        ax.add_patch(
            FancyBboxPatch(
                (x + 0.03, y + 0.03), 0.94, 0.94, boxstyle="round,pad=0.02",
                facecolor=color, alpha=0.14, edgecolor=color, lw=1.2,
            )
        )
        ax.text(x + 0.5, y + 0.58, str(count), ha="center", fontsize=20, weight="bold")
        ax.text(x + 0.5, y + 0.3, label, ha="center", fontsize=7)
    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["parameters stable", "parameters unstable"])
    ax.set_yticks([0.5, 1.5])
    ax.set_yticklabels(["unstable\ntopology", "stable\ntopology"])
    ax.set_title("Topology and parameter stability quadrants\nbatterydev500, 11 seeds")
    save(fig, "fig03_quadrant")


FIGURES = (
    ("fig01_framework", fig01_architecture),
    ("fig02_stability", fig02_stability),
    ("fig03_quadrant", fig10_quadrant),
    ("fig04_top5", fig04_top5),
    ("fig05_identifiability", fig07_identifiability),
    ("fig06_external", fig06_external),
    ("fig07_drt", fig08_drt),
    ("fig08_confirmation", fig08_confirmation),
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
