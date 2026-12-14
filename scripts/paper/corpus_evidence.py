#!/usr/bin/env python3
"""`paper/evidence/engine/corpus.json` from the rows of a full-corpus pass.

Measured spectra are those outside the `synthetic` sector and the
model-generated BatteryDEV banks (`corpus_run.MODEL_GENERATED`). Coverage is
a run whose status is not `Rejected`; selection states are the committing
states; `kk_fail` is a Lin-KK `fail`.

    python3 scripts/paper/corpus_evidence.py --rows <corpus_run out>/rows --engine <commit> \
        --out paper/evidence/engine/corpus.json
"""
import argparse, csv, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "benchmark"))
from corpus_run import MODEL_GENERATED, RESOLVED  # noqa: E402


def block(rows):
    n = len(rows)
    frac = lambda k: {"numerator": k, "denominator": n}
    return {"n": n, "coverage": frac(sum(r["status"] != "Rejected" for r in rows)),
            "states": frac(sum(r["state"] in RESOLVED for r in rows)),
            "kk_fail": frac(sum(r["kk_status"] == "fail" for r in rows)),
            "data_invalid": frac(sum(r["state"] == "data_invalid" for r in rows)),
            "drift_corrected": frac(sum(r["state"] == "drift_corrected" for r in rows))}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=Path, required=True)
    ap.add_argument("--engine", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows = [r for f in sorted(a.rows.glob("*.csv")) for r in csv.DictReader(f.open(newline=""))]
    measured = [r for r in rows if r["sector"] != "synthetic" and r["bank"] not in MODEL_GENERATED]
    generated = [r for r in rows if r["bank"] in MODEL_GENERATED]
    out = {"n": len(rows), "measured": block(measured), "model_generated": block(generated),
           "errors": sum(bool(r.get("error")) for r in rows), "engine": a.engine,
           "mode": "quick --no-uncertainty", "reserved_excluded": 798}
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out["measured"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
