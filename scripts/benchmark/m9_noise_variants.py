#!/usr/bin/env python3
"""M9 with a non-proportional error structure and with measurement-chain artefacts.

The M9 banks (``datasets/banks/m9-impedancepy-a`` and ``-b``) add proportional
complex Gaussian noise, the error model the engine assumes. This script keeps
their circuits, parameter values and frequency grid (100 kHz to 0.1 Hz, 10
points per decade), recomputes the noise-free impedance with impedance.py and
writes two new banks per panel:

* ``orazem``: noise with the error structure of Orazem et al., equal and
  independent in the real and imaginary parts,
  sigma = alpha |Z''| + beta |Z' - R0| + gamma |Z|^2 / Rm + delta, with
  alpha = 0.002, beta = 0.002, gamma = 0.001 (Rm = the largest |Z| of the
  spectrum) and delta = 1e-4 times the smallest |Z|, so that the error is not
  proportional to |Z| and nearly vanishes where Z'' and Z' - R0 do;
* ``orazem-chain``: the same noise added to the impedance seen through the
  measured laboratory chain of equation (3), with the gain, lead inductance and
  stray capacitance of fixture S1 (``paper/evidence/calibration/fixture.json``).

    ~/eis-dev-work/m9-venv/bin/python scripts/benchmark/m9_noise_variants.py --out <dir>

writes ``<dir>/<variant>-<panel>/{spectra/,truth.csv,manifest.json}``, banks for
``eis bench``. Seed 20261211.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

import numpy as np
from impedance.models.circuits import CustomCircuit

ROOT = Path(__file__).resolve().parents[2]
SEED = 20261211
ALPHA, BETA, GAMMA, DELTA = 0.002, 0.002, 0.001, 1e-4
FIXTURE = json.loads((ROOT / "paper/evidence/calibration/fixture.json").read_text())


def sigma(z: np.ndarray, r0: float) -> np.ndarray:
    modulus = np.abs(z)
    return (ALPHA * np.abs(z.imag) + BETA * np.abs(z.real - r0) + GAMMA * modulus ** 2 / modulus.max()
            + DELTA * modulus.min())


def through_chain(z: np.ndarray, f: np.ndarray) -> np.ndarray:
    omega = 2 * np.pi * f
    gain = complex(FIXTURE["gain_re"], FIXTURE["gain_im"])
    series = z + 1j * omega * FIXTURE["inductance_h"]
    return gain * series / (1 + 1j * omega * FIXTURE["capacitance_f"] * series)


def series_resistance(expression: str, values: list[float]) -> float:
    """Value of R0 (the high-frequency resistance) in the M9 parameter order."""
    names = [token for token in expression.replace("p(", "").replace(")", "").replace(",", "-").split("-") if token]
    index, position = names.index("R0"), 0
    for name in names[:index]:
        position += 2 if name.startswith(("CPE", "Wo", "Ws", "G")) else 1
    return values[position]


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rng = np.random.default_rng(SEED)
    f = np.logspace(5, -1, 61)
    for panel in ("a", "b"):
        source = ROOT / "datasets/banks" / f"m9-impedancepy-{panel}"
        truth = list(csv.DictReader((source / "truth.csv").open(encoding="utf-8")))
        for variant in ("orazem", "orazem-chain"):
            bank = args.out / f"{variant}-{panel}"
            (bank / "spectra").mkdir(parents=True, exist_ok=True)
            for row in truth:
                values = json.loads(row["values"])
                z = CustomCircuit(row["expression"], initial_guess=values).predict(f, use_initial=True)
                if variant == "orazem-chain":
                    z = through_chain(z, f)
                s = sigma(z, series_resistance(row["expression"], values))
                z = z + s * rng.standard_normal(f.size) + 1j * s * rng.standard_normal(f.size)
                with (bank / "spectra" / f"{row['id']}.csv").open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(["frequency_hz", "z_re", "z_im"])
                    writer.writerows([repr(float(fi)), repr(float(zi.real)), repr(float(zi.imag))]
                                     for fi, zi in zip(f, z))
            with (bank / "truth.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(["id", "label", "expression", "points", "values"])
                writer.writerows([r["id"], f"{variant}", r["expression"], r["points"], r["values"]] for r in truth)
            (bank / "manifest.json").write_text(json.dumps({
                "source": str(source.relative_to(ROOT)), "variant": variant, "seed": SEED,
                "error_structure": {"alpha": ALPHA, "beta": BETA, "gamma": GAMMA, "delta": DELTA},
                "chain": ({k: FIXTURE[k] for k in ("gain_re", "gain_im", "inductance_h", "capacitance_f")}
                          if variant == "orazem-chain" else None)}, indent=1) + "\n", encoding="utf-8")
            print(f"{len(truth)} spectra in {bank}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
