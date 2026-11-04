#!/usr/bin/env python3
"""Current engine against the candidate engine on the same spectra.

The candidate engine changes seven things (prediction spread normalised by
|Z|; topology-dependence and profile likelihood restricted to the AICc support
set; neighbourhood search from every supported model; two library shapes;
Lin-KK on the full spectrum with a runs test; a proportional-plus-floor error
model). This script reads the stored reports of both engines and compares

* seed stability on the critical 100 x 20 campaign;
* truth recovery and decision states on the synthetic banks;
* decision states on the held-out and external banks;
* coverage, error and states on re-evaluation sets B and C (replays).

Writes ``paper/evidence/engine_comparison.json``. Run with
    EIS_MIRROR=<mirror> python3 scripts/campaigns_v03/engine_comparison.py
"""

from __future__ import annotations

import collections
import csv
import json
import os
import statistics
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(REPO / "scripts"))
from evaluation import reports  # noqa: E402

MIRROR = Path(os.environ["EIS_MIRROR"])
DEV = MIRROR / "paper-evaluation" / "development"
NEXT = MIRROR / "paper-evaluation" / "next"
OUT = REPO / "paper" / "evidence" / "engine_comparison.json"
SYNTHETIC = ("frozen500", "single-dispersion")
HELD_OUT = ("batterydev-all",)
EXTERNAL = ("mustafa-lfp", "buchicchio", "bronze-conservation", "realhyfc-pem", "siox-pdms",
            "cobalt-corrosion", "wisconsin-panasonic")
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}


def load(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def state(report: dict) -> str:
    value = (report.get("model_set_decision") or {}).get("state") or "missing"
    return "resolved" if value in RESOLVED else value


def stability(root: Path) -> dict:
    """Seed stability of the raw top-1, raw Top-5 and AICc support set."""
    counts = collections.Counter()
    spectra = 0
    absent = collections.Counter()
    for folder in sorted(path for path in root.iterdir() if path.is_dir()):
        runs = [load(path) for path in sorted(folder.glob("seed-*/report.json"))]
        runs = [run for run in runs if run and "ranking" in run]
        if len(runs) < 2:
            continue
        spectra += 1
        tops = [run["ranking"]["raw_top5"]["models"] for run in runs]
        top1 = [models[0]["canonical"] for models in tops if models]
        counts["top1"] += len(set(top1)) == 1
        counts["top5"] += len({frozenset(m["canonical"] for m in models) for models in tops}) == 1
        counts["support"] += len({frozenset(m["canonical"] for m in models
                                            if (m.get("delta_aicc") or 0.0) <= 8.0)
                                  for models in tops}) == 1
        modal = collections.Counter(top1).most_common(1)[0][0]
        circuits = {m["circuit"] for models in tops for m in models if m["canonical"] == modal}
        for run, models in zip(runs, tops):
            if models and models[0]["canonical"] != modal:
                generated = {d["circuit"] for d in run["candidate"]["definitions"]}
                absent["modal_not_generated" if not generated & circuits else "modal_generated"] += 1
    return {"spectra": spectra, "same_top1": counts["top1"], "same_raw_top5": counts["top5"],
            "same_support_set": counts["support"], "non_modal_runs": dict(absent)}


def bank_reports(suffix: str, banks: tuple[str, ...]) -> list[tuple[str, str, dict]]:
    rows = []
    for bank in banks:
        for path in sorted((MIRROR / "benchmarks" / bank).glob(f"pipeline*_{suffix}/results/*/report.json")):
            report = load(path)
            if report and "ranking" in report:
                rows.append((bank, path.parent.name, report))
    return rows


def truth_table() -> dict[tuple[str, str], str]:
    table = {}
    for bank in SYNTHETIC:
        path = REPO / "datasets" / "banks" / bank / "truth.csv"
        if not path.exists():
            continue
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if row.get("expression"):
                    table[(bank, row["id"])] = reports.canonical(row["expression"])
    return table


def banks_summary(suffix: str, banks: tuple[str, ...], truth: dict | None = None) -> dict:
    rows = bank_reports(suffix, banks)
    states = collections.Counter(state(report) for _, _, report in rows)
    result = {"runs": len(rows), "states": dict(states.most_common())}
    lin_kk = collections.Counter(((report.get("decision") or {}).get("data_valid") is False)
                                 for _, _, report in rows)
    result["data_invalid"] = lin_kk[True]
    if truth is not None:
        labelled = top1 = top5 = 0
        for bank, identifier, report in rows:
            expected = truth.get((bank, identifier))
            if not expected:
                continue
            labelled += 1
            models = [reports.canonical(m["circuit"]) for m in report["ranking"]["raw_top5"]["models"]]
            top1 += bool(models) and models[0] == expected
            top5 += expected in models
        result.update({"labelled": labelled, "top1_truth": top1, "top5_truth": top5})
    return result


def reevaluation(root: Path) -> dict:
    summary = load(root / "summary.json") or {}
    keys = ("sample", "answered", "coverage", "median_test_rmse", "top5_truth", "labelled", "states")
    return {key: summary.get(key) for key in keys}


def main() -> int:
    truth = truth_table()
    # (label, campaign root, bank-pipeline suffix)
    engines = (("current", DEV, "v03"), ("all_seven", MIRROR / "paper-evaluation" / "next", "next"),
               ("recommended", MIRROR / "paper-evaluation" / "recommended", "recommended"),
               ("full_screen", MIRROR / "paper-evaluation" / "full_screen", "full_screen"))
    result: dict = {"engines": {
        "current": "frozen engine of the paper",
        "all_seven": "all seven changes",
        "recommended": "changes 1, 2, 4, 5 and 7 (no default noise floor, original neighbour search)",
        "full_screen": "recommended plus a separate screening budget (reverted: identical results on every run)",
    }}
    for label, root, suffix in engines:
        result[label] = {
            "stability_100x20": stability(root / ("stability_100x20_full" if label == "current"
                                                  else "stability_100x20")),
            "synthetic_banks": banks_summary(suffix, SYNTHETIC, truth),
            "held_out": banks_summary(suffix, HELD_OUT),
            "external": banks_summary(suffix, EXTERNAL),
            "reevaluation_set_b": reevaluation(root / "v3_1_confirmation_r2_replay"),
            "reevaluation_set_c": reevaluation(root / "v3_1_final_test_replay"),
        }
    for label in ("no_floor", "no_templates", "old_neighbours", "no_profile"):
        result.setdefault("synthetic_ablation", {})[label] = banks_summary(label, SYNTHETIC, truth)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
