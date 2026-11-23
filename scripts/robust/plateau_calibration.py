#!/usr/bin/env python3
"""In-situ asymptotic-gain calibration for the dummy cells with a known plateau.

The built circuit fixes an asymptotic resistance: `R0` at high frequency for a
series/ Randles network, `R1` at low frequency for a parallel RC. The measured
impedance at that edge, divided by the known resistance, is a scalar complex
gain. This is a small, label-free calibration that corrects a session
gain/phase drift when no same-session standard exists.

    python3 scripts/robust/plateau_calibration.py --binary target/release/eis \
        --work /tmp/test7-plateau

It writes calibrated spectra, runs `eis analyze --accuracy-floor 0.12`, and
scores the selected circuits. It is a diagnostic/benchmark, not the default
analysis path.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# population -> (edge, resistance position). The resistance is read from the
# built component table; these are the networks whose edge plateau is actually
# reached in the measured band. N4/N6/N7/N8/N9 are excluded: their high
# frequency is dominated by the second arc or the lead inductance.
PLATEAU = {
    "N1": ("high", "R0"),
    "N1_1": ("low", "R1"),
    "N1_2": ("high", "R0"),
    "N2": ("low", "R1"),
    "N3": ("high", "R0"),
    "N5": ("low", "R1"),
}
SI = {"ohm": 1.0, "kohm": 1e3, "F": 1.0, "uF": 1e-6, "nF": 1e-9, "pF": 1e-12}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--bank", type=Path, default=ROOT / "datasets/banks/dummy-lab-test7")
    parser.add_argument("--floor", type=float, default=0.12)
    parser.add_argument("--work", type=Path, default=Path("/tmp/test7-plateau"))
    parser.add_argument("--points", type=int, default=10)
    parser.add_argument("--workers", type=int, default=16)
    args = parser.parse_args()
    parts = {part["label"]: part for part in json.loads((args.bank / "components.json").read_text())}
    truth = list(csv.DictReader((args.bank / "truth.csv").open()))
    spectra = args.work / "spectra"
    runs = args.work / "runs"
    spectra.mkdir(parents=True, exist_ok=True)
    runs.mkdir(parents=True, exist_ok=True)
    table = []
    jobs = []
    for record in truth:
        population = record["population"]
        if population not in PLATEAU:
            continue
        edge, position = PLATEAU[population]
        labels = {}
        for assignment in record["components"].split(";"):
            key, _, label = assignment.partition("=")
            labels[key.strip()] = label.strip()
        part = parts[labels[position]]
        resistance = float(part["measured"]) * SI[part["measured_unit"]]
        points = sorted(
            (float(row["frequency_hz"]), complex(float(row["z_re"]), float(row["z_im"])))
            for row in csv.DictReader((args.bank / "spectra" / f"{record['id']}.csv").open())
        )
        band = points[-args.points :] if edge == "high" else points[: args.points]
        ratios = [value / resistance for _, value in band]
        gain = complex(
            statistics.median([ratio.real for ratio in ratios]),
            statistics.median([ratio.imag for ratio in ratios]),
        )
        magnitude = abs(gain)
        phase = math.degrees(math.atan2(gain.imag, gain.real))
        # The plateau is accepted only when it looks like a real constant
        # resistance: |g| within 20 % of 1 and |phase| below 5 degrees.
        valid = abs(magnitude - 1.0) < 0.20 and abs(phase) < 5.0
        source = spectra / f"{record['id']}.csv"
        with source.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            for frequency, value in points:
                calibrated = value / gain
                writer.writerow([repr(frequency), repr(calibrated.real), repr(calibrated.imag)])
        table.append({
            "id": record["id"], "population": population, "edge": edge,
            "resistance_ohm": resistance, "gain_magnitude": magnitude,
            "gain_phase_deg": phase, "valid": valid,
        })
        if valid:
            jobs.append(source)
    json.dump(table, (args.work / "plateau.json").open("w"), indent=2)

    def run_one(source: Path) -> None:
        subprocess.run(
            [str(args.binary), "analyze", "--input", str(source),
             "--output", str(runs / source.stem), "--no-uncertainty",
             "--seed", "42", "--mode", "full", "--accuracy-floor", str(args.floor)],
            check=True, capture_output=True, text=True,
        )

    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        list(executor.map(run_one, jobs))
    print(json.dumps({"spectra": len(jobs), "valid": sum(row["valid"] for row in table),
                      "work": str(args.work)}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
