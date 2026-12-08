#!/usr/bin/env python3
"""Sensitivity of the S3R endpoints to the declared statistical constants.

Reruns the S3R replicate (``s3_replicate.py``) once per variant, changing one
constant at a time and keeping every other argument of ``runs.SINGLE_ARGS``:

- ``--effective-fraction-floor`` (floor of the effective sample fraction that
  sets ĉ; default 0.2),
- ``--identifiability-ratio`` (largest relative standard error called
  identifiable; default 0.5),
- ``--parsimony-delta-aicc`` (ΔAICc window of the parsimony tie-break;
  default 8),
- ``--profile-overdispersion`` (profile-likelihood threshold multiplied by
  ĉ; post hoc, default off).

The ``default`` variant reruns the production configuration as the paired
reference. Nothing else is recalibrated; endpoints are those of S3.

    RAYON_NUM_THREADS=2 python3 scripts/paper/s3r_sensitivity.py --work <disk dir> \
        --out paper/evidence/s3-replicate/sensitivity.json --workers 14
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
import analyse  # noqa: E402
import endpoints  # noqa: E402
import runs  # noqa: E402

DRAW = ROOT / "paper/evidence/s3-replicate/draw"

VARIANTS = {
    "default": [],
    "ess-floor-0.1": ["--effective-fraction-floor", "0.1"],
    "ess-floor-0.4": ["--effective-fraction-floor", "0.4"],
    "ident-0.25": ["--identifiability-ratio", "0.25"],
    "ident-1.0": ["--identifiability-ratio", "1.0"],
    "parsimony-2": ["--parsimony-delta-aicc", "2"],
    "parsimony-4": ["--parsimony-delta-aicc", "4"],
    "parsimony-16": ["--parsimony-delta-aicc", "16"],
    "profile-chat": ["--profile-overdispersion"],
}


def run_variant(binary: Path, inputs: dict, truth: dict, work: Path, extra: list[str], workers: int) -> dict:
    args = runs.SINGLE_ARGS + extra

    def one(key: str):
        return analyse.run_one(binary, inputs[key], work / key, key, args)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        engine = {k: r for k, (r, _) in zip(inputs, pool.map(one, list(inputs)))}
    result = endpoints.synthetic_endpoints(truth, engine, None)
    result["secondary"] = analyse.synthetic_secondary(truth, engine)
    rows = {key: {"selected": engine[key].selected, "state": engine[key].state,
                  "resolved": engine[key].resolved,
                  "match": bool(row["expression"]) and endpoints.truth_match(engine[key], row["expression"])}
            for key, row in sorted(truth.items())}
    return {"args": extra, "endpoints": result, "rows": rows}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    parser.add_argument("--only", nargs="*", default=list(VARIANTS))
    args = parser.parse_args()

    inputs, truth = runs.synthetic_inputs(DRAW, args.work / "inputs")
    payload = json.loads(args.out.read_text()) if args.out.exists() else {}
    payload["binary_sha256"] = hashlib.sha256(args.binary.read_bytes()).hexdigest()
    payload["base_args"] = runs.SINGLE_ARGS
    payload.setdefault("variants", {})
    for name in args.only:
        out = run_variant(args.binary, inputs, truth, args.work / name, VARIANTS[name], args.workers)
        payload["variants"][name] = out
        args.out.write_text(json.dumps(payload, indent=1, default=list) + "\n")
        e1, e3, e4 = out["endpoints"]["E1"], out["endpoints"]["E3"], out["endpoints"]["E4"]
        print(f"{name}: E1 {e1['candidate_top1_truth']}/{e1['population']}  E3 {e3['correct']}/{e3['resolved']}"
              f"  E4 {e4['resolved']}/{e4['population']}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
