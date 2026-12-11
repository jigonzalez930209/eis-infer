#!/usr/bin/env python3
"""Calibrated reanalysis of the laboratory cells at the floor of the fixture used.

The calibrated reanalysis of the manuscript de-embeds every test-7 sweep with
the fixture of chain sweep S1 but declares the largest chain floor of the
three fixtures (S2). This script de-embeds the 33 sweeps with each of the
three fixtures in turn and declares, for each, that fixture's own chain floor:
the S1 arm is the reanalysis with the floor of the fixture actually used, and
the S2 and S3 arms show how much the result depends on which chain sweep is
taken as the fixture. Same rule as the reanalysis (the declared accuracy in
the error model and in the accuracy parsimony over all certified candidates),
full mode, seed 42, no uncertainty analysis.

    python3 scripts/paper/calibration_floor.py --binary <eis> --work <scratch> \
        --out paper/evidence/calibration/fixture-floor.json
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

BANK = ROOT / "datasets/banks/dummy-lab-test7"
CALIBRATION = ROOT / "paper/evidence/calibration"
FIXTURES = {"S1": CALIBRATION / "fixture.json", "S2": CALIBRATION / "replicate-S2/fixture.json",
            "S3": CALIBRATION / "replicate-S3/fixture.json"}
SELECTION_STATES = {"stable_selection", "ambiguous_selection", "no_consensus"}


def run(binary: Path, spectrum: Path, output: Path, level: float, fixture: Path) -> None:
    if (output / "final_report.json").is_file():
        return
    command = [str(binary), "analyze", "--input", str(spectrum), "--output", str(output),
               "--no-uncertainty", "--seed", "42", "--mode", "full", "--accuracy-floor", repr(level),
               f"--instrument-accuracy={level!r}", "--accuracy-all-candidates", "--calibration", str(fixture)]
    subprocess.run(command, check=True, capture_output=True, text=True, env={**os.environ, "RAYON_NUM_THREADS": "2"})


def score(folder: Path, built: str) -> dict:
    report = json.loads((folder / "final_report.json").read_text())
    schema = json.loads((folder / "report.json").read_text())
    selected = (report.get("decision") or {}).get("selected_circuit") or ""
    state = ((schema.get("model_set_decision") or {}).get("state")) or ""
    match = bool(physical_set.matches(selected, built, True, lossy=True))
    return {"selected": selected, "state": state, "class": match,
            "false_certainty": (not match) and state in SELECTION_STATES}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    truth = [r for r in csv.DictReader((BANK / "truth.csv").open()) if r["expression"]]
    floors = {name: json.loads(path.read_text())["chain_floor"] for name, path in FIXTURES.items()}
    jobs = [(BANK / "spectra" / f"{r['id']}.csv", args.work / name / r["id"], floors[name], FIXTURES[name])
            for name in FIXTURES for r in truth]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: run(args.binary, *job), jobs))

    arms = {}
    for name in FIXTURES:
        rows = [{"id": r["id"], "built": r["expression"], **score(args.work / name / r["id"], r["expression"])}
                for r in truth]
        arms[name] = {"fixture": str(FIXTURES[name].relative_to(ROOT)), "chain_floor": floors[name],
                      "n": len(rows), "class": sum(r["class"] for r in rows),
                      "false_certainty": sum(r["false_certainty"] for r in rows),
                      "committed": sum(r["state"] in SELECTION_STATES for r in rows), "rows": rows}
        print(name, f"floor {floors[name]:.4f}", f"class {arms[name]['class']}/{len(rows)}",
              f"false certainty {arms[name]['false_certainty']}")
    args.out.write_text(json.dumps({"arms": arms}, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
