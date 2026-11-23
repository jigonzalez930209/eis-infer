#!/usr/bin/env python3
"""Runs the reference-standard calibration benchmark for test 7.

1. fits the series-L / shunt-C / complex-gain fixture from the standards;
2. de-embeds every spectrum in the bank;
3. runs `eis analyze --accuracy-floor <floor>` on each calibrated spectrum;
4. scores the selected circuits against the built topologies.

Example:

    python3 scripts/robust/reference_calibration.py \
      --binary target/release/eis \
      --standard datasets/banks/dummy-lab-test7/chain/N0_con_1000ohms_S1_14-Pot_Z.csv \
      --standard datasets/banks/dummy-lab-test7/chain/N0_con_9.97Kohms_S1_14-Pot_Z.csv \
      --standard datasets/banks/dummy-lab-test7/chain/N0_con_99.7Kohms_S1_14-Pot_Z.csv \
      --standard-ohm 1000 --standard-ohm 9970 --standard-ohm 99700 \
      --floor 0.12 --instrument-accuracy 0.12 --accuracy-all-candidates \
      --work /tmp/test7-calibrated
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]


def deembed(value: complex, frequency: float, gain: complex, inductance: float, capacitance: float) -> complex:
    w = 2.0 * math.pi * frequency
    return 1.0 / (1.0 / (value / gain) - 1j * w * capacitance) - 1j * w * inductance


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--bank", type=Path, default=ROOT / "datasets/banks/dummy-lab-test7")
    parser.add_argument("--standard", type=Path, action="append", required=True)
    parser.add_argument("--standard-ohm", type=float, action="append", required=True)
    parser.add_argument("--floor", type=float, default=0.12)
    parser.add_argument("--instrument-accuracy", type=float, default=0.0,
                        help="declared instrument accuracy for the parsimony rule (0 disables)")
    parser.add_argument("--accuracy-all-candidates", action="store_true",
                        help="apply the accuracy parsimony to every certified candidate")
    parser.add_argument("--work", type=Path, default=Path("/tmp/test7-calibrated"))
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--workers", type=int, default=16)
    args = parser.parse_args()
    if len(args.standard) != len(args.standard_ohm):
        raise SystemExit("give one --standard-ohm per --standard")
    args.work.mkdir(parents=True, exist_ok=True)
    spectra = sorted((args.bank / "spectra").glob("*.csv"))
    if not spectra:
        raise SystemExit("no spectra in the bank")
    fixture_dir = args.work / "fixture"
    command = [
        str(args.binary), "calibrate-standard",
        "--input", str(spectra[0]), "--output", str(fixture_dir),
    ]
    for standard, resistance in zip(args.standard, args.standard_ohm):
        command += ["--standard", str(standard), "--standard-ohm", str(resistance)]
    subprocess.run(command, check=True, capture_output=True, text=True)
    fixture = json.loads((fixture_dir / "fixture.json").read_text())
    gain = complex(fixture["gain_re"], fixture["gain_im"])
    inductance = fixture["inductance_h"]
    capacitance = fixture["capacitance_f"]
    calibrated_dir = args.work / "spectra"
    calibrated_dir.mkdir(parents=True, exist_ok=True)
    for source in spectra:
        rows = list(csv.DictReader(source.open()))
        with (calibrated_dir / source.name).open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            for row in rows:
                frequency = float(row["frequency_hz"])
                value = complex(float(row["z_re"]), float(row["z_im"]))
                calibrated = deembed(value, frequency, gain, inductance, capacitance)
                writer.writerow([repr(frequency), repr(calibrated.real), repr(calibrated.imag)])
    runs_dir = args.work / "runs"
    runs_dir.mkdir(parents=True, exist_ok=True)

    def run_one(source: Path) -> None:
        output = runs_dir / source.stem
        command = [
            str(args.binary), "analyze", "--input", str(source), "--output", str(output),
            "--no-uncertainty", "--seed", str(args.seed), "--mode", "full",
            "--accuracy-floor", str(args.floor),
        ]
        if args.instrument_accuracy > 0.0:
            command.append(f"--instrument-accuracy={args.instrument_accuracy}")
        if args.accuracy_all_candidates:
            command.append("--accuracy-all-candidates")
        subprocess.run(command, check=True, capture_output=True, text=True)

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        list(executor.map(run_one, sorted(calibrated_dir.glob("*.csv"))))
    score = args.work / "score.json"
    subprocess.run(
        [sys.executable, str(ROOT / "scripts/robust/score_runs.py"),
         "--runs", str(runs_dir), "--bank", str(args.bank), "--out", str(score)],
        check=True,
    )
    payload = json.loads(score.read_text())
    print(json.dumps({"fixture": fixture, "floor": args.floor, "total": payload["total"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
