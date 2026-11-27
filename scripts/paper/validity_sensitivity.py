#!/usr/bin/env python3
"""Sensitivity of `DataInvalid` on the measured corpus to the validation thresholds.

A spectrum is `DataInvalid` when Lin-KK fails or the sweep drifts
(``KkValidity::grade``). Lin-KK fails when the relative RMS exceeds
``conditional_rms`` (0.05) and the residual is neither approximation-limited
nor noise-dominated; the sweep drifts when F > ``SWEEP_DRIFT_F`` (15) and
|β| >= ``SWEEP_DRIFT_FRACTION`` (0.025). The diagnose mode of the engine
reports every quantity those rules read, so the rules are re-evaluated here
at other thresholds without changing the engine. At the production
thresholds the re-evaluation must reproduce the engine's own flags (checked).

    python3 scripts/paper/validity_sensitivity.py --corpus <eis-corpus-normalized-v1> \
        --work <disk dir> --out paper/evidence/engine/validity-sensitivity.json --jobs 14
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "benchmark"))
from corpus_run import MODEL_GENERATED, spectra  # noqa: E402
from reserved import key, reserved_keys  # noqa: E402

RMS = (0.05, 0.075, 0.10, 0.15, 0.20)
DRIFT_F = (7.5, 15.0, 30.0, 60.0)
DRIFT_BETA = (0.0125, 0.025, 0.05)
FIELDS = ("status", "relative_rms", "approximation_limited", "noise_dominated", "sweep_drift",
          "drift_f_statistic", "drift_fraction", "noise_free")


def diagnose(binary: Path, work: Path, job) -> dict:
    bank, ident, points = job
    folder = work / hashlib.sha256(f"{bank}/{ident}".encode()).hexdigest()[:16]
    report = folder / "out" / "final_report.json"
    if not report.exists():
        folder.mkdir(parents=True, exist_ok=True)
        with (folder / "s.csv").open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            writer.writerows(points)
        subprocess.run([str(binary), "analyze", "--input", str(folder / "s.csv"), "--output", str(folder / "out"),
                        "--artifacts", "report", "--mode", "diagnose"], capture_output=True,
                       env={**os.environ, "RAYON_NUM_THREADS": "1"}, check=False)
    try:
        kk = json.loads(report.read_text()).get("lin_kk") or {}
    except (OSError, json.JSONDecodeError):
        return {"bank": bank, "id": ident, "error": True}
    return {"bank": bank, "id": ident, **{f: kk.get(f) for f in FIELDS}}


def kk_fail(row: dict, rms: float) -> bool:
    return (row["relative_rms"] or 0) > rms and not row["approximation_limited"] and not row["noise_dominated"]


def invalid(row: dict, rms: float, f: float, beta: float) -> bool:
    drift = (not row["noise_free"] and row["drift_f_statistic"] is not None and row["drift_f_statistic"] > f
             and row["drift_fraction"] is not None and abs(row["drift_fraction"]) >= beta)
    return kk_fail(row, rms) or drift


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", type=Path, required=True)
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--jobs", type=int, default=14)
    args = parser.parse_args()

    reserved = reserved_keys()
    jobs = []
    for bank_csv in sorted(args.corpus.glob("banks/*/*/spectra.csv")):
        sector, bank = bank_csv.parent.parent.name, bank_csv.parent.name
        if sector == "synthetic" or bank in MODEL_GENERATED:
            continue
        jobs += [(bank, i, p) for i, p in spectra(bank_csv).items() if key(bank, i) not in reserved]
    with ThreadPoolExecutor(args.jobs) as pool:
        rows = list(pool.map(lambda job: diagnose(args.binary, args.work, job), jobs))
    good = [r for r in rows if not r.get("error")]
    engine_flag = sum(1 for r in good if r["status"] == "fail" or r["sweep_drift"])
    production = sum(invalid(r, 0.05, 15.0, 0.025) for r in good)
    grid = [{"conditional_rms": rms, "drift_f": f, "drift_beta": beta,
             "invalid": (n := sum(invalid(r, rms, f, beta) for r in good)), "rate": n / len(good)}
            for rms, f, beta in itertools.product(RMS, DRIFT_F, DRIFT_BETA)]
    payload = {"binary_sha256": hashlib.sha256(args.binary.read_bytes()).hexdigest(),
               "spectra": len(rows), "errors": len(rows) - len(good),
               "engine_invalid": engine_flag, "reevaluated_at_production": production,
               "kk_fail": sum(1 for r in good if r["status"] == "fail"),
               "sweep_drift": sum(1 for r in good if r["sweep_drift"]),
               "both": sum(1 for r in good if r["status"] == "fail" and r["sweep_drift"]),
               "kk_fail_at": {str(rms): sum(kk_fail(r, rms) for r in good) for rms in RMS},
               "grid": grid}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps({k: v for k, v in payload.items() if k != "grid"}, indent=1))
    return 0 if production == engine_flag else 1


if __name__ == "__main__":
    raise SystemExit(main())
