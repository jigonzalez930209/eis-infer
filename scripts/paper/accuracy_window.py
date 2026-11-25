#!/usr/bin/env python3
"""Declared-accuracy sweep on the dummy-cell banks.

For every spectrum of the laboratory and public dummy-cell banks, the final
engine is run at a grid of declared accuracies (the same value for
``--accuracy-floor`` and ``--instrument-accuracy``, with
``--accuracy-all-candidates``; the lowest level is the default
configuration). For each spectrum the script records the noise floor that
Lin-KK measures before any model is fitted (relative residual, stochastic and
structured error of the error profile) and whether the selected circuit is the
built one at each level. The admissible window of a spectrum is the set of
levels at which the selection matches the built class.

Two declared accuracies fixed before any circuit is fitted are then run: the
noise rule, RULE_FACTOR times the spectrum's own Lin-KK relative residual (at
least RULE_MINIMUM), on every bank; and the chain rule, the largest chain floor
of the standard calibrations in ``paper/evidence/calibration``, on the
calibrated laboratory bank.

    python3 scripts/paper/accuracy_window.py --work <scratch> \
        --out paper/evidence/accuracy-window/summary.json

Runs: full mode, seed 42, no uncertainty analysis.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import physical_set  # noqa: E402

SELECTION_STATES = {"stable_selection", "ambiguous_selection", "no_consensus"}
LEVELS = [0.003, 0.01, 0.02, 0.03, 0.05, 0.07, 0.10, 0.12, 0.15, 0.20, 0.30]
FIXTURE = ROOT / "paper/evidence/calibration/fixture.json"
RAW_LEVELS = [0.003, 0.05, 0.12]
AICC_LEVELS = [0.07, 0.12]
# Per-spectrum declared accuracy from the noise floor: RULE_FACTOR times the
# Lin-KK relative residual, at least RULE_MINIMUM (the all-candidates scope).
RULE_FACTOR = 3.0
RULE_MINIMUM = 0.01
# arm, bank, calibrated, levels; the "-aicc" arm declares the accuracy only in
# the error model of the ranking (no accuracy parsimony)
ARMS = [
    ("lab-calibrated", "dummy-lab-test7", True, LEVELS),
    ("lab-calibrated-aicc", "dummy-lab-test7", True, AICC_LEVELS),
    ("lab-raw", "dummy-lab-test7", False, RAW_LEVELS),
    ("lab-earlier", "dummy-lab-20260505", False, LEVELS),
    ("public-randles", "dummy-randles-miranda", False, LEVELS),
    ("public-beaunier", "dummy-beaunier-lentka", False, LEVELS),
]


def flags(level: float, arm: str) -> list[str]:
    if level == LEVELS[0]:
        return []  # default configuration: 0.3 %, nested rule, no floor
    if arm.endswith("-aicc"):
        return ["--accuracy-floor", repr(level)]
    return ["--accuracy-floor", repr(level), f"--instrument-accuracy={level!r}", "--accuracy-all-candidates"]


def run(binary: Path, spectrum: Path, output: Path, level: float, calibrated: bool, arm: str) -> None:
    """One engine run; two threads per process so the pool does not oversubscribe."""
    if (output / "final_report.json").is_file():
        return
    command = [str(binary), "analyze", "--input", str(spectrum), "--output", str(output),
               "--no-uncertainty", "--seed", "42", "--mode", "full", *flags(level, arm)]
    if calibrated:
        command += ["--calibration", str(FIXTURE)]
    env = {**os.environ, "RAYON_NUM_THREADS": "2"}
    subprocess.run(command, check=True, capture_output=True, text=True, env=env)


def noise(report: dict) -> dict:
    kk = report.get("lin_kk") or {}
    profile = kk.get("error_profile") or {}
    return {
        "linkk_rms": kk.get("relative_rms"),
        "stochastic": profile.get("stochastic"),
        "structured": profile.get("structured"),
        "linkk_status": kk.get("status"),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    jobs, spectra = [], []
    for arm, bank, calibrated, levels in ARMS:
        truth = list(csv.DictReader((ROOT / "datasets/banks" / bank / "truth.csv").open()))
        for record in truth:
            if not record["expression"]:
                continue  # L6: no recorded topology
            source = ROOT / "datasets/banks" / bank / "spectra" / f"{record['id']}.csv"
            spectra.append((arm, record["id"], record["expression"], levels))
            for level in levels:
                jobs.append((source, args.work / arm / f"{level:.3f}" / record["id"], level, calibrated, arm))

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: run(args.binary, *job), jobs))

    def score(folder: Path, built: str) -> dict:
        report = json.loads((folder / "final_report.json").read_text())
        schema = json.loads((folder / "report.json").read_text())
        selected = (report.get("decision") or {}).get("selected_circuit") or ""
        ranked = report.get("ranked") or []
        built_fits = [entry["relative_rmse"] for entry in ranked
                      if entry.get("converged") and entry.get("relative_rmse") is not None
                      and physical_set.matches(entry.get("circuit", ""), built, True, lossy=True)]
        state = ((schema.get("model_set_decision") or {}).get("state")) or ""
        match = bool(physical_set.matches(selected, built, True, lossy=True))
        return {
            "selected": selected,
            "class": match,
            "canonical": bool(physical_set.matches(selected, built, False)),
            "top5": any(physical_set.matches(entry.get("circuit", ""), built, True, lossy=True)
                        for entry in ranked[:5]),
            "state": state,
            "false_certainty": (not match) and state in SELECTION_STATES,
            "noise_free": bool((report.get("lin_kk") or {}).get("noise_free")),
            "built_rmse": min(built_fits) if built_fits else None,
            "noise": noise(report),
        }

    rows = []
    for arm, identifier, built, levels in spectra:
        row = {"arm": arm, "id": identifier, "built": built, "levels": {}}
        for level in levels:
            record = score(args.work / arm / f"{level:.3f}" / identifier, built)
            if level == levels[0]:
                row.update(record.pop("noise"))
            else:
                record.pop("noise")
            row["levels"][f"{level:.3f}"] = record
        matching = [level for level in levels if row["levels"][f"{level:.3f}"]["class"]]
        row["window"] = [min(matching), max(matching)] if matching else None
        rows.append(row)

    # Declared accuracy fixed before any circuit is fitted: from the Lin-KK
    # residual of the spectrum itself (every arm with a default run) and, for
    # the calibrated bank, from the chain floor of the standards.
    chain = max(json.loads(path.read_text())["chain_floor"]
                for path in sorted((ROOT / "paper/evidence/calibration").rglob("fixture.json")))
    rule_jobs = []
    for row in rows:
        arm, bank, calibrated, levels = next(item for item in ARMS if item[0] == row["arm"])
        if levels[0] != LEVELS[0] or row["linkk_rms"] is None:
            continue
        source = ROOT / "datasets/banks" / bank / "spectra" / f"{row['id']}.csv"
        row["noise_rule_level"] = max(RULE_MINIMUM, RULE_FACTOR * row["linkk_rms"])
        rule_jobs.append((source, args.work / arm / "noise-rule" / row["id"], row["noise_rule_level"], calibrated, arm))
        if calibrated:
            rule_jobs.append((source, args.work / arm / "chain-rule" / row["id"], chain, calibrated, arm))
            # ablation: the same declared accuracy in the error model only
            rule_jobs.append((source, args.work / f"{arm}-aicc" / "chain-rule" / row["id"], chain, calibrated,
                              f"{arm}-aicc"))
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: run(args.binary, *job), rule_jobs))
    for row in rows:
        if "noise_rule_level" not in row:
            continue
        row["noise_rule"] = score(args.work / row["arm"] / "noise-rule" / row["id"], row["built"])
        row["noise_rule"].pop("noise")
        if (args.work / row["arm"] / "chain-rule" / row["id"]).is_dir():
            row["chain_rule"] = score(args.work / row["arm"] / "chain-rule" / row["id"], row["built"])
            row["chain_rule"].pop("noise")
            row["chain_rule_aicc"] = score(args.work / f"{row['arm']}-aicc" / "chain-rule" / row["id"], row["built"])
            row["chain_rule_aicc"].pop("noise")

    by_arm = {}
    for arm, _, _, levels in ARMS:
        members = [row for row in rows if row["arm"] == arm]
        by_arm[arm] = {
            "n": len(members),
            "class": {f"{level:.3f}": sum(r["levels"][f"{level:.3f}"]["class"] for r in members) for level in levels},
            "canonical": {f"{level:.3f}": sum(r["levels"][f"{level:.3f}"]["canonical"] for r in members) for level in levels},
            "top5": {f"{level:.3f}": sum(r["levels"][f"{level:.3f}"]["top5"] for r in members) for level in levels},
            "false_certainty": {f"{level:.3f}": sum(r["levels"][f"{level:.3f}"]["false_certainty"] for r in members) for level in levels},
            "noise_free": {f"{level:.3f}": sum(r["levels"][f"{level:.3f}"]["noise_free"] for r in members) for level in levels},
        }
        for rule in ("noise_rule", "chain_rule", "chain_rule_aicc"):
            ruled = [r[rule] for r in members if rule in r]
            if ruled:
                by_arm[arm][rule] = {key: sum(bool(r[key]) for r in ruled)
                                     for key in ("class", "canonical", "top5", "false_certainty", "noise_free")}
                by_arm[arm][rule]["n"] = len(ruled)
    payload = {"levels": LEVELS, "fixture": str(FIXTURE.relative_to(ROOT)), "chain_floor": chain,
               "noise_rule": {"factor": RULE_FACTOR, "minimum": RULE_MINIMUM}, "arms": by_arm, "rows": rows}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    for arm, block in by_arm.items():
        print(arm, block["n"], " ".join(f"{k}:{v}" for k, v in block["class"].items()),
              block.get("noise_rule"), block.get("chain_rule"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
