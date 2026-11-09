#!/usr/bin/env python3
"""Synthetic physical bank of the fast suite: built networks seen through a real instrument.

Every spectrum is a network of discrete parts (the truth, a schematic) measured
the way a potentiostat measures a dummy cell:

* lead inductance in series (0.05-2 uH);
* dielectric loss of every capacitor (a CPE with n in [0.995, 1], same
  admittance magnitude at the corner frequency);
* instrument gain error (|g| <= 1e-3) and a causal phase lag from the
  instrument bandwidth (a single pole at 5-50 MHz);
* proportional Gaussian noise, sigma in [1e-4, 5e-4] of |Z|.

The artefacts change |Z| by about 0.05-0.3 %, the scale of a commercial
instrument's accuracy, while the noise sits well below it: the regime of the
measured dummy cells, which the synthetic draws (sigma >= 1e-3) never reach.

The element equations are written here (numpy), not taken from the engine.

    python3 scripts/fastsuite/physical_synth.py --out <dir> [--seed 20261109] [--per-family 10]
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np

FAMILIES = ("R0-p(R1,C1)", "R0-p(R1,C1)-p(R2,C2)", "R0-p(C1,R1-p(R2,C2))", "R0-p(R1,C1)-C2")


def par(*z):
    return 1.0 / sum(1.0 / v for v in z)


def cap(c, w, n, wc):
    """Capacitor with dielectric loss: CPE with the capacitor's |Y| at wc."""
    q = c * wc ** (1.0 - n)
    return 1.0 / (q * (1j * w) ** n)


def network(family, rng, w):
    log = lambda lo, hi: float(10 ** rng.uniform(np.log10(lo), np.log10(hi)))  # noqa: E731
    n = lambda: float(rng.uniform(0.995, 1.0))  # noqa: E731
    r0 = log(10, 1000)
    if family == "R0-p(R1,C1)":
        r1, fc = log(100, 1e5), log(1, 1e4)
        c1 = 1 / (2 * np.pi * fc * r1)
        z = r0 + par(r1, cap(c1, w, n(), 2 * np.pi * fc))
        values = {"R0": r0, "R1": r1, "C1": c1}
    elif family == "R0-p(R1,C1)-p(R2,C2)":
        r1, r2 = log(100, 1e5), 0
        r2 = r1 * log(0.3, 3)
        f1 = log(30, 1e4)
        f2 = f1 / log(30, 300)
        c1, c2 = 1 / (2 * np.pi * f1 * r1), 1 / (2 * np.pi * f2 * r2)
        z = r0 + par(r1, cap(c1, w, n(), 2 * np.pi * f1)) + par(r2, cap(c2, w, n(), 2 * np.pi * f2))
        values = {"R0": r0, "R1": r1, "C1": c1, "R2": r2, "C2": c2}
    elif family == "R0-p(C1,R1-p(R2,C2))":
        r1, r2 = log(100, 1e5), 0
        r2 = r1 * log(1, 10)
        f1 = log(100, 2e4)
        f2 = f1 / log(30, 300)
        c1, c2 = 1 / (2 * np.pi * f1 * r1), 1 / (2 * np.pi * f2 * r2)
        z = r0 + par(cap(c1, w, n(), 2 * np.pi * f1), r1 + par(r2, cap(c2, w, n(), 2 * np.pi * f2)))
        values = {"R0": r0, "C1": c1, "R1": r1, "R2": r2, "C2": c2}
    else:
        r1, fc = log(100, 1e5), log(10, 1e4)
        c1 = 1 / (2 * np.pi * fc * r1)
        fb = fc / log(30, 300)
        c2 = 1 / (2 * np.pi * fb * r1)
        z = r0 + par(r1, cap(c1, w, n(), 2 * np.pi * fc)) + cap(c2, w, n(), 2 * np.pi * fb)
        values = {"R0": r0, "R1": r1, "C1": c1, "C2": c2}
    return z, values


def generate(seed: int, per_family: int) -> list[dict]:
    rng = np.random.default_rng(seed)
    f = np.logspace(5, -1, 61)
    w = 2 * np.pi * f
    rows = []
    for family in FAMILIES:
        for index in range(per_family):
            z, values = network(family, rng, w)
            lead = float(10 ** rng.uniform(np.log10(5e-8), np.log10(2e-6)))
            gain = float(rng.uniform(-1e-3, 1e-3))
            pole = float(10 ** rng.uniform(np.log10(5e6), np.log10(5e7)))
            sigma = float(10 ** rng.uniform(np.log10(1e-4), np.log10(5e-4)))
            measured = (z + 1j * w * lead) * (1 + gain) / (1 + 1j * f / pole)
            noise = sigma * np.abs(measured) * (rng.standard_normal(f.size) + 1j * rng.standard_normal(f.size))
            measured = measured + noise / np.sqrt(2)
            rows.append({
                "id": f"ps-{len(rows):03d}", "expression": family, "values": values,
                "artefacts": {"lead_h": lead, "gain": gain, "pole_hz": pole, "relative_sigma": sigma},
                "f": f, "z": measured,
            })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=20261109)
    parser.add_argument("--per-family", type=int, default=10)
    args = parser.parse_args()
    rows = generate(args.seed, args.per_family)
    (args.out / "spectra").mkdir(parents=True, exist_ok=True)
    with (args.out / "truth.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "label", "expression", "points", "values", "artefacts"])
        for row in rows:
            writer.writerow([row["id"], "constructed network", row["expression"], len(row["f"]),
                             json.dumps(row["values"]), json.dumps(row["artefacts"])])
            with (args.out / "spectra" / f"{row['id']}.csv").open("w", newline="", encoding="utf-8") as spectrum:
                out = csv.writer(spectrum)
                out.writerow(["frequency_hz", "z_re", "z_im"])
                for fi, zi in zip(row["f"], row["z"]):
                    out.writerow([repr(float(fi)), repr(float(zi.real)), repr(float(zi.imag))])
    (args.out / "manifest.json").write_text(json.dumps({"seed": args.seed, "per_family": args.per_family,
                                                        "families": list(FAMILIES)}, indent=1) + "\n")
    print(f"{len(rows)} spectra in {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
