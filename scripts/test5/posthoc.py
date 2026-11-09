#!/usr/bin/env python3
"""Post-hoc reading of sealed test 5 (not an endpoint of `paper/protocols/test-5/PROTOCOL.md`).

The protocol's gates P1 and P2 ask for canonical equality with the constructed
topology. This script, written after the opening and labelled as such,
describes *how* the released engine's selections differ from the constructed
networks:

* where the constructed topology (or, for D2, its response-equivalent Voigt
  form `p(R,C)-p(R,C)`) ranks in the stored primary run, with its ΔAICc and
  relative RMSE against the selection;
* which elements of the selection reproduce the constructed elements: for each
  nominal resistance the fitted resistance closest to it, and for each nominal
  capacitance the closest capacitance or near-ideal CPE (n >= 0.98, whose Q is
  then read as a capacitance);
* which elements are left over (wiring and instrument structure).

It reads the stored reports of the opening only and runs no engine.

    python3 scripts/test5/posthoc.py --runs <run directory of the opening>
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))
import reports  # noqa: E402

SUMMARY = ROOT / "paper" / "evidence" / "test-5" / "summary.json"
OUT = ROOT / "paper" / "evidence" / "test-5" / "posthoc.json"
VOIGT_EQUIVALENT = {"p(C1,R1-p(R2,C2))": "R0-p(R1,C1)-p(R2,C2)"}
NEAR_IDEAL_CPE = 0.98


def capacitances(parameters: dict[str, float]) -> dict[str, float]:
    out = {name: value for name, value in parameters.items() if re.fullmatch(r"C\d+", name)}
    for name, value in parameters.items():
        match = re.fullmatch(r"(CPE\d+)\.Q", name)
        if match and parameters.get(f"{match.group(1)}.n", 0.0) >= NEAR_IDEAL_CPE:
            out[match.group(1)] = value
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", type=Path, required=True)
    args = parser.parse_args()
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    banks = {}
    rows = []
    for record in summary["spectra"]:
        population, spectrum = record["population"], record["spectrum"]
        report = json.loads((args.runs / population / spectrum / "seed-42" / "final_report.json")
                            .read_text(encoding="utf-8"))
        bank = record["constructed"]
        if population not in banks:
            slug = {"D1": "dummy-randles-miranda", "D2": "dummy-beaunier-lentka", "D3": "dummy-diode-lentka"}[population]
            banks[population] = json.loads((ROOT / "datasets" / "banks" / slug / "manifest.json")
                                           .read_text(encoding="utf-8"))
        nominal = banks[population].get("nominal", {}).get(spectrum, {})
        ranked = [entry for entry in report.get("ranked") or [] if entry.get("discarded") is None]
        fits = {fit["circuit"]: fit for fit in report.get("fits") or []}
        aicc = {entry["circuit"]: (entry.get("statistics") or {}).get("aicc") for entry in ranked}
        best = min((value for value in aicc.values() if value is not None), default=None)
        targets = {reports.canonical(bank)}
        if bank in VOIGT_EQUIVALENT:
            targets.add(reports.canonical(VOIGT_EQUIVALENT[bank]))
        constructed_rank = None
        for index, entry in enumerate(ranked, 1):
            if reports.canonical(entry["circuit"]) in targets:
                fit = fits.get(entry["circuit"], {})
                constructed_rank = {
                    "circuit": entry["circuit"],
                    "rank": index,
                    "ranked": len(ranked),
                    "delta_aicc": None if aicc[entry["circuit"]] is None or best is None
                    else aicc[entry["circuit"]] - best,
                    "relative_rmse": fit.get("relative_rmse"),
                }
                break
        selected = record["selected"]
        reading = {}
        if selected:
            parameters = {p["name"]: p["value"] for p in fits[selected]["parameters"]}
            resistances = {name: value for name, value in parameters.items() if re.fullmatch(r"R\d+", name)}
            caps = capacitances(parameters)
            used = set()
            for label, value in nominal.items():
                pool = resistances if label.startswith("R") else caps
                candidates = [(abs(math.log(fitted / value)), name) for name, fitted in pool.items()
                              if name not in used and fitted > 0]
                if not candidates:
                    continue
                _, name = min(candidates)
                used.add(name)
                tolerance = 0.05 if label.startswith("R") else 0.20
                error = pool[name] / value - 1.0
                reading[label] = {"fitted_element": name, "nominal": value, "fitted": pool[name],
                                  "relative_error": error, "within_tolerance": abs(error) <= tolerance}
            accounted = set(used) | {f"{name}.n" for name in used if name.startswith("CPE")} | \
                {f"{name}.Q" for name in used if name.startswith("CPE")}
            leftover = {name: value for name, value in parameters.items() if name not in accounted}
        else:
            leftover = {}
        selected_fit = fits.get(selected or "", {})
        rows.append({
            "population": population,
            "spectrum": spectrum,
            "constructed": bank,
            "selected": selected,
            "state": record["state"],
            "selected_relative_rmse": selected_fit.get("relative_rmse"),
            "constructed_in_ranking": constructed_rank,
            "rmse_ratio_constructed_over_selected": (constructed_rank or {}).get("relative_rmse") /
            selected_fit["relative_rmse"] if constructed_rank and selected_fit.get("relative_rmse") else None,
            "nominal_elements_in_selection": reading,
            "other_parameters_of_selection": leftover,
        })
    d1 = [row for row in rows if row["population"] == "D1"]
    d1_all_within = sum(1 for row in d1 if row["nominal_elements_in_selection"]
                        and all(v["within_tolerance"] for v in row["nominal_elements_in_selection"].values())
                        and len(row["nominal_elements_in_selection"]) == 3)
    payload = {
        "note": "Post-hoc reading written after the opening; not an endpoint of the protocol. Gates P1-P4 are in "
                "summary.json and are unchanged.",
        "rules": {"near_ideal_cpe_n": NEAR_IDEAL_CPE, "tolerance": {"R": 0.05, "C": 0.20},
                  "voigt_equivalent": VOIGT_EQUIVALENT},
        "d1_all_three_nominal_elements_within_tolerance": {"k": d1_all_within, "n": len(d1)},
        "spectra": rows,
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: payload[k] for k in ("d1_all_three_nominal_elements_within_tolerance",)}, indent=1))
    for row in rows:
        c = row["constructed_in_ranking"] or {}
        print(row["population"], row["spectrum"][:22], row["selected"], "| rank", c.get("rank"), "dAICc",
              None if c.get("delta_aicc") is None else round(c["delta_aicc"], 1), "| ratio",
              None if row["rmse_ratio_constructed_over_selected"] is None
              else round(row["rmse_ratio_constructed_over_selected"], 1),
              "|", {k: f"{v['fitted_element']} {100*v['relative_error']:+.1f}%" for k, v in
                    row["nominal_elements_in_selection"].items()},
              "| other", {k: f"{v:.3g}" for k, v in row["other_parameters_of_selection"].items()})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
