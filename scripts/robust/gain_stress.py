#!/usr/bin/env python3
"""Stress test for the `eis calibrate` complex-gain estimator.

Generates a known two-arc circuit, applies a piecewise complex gain with a
jump, adds noise and outliers, and checks that the segmented estimator
recovers the gain segments. This is a controlled test of the estimator, not a
claim about a real instrument.

    python3 scripts/robust/gain_stress.py --binary target/release/eis
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np

CIRCUIT = "R0-p(R1,CPE1)-p(R2,CPE2)"


def impedance(frequency: np.ndarray) -> np.ndarray:
    w = 2 * np.pi * frequency
    s = 1j * w
    r0, r1, q1, n1, r2, q2, n2 = 10.0, 100.0, 1e-4, 0.85, 500.0, 1e-5, 0.90
    z1 = 1.0 / (1.0 / r1 + q1 * s**n1)
    z2 = 1.0 / (1.0 / r2 + q2 * s**n2)
    return r0 + z1 + z2


def gain(frequency: np.ndarray, jump_hz: float = 100.0) -> np.ndarray:
    first = 1.05 * np.exp(1j * math.radians(2.0))
    second = 0.95 * np.exp(-1j * math.radians(1.0))
    return np.where(frequency < jump_hz, first, second)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=Path("target/release/eis"))
    parser.add_argument("--cases", type=int, default=5)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()
    if not args.binary.is_file():
        raise SystemExit(f"binary not found: {args.binary}")
    rng = np.random.default_rng(args.seed)
    frequency = np.geomspace(0.1, 1e5, 61)
    true_gain = gain(frequency)
    successes = 0
    rows = []
    for case in range(args.cases):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            z = impedance(frequency) * true_gain
            noise = rng.normal(0.0, 0.01, size=z.shape) + 1j * rng.normal(0.0, 0.01, size=z.shape)
            z = z * (1.0 + noise)
            # Two gross outliers, one on each side of the jump.
            for index in (12, 45):
                z[index] *= 3.0
            source = root / "spectrum.csv"
            with source.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["frequency_hz", "z_re", "z_im"])
                for f, value in zip(frequency, z):
                    writer.writerow([repr(float(f)), repr(float(value.real)), repr(float(value.imag))])
            output = root / "calibration"
            result = subprocess.run(
                [str(args.binary), "calibrate", "--input", str(source), "--output", str(output),
                 "--reference", CIRCUIT, "--max-segments", "4", "--seed", "42", "--mode", "full"],
                capture_output=True, text=True,
            )
            if result.returncode != 0:
                rows.append({"case": case, "status": "fit-failed", "detail": result.stderr[-300:]})
                continue
            payload = json.loads((output / "calibration.json").read_text())
            segments = []
            for segment in payload["segments"]:
                first = segment["first"]
                last = segment["last"]
                midpoint = 0.5 * (frequency[first] + frequency[last])
                expected = gain(np.array([midpoint]))[0]
                recovered = complex(segment["gain"]["re"], segment["gain"]["im"])
                segments.append({
                    "first_hz": float(frequency[first]),
                    "last_hz": float(frequency[last]),
                    "expected": [float(expected.real), float(expected.imag)],
                    "recovered": [float(recovered.real), float(recovered.imag)],
                    "error": float(abs(recovered - expected)),
                })
            recovered_segments = len(segments)
            max_error = max((segment["error"] for segment in segments), default=float("inf"))
            ok = recovered_segments == 2 and max_error < 0.10
            successes += int(ok)
            rows.append({
                "case": case, "status": "ok" if ok else "miss", "segments": recovered_segments,
                "max_gain_error": max_error, "improvement": payload["improvement"], "detail": segments,
            })
    print(json.dumps({"cases": args.cases, "successes": successes, "rows": rows}, indent=2))
    return 0 if successes == args.cases else 1


if __name__ == "__main__":
    raise SystemExit(main())
