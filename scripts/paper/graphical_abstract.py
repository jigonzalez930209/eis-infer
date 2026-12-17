#!/usr/bin/env python3
"""Graphical abstract for the submission (`paper/submission/GA_eis_infer.png` and `.tif`).

    python3 scripts/paper/graphical_abstract.py

One message: an automated selection names the built circuit of a dummy cell
only when the impedance accuracy of the measurement is declared, and the rule
that declares it from the noise floor has a cost on diffusion. The bars give
the built class selected on the 33 laboratory sweeps at the default accuracy
(pre-specified test), with the accuracy declared from the chain (post hoc;
the bar spans the floors of the three fixtures, the lighter part being reached
only at the largest), and on the public resistor-capacitor cells of the blind
test; the lines below give the commitments to a wrong class in the test
(none), diffusion on the laboratory ferricyanide spectra (the pre-specified
test, and the post hoc glassy-carbon subset, labelled as such) and the cost of
the noise-floor rule on the noisy public ferri/ferrocyanide cells. Values come
from the registry of the manuscript (test 9) and from `paper/evidence/test-7/results.json`,
`paper/evidence/accuracy-window/summary.json`,
`paper/evidence/calibration/fixture-floor.json`,
`paper/evidence/test-8-public/result.json` and
`paper/evidence/engine/summary.json`. The image is drawn 9 cm wide with text
of at least 10 pt, legible when printed 5 cm wide. No logo or reference
appears.
"""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from PIL import Image  # noqa: E402

import sys  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import registry_tokens  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "paper" / "evidence"
OUT = ROOT / "paper" / "submission" / "GA_eis_infer"
BLUE, VERMILION, INK, GREY, LIGHT = "#0072b2", "#d55e00", "#1b1b1b", "#6b6b6b", "#9ecae1"
WIDTH_CM, HEIGHT_CM = 9.0, 9.6
STYLE = {
    "font.family": "sans-serif",
    "font.sans-serif": ["Liberation Sans", "Arial", "Nimbus Sans", "DejaVu Sans"],
    "font.size": 10.5,
    "axes.linewidth": 0.9,
    "savefig.bbox": "standard",
}


def from_top(cm: float) -> float:
    """Figure fraction of a height given in centimetres from the top."""
    return 1 - cm / HEIGHT_CM


def load(path: str) -> dict:
    return json.loads((EVIDENCE / path).read_text(encoding="utf-8"))


def main() -> int:
    test7, window, test8, summary = (load("test-7/results.json"), load("accuracy-window/summary.json"),
                                     load("test-8-public/result.json"), load("engine/summary.json"))
    default = sum(r["top1_class"] for r in test7["rows"])
    wrong = sum(r["false_certainty"] for r in test7["rows"])
    calibrated = [r for r in window["rows"] if r["arm"] == "lab-calibrated"]
    built = sum(r["chain_rule"]["class"] for r in calibrated)
    lowest = min(arm["class"] for arm in load("calibration/fixture-floor.json")["arms"].values())
    blind = test8["rule_runs"]["Q1"]
    warburg = test8["rule_runs"]["Q5"]
    registry = registry_tokens.load()

    def value(token: str) -> str:
        return registry_tokens.render("{{" + token + "}}", registry).replace("-", "\u2212")
    # (label, k, n, colour, hatch): the post hoc reanalysis is hatched so it
    # does not read as a result of the same standing as the two tests.
    bars = (("laboratory cells,\npre-specified test", default, len(test7["rows"]), LIGHT, None),
            ("same cells, post hoc:\naccuracy from the chain", built, len(calibrated), "white", "////"),
            ("blind test, three RC\nnetworks, noise rule", blind["k"], blind["n"], BLUE, None))
    with plt.rc_context(STYLE):
        fig = plt.figure(figsize=(WIDTH_CM / 2.54, HEIGHT_CM / 2.54))
        fig.text(0.05, from_top(0.39), "EIS-Infer: name a circuit only to the\naccuracy the measurement can vouch for",
                 fontsize=12, weight="bold", va="top", color=INK)
        fig.text(0.05, from_top(1.94), "built circuit class selected on dummy cells", fontsize=10.5, color=GREY, va="center")
        ax = fig.add_axes((0.45, from_top(5.76), 0.33, 3.44 / HEIGHT_CM))
        for y, (label, k, n, color, hatch) in enumerate(bars):
            if hatch:
                # Post hoc bar: solid hatch to the floor of the fixture used, light hatch above.
                ax.barh(y, 100 * lowest / n, 0.62, color=color, hatch=hatch, edgecolor=BLUE)
                ax.barh(y, 100 * (k - lowest) / n, 0.62, left=100 * lowest / n, color=color, hatch="..",
                        edgecolor=LIGHT)
                text = f"{lowest}–{k}/{n}"
            else:
                ax.barh(y, 100 * k / n, 0.62, color=color, edgecolor=color)
                text = f"{k}/{n}"
            ax.text(100 * k / n + 3, y, text, va="center", fontsize=10.5, color=INK)
        ax.set_yticks(range(len(bars)), [b[0] for b in bars], fontsize=10)
        ax.tick_params(axis="y", length=0)
        ax.invert_yaxis()
        ax.set_xlim(0, 100)
        ax.set_xticks([])
        for side in ("top", "right", "bottom"):
            ax.spines[side].set_visible(False)
        fig.text(0.05, from_top(6.45), f"pre-specified test: never committed to a\nwrong circuit class ({wrong}/{len(test7['rows'])})",
                 fontsize=10, color=INK, va="center")
        fig.text(0.05, from_top(7.6), f"lab ferricyanide: diffusion in {value('R-T9-CONF-T1')}, test failed;\n"
                 f"post hoc, glassy carbon: $Z_\\mathrm{{diff}} \\propto c^{{{value('R-T9-SLOPE')}}}$ (planar: $c^{{-1}}$)",
                 fontsize=10, color=INK, va="center")
        fig.text(0.05, from_top(8.75), f"cost: noise rule missed diffusion on noisy public\n"
                 f"ferri/ferrocyanide cells (Warburg in {warburg['k']}/{warburg['n']})", fontsize=10, color=VERMILION,
                 va="center")
        fig.savefig(OUT.with_suffix(".png"), dpi=600)
        fig.savefig(OUT.with_suffix(".tif"), dpi=600, format="tiff", pil_kwargs={"compression": "tiff_lzw"})
        plt.close(fig)
    for suffix, fmt in ((".png", "PNG"), (".tif", "TIFF")):
        with Image.open(OUT.with_suffix(suffix)) as image:
            rgb = image.convert("RGB")
        kwargs = {"compression": "tiff_lzw"} if fmt == "TIFF" else {}
        rgb.save(OUT.with_suffix(suffix), format=fmt, dpi=(600, 600), **kwargs)
    print(f"wrote {OUT.with_suffix('.png').relative_to(ROOT)} and .tif")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
