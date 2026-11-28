#!/usr/bin/env python3
"""Figures 1-5 of the paper, in `paper/figures/jes/` (JES column width).

Every value is read from `paper/evidence/engine/summary.json` (via the
registry builder's source), the test-7 evidence or the declared-accuracy sweep
(`paper/evidence/accuracy-window/summary.json`), never typed here.

    python3 scripts/paper/jes_figures.py
"""

from __future__ import annotations

import csv
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figures as base  # noqa: E402
from figures import JES_STYLE, jes_figure, jes_save, letter, plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = json.loads((ROOT / "paper/evidence/engine/summary.json").read_text(encoding="utf-8"))
TEST7 = json.loads((ROOT / "paper/evidence/test-7/results.json").read_text(encoding="utf-8"))
WINDOW = json.loads((ROOT / "paper/evidence/accuracy-window/summary.json").read_text(encoding="utf-8"))
TEST7_TRUTH = list(csv.DictReader((ROOT / "datasets/banks/dummy-lab-test7/truth.csv").open(encoding="utf-8")))
ENGINE, OTHER = base.BLUE, base.ORANGE
Z = 1.959963984540054


def share(node: dict) -> tuple[float, float, float]:
    """Rate and the distances to its Wilson interval (for error bars)."""
    k, n = node["numerator"], node["denominator"]
    p = k / n
    centre = (p + Z * Z / (2 * n)) / (1 + Z * Z / n)
    half = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / (1 + Z * Z / n)
    return p, max(0.0, p - (centre - half)), max(0.0, (centre + half) - p)


def bars(ax, labels, nodes, color, offset=0.0, width=0.36, hatch=None, label=None):
    values = [share(node) for node in nodes]
    xs = [i + offset for i in range(len(labels))]
    ax.bar(xs, [100 * v[0] for v in values], width, color="white" if hatch else color, edgecolor=color,
           hatch=hatch, linewidth=0.8, label=label)
    ax.errorbar(xs, [100 * v[0] for v in values], yerr=[[100 * v[1] for v in values], [100 * v[2] for v in values]],
                fmt="none", ecolor=base.INK, elinewidth=0.6, capsize=1.5)


def figure2_accuracy() -> None:
    fs, m9, e1 = SUMMARY["fastsuite"], SUMMARY["m9"], SUMMARY["e1"]["all"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(12.0)
        ax_a = fig.add_axes((0.14, 0.70, 0.83, 0.25))
        labels = ["S3", "M9 a", "M9 b"]
        bars(ax_a, labels, [fs["S3"]["top1"], m9["a"]["top1"], m9["b"]["top1"]], ENGINE, -0.19, label="top-1")
        bars(ax_a, labels, [fs["S3"]["top5"], m9["a"]["in_pool"], m9["b"]["in_pool"]], ENGINE, 0.19, hatch="////",
             label="top-5 (S3) / in pool (M9)")
        ax_a.set_xticks(range(3), labels)
        ax_a.set_ylim(0, 125)
        ax_a.set_yticks([0, 25, 50, 75, 100])
        ax_a.set_ylabel("spectra (%)")
        ax_a.legend(loc="upper center", ncol=2)
        letter(fig, ax_a, "A")

        ax_b = fig.add_axes((0.14, 0.40, 0.83, 0.19))
        labels_b = ["commitments\ncorrect (S3)", "commitments on\nout-of-library (S3)"]
        bars(ax_b, labels_b, [fs["S3"]["resolved_correct"], fs["S3"]["out_of_library_false_certainty"]], ENGINE,
             width=0.45)
        ax_b.set_xticks(range(2), labels_b)
        ax_b.set_ylim(0, 105)
        ax_b.set_ylabel("spectra (%)")
        letter(fig, ax_b, "B")

        ax_c = fig.add_axes((0.14, 0.08, 0.83, 0.22))
        labels_c = ["answered", "exact topology", "class"]
        keys = ["answered", "exact", "class"]
        bars(ax_c, labels_c, [e1["engine"][k] for k in keys], ENGINE, -0.19, label="EIS-Infer")
        bars(ax_c, labels_c, [e1["autoeis"][k] for k in keys], OTHER, 0.19, label="AutoEIS")
        ax_c.set_xticks(range(3), labels_c)
        ax_c.set_ylim(0, 125)
        ax_c.set_yticks([0, 25, 50, 75, 100])
        ax_c.set_ylabel("of 80 spectra (%)")
        ax_c.legend(loc="upper center", ncol=2)
        letter(fig, ax_c, "C")
        jes_save(fig, "figure2")


STATE_SHORT = {"parameters_not_identifiable": "PNI", "topology_dependent": "TD", "ambiguous_selection": "sel",
               "stable_selection": "sel", "no_consensus": "sel", "predictively_equivalent": "PE",
               "data_invalid": "DI", "library_insufficient": "LI"}


def figure3_test7() -> None:
    order = ["N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9", "N1_1", "N1_2"]
    frozen = [dict(population=r["population"], key=r["replicate"], top1=r["top1_class"], top5=r["top5_class"],
                   state=r["state"]) for r in TEST7["rows"]]
    truth = {r["id"]: r["population"] for r in TEST7_TRUTH}
    calibrated = [dict(population=truth[r["id"]], key=r["id"], top1=r["chain_rule"]["class"],
                       top5=r["chain_rule"]["top5"], state=r["chain_rule"]["state"])
                  for r in WINDOW["rows"] if r["arm"] == "lab-calibrated"]
    chain = 100 * WINDOW["chain_floor"]
    panels = [(frozen, "A", "prospective run, default accuracy 0.3 %"),
              (calibrated, "B", f"calibrated, accuracy at the chain floor ({chain:.1f} %)")]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(9.5)
        for index, (rows, label, title) in enumerate(panels):
            ax = fig.add_axes((0.17, 0.58 - 0.47 * index, 0.81, 0.36))
            for x, network in enumerate(order):
                members = sorted((r for r in rows if r["population"] == network), key=lambda r: r["key"])
                for y, row in enumerate(members):
                    ax.scatter(x, y, s=46, marker="s", facecolor=ENGINE if row["top1"] else "white",
                               edgecolor=ENGINE if row["top5"] else base.GREY, linewidth=0.9)
                    ax.text(x, y - 0.42, STATE_SHORT.get(row["state"], row["state"][:3]), ha="center",
                            va="center", fontsize=7, color=base.INK)
            ax.axvline(4.5, color=base.GREY, lw=0.6, ls=":")
            ax.set_xticks(range(len(order)), order if index else [""] * len(order), rotation=45)
            ax.set_yticks(range(3), ["sweep 1", "sweep 2", "sweep 3"])
            ax.set_ylim(-0.75, 2.5)
            ax.set_xlim(-0.6, len(order) - 0.4)
            ax.text(2.0, 2.35, "gated", ha="center", fontsize=7)
            ax.text(7.5, 2.35, "secondary", ha="center", fontsize=7)
            ax.set_title(title, fontsize=8, loc="left")
            letter(fig, ax, label)
        jes_save(fig, "figure3")


def figure4_reserved() -> None:
    shift = SUMMARY["reserved"]["measured"]["shift"]
    names = [("R1_coverage", "coverage"), ("R2_selection_state", "commitments"),
             ("R3_kk_fail", "Kramers–Kronig\nfailures"), ("R3_data_invalid", "rejected\nmeasurements")]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(5.0)
        ax = fig.add_axes((0.30, 0.20, 0.65, 0.72))
        for y, (key, label) in enumerate(reversed(names)):
            node = shift[key]
            d, (lo, hi) = 100 * node["difference"], (100 * node["ci95"][0], 100 * node["ci95"][1])
            ax.errorbar(d, y, xerr=[[d - lo], [hi - d]], fmt="o", color=ENGINE, ms=3.5, elinewidth=0.8, capsize=2)
        ax.axvline(0, color=base.GREY, lw=0.6)
        for edge in (-10, 10):
            ax.axvline(edge, color=base.GREY, lw=0.6, ls="--")
        ax.set_yticks(range(len(names)), [label for _, label in reversed(names)])
        ax.set_xlim(-12, 12)
        ax.set_xlabel("reserved minus development control (percentage points)")
        jes_save(fig, "figure5")


ARM_STYLE = (
    ("lab-calibrated", "lab N1–N9, calibrated", base.BLUE, "o"),
    ("lab-earlier", "lab L1–L5 (RC and LC)", base.GREEN, "s"),
    ("public-randles", "public D1", base.ORANGE, "^"),
    ("public-beaunier", "public D2", base.PURPLE, "v"),
)


def figure5_accuracy() -> None:
    levels = WINDOW["levels"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(13.0)
        ax_a = fig.add_axes((0.14, 0.66, 0.83, 0.30))
        for arm, label, color, marker in ARM_STYLE:
            block = WINDOW["arms"][arm]
            ys = [100 * block["class"][f"{level:.3f}"] / block["n"] for level in levels]
            ax_a.plot([100 * level for level in levels], ys, marker=marker, ms=3.2, color=color, lw=0.9,
                      label=f"{label} (n = {block['n']})")
        ax_a.axvline(100 * WINDOW["chain_floor"], color=base.GREY, lw=0.6, ls="--")
        ax_a.set_xscale("log")
        ax_a.set_xticks([0.3, 1, 3, 10, 30], ["0.3", "1", "3", "10", "30"])
        ax_a.set_ylim(0, 105)
        ax_a.set_xlabel("declared accuracy (% of |Z|)")
        ax_a.set_ylabel("class match (%)")
        ax_a.legend(loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2, fontsize=7, frameon=False)
        letter(fig, ax_a, "A")

        ax_b = fig.add_axes((0.14, 0.07, 0.83, 0.38))
        for arm, label, color, marker in ARM_STYLE:
            rows = [r for r in WINDOW["rows"] if r["arm"] == arm and r.get("linkk_rms")]
            xs, ys, hollow = [], [], []
            for r in rows:
                fits = [v["built_rmse"] for v in r["levels"].values() if v["built_rmse"] is not None]
                if fits:
                    xs.append(100 * r["linkk_rms"])
                    ys.append(100 * min(fits))
                    hollow.append(not r["noise_rule"]["class"])
            ax_b.scatter(xs, ys, s=12, marker=marker, facecolor=[("white" if h else color) for h in hollow],
                         edgecolor=color, linewidth=0.7)
        span = [0.02, 50]
        ax_b.plot(span, span, color=base.GREY, lw=0.6)
        factor = WINDOW["noise_rule"]["factor"]
        ax_b.plot(span, [factor * x for x in span], color=base.INK, lw=0.7, ls="--")
        ax_b.text(0.03, 12, f"dashed: {factor:g} × Lin-KK\nsolid: equal residuals", fontsize=7, va="center")
        ax_b.set_xscale("log")
        ax_b.set_yscale("log")
        ax_b.set_xlim(*span)
        ax_b.set_ylim(*span)
        ax_b.set_xlabel("Lin-KK relative residual (% of |Z|)")
        ax_b.set_ylabel("built circuit residual (%)")
        letter(fig, ax_b, "B")
        jes_save(fig, "figure4")


def figure1_steps() -> None:
    """The six steps from a spectrum to a report, with the data each step uses."""
    from matplotlib.patches import FancyBboxPatch
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(6.5)
        ax = fig.add_axes((0, 0, 1, 1))
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 6.5)
        ax.axis("off")
        steps = (
            ("1  Check the measurement", "de-embedding (eq. 3, if calibrated); Lin-KK, drift", "full spectrum", base.GREEN),
            ("2  Generate candidates", "library, DRT, enumeration, neighbourhood", "fit band", base.DEFAULT),
            ("3  Fit and certify", "1 024 starts, eq. 1", "fit band", base.DEFAULT),
            ("4  Rank and select", "AICc, eqs. 2 and 4; parsimony; accuracy", "fit band", base.DEFAULT),
            ("5  Test the competitors", "agreement across seeds, identifiability", "competing circuits", base.PURPLE),
            ("6  Report", "selected circuit, five best, commitment or reason", "report", base.VERMILION),
        )
        height, gap, top = 0.78, 0.25, 6.3
        for index, (title, detail, scope, color) in enumerate(steps):
            y = top - index * (height + gap) - height
            ax.add_patch(FancyBboxPatch((0.15, y), 6.7, height, boxstyle="round,pad=0.02,rounding_size=0.12",
                                        linewidth=0.8, edgecolor=color, facecolor="white"))
            ax.text(0.35, y + height * 0.66, title, fontsize=7.5, weight="bold", va="center")
            ax.text(0.35, y + height * 0.27, detail, fontsize=7, va="center", color=base.INK)
            ax.text(7.05, y + height / 2, scope, fontsize=7, va="center", color=color, style="italic")
            if index < len(steps) - 1:
                ax.annotate("", xy=(3.5, y - gap + 0.02), xytext=(3.5, y - 0.02),
                            arrowprops=dict(arrowstyle="-|>", lw=0.7, color=base.GREY, mutation_scale=7))
        jes_save(fig, "figure1")


def main() -> int:
    figure1_steps()
    figure2_accuracy()
    figure3_test7()
    figure4_reserved()
    figure5_accuracy()
    print("wrote figure1, figure2, figure3, figure4, figure5 in paper/figures/jes/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
