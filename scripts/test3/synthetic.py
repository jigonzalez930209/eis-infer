#!/usr/bin/env python3
"""Labelled synthetic component (S) of sealed test 3.

The spectra are generated with `pyimpspec` (an implementation independent
of the engine; its element equations agree with the engine's within
1.5e-15, paper Section 3.1), so the truth does not come from the code under
test. Two classes of circuit:

* in-library: the 16 `frozen500` topologies plus four larger shapes the
  production library proposes (Randles with W and with G, the two-arc
  circuit with a finite-length Warburg tail, three arcs). The truth is the
  engine expression; `W`, `Wo`, `Ws` and `G` use the exponent 0.5 that the
  engine's classical elements fix.
* out-of-library: six shapes the production library cannot express exactly
  (Havriliak-Negami arc, de Levie porous electrode, blocking transmission
  line with a CPE boundary, fractal Gerischer, anomalous finite Warburg,
  modified inductor). They have no engine expression; the endpoint is the
  behaviour of the report, not a circuit match.

Noise strata: `none` (exact), `proportional` (Gaussian, sigma proportional
to |Z|), `floor` (proportional plus an absolute floor), `correlated` (AR(1)
across frequency), `drift` (the resistances drift linearly during the sweep,
which is measured from high to low frequency; the spectrum violates
Kramers-Kronig). All parameters come from `paper/protocols/test-3/
synthetic.json`; the script has no defaults.

    .venv/autoeis/bin/python scripts/test3/synthetic.py --draw validation --out <dir>
    .venv/autoeis/bin/python scripts/test3/synthetic.py --draw sealed --out <dir>
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
from pathlib import Path

import numpy as np
import pyimpspec

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / "paper" / "protocols" / "test-3" / "synthetic.json"
# Every sealed draw's configuration: their sealed seeds are never development data.
SEALED_CONFIGS = (CONFIG, ROOT / "paper" / "protocols" / "test-4" / "synthetic.json")


class Sampler:
    """Draws the parameters of one spectrum inside its frequency band."""

    def __init__(self, rng: np.random.Generator, config: dict, fmin: float, fmax: float) -> None:
        self.rng = rng
        self.p = config["parameters"]
        self.grid = config["grid"]
        self.fmin = fmin
        self.fmax = fmax

    def log_uniform(self, bounds: list[float]) -> float:
        low, high = bounds
        assert 0 < low < high, bounds
        return float(10 ** self.rng.uniform(math.log10(low), math.log10(high)))

    def uniform(self, bounds: list[float]) -> float:
        low, high = bounds
        assert low < high, bounds
        return float(self.rng.uniform(low, high))

    def band_frequencies(self, count: int) -> list[float]:
        """`count` characteristic frequencies inside the band, sorted
        descending and separated by at least the configured gap."""
        margin = self.grid["arc_margin_decades"]
        gap = self.grid["arc_min_separation_decades"]
        low = math.log10(self.fmin) + margin
        high = math.log10(self.fmax) - margin
        assert high - low >= gap * (count - 1), (self.fmin, self.fmax, count)
        for _ in range(10_000):
            values = sorted((self.rng.uniform(low, high) for _ in range(count)), reverse=True)
            if all(a - b >= gap for a, b in zip(values, values[1:])):
                return [10 ** v for v in values]
        raise RuntimeError(f"no separated frequencies for {count} arcs in [{self.fmin}, {self.fmax}]")

    def r0(self) -> float:
        return self.log_uniform(self.p["r0_ohm_range"])

    def arc_r(self, r0: float) -> float:
        return r0 * self.log_uniform(self.p["arc_r_over_r0_range"])

    def cpe_n(self) -> float:
        return self.uniform(self.p["cpe_n_range"])

    def inductance(self, r0: float) -> float:
        reactance = r0 * self.log_uniform(self.p["inductance_reactance_over_r0_at_fmax_range"])
        return reactance / (2 * math.pi * self.fmax)

    def diffusion_magnitude(self, total_r: float) -> float:
        return total_r * self.log_uniform(self.p["diffusion_magnitude_over_total_r_range"])


def q_admittance(r: float, f: float, n: float) -> float:
    """CPE admittance whose ZARC with `r` peaks at `f`: (2 pi f)^n r Y = 1."""
    return 1.0 / (r * (2 * math.pi * f) ** n)


def cap(r: float, f: float) -> float:
    return 1.0 / (2 * math.pi * f * r)


def arc(s: Sampler, r0: float, f: float, cpe: bool) -> tuple[str, float]:
    r = s.arc_r(r0)
    if cpe:
        n = s.cpe_n()
        return f"(R{{R={r!r}}}Q{{Y={q_admittance(r, f, n)!r},n={n!r}}})", r
    return f"(R{{R={r!r}}}C{{C={cap(r, f)!r}}})", r


def warburg_y(magnitude: float, f: float) -> float:
    """W admittance with |Z_W(f)| = magnitude: |1/(Y sqrt(j w))| = 1/(Y sqrt(w))."""
    return 1.0 / (magnitude * math.sqrt(2 * math.pi * f))


def finite_warburg(kind: str, s: Sampler, total_r: float, n: float = 0.5) -> str:
    (fc,) = s.band_frequencies(1)
    b = 1.0 / (2 * math.pi * fc)
    rd = s.diffusion_magnitude(total_r)
    y = b ** n / rd
    return f"{kind}{{Y={y!r},B={b!r},n={n!r}}}"


# Each family returns its pyimpspec circuit description. In-library families
# carry the engine expression of their topology.
def fam_blocking_c(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1)
    return f"R{{R={r0!r}}}C{{C={cap(r0, f)!r}}}"


def fam_blocking_cpe(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1); n = s.cpe_n()
    return f"R{{R={r0!r}}}Q{{Y={q_admittance(r0, f, n)!r},n={n!r}}}"


def fam_gerischer(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1); rg = s.arc_r(r0)
    return f"R{{R={r0!r}}}Ga{{R={rg!r},tau={1 / (2 * math.pi * f)!r},n=0.5}}"


def fam_l_rc(s, cpe):
    r0 = s.r0(); (f,) = s.band_frequencies(1); a, _ = arc(s, r0, f, cpe)
    return f"L{{L={s.inductance(r0)!r}}}R{{R={r0!r}}}{a}"


def fam_ws(s):
    r0 = s.r0()
    return f"R{{R={r0!r}}}" + finite_warburg("Ws", s, s.arc_r(r0))


def fam_arcs(s, kinds, tail=None):
    r0 = s.r0(); fs = s.band_frequencies(len(kinds)); parts = [f"R{{R={r0!r}}}"]; total = r0
    for f, cpe in zip(fs, kinds):
        a, r = arc(s, r0, f, cpe); parts.append(a); total += r
    if tail == "W":
        mag = s.diffusion_magnitude(total)
        parts.append(f"W{{Y={warburg_y(mag, s.fmin)!r},n=0.5}}")
    elif tail in ("Wo", "Ws"):
        parts.append(finite_warburg(tail, s, total))
    return "".join(parts)


def fam_r_w_parallel(s):
    r0 = s.r0(); r1 = s.arc_r(r0); (f,) = s.band_frequencies(1)
    return f"R{{R={r0!r}}}(R{{R={r1!r}}}W{{Y={warburg_y(r1, f)!r},n=0.5}})"


def fam_randles(s, tail):
    r0 = s.r0(); r1 = s.arc_r(r0); (f,) = s.band_frequencies(1); n = s.cpe_n()
    q = f"Q{{Y={q_admittance(r1, f, n)!r},n={n!r}}}"
    if tail == "W":
        t = f"W{{Y={warburg_y(s.diffusion_magnitude(r1), s.fmin)!r},n=0.5}}"
    else:
        (fg,) = s.band_frequencies(1)
        t = f"Ga{{R={s.diffusion_magnitude(r1)!r},tau={1 / (2 * math.pi * fg)!r},n=0.5}}"
    return f"R{{R={r0!r}}}({q}[R{{R={r1!r}}}{t}])"


# Out-of-library families.
def fam_hn(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1); r = s.arc_r(r0)
    a = s.uniform(s.p["hn_a_range"]); b = s.uniform(s.p["hn_b_range"])
    return f"R{{R={r0!r}}}Ha{{R={r!r},tau={1 / (2 * math.pi * f)!r},a={a!r},b={b!r}}}"


def fam_de_levie(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1)
    r_i = s.arc_r(r0); r_r = s.arc_r(r0); n = s.uniform(s.p["de_levie_n_range"])
    y = 1.0 / (r_r * (2 * math.pi * f) ** n)
    return f"R{{R={r0!r}}}Ls{{R_i={r_i!r},R_r={r_r!r},Y={y!r},n={n!r},d=1.0}}"


def fam_tlm_blocking(s):
    r0 = s.r0(); (f, fb) = s.band_frequencies(2)
    r_i = s.arc_r(r0); n = s.cpe_n(); n_b = s.cpe_n()
    y = q_admittance(r_i, f, n); y_b = q_admittance(r_i, fb, n_b)
    return f"R{{R={r0!r}}}Tlmbq{{R_i={r_i!r},Y={y!r},n={n!r},Y_B={y_b!r},n_B={n_b!r},L=1.0}}"


def fam_fractal_gerischer(s):
    r0 = s.r0(); (f, fg) = s.band_frequencies(2); a, r = arc(s, r0, f, True)
    n = s.uniform(s.p["fractal_gerischer_n_range"])
    return f"R{{R={r0!r}}}{a}Ga{{R={s.diffusion_magnitude(r0 + r)!r},tau={1 / (2 * math.pi * fg)!r},n={n!r}}}"


def fam_anomalous_warburg(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1); a, r = arc(s, r0, f, True)
    n = s.uniform(s.p["anomalous_warburg_n_range"])
    return f"R{{R={r0!r}}}{a}" + finite_warburg("Wo", s, r0 + r, n=n)


def fam_modified_inductor(s):
    r0 = s.r0(); (f,) = s.band_frequencies(1); a, _ = arc(s, r0, f, True)
    n = s.uniform(s.p["modified_inductor_n_range"])
    reactance = r0 * s.log_uniform(s.p["inductance_reactance_over_r0_at_fmax_range"])
    l = reactance / (2 * math.pi * s.fmax) ** n
    return f"La{{L={l!r},n={n!r}}}R{{R={r0!r}}}{a}"


IN_LIBRARY = {
    "R0-C1": fam_blocking_c,
    "R0-CPE1": fam_blocking_cpe,
    "R0-G1": fam_gerischer,
    "R0-L0-p(R1,C1)": lambda s: fam_l_rc(s, False),
    "R0-L0-p(R1,CPE1)": lambda s: fam_l_rc(s, True),
    "R0-Ws1": fam_ws,
    "R0-p(R1,C1)": lambda s: fam_arcs(s, [False]),
    "R0-p(R1,C1)-p(R2,C2)": lambda s: fam_arcs(s, [False, False]),
    "R0-p(R1,CPE1)": lambda s: fam_arcs(s, [True]),
    "R0-p(R1,CPE1)-W1": lambda s: fam_arcs(s, [True], "W"),
    "R0-p(R1,CPE1)-Wo1": lambda s: fam_arcs(s, [True], "Wo"),
    "R0-p(R1,CPE1)-Ws1": lambda s: fam_arcs(s, [True], "Ws"),
    "R0-p(R1,CPE1)-p(R2,C2)": lambda s: fam_arcs(s, [True, False]),
    "R0-p(R1,CPE1)-p(R2,CPE2)": lambda s: fam_arcs(s, [True, True]),
    "R0-p(R1,CPE1)-p(R2,CPE2)-W1": lambda s: fam_arcs(s, [True, True], "W"),
    "R0-p(R1,W1)": fam_r_w_parallel,
    "R0-p(CPE1,R1-W1)": lambda s: fam_randles(s, "W"),
    "R0-p(CPE1,R1-G1)": lambda s: fam_randles(s, "G"),
    "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1": lambda s: fam_arcs(s, [True, True], "Wo"),
    "R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)": lambda s: fam_arcs(s, [True, True, True]),
}
OUT_OF_LIBRARY = {
    "havriliak-negami": fam_hn,
    "de-levie": fam_de_levie,
    "tlm-blocking-cpe": fam_tlm_blocking,
    "fractal-gerischer": fam_fractal_gerischer,
    "anomalous-finite-warburg": fam_anomalous_warburg,
    "modified-inductor": fam_modified_inductor,
}
# Parameters that the drift stratum scales during the sweep.
RESISTIVE = ("R", "R_i", "R_r")


def grid(rng: np.random.Generator, config: dict) -> np.ndarray:
    g = config["grid"]
    fmax = 10 ** rng.uniform(*g["fmax_log10_range"])
    decades = rng.uniform(*g["decades_range"])
    fmin = max(fmax / 10 ** decades, g["fmin_floor_hz"])
    decades = math.log10(fmax / fmin)
    assert decades >= g["decades_range"][0] - 1e-9 or fmin == g["fmin_floor_hz"], decades
    ppd = int(rng.integers(g["points_per_decade_range"][0], g["points_per_decade_range"][1] + 1))
    count = int(round(decades * ppd)) + 1
    return np.logspace(math.log10(fmax), math.log10(fmin), count)  # sweep order: high to low


def impedance(cdc: str, frequencies: np.ndarray) -> np.ndarray:
    circuit = pyimpspec.parse_cdc(cdc)
    z = np.asarray(circuit.get_impedances(frequencies), dtype=complex)
    assert z.shape == frequencies.shape and np.all(np.isfinite(z)), cdc
    return z


def drifted(cdc: str, frequencies: np.ndarray, fraction: float) -> np.ndarray:
    """Each point is measured with every resistance scaled by
    1 + fraction * t, t from 0 (first, highest frequency) to 1 (last)."""
    circuit = pyimpspec.parse_cdc(cdc)
    base = [(element, dict(element.get_values())) for element in circuit.get_elements()]
    values = np.empty(frequencies.shape, dtype=complex)
    for k, f in enumerate(frequencies):
        t = k / (len(frequencies) - 1)
        for element, params in base:
            element.set_values(**{key: (value * (1 + fraction * t) if key in RESISTIVE else value)
                                  for key, value in params.items()})
        values[k] = complex(circuit.get_impedances(np.array([f]))[0])
    assert np.all(np.isfinite(values)), cdc
    return values


def add_noise(rng: np.random.Generator, z: np.ndarray, stratum: str, config: dict) -> tuple[np.ndarray, dict]:
    n = config["noise"]
    if stratum == "none":
        return z.copy(), {}
    sigma = float(10 ** rng.uniform(*np.log10(n["relative_sigma_range"])))
    scale = sigma * np.abs(z)
    meta = {"relative_sigma": sigma}
    if stratum == "floor":
        factor = float(rng.uniform(*n["floor_factor_range"]))
        floor = factor * sigma * float(np.min(np.abs(z)))
        scale = np.sqrt(scale ** 2 + floor ** 2)
        meta["absolute_floor"] = floor
    if stratum == "correlated":
        rho = n["ar1_rho"]
        eps = rng.standard_normal((2, len(z)))
        e = np.empty_like(eps)
        e[:, 0] = eps[:, 0]
        for k in range(1, len(z)):
            e[:, k] = rho * e[:, k - 1] + math.sqrt(1 - rho ** 2) * eps[:, k]
        meta["ar1_rho"] = rho
    else:
        e = rng.standard_normal((2, len(z)))
    return z + scale * (e[0] + 1j * e[1]), meta


def generate(draw: str, config: dict, seed: int) -> list[dict]:
    rng = np.random.default_rng(seed)
    rows = []
    plan = [(name, "in_library", config["allocation"]["in_library_per_family"]) for name in IN_LIBRARY]
    plan += [(name, "out_of_library", config["allocation"]["out_of_library_per_family"]) for name in OUT_OF_LIBRARY]
    index = 0
    for family, klass, allocation in plan:
        builder = (IN_LIBRARY | OUT_OF_LIBRARY)[family]
        strata = [stratum for stratum, count in allocation.items() for _ in range(count)]
        for stratum in strata:
            frequencies = grid(rng, config)
            sampler = Sampler(rng, config, float(frequencies.min()), float(frequencies.max()))
            cdc = builder(sampler)
            if stratum == "drift":
                fraction = float(rng.uniform(*config["noise"]["drift_fraction_range"])) * float(rng.choice([-1.0, 1.0]))
                clean = drifted(cdc, frequencies, fraction)
                z, meta = add_noise(rng, clean, "proportional", config)
                meta["drift_fraction"] = fraction
            else:
                clean = impedance(cdc, frequencies)
                z, meta = add_noise(rng, clean, stratum, config)
            rows.append({
                "id": f"s3-{draw[:3]}-{index:04d}",
                "class": klass,
                "family": family,
                "expression": family if klass == "in_library" else "",
                "stratum": stratum,
                "cdc": cdc,
                "noise": meta,
                "frequencies": frequencies,
                "z": z,
            })
            index += 1
    return rows


def write(rows: list[dict], out: Path, draw: str) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    with (out / "spectra.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "frequency_hz", "z_re", "z_im"])
        for row in rows:
            for f, z in zip(row["frequencies"], row["z"]):
                writer.writerow([row["id"], repr(float(f)), repr(float(z.real)), repr(float(z.imag))])
    with (out / "truth.csv").open("w", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "class", "family", "expression", "stratum", "points", "cdc", "noise"])
        for row in rows:
            writer.writerow([row["id"], row["class"], row["family"], row["expression"], row["stratum"],
                             len(row["frequencies"]), row["cdc"], json.dumps(row["noise"], sort_keys=True)])
    digest = {name: hashlib.sha256((out / name).read_bytes()).hexdigest() for name in ("spectra.csv", "truth.csv")}
    manifest = {"draw": draw, "seed": None, "spectra": len(rows), "sha256": digest,
                "generator": "scripts/test3/synthetic.py", "config": "paper/protocols/test-3/synthetic.json",
                "pyimpspec": pyimpspec.__version__ if hasattr(pyimpspec, "__version__") else "unknown"}
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--draw", choices=("validation", "sealed"), required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seed", type=int,
                        help="another development draw: a validation draw with this seed (never a sealed one)")
    parser.add_argument("--config", type=Path, default=CONFIG,
                        help="the configuration (default: test 3); test 4 uses paper/protocols/test-4/synthetic.json")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    seed = config["seeds"][args.draw]
    if args.seed is not None:
        sealed = {json.loads(path.read_text(encoding="utf-8"))["seeds"]["sealed"] for path in SEALED_CONFIGS}
        if args.draw != "validation" or args.seed in sealed:
            raise SystemExit("--seed draws development data only: --draw validation and not a sealed seed")
        seed = args.seed
    rows = generate(args.draw, config, seed)
    manifest = write(rows, args.out, args.draw)
    manifest["seed"] = seed
    manifest["config"] = str(args.config.resolve().relative_to(ROOT))
    (args.out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"{args.draw}: {len(rows)} spectra -> {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
