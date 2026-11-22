#!/usr/bin/env python3
"""Collect the frozen-engine evidence into `paper/evidence/frozen-engine/summary.json`.

Every value the rewritten paper reports for the frozen engine (source commit
`1dda2ea`) comes from this file, as `{numerator, denominator}` pairs or plain
values, so `registry_build.py` can point at it. Inputs, all produced with the
frozen engine or with a build whose reports are byte-identical to it:

- `fastsuite.json`: the development suite (PH, S3, M3, U3, ST3);
- `m9_panel_a.json`, `m9_panel_b.json`: the independent-simulator banks
  (impedance.py); with `--m9-runs` the per-spectrum reports are read to
  classify the top-1 misses (ambiguous: truth in the pool within ΔAICc 2);
- `e1_rows.json`: AutoEIS against the engine on the E1 sample;
- `measured_banks.json`: selection states on four measured banks;
- `../test-7/results.json` and `posthoc-relaxed-gates.json`;
- `../reserved-e3/results.json`;
- `corpus.json` (full-corpus pass) when present.

    python3 scripts/paper/frozen_evidence.py [--m9-runs ~/eis-dev-work/m9/runs-1dda2ea ~/eis-dev-work/m9/runs-b-1dda2ea]
"""

from __future__ import annotations

import argparse
import json
import statistics
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FOLDER = ROOT / "paper" / "evidence" / "frozen-engine"
ENGINE = {"source_commit": "1dda2ea",
          "binary_sha256": "d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba"}


def frac(numerator: int, denominator: int) -> dict:
    return {"numerator": int(numerator), "denominator": int(denominator)}


def load(name: str) -> dict:
    return json.loads((FOLDER / name).read_text(encoding="utf-8"))


def fastsuite() -> dict:
    steps = load("fastsuite.json")["steps"]
    ph, s3 = steps["PH"]["candidate"], steps["S3"]
    out = {
        "PH": {"top1_class": frac(ph["top1_class"], ph["n"]), "top1_canonical": frac(ph["top1"], ph["n"]),
               "top5": frac(ph["top5"], ph["n"]), "false_certainty_class": frac(ph["false_certainty_class"], ph["n"]),
               "noise_free": frac(ph["noise_free"], ph["n"])},
        "S3": {"top1": frac(s3["E1"]["candidate_top1_truth"], s3["E1"]["population"]),
               "top5": frac(s3["top5_in_kk"][0], s3["E1"]["population"]),
               "resolved_correct": frac(s3["E3"]["correct"], s3["E3"]["resolved"]),
               "resolved_in_library": frac(s3["E3"]["resolved"], s3["E1"]["population"]),
               "out_of_library_false_certainty": frac(s3["E4"]["resolved"], s3["E4"]["population"]),
               "drift_detected": frac(s3["E5"]["detected"], s3["E5"]["drift"]),
               "false_data_invalid": frac(s3["E5"]["false_data_invalid"], s3["E5"]["kk_consistent"]),
               "noise_free_flagged": frac(s3["E8"]["flagged"], s3["E8"]["exact"]),
               "noise_free_false_flag": frac(s3["E8"]["false_flag"], s3["E8"]["noisy"])},
    }
    for name in ("M3", "U3"):
        step = steps[name]
        out[name] = {"coverage": frac(step["answered"], step["population"]),
                     "resolved": frac(step["resolved"][0], step["population"]),
                     "median_test_relative_rmse": step["median_test_relative_rmse"]}
    out["ST3"] = {"stable": frac(steps["ST3"]["candidate_stable"], steps["ST3"]["population"])}
    return out


def m9(runs: list[Path] | None) -> dict:
    out = {}
    for index, panel in enumerate(("a", "b")):
        data = load(f"m9_panel_{panel}.json")
        overall = data["summary"]["overall"]
        entry = {"top1": frac(overall["top1"]["hits"], overall["top1"]["n"]),
                 "in_pool": frac(overall["in_pool"]["hits"], overall["in_pool"]["n"]),
                 "median_seconds": data["summary"]["seconds_median"]}
        if runs:
            ambiguous, real, foster_cauer = 0, 0, 0
            for row in data["rows"]:
                if row["top1"]:
                    continue
                if row["truth"] == "R0-p(C1,R1-p(R2,C2))" and row["selected"] == "R0-p(R1,C1)-p(R2,C2)":
                    foster_cauer += 1
                    continue
                ranking = json.loads((runs[index] / row["id"] / "report.json").read_text())["ranking"]
                fits = {e["circuit"]: e for e in ranking["entries"]}
                truth, chosen = fits.get(row["truth"]), fits.get(row["selected"])
                if truth and chosen and truth["aicc"] >= chosen["aicc"] - 2:
                    ambiguous += 1
                else:
                    real += 1
            entry.update(misses_foster_cauer=foster_cauer, misses_ambiguous=ambiguous, misses_other=real)
        out[panel] = entry
    return out


def e1() -> dict:
    rows = load("e1_rows.json")
    out = {}
    for label, members in (("all", rows), *((s, [r for r in rows if r["set"] == s]) for s in ("S3", "M9a", "M9b"))):
        n = len(members)
        out[label] = {tool: {"answered": frac(sum(bool(r[tool]) for r in members), n),
                             "exact": frac(sum(r[f"{tool}_exact"] for r in members), n),
                             "class": frac(sum(r[f"{tool}_class"] for r in members), n)}
                      for tool in ("autoeis", "engine")}
    out["autoeis_median_seconds"] = statistics.median(r["autoeis_seconds"] for r in rows)
    return out


def measured_banks() -> dict:
    banks = load("measured_banks.json")["banks"]
    return {bank: frac(entry["resolved"], entry["n"]) for bank, entry in banks.items()}


def test7() -> dict:
    results = json.loads((ROOT / "paper/evidence/test-7/results.json").read_text())
    relaxed = json.loads((ROOT / "paper/evidence/test-7/posthoc-relaxed-gates.json").read_text())
    gates = {name: frac(g["value"]["k"], g["value"]["n"]) | {"pass": g["pass"]} for name, g in results["gates"].items()}
    sec = results["secondary"]
    return {"gates": gates, "verdict": "PASS" if results["passes"] else "FAIL",
            "relaxed_verdict": relaxed["relaxed_verdict"],
            "top1_canonical_gated": frac(sec["top1_canonical_gated"]["k"], sec["top1_canonical_gated"]["n"]),
            "resistors_within_2_percent": frac(sec["resistors_within_2_percent"]["k"], sec["resistors_within_2_percent"]["n"]),
            "capacitors_within_5_percent": frac(sec["capacitors_within_5_percent"]["k"], sec["capacitors_within_5_percent"]["n"])}


def reserved() -> dict:
    results = json.loads((ROOT / "paper/evidence/reserved-e3/results.json").read_text())
    out = {}
    for group in ("measured", "model_generated"):
        entry = results[group]
        out[group] = {"reserved": {k: frac(entry["reserved"][k]["k"], entry["reserved"]["n"])
                                   for k in ("R1_coverage", "R2_selection_state", "R3_kk_fail", "R3_data_invalid")},
                      "control": {k: frac(entry["control"][k]["k"], entry["control"]["n"])
                                  for k in ("R1_coverage", "R2_selection_state", "R3_kk_fail", "R3_data_invalid")},
                      "shift": entry["shift"]}
    out["all_reserved_n"] = results["all_reserved"]["n"]
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--m9-runs", nargs=2, type=Path)
    args = parser.parse_args()
    previous = load("summary.json") if (FOLDER / "summary.json").exists() else {}
    summary = {"engine": ENGINE, "fastsuite": fastsuite(), "e1": e1(), "measured_banks": measured_banks(),
               "test7": test7(), "reserved": reserved()}
    summary["m9"] = m9([p.expanduser() for p in args.m9_runs]) if args.m9_runs else previous.get("m9", m9(None))
    if (FOLDER / "corpus.json").exists():
        summary["corpus"] = load("corpus.json")
    (FOLDER / "summary.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: summary[k] for k in ("m9", "test7")}, indent=1)[:1500])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
