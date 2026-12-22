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
SYNTHETIC = json.loads((ROOT / "paper/evidence/engine/synthetic-metrics.json").read_text(encoding="utf-8"))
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


def hbars(ax, labels, nodes, color):
    """Horizontal bars with Wilson intervals and the count written at the end of each bar."""
    for y, node in enumerate(nodes):
        p, lo, hi = share(node)
        ax.barh(y, 100 * p, 0.55, color=color)
        ax.errorbar(100 * p, y, xerr=[[100 * lo], [100 * hi]], fmt="none", ecolor=base.INK, elinewidth=0.6,
                    capsize=1.5)
        ax.text(100 * (p + hi) + 2, y, f"{node['numerator']}/{node['denominator']}", va="center", fontsize=7)
    ax.set_yticks(range(len(labels)), labels)
    ax.invert_yaxis()
    # Room at the right for the count written after the longest bar.
    ax.set_xlim(0, 125)
    ax.set_xticks([0, 25, 50, 75, 100])


def figure2_accuracy() -> None:
    fs, m9, e1 = SUMMARY["fastsuite"], SUMMARY["m9"], SUMMARY["e1"]["all"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(13.5)
        ax_a = fig.add_axes((0.14, 0.615, 0.83, 0.225))
        labels = ["S3", "M9 panel a", "M9 panel b"]
        bars(ax_a, labels, [fs["S3"]["top1"], m9["a"]["top1"], m9["b"]["top1"]], ENGINE, -0.19,
             label="selected circuit is the generating one")
        top5 = [{"numerator": SYNTHETIC[name]["top5"], "denominator": SYNTHETIC[name]["n"]} for name in ("M9A", "M9B")]
        bars(ax_a, labels, [fs["S3"]["top5"]] + top5, ENGINE, 0.19, hatch="////", label="among the five best")
        ax_a.set_xticks(range(3), [f"{name}\n(n = {node['denominator']})" for name, node in
                                   zip(labels, [fs["S3"]["top1"], m9["a"]["top1"], m9["b"]["top1"]])])
        ax_a.set_ylim(0, 105)
        ax_a.set_yticks([0, 25, 50, 75, 100])
        ax_a.set_ylabel("spectra (%)")
        ax_a.legend(loc="lower left", bbox_to_anchor=(0.0, 1.02), ncol=1, fontsize=7, handlelength=1.4,
                    borderaxespad=0.0)
        fig.text(0.015, 0.99, "a", fontsize=8, weight="bold", va="top")

        ax_b = fig.add_axes((0.40, 0.37, 0.57, 0.135))
        hbars(ax_b, ["commitments that name\nthe generating circuit", "out-of-library spectra\nwith a commitment"],
              [fs["S3"]["resolved_correct"], fs["S3"]["out_of_library_false_certainty"]], ENGINE)
        ax_b.set_xlabel("S3 (%)")
        letter(fig, ax_b, "b", x=0.015)

        ax_c = fig.add_axes((0.14, 0.07, 0.83, 0.2))
        labels_c = ["circuit returned", "exact circuit", "time-constant class"]
        keys = ["answered", "exact", "class"]
        bars(ax_c, labels_c, [e1["engine"][k] for k in keys], ENGINE, -0.19, label="EIS-Infer")
        bars(ax_c, labels_c, [e1["autoeis"][k] for k in keys], OTHER, 0.19, label="AutoEIS")
        ax_c.set_xticks(range(3), labels_c)
        ax_c.set_ylim(0, 125)
        ax_c.set_yticks([0, 25, 50, 75, 100])
        ax_c.set_ylabel("E1 spectra (%, n = 80)")
        ax_c.legend(loc="upper center", ncol=2)
        letter(fig, ax_c, "c")
        jes_save(fig, "figure2")

STATE_SHORT = {"parameters_not_identifiable": "PNI", "topology_dependent": "TD", "ambiguous_selection": "sel",
               "stable_selection": "sel", "no_consensus": "sel", "predictively_equivalent": "PE",
               "data_invalid": "DI", "library_insufficient": "LI"}


def figure3_test7() -> None:
    order = ["N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9", "N1_1", "N1_2"]
    frozen = [dict(population=r["population"], key=r["replicate"], top1=r["top1_class"], top5=r["top5_class"],
                   state=r["state"]) for r in TEST7["rows"]]
    built = {r["population"]: r["constructed"] for r in TEST7["rows"]}
    truth = {r["id"]: r["population"] for r in TEST7_TRUTH}
    calibrated = [dict(population=truth[r["id"]], key=r["id"], top1=r["chain_rule"]["class"],
                       top5=r["chain_rule"]["top5"], state=r["chain_rule"]["state"])
                  for r in WINDOW["rows"] if r["arm"] == "lab-calibrated"]
    chain = 100 * WINDOW["chain_floor"]
    panels = [(frozen, "a", "pre-specified test, default declared accuracy (0.3 %)"),
              (calibrated, "b", f"post hoc: chain corrected, largest chain floor ({chain:.1f} %)")]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(12.0)
        for index, (rows, label, title) in enumerate(panels):
            ax = fig.add_axes((0.17, 0.68 - 0.37 * index, 0.81, 0.265))
            for x, network in enumerate(order):
                members = sorted((r for r in rows if r["population"] == network), key=lambda r: r["key"])
                for y, row in enumerate(members):
                    ax.scatter(x, y, s=46, marker="s", facecolor=ENGINE if row["top1"] else "white",
                               edgecolor=ENGINE if row["top5"] else base.GREY, linewidth=0.9)
                    ax.text(x, y - 0.42, STATE_SHORT.get(row["state"], row["state"][:3]), ha="center",
                            va="center", fontsize=7, color=base.INK)
            ax.axvline(4.5, color=base.GREY, lw=0.6, ls=":")
            ticks = order if index else [""] * len(order)
            ax.set_xticks(range(len(order)), ticks, rotation=90 if index else 0)
            ax.set_yticks(range(3), ["sweep 1", "sweep 2", "sweep 3"])
            ax.set_ylim(-0.75, 2.5)
            ax.set_xlim(-0.6, len(order) - 0.4)
            ax.text(2.0, 2.35, "gated", ha="center", fontsize=7)
            ax.text(7.5, 2.35, "secondary", ha="center", fontsize=7)
            ax.set_title(title, fontsize=7, loc="left")
            letter(fig, ax, label)
        key = fig.add_axes((0.0, 0.0, 1.0, 0.205))
        key.axis("off")
        key.set_xlim(0, 10)
        key.set_ylim(0, 1)
        for x, face, edge, text in ((0.3, ENGINE, ENGINE, "built class selected"),
                                    (3.5, "white", ENGINE, "among the five best"),
                                    (6.7, "white", base.GREY, "neither")):
            key.scatter(x, 0.9, s=30, marker="s", facecolor=face, edgecolor=edge, linewidth=0.9, clip_on=False)
            key.text(x + 0.25, 0.9, text, fontsize=7, va="center")
        circuits = {}
        for n in order:
            circuits.setdefault(built[n], []).append(n)
        lines = [f"{c}: {', '.join(ns)}" for c, ns in circuits.items()]
        legend_lines = ["built circuits: " + " · ".join(lines[:2]), " · ".join(lines[2:]),
                        "sel commitment · PNI a parameter not determined",
                        "PE competitors predict equally · TD competitors differ in which",
                        "parameters are determined"]
        for y, text in zip((0.73, 0.59, 0.41, 0.27, 0.13), legend_lines):
            key.text(0.15, y, text, fontsize=7, va="center")
        jes_save(fig, "figure3")


FIXTURE = json.loads((ROOT / "paper/evidence/calibration/fixture.json").read_text(encoding="utf-8"))
LAB_BANK = ROOT / "datasets/banks/dummy-lab-test7"
COMPONENTS = {c["label"]: c for c in json.loads((LAB_BANK / "components.json").read_text(encoding="utf-8"))}
UNITS = {"ohm": 1.0, "kohm": 1e3, "uF": 1e-6, "nF": 1e-9}
CHAIN_EXAMPLE = "N5_S1_14-Pot_Z"
CHAIN_ROW = next(r for r in TEST7["rows"] if r["id"] == CHAIN_EXAMPLE)
STANDARDS = (("N0_con_11.4ohms", "N0.R11.4"), ("N0_con_100.6ohms", "N0.R100.6"), ("N0_con_1000ohms", "N0.R1000"),
             ("N0_con_9.97Kohms", "N0.R9.97K"), ("N0_con_99.7Kohms", "N0.R99.7K"))


def spectrum(path: Path) -> tuple[list[float], list[complex]]:
    rows = list(csv.DictReader(path.open(encoding="utf-8")))
    return [float(r["frequency_hz"]) for r in rows], [complex(float(r["z_re"]), float(r["z_im"])) for r in rows]


def component(label: str) -> float:
    entry = COMPONENTS[label]
    return float(entry["measured"]) * UNITS[entry["measured_unit"]]


def deembed(z: complex, f: float) -> complex:
    """Inverse of equation (3) with the fitted chain (crates/eis-fit/src/fixture.rs)."""
    w = 2 * math.pi * f
    scaled = z / complex(FIXTURE["gain_re"], FIXTURE["gain_im"])
    return 1 / (1 / scaled - 1j * w * FIXTURE["capacitance_f"]) - 1j * w * FIXTURE["inductance_h"]


def selected_impedance(parameters: dict, f: float) -> complex:
    """L0-R0-p(R1,CPE1)-p(R2,CPE2), the circuit selected by default on the example sweep."""
    v = {k: item["value"] for k, item in parameters.items()}
    jw = 1j * 2 * math.pi * f

    def arc(r, q, n):
        return 1 / (1 / r + q * jw ** n)
    return jw * v["L0"] + v["R0"] + arc(v["R1"], v["CPE1.Q"], v["CPE1.n"]) + arc(v["R2"], v["CPE2.Q"], v["CPE2.n"])


def figure4_chain() -> None:
    """The measurement chain in a dummy-cell spectrum, from the sealed test-7 evidence only."""
    row = next(r for r in TEST7["rows"] if r["id"] == CHAIN_EXAMPLE)
    assert row["selected"] == "L0-R0-p(R1,CPE1)-p(R2,CPE2)", row["selected"]
    freq, measured = spectrum(LAB_BANK / "spectra" / f"{CHAIN_EXAMPLE}.csv")
    corrected = [deembed(z, f) for z, f in zip(measured, freq)]
    r1, c1 = component("N5.R1"), component("N5.C1")
    grid = [10 ** (math.log10(min(freq)) + i * (math.log10(max(freq)) - math.log10(min(freq))) / 300)
            for i in range(301)]
    def built(f):
        return 1 / (1 / r1 + 1j * 2 * math.pi * f * c1)

    def deg(z):
        return math.degrees(math.atan2(z.imag, z.real))

    def mag_dev(z, ref):
        return 100 * (abs(z) / abs(ref) - 1)

    def ph_dev(z, ref):
        return deg(z) - deg(ref)

    fitted = [selected_impedance(row["fitted_top1"], f) for f in grid]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(14.0)
        boxes = [(0.17, 0.775, 0.80, 0.175), (0.17, 0.565, 0.80, 0.175), (0.17, 0.285, 0.80, 0.175),
                 (0.17, 0.075, 0.80, 0.175)]
        ax_a, ax_b, ax_c, ax_d = [fig.add_axes(b) for b in boxes]
        for ax, dev in ((ax_a, mag_dev), (ax_b, ph_dev)):
            ax.plot(grid, [dev(z, built(f)) for z, f in zip(fitted, grid)], color=OTHER, lw=0.9, ls="--",
                    label="selected by default,\n" + CHAIN_ROW["selected"])
            ax.scatter(freq, [dev(z, built(f)) for z, f in zip(measured, freq)], s=8, facecolor="white",
                       edgecolor=base.INK, linewidth=0.6, label="measured", zorder=3)
            ax.scatter(freq, [dev(z, built(f)) for z, f in zip(corrected, freq)], s=6, color=ENGINE,
                       label="corrected for the chain", zorder=4)
        ax_a.set_ylabel("|Z|/|Z$_{\\mathrm{built}}$| − 1 (%)")
        ax_a.set_ylim(-75, 50)
        ax_a.set_yticks([-60, -30, 0, 30])
        ax_a.legend(loc="lower left", fontsize=7, handlelength=1.6, borderaxespad=0.2)
        ax_b.set_ylabel("phase − phase$_{\\mathrm{built}}$ (°)")
        letter(fig, ax_a, "a")
        letter(fig, ax_b, "b")
        colors = (base.PURPLE, OTHER, base.GREEN, ENGINE, base.INK)
        markers = ("o", "s", "^", "v", "D")
        for (stem, label), color, marker in zip(STANDARDS, colors, markers):
            f_std, z_std = spectrum(LAB_BANK / "chain" / f"{stem}_S1_14-Pot_Z.csv")
            value = component(label)
            name = f"{value / 1e3:g} kΩ" if value >= 1e3 else f"{value:g} Ω"
            ax_c.scatter(f_std, [100 * (abs(z) / value - 1) for z in z_std], s=6, marker=marker, color=color,
                         label=name, linewidth=0)
            ax_d.scatter(f_std, [deg(z) for z in z_std], s=6, marker=marker, color=color, linewidth=0)
        ax_c.set_ylabel("|Z|/R − 1 (%)")
        ax_c.set_ylim(-14, 6)
        ax_c.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), ncol=5, fontsize=7, handletextpad=0.1,
                    columnspacing=0.6, borderaxespad=0.1)
        ax_d.set_ylabel("phase (°)")
        for ax in (ax_a, ax_b, ax_c, ax_d):
            ax.set_xscale("log")
            ax.set_xlim(0.07, 1.4e5)
            ax.axhline(0, color=base.GREY, lw=0.5, zorder=1)
        for ax in (ax_a, ax_c):
            ax.set_xticklabels([])
        for ax in (ax_b, ax_d):
            ax.set_xlabel("frequency (Hz)")
        letter(fig, ax_c, "c")
        letter(fig, ax_d, "d")
        jes_save(fig, "figure4")


def figure6_reserved() -> None:
    shift = SUMMARY["reserved"]["measured"]["shift"]
    strata = json.loads((ROOT / "paper/evidence/reserved-e3/stratified.json").read_text(encoding="utf-8"))["endpoints"]
    names = [("R1_coverage", "coverage"), ("R2_selection_state", "commitments"),
             ("R3_kk_fail", "Kramers–Kronig\nfailures"), ("R3_data_invalid", "rejected\nmeasurements")]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(5.0)
        ax = fig.add_axes((0.30, 0.20, 0.65, 0.72))
        for y, (key, label) in enumerate(reversed(names)):
            node = shift[key]
            d, (lo, hi) = 100 * node["difference"], (100 * node["ci95"][0], 100 * node["ci95"][1])
            boot = strata[key]["dataset_bootstrap"]["ci95"]
            ax.plot([100 * boot[0], 100 * boot[1]], [y, y], color="#9ecae1", lw=4.0, solid_capstyle="butt", zorder=1)
            ax.errorbar(d, y, xerr=[[d - lo], [hi - d]], fmt="o", color=ENGINE, ms=3.5, elinewidth=0.8, capsize=2,
                        zorder=2)
        ax.axvline(0, color=base.GREY, lw=0.6)
        for edge in (-10, 10):
            ax.axvline(edge, color=base.GREY, lw=0.6, ls="--")
        ax.set_yticks(range(len(names)), [label for _, label in reversed(names)])
        ax.set_xlim(-12, 12)
        ax.set_xlabel("reserved minus control (percentage points)")
        jes_save(fig, "figure6")


TEST8P = json.loads((ROOT / "paper/evidence/test-8-public/result.json").read_text(encoding="utf-8"))
# (arm, selector of rows, label, colour, marker)
ARM_STYLE = (
    ("lab-calibrated", None, "lab N1–N9, chain corrected", base.BLUE, "o"),
    ("lab-earlier", "RC", "lab L1–L3, RC", base.GREEN, "s"),
    ("lab-earlier", "LC", "lab L4–L5, LC tank", base.YELLOW, "D"),
    ("public-randles", None, "public R0-p(R1,C1) cells", base.ORANGE, "^"),
    ("public-beaunier", None, "public p(C1,R1-p(R2,C2))", base.PURPLE, "v"),
)


def arm_rows(arm: str, selector: str | None) -> list[dict]:
    rows = [r for r in WINDOW["rows"] if r["arm"] == arm]
    if selector == "LC":
        return [r for r in rows if "L" in r["built"]]
    if selector == "RC":
        return [r for r in rows if "L" not in r["built"]]
    return rows


def figure5_accuracy() -> None:
    levels = WINDOW["levels"]
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(16.8)
        ax_a = fig.add_axes((0.14, 0.738, 0.83, 0.233))
        for arm, selector, label, color, marker in ARM_STYLE:
            rows = arm_rows(arm, selector)
            ys = [100 * sum(r["levels"][f"{level:.3f}"]["class"] for r in rows) / len(rows) for level in levels]
            ax_a.plot([100 * level for level in levels], ys, marker=marker, ms=3.2, color=color, lw=0.9,
                      label=f"{label} (n = {len(rows)})")
        ax_a.axvline(100 * WINDOW["chain_floor"], color=base.GREY, lw=0.6, ls="--")
        ax_a.set_xscale("log")
        ax_a.set_xticks([0.3, 1, 3, 10, 30], ["0.3", "1", "3", "10", "30"])
        ax_a.set_ylim(-3, 105)
        ax_a.set_xlabel("declared accuracy (% of |Z|)")
        ax_a.set_ylabel("built class selected (%)")
        ax_a.legend(loc="upper center", bbox_to_anchor=(0.45, -0.2), ncol=1, fontsize=7, frameon=False,
                    columnspacing=0.8, handlelength=1.6)
        letter(fig, ax_a, "a")

        ax_b = fig.add_axes((0.14, 0.271, 0.83, 0.252))
        for arm, selector, label, color, marker in ARM_STYLE:
            xs, ys, hollow = [], [], []
            for r in arm_rows(arm, selector):
                fits = [v["built_rmse"] for v in r["levels"].values() if v["built_rmse"] is not None]
                if r.get("linkk_rms") and fits:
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
        letter(fig, ax_b, "b")

        ax_c = fig.add_axes((0.40, 0.048, 0.57, 0.143))
        groups = (("R0-p(R1,C1) cell", lambda r: r["source"] == "P1"),
                  ("RC networks", lambda r: r["source"] == "P3" and r["group"] == "A"),
                  ("ferri/ferrocyanide", lambda r: r["group"] == "D"))
        counts = []
        for y, (label, keep) in enumerate(groups):
            rows = [r for r in TEST8P["rows"] if keep(r)]
            hit = [(r["rule"]["warburg"] if r["group"] == "D" else r["rule"]["class"]) for r in rows]
            xs = [100 * r["rule_level"] for r in rows]
            jitter = [y + 0.25 * (((i * 0.618) % 1) - 0.5) for i in range(len(rows))]
            ax_c.scatter(xs, jitter, s=8, marker="o", facecolor=[ENGINE if h else "white" for h in hit],
                         edgecolor=ENGINE if label != "ferri/ferrocyanide" else OTHER, linewidth=0.6)
            counts.append(f"{label}\n{sum(hit)}/{len(rows)}")
        ax_c.set_yticks(range(len(groups)), counts)
        ax_c.invert_yaxis()
        ax_c.set_xscale("log")
        ax_c.set_xlim(0.7, 100)
        ax_c.set_xticks([1, 3, 10, 30], ["1", "3", "10", "30"])
        ax_c.set_xlabel("accuracy declared by the rule (% of |Z|)")
        letter(fig, ax_c, "c", x=0.015)
        jes_save(fig, "figure5")

def figure1_steps() -> None:
    """(a) The workflow from a spectrum to a report, with every decision and the reason each exit gives;
    (b) the report of one laboratory sweep (test-7 evidence).

    Decisions are drawn as hexagons in the order the report checks them (Table S3): the first exit that
    holds is the reason to abstain. Panel a is drawn in centimetres, one axis unit per centimetre."""
    from matplotlib.patches import FancyBboxPatch, Polygon
    row = next(r for r in TEST7["rows"] if r["id"] == CHAIN_EXAMPLE)
    undetermined = [k for k, v in row["fitted_top1"].items() if not v["identifiable"]]
    width, top_cm, bottom_cm = 8.2, 14.6, 3.9
    height = top_cm + bottom_cm
    fs = fs_small = 7.0
    main_l, main_r, exit_l, exit_r = 0.4, 4.75, 5.1, 8.15
    mid = (main_l + main_r) / 2
    exit_mid = (exit_l + exit_r) / 2
    arrow = dict(arrowstyle="-|>", lw=0.6, color=base.GREY, mutation_scale=6, shrinkA=0, shrinkB=0)
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(height)
        ax = fig.add_axes((0, bottom_cm / height, 1, top_cm / height))
        # A margin of about 1.5 mm on both sides keeps the loop line and the exit boxes off the trim edge.
        ax.set_xlim(-0.15, width + 0.1)
        ax.set_ylim(0, top_cm)
        ax.axis("off")

        def box(x0, x1, yc, h, lines, color, dashed=False, fill="white"):
            ax.add_patch(FancyBboxPatch((x0, yc - h / 2), x1 - x0, h, boxstyle="round,pad=0,rounding_size=0.08",
                                        linewidth=0.7, edgecolor=color, facecolor=fill,
                                        linestyle=(0, (2.5, 1.5)) if dashed else "-"))
            for i, (text, weight) in enumerate(lines):
                y = yc + (len(lines) - 1) * 0.145 - i * 0.29
                ax.text((x0 + x1) / 2, y, text, fontsize=fs if weight == "bold" else fs_small,
                        weight=weight, ha="center", va="center", color=base.INK)

        def hexagon(yc, text, h=0.5, tip=0.22):
            ax.add_patch(Polygon([(main_l, yc), (main_l + tip, yc + h / 2), (main_r - tip, yc + h / 2), (main_r, yc),
                                  (main_r - tip, yc - h / 2), (main_l + tip, yc - h / 2)],
                                 closed=True, linewidth=0.7, edgecolor=base.PURPLE, facecolor="#f7eef3"))
            ax.text(mid, yc, text, fontsize=fs, ha="center", va="center", color=base.INK)

        def down(x, y0, y1, label=None):
            ax.annotate("", xy=(x, y1), xytext=(x, y0), arrowprops=arrow)
            if label:
                ax.text(x + 0.08, (y0 + y1) / 2, label, fontsize=fs_small, va="center", color=base.GREY)

        def right(y, label, x0=main_r, x1=exit_l):
            ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=arrow)
            ax.text((x0 + x1) / 2, y + 0.06, label, fontsize=fs_small, ha="center", va="bottom", color=base.GREY)

        def leave(yc, text, h=0.62, dashed=False, note=None):
            box(exit_l, exit_r, yc, h, [(line, "normal") for line in text.split("\n")], base.VERMILION, dashed)
            if note:
                ax.text(exit_r + 0.02, yc + h / 2, note, fontsize=fs, weight="bold", ha="right", va="top",
                        color=base.VERMILION)

        hh = 0.5
        y = top_cm - 0.25
        ax.text(main_l, y, "spectrum", fontsize=fs_small, va="center", color=base.GREY)
        ax.text(exit_mid, y, "reason to abstain", fontsize=fs, weight="bold", ha="center", va="center",
                color=base.VERMILION)
        d1 = y - 0.7
        down(mid, y - 0.1, d1 + hh / 2)
        hexagon(d1, "Standards on the same chain?")
        b1 = d1 - 0.85
        down(mid, d1 - hh / 2, b1 + 0.2, "yes")
        box(main_l + 0.3, main_r, b1, 0.4, [("Correct the chain: L, C, g (eq. 3)", "bold")], base.GREEN)
        b2 = b1 - 0.8
        down(mid, b1 - 0.2, b2 + 0.2)
        box(main_l + 0.3, main_r, b2, 0.4, [(r"Lin-KK test: noise floor $\varepsilon_{\mathrm{KK}}$", "bold")], base.DEFAULT)
        ax.plot([main_l, 0.15, 0.15], [d1, d1, b2], lw=0.6, color=base.GREY)
        ax.annotate("", xy=(main_l + 0.3, b2), xytext=(0.15, b2), arrowprops=arrow)
        ax.text(0.2, (d1 + b2) / 2 + 0.2, "no", fontsize=fs_small, color=base.GREY, rotation=90, va="center")
        d2 = b2 - 0.8
        down(mid, b2 - 0.2, d2 + hh / 2)
        hexagon(d2, "Consistent (Lin-KK), no drift?")
        right(d2, "no")
        leave(d2, "inconsistent or drifting\n(flag; analysis goes on)", dashed=True)
        b3 = d2 - 0.95
        down(mid, d2 - hh / 2, b3 + 0.32, "yes")
        box(main_l, exit_r, b3, 0.64, [("Declare the accuracy $a$ (Table 1)", "bold"),
                                        (r"chain floor, or max(1 %, 3$\varepsilon_{\mathrm{KK}}$), or 0.3 % by default", "normal")],
            base.DEFAULT)
        b4 = b3 - 0.95
        down(mid, b3 - 0.32, b4 + 0.32)
        box(main_l, exit_r, b4, 0.64, [("Propose, fit (eq. 1) and certify candidates", "bold"),
                                        ("library, relaxation times, enumeration, one-element changes", "normal")],
            base.DEFAULT)
        d3 = b4 - 0.9
        down(mid, b4 - 0.32, d3 + hh / 2)
        hexagon(d3, "A certified candidate fits?")
        right(d3, "no")
        leave(d3, "no circuit of the\nlibrary fits")
        d4 = d3 - 0.88
        down(mid, d3 - hh / 2, d4 + hh / 2, "yes")
        hexagon(d4, "Declared accuracy $a$ ≥ 1 %?")
        right(d4, "yes")
        box(exit_l, exit_r, d4, 0.62, [("simplest converged", "normal"), ("circuit within $a$", "normal")], base.BLUE)
        b5 = d4 - 0.95
        down(mid, d4 - hh / 2, b5 + 0.32, "no")
        box(main_l, main_r, b5, 0.64, [("lowest AICc (eqs. 2, 4), then", "normal"),
                                        ("its simplest sub-circuit within $a$", "normal")], base.BLUE)
        b6 = b5 - 0.95
        down(mid, b5 - 0.32, b6 + 0.32)
        down(exit_mid, d4 - 0.31, b6 + 0.32)
        box(main_l, exit_r, b6, 0.64, [("Selected circuit and its competitors", "bold"),
                                        ("certified circuits of other topologies within 4 AICc units", "normal")],
            base.DEFAULT)
        checks = (("Predictions differ > 20 %?", "yes", "competitors predict\ndifferently", None),
                  ("Every parameter determined?", "no", "a parameter is not\ndetermined (panel b)", None),
                  ("Competitors all determined?", "no", "determinacy depends\non the circuit", None),
                  ("No competitor left?", "no", "competitors predict\nequally well", None),
                  ("Residuals uncorrelated?", "no", "correlated residuals", None))
        previous = b6 - 0.32
        yc = b6 - 0.32
        for i, (question, exit_label, reason, note) in enumerate(checks):
            yc = previous - 0.62
            down(mid, previous, yc + hh / 2, None if i == 0 else ("no" if checks[i - 1][1] == "yes" else "yes"))
            hexagon(yc, question)
            right(yc, exit_label)
            leave(yc, reason, h=0.62 if "\n" in reason else 0.3, note=note)
            previous = yc - hh / 2
        b7 = previous - 0.5
        down(mid, previous, b7 + 0.2, "yes")
        box(main_l, main_r, b7, 0.4, [("Commit to the selected circuit", "bold")], base.GREEN, fill="#e8f5f0")
        fig.text(0.008, 0.995, "a", fontsize=8, weight="bold", va="top")

        panel = fig.add_axes((0, 0, 1, (bottom_cm - 0.15) / height))
        panel.set_xlim(0, width)
        panel.set_ylim(0, bottom_cm - 0.15)
        panel.axis("off")
        panel.add_patch(FancyBboxPatch((main_l, 0.08), exit_r - main_l, bottom_cm - 0.38, boxstyle="round,pad=0,rounding_size=0.1",
                                       linewidth=0.8, edgecolor=base.VERMILION, facecolor="white", clip_on=False))
        def core(c: str) -> str:
            parts = [part for part in c.split("-") if not part.startswith("L")]
            return "-".join(parts[1:] if parts and parts[0].startswith("R") and len(parts) > 1 else parts)
        built = row["constructed"]
        rows = [("", f"Report: 10 ms parallel RC dummy cell, built {built}, sweep 1", "bold")]
        for i, c in enumerate(row["top5"]):
            tag = "  (selected)" if c == row["selected"] else "  (built class)" if core(c) == core(built) else ""
            rows.append(("five best" if i == 0 else "", f"{i + 1}  {c}{tag}", "normal"))
        rows += [("outcome", "abstains: a parameter of the selected circuit", "normal"),
                 ("", "is not determined (" + ", ".join(k.replace(".", " ") for k in undetermined) + ")", "normal")]
        step = (bottom_cm - 0.75) / len(rows)
        for i, (label, text, weight) in enumerate(rows):
            yy = bottom_cm - 0.55 - i * step
            if weight == "bold":
                panel.text(main_l + 0.2, yy, text, fontsize=7, weight=weight, va="center")
                continue
            panel.text(main_l + 0.2, yy, label, fontsize=7, va="center", color=base.GREY)
            panel.text(main_l + 1.55, yy, text, fontsize=7, va="center")
        fig.text(0.008, (bottom_cm - 0.15) / height, "b", fontsize=8, weight="bold", va="bottom")
        jes_save(fig, "figure1")


SPECTRA_S1 = json.loads((ROOT / "paper/evidence/figure-s1/curves.json").read_text(encoding="utf-8"))


def figure_s1_spectra() -> None:
    """Nyquist plots of two measured spectra, each with two competing fits
    (`scripts/paper/figure_s1_data.py`); one format only, as ECS requires. Each panel: a title line,
    the legend, then the plot."""
    with plt.rc_context(JES_STYLE):
        fig = jes_figure(12.0)
        styles = ((ENGINE, "-"), (OTHER, "--"))
        for row, case in enumerate(SPECTRA_S1["cases"]):
            bottom = 0.575 - 0.49 * row
            nyq = fig.add_axes((0.15, bottom, 0.80, 0.22))
            measured = sorted(case["measured"])
            scale, unit = (1e3, r"k$\Omega$") if max(p[1] for p in measured) > 5e3 else (1.0, r"$\Omega$")
            handles = [nyq.plot([p[1] / scale for p in measured], [-p[2] / scale for p in measured], "o", ms=2.0,
                                mfc="white", mec=base.INK, mew=0.5, label="measured")[0]]
            for curve, (color, dash) in zip(case["curves"], styles):
                points = sorted(curve["points"])
                handles.append(nyq.plot([p[1] / scale for p in points], [-p[2] / scale for p in points], dash,
                                        color=color, lw=0.9,
                                        label=f"{curve['circuit']}, relative RMS error "
                                              f"{100 * curve['relative_rmse']:.1f} %")[0])
            # ECS style for EIS plots: a Nyquist plot marks some frequencies.
            # Each label sits inside the arc, away from the curve (equal axes: one unit both ways).
            xs = [p[1] / scale for p in measured]
            ys = [-p[2] / scale for p in measured]
            centre = ((min(xs) + max(xs)) / 2, 0.3 * max(ys))
            for point in decade_points(measured):
                x, y = point[1] / scale, -point[2] / scale
                dx, dy = centre[0] - x, centre[1] - y
                norm = math.hypot(dx, dy) or 1.0
                ux, uy = dx / norm, dy / norm
                nyq.plot(x, y, "o", ms=2.6, color=base.INK, zorder=5)
                nyq.annotate(frequency_label(point[0]), (x, y), xytext=(9 * ux, 9 * uy),
                             textcoords="offset points", fontsize=7, color=base.INK,
                             ha="left" if ux > 0.3 else "right" if ux < -0.3 else "center",
                             va="bottom" if uy > 0.3 else "top" if uy < -0.3 else "center")
            nyq.set_xlabel(f"$Z'$ ({unit})")
            nyq.set_ylabel(f"$-Z''$ ({unit})")
            nyq.set_aspect("equal", adjustable="datalim")
            top = bottom + 0.22
            truth = "reference model" if "ferri" in case["label"] else "built"
            fig.text(0.015, top + 0.135, f"{case['label']};\n{truth} {case['built']}", fontsize=7, weight="bold",
                     ha="left", va="bottom", linespacing=1.3)
            fig.legend(handles=handles, fontsize=7, frameon=False, loc="lower left", bbox_to_anchor=(0.03, top + 0.03),
                       ncol=1, borderaxespad=0.0, handlelength=1.8, labelspacing=0.25)
            letter(fig, nyq, ("a", "b")[row])
        jes_save(fig, "figureS1")


def decade_points(measured: list, most: int = 4) -> list:
    """The measured points nearest each decade of frequency, at most ``most`` of them, spread evenly."""
    frequencies = [p[0] for p in measured if p[0] > 0]
    low, high = math.ceil(math.log10(min(frequencies))), math.floor(math.log10(max(frequencies)))
    decades = list(range(low, high + 1))
    step = max(1, math.ceil(len(decades) / most))
    chosen = []
    for decade in decades[::step]:
        nearest = min(measured, key=lambda p: abs(math.log10(p[0]) - decade) if p[0] > 0 else math.inf)
        if abs(math.log10(nearest[0]) - decade) < 0.15 and nearest not in chosen:
            chosen.append(nearest)
    return chosen


def frequency_label(frequency: float) -> str:
    exponent = round(math.log10(frequency))
    return {0: "1 Hz", 1: "10 Hz", 2: "100 Hz", 3: "1 kHz", 4: "10 kHz", 5: "100 kHz",
            6: "1 MHz", -1: "0.1 Hz", -2: "10 mHz", -3: "1 mHz"}.get(exponent, f"$10^{{{exponent}}}$ Hz")


def main() -> int:
    figure1_steps()
    figure2_accuracy()
    figure3_test7()
    figure4_chain()
    figure5_accuracy()
    figure6_reserved()
    figure_s1_spectra()
    print("wrote figure1 to figure6 and figureS1 in paper/figures/jes/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
