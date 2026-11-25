#!/usr/bin/env python3
"""E1 baseline: plain AICc over a fixed candidate list, fitted by impedance.py.

The baseline separates the ranking of EIS-Infer from its search. Every
spectrum of the AutoEIS comparison (``paper/evidence/engine/e1_rows.json``) is
fitted with impedance.py 1.7.1 to every circuit of CANDIDATES (the 20 library
circuits of S3 and the circuits of the M9 panels: a list that contains every
generating circuit of the sample, so the baseline is favoured), with
STARTS random log-uniform starts per circuit, modulus weighting, and the
circuit of lowest AICc (n = 2N real observations) is selected. No abstention,
no identifiability check, no common overdispersion.

    .venv/autoeis/bin/python scripts/paper/e1_aicc_baseline.py \
        --s3 <dir with s3-sea-*.csv> --cache <dir> --out paper/evidence/engine/e1_aicc_baseline.json

Exact match: same canonical topology (``physical_set.matches``, strict);
class match: exact, or the tolerances of the paper (lossy).
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import warnings
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from impedance.models.circuits import CustomCircuit

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import physical_set  # noqa: E402

S3_LIBRARY = ["R0-C1", "R0-CPE1", "R0-G1", "R0-Ws1", "R0-p(R1,C1)", "R0-p(R1,CPE1)", "R0-L0-p(R1,C1)",
              "R0-L0-p(R1,CPE1)", "R0-p(R1,W1)", "R0-p(CPE1,R1-W1)", "R0-p(CPE1,R1-G1)", "R0-p(R1,CPE1)-W1",
              "R0-p(R1,CPE1)-Wo1", "R0-p(R1,CPE1)-Ws1", "R0-p(R1,C1)-p(R2,C2)", "R0-p(R1,CPE1)-p(R2,C2)",
              "R0-p(R1,CPE1)-p(R2,CPE2)", "R0-p(R1,CPE1)-p(R2,CPE2)-W1", "R0-p(R1,CPE1)-p(R2,CPE2)-Wo1",
              "R0-p(R1,CPE1)-p(R2,CPE2)-p(R3,CPE3)"]
M9 = ["L0-R0-p(R1,CPE1)", "R0-p(C1,R1-p(R2,C2))", "R0-p(CPE1,R1-Wo1)", "R0-p(R1,CPE1)-G1",
      "R0-p(CPE1,R1-Ws1)", "R0-p(CPE1,R1-p(R2,CPE2))", "R0-W1", "R0-p(R1,C1)-CPE2",
      "L0-R0-p(R1,CPE1)-p(R2,CPE2)"]
CANDIDATES = S3_LIBRARY + M9
STARTS = 6
ELEMENT = re.compile(r"(CPE|Wo|Ws|[RCLWG])\d+")


def guesses(circuit: str, f: np.ndarray, z: np.ndarray, rng: np.random.Generator) -> list[float]:
    zmax, zmin = np.abs(z).max(), max(np.abs(z).min(), 1e-12)
    tau = lambda: 1 / (2 * math.pi * 10 ** rng.uniform(math.log10(f.min()), math.log10(f.max())))
    resistance = lambda: 10 ** rng.uniform(math.log10(zmin) - 1, math.log10(zmax) + 0.5)
    out: list[float] = []
    for kind in ELEMENT.findall(circuit):
        if kind == "R":
            out.append(resistance())
        elif kind == "C":
            out.append(tau() / resistance())
        elif kind == "L":
            out.append(resistance() / (2 * math.pi * f.max()) * rng.uniform(0.01, 1))
        elif kind == "CPE":
            out += [tau() / resistance(), rng.uniform(0.6, 1.0)]
        elif kind == "W":
            out.append(resistance() / math.sqrt(tau()))
        elif kind in ("Wo", "Ws"):
            out += [resistance(), tau()]
        elif kind == "G":
            out += [resistance(), tau()]
    return out


def fit(circuit: str, f: np.ndarray, z: np.ndarray, seed: int) -> tuple[float, int] | None:
    rng = np.random.default_rng(seed)
    best = None
    for _ in range(STARTS):
        model = CustomCircuit(circuit, initial_guess=guesses(circuit, f, z, rng))
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                model.fit(f, z, weight_by_modulus=True, maxfev=4000)
            r = (model.predict(f) - z) / np.abs(z)
            rss = float(np.sum(r.real ** 2 + r.imag ** 2))
        except Exception:  # noqa: BLE001 - a failed start is skipped
            continue
        if np.isfinite(rss) and (best is None or rss < best):
            best = rss
    if best is None:
        return None
    best = max(best, 1e-300)  # noise-free spectra fit exactly
    n, k = 2 * len(f), len(model.initial_guess)
    if n - k - 1 <= 0:
        return None
    return n * math.log(best / n) + 2 * k + 2 * k * (k + 1) / (n - k - 1), k


def one(job: tuple[str, str, str, str]) -> dict:
    identifier, path, truth, cache = job
    stored = Path(cache) / (identifier.replace("/", "__") + ".json")
    if stored.is_file():
        return json.loads(stored.read_text())
    result = _one(identifier, path, truth)
    stored.write_text(json.dumps(result))
    return result


def _one(identifier: str, path: str, truth: str) -> dict:
    data = np.loadtxt(path, delimiter=",", skiprows=1)
    f, z = data[:, 0], data[:, 1] + 1j * data[:, 2]
    scores = {}
    for index, circuit in enumerate(CANDIDATES):
        result = fit(circuit, f, z, seed=index)
        if result is not None:
            scores[circuit] = result[0]
    selected = min(scores, key=scores.get) if scores else None
    ranked = sorted(scores, key=scores.get)
    exact = bool(selected) and bool(physical_set.matches(selected, truth, False))
    return {"id": identifier, "truth": truth, "selected": selected, "top5": ranked[:5],
            "exact": exact,
            "class": exact or (bool(selected) and bool(physical_set.matches(selected, truth, True, lossy=True)))}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--s3", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--cache", type=Path, required=True)
    args = parser.parse_args()
    args.cache.mkdir(parents=True, exist_ok=True)
    rows = json.loads((ROOT / "paper/evidence/engine/e1_rows.json").read_text())
    jobs = []
    for row in rows:
        if row["set"] == "S3":
            path = args.s3 / f"{row['id']}.csv"
        else:
            path = ROOT / "datasets/banks" / f"m9-impedancepy-{row['set'][-1]}" / "spectra" / f"{row['id']}.csv"
        jobs.append((f"{row['set']}/{row['id']}", str(path), row["truth"], str(args.cache)))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(one, jobs))
    summary = {}
    for label in ("S3", "M9a", "M9b", "all"):
        members = [r for r in results if label == "all" or r["id"].startswith(label + "/")]
        summary[label] = {"n": len(members), "exact": sum(r["exact"] for r in members),
                          "class": sum(r["class"] for r in members),
                          "top5": sum(any(physical_set.matches(c, r["truth"], False) for c in r["top5"])
                                      for r in members)}
    payload = {"impedance_py": "1.7.1", "candidates": CANDIDATES, "starts": STARTS, "summary": summary,
               "rows": results}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
