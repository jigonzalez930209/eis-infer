#!/usr/bin/env python3
"""Graphical abstract for the submission (`paper/submission/GA_eis_infer.png` and `.tif`).

    python3 scripts/paper/graphical_abstract.py

One panel, one message: on the same 80 labelled spectra, how often each tool
names the exact generating topology, and how many wrong circuits the engine
committed to on the 33 laboratory dummy-cell spectra. Values come from
`paper/evidence/frozen-engine/summary.json`. The image is drawn 9 cm wide with
body text at 12.6 pt and the title at 12 pt, so that it stays legible when
printed 5 cm wide. No logo or reference appears.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SUMMARY = ROOT / "paper" / "evidence" / "frozen-engine" / "summary.json"
OUT = ROOT / "paper" / "submission" / "GA_eis_infer"
BLUE, VERMILION, INK, GREY = "#0072b2", "#d55e00", "#1b1b1b", "#6b6b6b"
TITLE = "Automated equivalent-circuit selection\nthat names the circuit\nor says why it cannot"
WIDTH_CM, HEIGHT_CM = 9.0, 8.6
STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "Arial", "Nimbus Sans", "DejaVu Sans"],
    "font.size": 12.6,
    "axes.linewidth": 0.9,
    "savefig.bbox": "standard",
}


def main() -> int:
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    e1 = summary["e1"]["all"]
    q3 = summary["test7"]["gates"]["Q3_false_certainty"]
    rows = (("EIS-Infer", e1["engine"]["exact"], BLUE), ("AutoEIS", e1["autoeis"]["exact"], VERMILION))
    with plt.rc_context(STYLE):
        fig = plt.figure(figsize=(WIDTH_CM / 2.54, HEIGHT_CM / 2.54))
        fig.text(0.05, 0.95, TITLE, fontsize=12, weight="bold", va="top", color=INK)
        ax = fig.add_axes((0.30, 0.30, 0.62, 0.28))
        for y, (name, node, colour) in enumerate(reversed(rows)):
            ax.barh(y, node["numerator"], color=colour, height=0.6)
            ax.text(node["numerator"] + 1.5, y, f"{node['numerator']}/{node['denominator']}", va="center", color=INK)
        ax.set_yticks(range(len(rows)), [name for name, _, _ in reversed(rows)])
        ax.set_xlim(0, 100)
        ax.set_xticks([])
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        fig.text(0.05, 0.62, "Exact topology on the same 80 spectra", color=GREY)
        fig.text(0.05, 0.12, f"Laboratory dummy cells: wrong circuit\ncommitted to in {q3['numerator']} of {q3['denominator']} spectra",
                 color=INK)
        fig.savefig(OUT.with_suffix(".png"), dpi=600, metadata={"Software": None})
        fig.savefig(OUT.with_suffix(".tif"), dpi=600, format="tiff", pil_kwargs={"compression": "tiff_lzw"})
        plt.close(fig)
    print(f"wrote {OUT}.png and .tif")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
