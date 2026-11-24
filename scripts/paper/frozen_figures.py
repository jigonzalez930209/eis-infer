#!/usr/bin/env python3
"""Figures 2-4 of the frozen-engine paper, in `paper/figures/jes/` (JES column width).

Every value is read from `paper/evidence/frozen-engine/summary.json` (via the
registry builder's source) or from the test-7 evidence, never typed here.

    python3 scripts/paper/frozen_figures.py
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import figures as base  # noqa: E402
from figures import JES_STYLE, jes_figure, jes_save, letter, plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = json.loads((ROOT / "paper/evidence/frozen-engine/summary.json").read_text(encoding="utf-8"))
TEST7 = json.loads((ROOT / "paper/evidence/test-7/results.json").read_text(encoding="utf-8"))
FINAL_TESTS = json.loads((ROOT / "paper/evidence/final-engine-tests/summary.json").read_text(encoding="utf-8"))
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
        labels_b = ["selection states\ncorrect (S3)", "selection states on\nout-of-library (S3)"]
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
    calibrated = [dict(population=r["population"], key=r["id"], top1=r["class"], top5=r["top5"], state=r["state"])
                  for r in FINAL_TESTS["test7"]["rows"]]
    panels = [(frozen, "A", "declared accuracy 0.3 % (frozen, prospective)"),
              (calibrated, "B", "calibrated, declared accuracy 12 % (post hoc)")]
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
    names = [("R1_coverage", "coverage"), ("R2_selection_state", "selection states"),
             ("R3_kk_fail", "Lin-KK failures"), ("R3_data_invalid", "DataInvalid")]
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
        jes_save(fig, "figure4")


def main() -> int:
    figure2_accuracy()
    figure3_test7()
    figure4_reserved()
    print("wrote figure2, figure3, figure4 in paper/figures/jes/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
