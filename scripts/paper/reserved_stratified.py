#!/usr/bin/env python3
"""Reserved minus control, stratified by dataset.

The pooled difference of Figure 6 treats every spectrum as independent,
although spectra of one dataset share an instrument, a cell and a protocol.
This script recomputes each difference (reserved minus development control,
measured datasets with a control) two ways that respect the datasets:

* Mantel–Haenszel risk difference over datasets, with the Sato variance;
* bootstrap over datasets (whole datasets resampled with replacement, the
  pooled difference recomputed), 95 % percentile interval.

    python3 scripts/paper/reserved_stratified.py --out paper/evidence/reserved-e3/stratified.json
"""

from __future__ import annotations

import argparse
import json
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ENDPOINTS = ("R1_coverage", "R2_selection_state", "R3_kk_fail", "R3_data_invalid")
MODEL_GENERATED = {"batterydev-all", "batterydev-unlabeled"}
Z = 1.959963984540054


def mantel_haenszel(strata: list[tuple[int, int, int, int]]) -> dict:
    """Risk difference (a/n1 - c/n0) over strata (a, n1, c, n0), Sato variance."""
    num = den = p_sum = q_sum = 0.0
    for a, n1, c, n0 in strata:
        n = n1 + n0
        num += (a * n0 - c * n1) / n
        den += n1 * n0 / n
        p_sum += (n1 ** 2 * c - n0 ** 2 * a + n1 * n0 * (n0 - n1) / 2) / n ** 2
        q_sum += (a * (n0 - c) + c * (n1 - a)) / (2 * n)
    rd = num / den
    var = (rd * p_sum + q_sum) / den ** 2
    half = Z * math.sqrt(max(var, 0.0))
    return {"difference": round(rd, 4), "ci95": [round(rd - half, 4), round(rd + half, 4)]}


def pooled(strata: list[tuple[int, int, int, int]]) -> float:
    a = sum(s[0] for s in strata)
    n1 = sum(s[1] for s in strata)
    c = sum(s[2] for s in strata)
    n0 = sum(s[3] for s in strata)
    return a / n1 - c / n0


def bootstrap(strata: list[tuple[int, int, int, int]], reps: int, seed: int) -> dict:
    rng = random.Random(seed)
    values = sorted(pooled([rng.choice(strata) for _ in strata]) for _ in range(reps))
    lo, hi = values[int(0.025 * reps)], values[int(0.975 * reps) - 1]
    return {"difference": round(pooled(strata), 4), "ci95": [round(lo, 4), round(hi, 4)], "reps": reps, "seed": seed}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--results", type=Path, default=ROOT / "paper/evidence/reserved-e3/results.json")
    parser.add_argument("--reps", type=int, default=20000)
    parser.add_argument("--seed", type=int, default=20261211)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.results.read_text(encoding="utf-8"))
    banks = {name: b for name, b in data["by_bank"].items()
             if name not in MODEL_GENERATED and b.get("control") and b["control"].get("n")}
    payload: dict = {"datasets": len(banks), "reserved_n": sum(b["reserved"]["n"] for b in banks.values()),
                     "control_n": sum(b["control"]["n"] for b in banks.values()), "endpoints": {}}
    for endpoint in ENDPOINTS:
        strata = [(b["reserved"][endpoint]["k"], b["reserved"]["n"], b["control"][endpoint]["k"], b["control"]["n"])
                  for b in banks.values()]
        payload["endpoints"][endpoint] = {
            "pooled_newcombe": data["measured"]["shift"][endpoint],
            "mantel_haenszel": mantel_haenszel(strata),
            "dataset_bootstrap": bootstrap(strata, args.reps, args.seed),
        }
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
