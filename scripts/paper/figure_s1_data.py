#!/usr/bin/env python3
"""Data of Figure S1: two measured spectra and two competing fits of each.

Reads the stored run reports and writes, for each case, the measured spectrum
and the fitted impedance of two circuits at the measured frequencies
(observed minus the stored residual; the engine stores observed minus model).

    python3 scripts/paper/figure_s1_data.py --out paper/evidence/figure-s1/curves.json
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HOME = Path.home() / "eis-dev-work"
CASES = (
    {"id": "N7_S2_14-Pot_Z", "label": "dummy cell N7, sweep 2 (test 7)",
     "built": "R0-p(R1,C1)-p(R2,C2)",
     "report": HOME / "test7-open/N7_S2_14-Pot_Z/seed-42/final_report.json",
     "spectrum": ROOT / "datasets/banks/dummy-lab-test7/spectra/N7_S2_14-Pot_Z.csv",
     "circuits": ["R0-p(R1,CPE1)-p(R2,C2)", "R0-p(CPE1,R1-p(R2,CPE2))"]},
    {"id": "p3-ferri-ferrocyanide-10mm", "label": "ferri/ferrocyanide cell, 10 mM (test 8P)",
     "built": "R0-p(C1,R1-W1)",
     "report": HOME / "test8p/work/rule/p3-ferri-ferrocyanide-10mm/final_report.json",
     "spectrum": ROOT / "datasets/banks/test8-public/spectra/p3-ferri-ferrocyanide-10mm.csv",
     "circuits": ["R0-L0-p(R1,C1)-p(R2,C2)", "R0-p(CPE1,R1-W1)"]},
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    cases = []
    for case in CASES:
        report = json.loads(case["report"].read_text(encoding="utf-8"))
        rows = list(csv.DictReader(case["spectrum"].open(encoding="utf-8")))
        measured = [[float(r["frequency_hz"]), float(r["z_re"]), float(r["z_im"])] for r in rows]
        fits = {fit["circuit"]: fit for fit in report["fits"]}
        curves = []
        for circuit in case["circuits"]:
            fit = fits[circuit]
            points = []
            for point in fit["residuals"]:
                f = point["frequency_hz"]
                z = next((m for m in measured if abs(m[0] - f) <= 1e-6 * f), None)
                if z is not None:
                    points.append([f, z[1] - point["residual_re"], z[2] - point["residual_im"]])
            curves.append({"circuit": circuit, "relative_rmse": fit["relative_rmse"], "points": points})
        cases.append({"id": case["id"], "label": case["label"], "built": case["built"],
                      "selected": report["decision"].get("selected_circuit"),
                      "measured": measured, "curves": curves})
    args.out.write_text(json.dumps({"cases": cases}, indent=0) + "\n", encoding="utf-8")
    print(f"wrote {len(cases)} cases to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
