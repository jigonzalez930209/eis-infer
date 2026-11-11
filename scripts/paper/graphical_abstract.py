#!/usr/bin/env python3
"""Graphical abstract for the submission (`paper/submission/GA_eis_infer.png`).

    .venv/paper/bin/python scripts/paper/graphical_abstract.py

The journal takes the graphical abstract as a separate image file. The bars are
the counts of `paper/evidence/review/stability_layers.json`: of 100 battery
spectra fitted with 20 seeds, how many keep the same answer in every seed, with
each seed searching its own candidates and with one fixed candidate pool.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
LAYERS = ROOT / "paper" / "evidence" / "review" / "stability_layers.json"
OUT = ROOT / "paper" / "submission" / "GA_eis_infer.png"
BLUE, ORANGE, INK, GREY = "#0072b2", "#d55e00", "#1b1b1b", "#7f7f7f"
ROWS = (("best-ranked circuit", "raw_rank_1"), ("support set\n($\\Delta$AICc $\\leq$ 8)", "support_set"),
        ("five best circuits", "raw_top5_set"))


def main() -> int:
    layers = json.loads(LAYERS.read_text(encoding="utf-8"))
    own = layers["critical_100x20"]["stable"]
    fixed = layers["critical_100x20_fixed_union_pool"]["stable"]
    fig, ax = plt.subplots(figsize=(5.0, 2.9))
    positions = range(len(ROWS))
    ax.barh([y - 0.19 for y in positions], [own[key] for _, key in ROWS], height=0.36, color=ORANGE,
            label="each seed searches its own candidates")
    ax.barh([y + 0.19 for y in positions], [fixed[key] for _, key in ROWS], height=0.36, color=BLUE,
            label="same candidate pool in every seed")
    for y, (_, key) in zip(positions, ROWS):
        ax.text(own[key] + 1.5, y - 0.19, str(own[key]), va="center", fontsize=9, color=INK)
        ax.text(fixed[key] + 1.5, y + 0.19, str(fixed[key]), va="center", fontsize=9, color=INK)
    ax.set_yticks(list(positions), [label for label, _ in ROWS], fontsize=9)
    ax.invert_yaxis()
    ax.set_xlim(0, 112)
    ax.set_xlabel("spectra with the same answer in all 20 seeds (of 100)", fontsize=9)
    ax.tick_params(axis="x", labelsize=8)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.legend(frameon=False, fontsize=8, loc="upper center", bbox_to_anchor=(0.45, -0.22), ncol=1)
    ax.set_title("Automated equivalent-circuit selection:\nthe winner is more stable than the alternatives",
                 fontsize=10, weight="bold", loc="left", pad=10)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT, dpi=600, bbox_inches="tight", metadata={"Software": None})
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
