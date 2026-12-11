#!/usr/bin/env python3
"""Held-out frequencies by extrapolation on the labelled synthetic set S3.

The runs of S3 hold out a random 20 % of the frequencies (random
log-frequency split, seed 7): the held-out points lie between training points
and test interpolation. Here the same 330 spectra are run with the held-out
20 % at either end of the band (``--split-scheme high-tail`` and
``low-tail``), everything else as in S3 (``runs.SINGLE_ARGS``); the random
split is run again with the same binary as the control, and must reproduce the
S3 endpoints of the paper. For each split the script reports the S3
endpoints, the validity states (in particular ``PredictionUnstable``, the
state that the held-out prediction sets) and the held-out relative RMS error
of the selected circuit.

    python3 scripts/paper/s3_extrapolation.py --binary <eis> --work <scratch> \
        --out paper/evidence/engine/s3_extrapolation.json
"""

from __future__ import annotations

import argparse
import json
import os
import statistics
import subprocess
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
import endpoints  # noqa: E402
import runs  # noqa: E402

DRAW = ROOT / "evidence/archive/paper-development/manifests/test-3/synthetic"
SCHEMES = ("random-log-frequency", "high-tail", "low-tail")


def args_for(scheme: str) -> list[str]:
    out = list(runs.SINGLE_ARGS)
    out[out.index("--split-scheme") + 1] = scheme
    return out


def run(binary: Path, spectrum: Path, output: Path, extra: list[str]) -> None:
    if (output / "final_report.json").is_file():
        return
    output.mkdir(parents=True, exist_ok=True)
    subprocess.run([str(binary), "analyze", "--input", str(spectrum), "--output", str(output), *extra],
                   check=True, capture_output=True, text=True, env={**os.environ, "RAYON_NUM_THREADS": "2"})


def summarise(truth: dict, engine: dict[str, endpoints.Run]) -> dict:
    result = endpoints.synthetic_endpoints(truth, engine, None)
    in_kk = [k for k, r in truth.items() if r["class"] == "in_library" and r["stratum"] in endpoints.KK_CONSISTENT]
    errors = [engine[k].test_relative_rmse for k in in_kk if engine[k].test_relative_rmse is not None]
    return {"E1": result["E1"], "E3": result["E3"], "E4": result["E4"],
            "states": dict(Counter(engine[k].state for k in truth)),
            "states_in_library": dict(Counter(engine[k].state for k in in_kk)),
            "held_out_rmse_median": statistics.median(errors) if errors else None}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    inputs, truth = runs.synthetic_inputs(DRAW, args.work)
    jobs = [(inputs[key], args.work / scheme / key, args_for(scheme)) for scheme in SCHEMES for key in truth]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: run(args.binary, *job), jobs))

    arms = {}
    for scheme in SCHEMES:
        arms[scheme] = {k: endpoints.read_run(k, args.work / scheme / k / "final_report.json") for k in truth}
    summary = {name: summarise(truth, engine) for name, engine in arms.items()}
    rows = [{"id": k, "class": r["class"], "stratum": r["stratum"], "truth": r["expression"],
             **{name: {"selected": arms[name][k].selected, "state": arms[name][k].state,
                       "match": bool(r["expression"]) and endpoints.truth_match(arms[name][k], r["expression"]),
                       "held_out_rmse": arms[name][k].test_relative_rmse} for name in arms}}
            for k, r in sorted(truth.items())]
    args.out.write_text(json.dumps({"args": {s: args_for(s) for s in SCHEMES}, "summary": summary, "rows": rows},
                                   indent=1) + "\n", encoding="utf-8")
    for name, block in summary.items():
        print(name, f"E1 {block['E1']['candidate_top1_truth']}/{block['E1']['population']}",
              f"E3 {block['E3']['correct']}/{block['E3']['resolved']}", f"E4 {block['E4']['resolved']}/"
              f"{block['E4']['population']}", block["states"].get("prediction_unstable", 0),
              f"median held-out {block['held_out_rmse_median']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
