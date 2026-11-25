#!/usr/bin/env python3
"""S3R: an independent replicate of the labelled synthetic set S3.

The draw (``paper/evidence/s3-replicate/draw``) comes from the S3 generator
and configuration (``scripts/test3/synthetic.py``, configuration copied to
``paper/evidence/s3-replicate/synthetic.json``) with a new seed,
348790058 = int(sha256("eis-infer S3R replicate 2026-11-25")[:8], 16) mod 1e9,
fixed before the draw was generated. Nothing of the engine was recalibrated:
the engine runs with the configuration of S3 (``runs.SINGLE_ARGS``) and the
endpoints are those of S3 (``endpoints.synthetic_endpoints``).

Per spectrum the script also keeps the selected circuit, the validity state,
the five best and the AICc gap between the first and second ranked circuits,
used by ``risk_coverage.py``.

    RAYON_NUM_THREADS=2 python3 scripts/paper/s3_replicate.py --work <disk dir> \
        --out paper/evidence/s3-replicate/results.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
import analyse  # noqa: E402
import endpoints  # noqa: E402
import runs  # noqa: E402

DRAW = ROOT / "paper/evidence/s3-replicate/draw"


def gap(report_path: Path) -> dict | None:
    """Plain AICc gap between the two lowest-AICc converged candidates, and the lowest one."""
    report = json.loads(report_path.read_text())
    values = sorted((entry["statistics"]["aicc"], entry["circuit"]) for entry in report.get("ranked") or []
                    if entry.get("converged") and (entry.get("statistics") or {}).get("aicc") is not None)
    if len(values) < 2:
        return None
    return {"gap": values[1][0] - values[0][0], "min_aicc_circuit": values[0][1]}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()

    inputs, truth = runs.synthetic_inputs(DRAW, args.work)
    engine, seconds = analyse.run_single(args.binary, inputs, args.work / "runs", args.workers)
    result = endpoints.synthetic_endpoints(truth, engine, None)
    result["secondary"] = analyse.synthetic_secondary(truth, engine)
    rows = []
    for key, row in sorted(truth.items()):
        run = engine[key]
        report = args.work / "runs" / key / "final_report.json"
        rows.append({"id": key, "class": row["class"], "stratum": row["stratum"], "truth": row["expression"],
                     "selected": run.selected, "state": run.state, "resolved": run.resolved,
                     "match": bool(row["expression"]) and endpoints.truth_match(run, row["expression"]),
                     "top5": list(run.top5), "aicc": gap(report) if report.exists() else None,
                     "seconds": round(seconds[key], 2)})
    manifest = json.loads((DRAW / "manifest.json").read_text())
    payload = {"draw": manifest, "args": runs.SINGLE_ARGS, "endpoints": result, "rows": rows}
    args.out.write_text(json.dumps(payload, indent=1, default=list) + "\n")
    e1, e3, e4 = result["E1"], result["E3"], result["E4"]
    print(f"E1 {e1['candidate_top1_truth']}/{e1['population']}  E3 {e3['correct']}/{e3['resolved']}"
          f"  E4 {e4['resolved']}/{e4['population']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
