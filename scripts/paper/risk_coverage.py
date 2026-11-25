#!/usr/bin/env python3
"""Risk and coverage of the engine's abstention on S3R, against naive abstention.

Population: the S3R replicate (``paper/evidence/s3-replicate/results.json``),
which no part of the engine was tuned on. Coverage is the share of spectra on
which a commitment is made; risk is the share of commitments that are wrong
(in-library: the selected circuit is not the generating one; out-of-library:
every commitment is wrong).

* **engine:** commitment = the run is ``Resolved`` (a selection state), at the
  production support window and, offline with ``eis reclassify``, at the
  windows of WINDOWS (no refit).
* **naive:** commitment = the plain-AICc gap between the two lowest-AICc
  candidates of the same run is at least t, for t in THRESHOLDS; the circuit
  committed to is the lowest-AICc one.

    python3 scripts/paper/risk_coverage.py --work <the --work of s3_replicate.py> \
        --out paper/evidence/s3-replicate/risk-coverage.json
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
import endpoints  # noqa: E402

SELECTION_STATES = {"stable_selection", "ambiguous_selection", "no_consensus"}
KK = set(endpoints.KK_CONSISTENT)
WINDOWS = [2.0, 4.0, 6.0, 8.0, 10.0]
THRESHOLDS = [0, 1, 2, 4, 6, 8, 10, 15, 20]


def same(circuit: str | None, truth: str) -> bool:
    return bool(circuit) and endpoints.reports.canonical(circuit) == endpoints.reports.canonical(truth)


def point(committed: list[tuple[bool, bool]], n: int) -> dict:
    """committed: (in_library, correct) per commitment."""
    wrong = sum(not correct for _, correct in committed)
    return {"coverage": [len(committed), n], "risk": [wrong, len(committed)],
            "wrong_out_of_library": sum(not lib for lib, _ in committed)}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--results", type=Path, default=ROOT / "paper/evidence/s3-replicate/results.json")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = [r for r in json.loads(args.results.read_text())["rows"] if r["stratum"] in KK]
    n = len(rows)

    engine = {"production": point([(r["class"] == "in_library", r["match"]) for r in rows if r["resolved"]], n)}
    for window in WINDOWS:
        committed = []
        for r in rows:
            stored = args.work / "runs" / r["id"] / "report.json"
            if not stored.exists():
                continue
            out = subprocess.run([str(args.binary), "reclassify", "--input", str(stored),
                                  "--support-window", repr(window)], capture_output=True, text=True, check=True)
            decision = json.loads(out.stdout)
            if decision["state"] in SELECTION_STATES:
                lib = r["class"] == "in_library"
                committed.append((lib, lib and same(decision.get("primary_model"), r["truth"])))
        engine[f"window_{window:g}"] = point(committed, n)

    naive = {}
    for t in THRESHOLDS:
        committed = []
        for r in rows:
            if r["aicc"] is None or r["aicc"]["gap"] < t:
                continue
            lib = r["class"] == "in_library"
            committed.append((lib, lib and same(r["aicc"]["min_aicc_circuit"], r["truth"])))
        naive[f"{t:g}"] = point(committed, n)

    payload = {"population": n, "strata": sorted(KK), "engine": engine, "naive_aicc_gap": naive}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    for name, block in [*engine.items(), *(("gap>=" + k, v) for k, v in naive.items())]:
        c, r = block["coverage"], block["risk"]
        print(f"{name:14s} coverage {c[0]:3d}/{c[1]}  risk {r[0]:3d}/{r[1]}  wrong-OOL {block['wrong_out_of_library']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
