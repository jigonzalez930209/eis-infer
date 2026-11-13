#!/usr/bin/env python3
"""Graphical abstract for the submission (`paper/submission/GA_eis_infer.png` and `.tif`).

    .venv/paper/bin/python scripts/paper/graphical_abstract.py

One panel, one message. The bars are the counts of
`paper/evidence/review/stability_layers.json`: of 100 battery spectra fitted
with 20 seeds, how many keep the same best-ranked circuit, support set and five
best circuits in every seed, when each seed searches its own candidates and
when all seeds share one candidate pool. The image is drawn 9 cm wide with body
text at 12.6 pt and the title at 12 pt, so that it stays legible when printed
5 cm wide (7 pt, the title 6.7 pt).
No logo, software name or reference appears.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.text  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
LAYERS = ROOT / "paper" / "evidence" / "review" / "stability_layers.json"
OUT = ROOT / "paper" / "submission" / "GA_eis_infer"
# Okabe-Ito: the default engine is blue in every figure of the paper.
BLUE, VERMILION, INK, GREY = "#0072b2", "#d55e00", "#1b1b1b", "#6b6b6b"
ROWS = (("best-ranked circuit", "raw_rank_1"), ("support set", "support_set"), ("five best circuits", "raw_top5_set"))
TITLE = "Automated equivalent-circuit selection:\nthe winner is more stable\nthan its alternatives"
WIDTH_CM, HEIGHT_CM = 9.0, 8.6
# 12.6 pt at 9 cm prints at 7 pt when the image is 5 cm wide; the title is 12 pt (6.7 pt at 5 cm).
BODY_PT, TITLE_PT = 12.6, 12.0
MIN_PT = TITLE_PT
STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "Arial", "Nimbus Sans", "DejaVu Sans"],
    "font.size": 12.6,
    "axes.linewidth": 0.9,
    "hatch.linewidth": 1.0,
    "savefig.bbox": "standard",
}


def main() -> int:
    layers = json.loads(LAYERS.read_text(encoding="utf-8"))
    own = layers["critical_100x20"]["stable"]
    shared = layers["critical_100x20_fixed_union_pool"]["stable"]
    spectra = layers["critical_100x20"]["spectra"]
    with plt.rc_context(STYLE):
        fig = plt.figure(figsize=(WIDTH_CM / 2.54, HEIGHT_CM / 2.54))
        fig.text(0.03, 0.975, TITLE, fontsize=TITLE_PT, weight="bold", ha="left", va="top", linespacing=1.12)
        ax = fig.add_axes((0.445, 0.205, 0.52, 0.50))
        height = 0.36
        for row, (label, key) in enumerate(ROWS):
            a, b = own[key], shared[key]
            ax.barh(row - height / 2, a, height, color=BLUE)
            ax.barh(row + height / 2, b, height, color="white", edgecolor=VERMILION, hatch="///", lw=1.2)
            ax.text(a - 2, row - height / 2, f"{a}", ha="right", va="center", fontsize=BODY_PT, color="white",
                    weight="bold")
            ax.text(b + 2, row + height / 2, f"{b}", ha="left", va="center", fontsize=BODY_PT, color=INK)
            ax.text(141, row, f"+{b - a}", ha="right", va="center", fontsize=BODY_PT, weight="bold",
                    color=VERMILION)
        ax.set_yticks(range(len(ROWS)), [label for label, _ in ROWS], fontsize=BODY_PT)
        ax.tick_params(axis="y", length=0, pad=4)
        ax.invert_yaxis()
        ax.set_xlim(0, 143)
        ax.set_xticks([])
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        fig.text(0.03, 0.765, f"same in all 20 seeds, of {spectra} spectra", fontsize=BODY_PT, color=GREY,
                 ha="left", va="top")
        handles = [plt.Rectangle((0, 0), 1, 1, color=BLUE),
                   plt.Rectangle((0, 0), 1, 1, facecolor="white", edgecolor=VERMILION, hatch="///", lw=1.2)]
        fig.legend(handles, ["seed-specific candidates", "shared candidate pool"], loc="lower left",
                   bbox_to_anchor=(0.02, 0.0), ncol=1, frameon=False, fontsize=BODY_PT, handlelength=1.6,
                   borderaxespad=0.3)
        small = [item.get_text() for item in fig.findobj(matplotlib.text.Text)
                 if item.get_text().strip() and item.get_fontsize() < MIN_PT - 1e-6]
        if small:
            raise SystemExit(f"text below {MIN_PT} pt: {small}")
        OUT.parent.mkdir(parents=True, exist_ok=True)
        fig.savefig(OUT.with_suffix(".png"), dpi=600, metadata={"Software": None})
        fig.savefig(OUT.with_suffix(".tif"), dpi=600, format="tiff", pil_kwargs={"compression": "tiff_lzw"})
        plt.close(fig)
    print(f"wrote {OUT.with_suffix('.png').relative_to(ROOT)} and .tif")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
