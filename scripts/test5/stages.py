#!/usr/bin/env python3
"""Stage-by-stage reading of sealed test 5 (not an endpoint of `paper/protocols/test-5/PROTOCOL.md`).

For the primary run (seed 42) of every spectrum of the opening, this script
reads what each stage of the released engine reported: quality control,
Lin-KK, the DRT, the candidate pool, the fit of the constructed network (or of
its response-equivalent Voigt form), the ranking and the decision cascade. It
reads the stored reports of the opening only and runs no engine; the gates
P1-P4 are in `summary.json` and are unchanged.

    python3 scripts/test5/stages.py --runs <run directory of the opening>
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))
import reports  # noqa: E402

SUMMARY = ROOT / "paper" / "evidence" / "test-5" / "summary.json"
OUT = ROOT / "paper" / "evidence" / "test-5" / "stages.json"
# The coating ladder and the two-RC Voigt form have the same impedance for every
# parameter set (Foster and Cauer realisations of one network).
EQUIVALENT = {"p(C1,R1-p(R2,C2))": ("R0-p(R1,C1)-p(R2,C2)",)}
BANDS = (("below 1 Hz", 0.0, 1.0), ("1 Hz-1 kHz", 1.0, 1e3), ("above 1 kHz", 1e3, math.inf))


def band_rms(residuals: list[dict]) -> dict[str, float | None]:
    out = {}
    for name, low, high in BANDS:
        values = [point["relative"] for point in residuals if low <= point["frequency_hz"] < high]
        out[name] = math.sqrt(sum(v * v for v in values) / len(values)) if values else None
    return out


def spectrum_stages(report: dict, payload: dict, constructed: str) -> dict:
    quality, lin_kk, drt, decision = report["quality"], report["lin_kk"], report["drt"], report["decision"]
    ranked = [entry for entry in report.get("ranked") or [] if entry.get("discarded") is None]
    fits = {fit["circuit"]: fit for fit in report.get("fits") or []}
    best = min((entry["statistics"]["aicc"] for entry in ranked
                if entry["statistics"].get("aicc") is not None), default=None)
    targets = {reports.canonical(constructed), *(reports.canonical(f) for f in EQUIVALENT.get(constructed, ()))}
    pool = {reports.canonical(circuit) for circuit in fits}
    constructed_fit = None
    for rank, entry in enumerate(ranked, 1):
        if reports.canonical(entry["circuit"]) in targets:
            fit = fits[entry["circuit"]]
            constructed_fit = {
                "circuit": entry["circuit"], "rank": rank, "ranked": len(ranked),
                "delta_aicc": entry["statistics"]["aicc"] - best,
                "relative_rmse": fit["relative_rmse"],
                "relative_rmse_over_lin_kk": fit["relative_rmse"] / lin_kk["relative_rms"],
                "relative_residual_rms_by_band": band_rms(fit.get("residuals") or []),
                "parameters": {p["name"]: p["value"] for p in fit["parameters"]},
            }
            break
    selected = decision.get("selected_circuit")
    model_set = payload.get("model_set_decision") or {}
    return {
        "quality": {"usable_for_fitting": quality["usable_for_fitting"], "estimated_noise": quality["estimated_noise"],
                    "warnings": quality["warnings"]},
        "lin_kk": {"status": lin_kk["status"], "relative_rms": lin_kk["relative_rms"],
                   "high_frequency_residual": lin_kk["high_frequency_residual"],
                   "noise_free": lin_kk.get("noise_free"), "warnings": lin_kk["warnings"]},
        "drt": {"peaks_hz": [peak["frequency_hz"] for peak in drt["peaks"]],
                "series_resistance_ohm": drt["series_resistance_ohm"],
                "polarization_resistance_ohm": drt["polarization_resistance_ohm"],
                "warnings": drt["warnings"]},
        "candidates": {"fitted": len(fits), "ranked": len(ranked),
                       "constructed_or_equivalent_fitted": bool(pool & targets)},
        "constructed_fit": constructed_fit,
        "selection": {"circuit": selected, "relative_rmse": fits.get(selected or "", {}).get("relative_rmse"),
                      "status": decision["status"], "abstain": decision["abstain"]},
        "state": {"state": model_set.get("state"), "reason_codes": model_set.get("reason_codes")},
    }


def span(values: list[float]) -> dict[str, float] | None:
    return {"min": min(values), "max": max(values)} if values else None


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--runs", type=Path, required=True)
    args = parser.parse_args()
    summary = json.loads(SUMMARY.read_text(encoding="utf-8"))
    rows = []
    for record in summary["spectra"]:
        run = args.runs / record["population"] / record["spectrum"] / "seed-42"
        report = json.loads((run / "final_report.json").read_text(encoding="utf-8"))
        payload = json.loads((run / "report.json").read_text(encoding="utf-8"))
        rows.append({"population": record["population"], "spectrum": record["spectrum"],
                     "constructed": record["constructed"],
                     **spectrum_stages(report, payload, record["constructed"])})
    d1 = [row for row in rows if row["population"] == "D1"]
    d1_fit = [row["constructed_fit"] for row in d1 if row["constructed_fit"]]
    d1_clean = [row for row in d1 if row["lin_kk"]["relative_rms"] < 1e-3]
    aggregate = {
        "d1": {
            "n": len(d1),
            "usable": sum(row["quality"]["usable_for_fitting"] for row in d1),
            "lin_kk_pass": sum(row["lin_kk"]["status"] == "pass" for row in d1),
            "noise_free": sum(bool(row["lin_kk"]["noise_free"]) for row in d1),
            "lin_kk_relative_rms": span([row["lin_kk"]["relative_rms"] for row in d1]),
            "drt_main_peak_hz": span([max(row["drt"]["peaks_hz"], key=lambda f: -abs(math.log10(f / 159.15)))
                                      for row in d1 if row["drt"]["peaks_hz"]]),
            "drt_series_resistance_ohm": span([row["drt"]["series_resistance_ohm"] for row in d1]),
            "drt_polarization_resistance_ohm": span([row["drt"]["polarization_resistance_ohm"] for row in d1]),
            "constructed_fitted": sum(row["candidates"]["constructed_or_equivalent_fitted"] for row in d1),
            "constructed_relative_rmse": span([fit["relative_rmse"] for fit in d1_fit]),
            "constructed_relative_rmse_clean": span([row["constructed_fit"]["relative_rmse"] for row in d1_clean
                                                     if row["constructed_fit"]]),
            "lin_kk_relative_rms_clean": span([row["lin_kk"]["relative_rms"] for row in d1_clean]),
            "clean_spectra": len(d1_clean),
            "constructed_over_lin_kk_clean": span([row["constructed_fit"]["relative_rmse_over_lin_kk"]
                                                   for row in d1_clean if row["constructed_fit"]]),
            "constructed_band_rms_clean": {
                name: span([row["constructed_fit"]["relative_residual_rms_by_band"][name] for row in d1_clean
                            if row["constructed_fit"] and row["constructed_fit"]["relative_residual_rms_by_band"][name]])
                for name, _, _ in BANDS},
            "constructed_rank": span([float(fit["rank"]) for fit in d1_fit]),
            "constructed_delta_aicc": span([fit["delta_aicc"] for fit in d1_fit]),
        },
        "d2_high_impedance": {
            "n": sum(row["spectrum"].startswith("hiadac") for row in rows),
            "drt_without_peaks": sum(row["spectrum"].startswith("hiadac") and not row["drt"]["peaks_hz"]
                                     for row in rows),
            "ideal_voigt_or_ladder_fitted": sum(row["spectrum"].startswith("hiadac")
                                                and row["candidates"]["constructed_or_equivalent_fitted"]
                                                for row in rows),
        },
    }
    payload = {
        "note": "Post-hoc stage-by-stage reading of the primary runs (seed 42) of the opening; not an endpoint "
                "of the protocol. Gates P1-P4 are in summary.json and are unchanged. 'clean' is a Lin-KK "
                "relative residual below 1e-3.",
        "equivalent_forms": EQUIVALENT,
        "aggregate": aggregate,
        "spectra": rows,
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(aggregate, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
