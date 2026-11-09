#!/usr/bin/env python3
"""Does the full-spectrum Lin-KK verdict agree with every reported validity state?

The engine runs quality control and Lin-KK (with its sweep-drift test) on the
full ingested spectrum, also with a frequency split. This script runs
``eis diagnose`` (quality control, Lin-KK and DRT on the full ingested spectrum,
no split) on every spectrum of the four re-evaluation sets and reports where
the full-spectrum verdict differs from the stored state. Writes ``paper/evidence/linkk_scope.json``.

Run in the mirror root of the evaluation harness:
    EIS_MIRROR=<mirror> python3 scripts/campaigns_v03/linkk_scope.py --work <scratch dir>
"""

from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
MIRROR = Path(os.environ["EIS_MIRROR"])
BINARY = MIRROR / "target" / "eval" / "eis"
EVIDENCE = REPO / "paper" / "evidence"
SETS = ("first-confirmation", "confirmation-set-a", "confirmation-set-b", "sealed-final-test")


def diagnose(source: Path, out: Path) -> tuple[str | None, bool | None, bool]:
    subprocess.run([str(BINARY), "diagnose", "--input", str(source), "--output", str(out)],
                   capture_output=True, check=False)
    for path in out.rglob("*.json"):
        document = json.loads(path.read_text())
        if isinstance(document, dict) and "lin_kk" in document:
            lin_kk = document["lin_kk"]
            return (lin_kk.get("status"), document.get("quality", {}).get("usable_for_fitting"),
                    bool(lin_kk.get("sweep_drift")))
    return None, None, False


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(MIRROR / "scripts"))
    from development import large_sample  # noqa: E402
    from evaluation import runner  # noqa: E402
    pool = {(row["bank"], row["spectrum_id"]): row for row in large_sample.answered_pool()}
    jobs = []
    for name in SETS:
        with (EVIDENCE / name / "per_spectrum.csv").open(newline="") as handle:
            for row in csv.DictReader(handle):
                jobs.append((name, row, runner.spectrum_path(pool[(row["bank"], row["spectrum_id"])])))

    def run(job):
        name, row, source = job
        key = hashlib.sha1(f"{name}/{row['bank']}/{row['spectrum_id']}".encode()).hexdigest()[:16]
        status, usable, drift = diagnose(source, args.work / key)
        stored_invalid = row["state"] == "data_invalid"
        full_invalid = (usable is False) or status == "fail" or drift
        return name, row, status, drift, stored_invalid, full_invalid

    with ThreadPoolExecutor(os.cpu_count() or 8) as executor:
        results = list(executor.map(run, jobs))
    summary = {"sets": {}, "differences": []}
    for name in SETS:
        rows = [result for result in results if result[0] == name]
        summary["sets"][name] = {
            "spectra": len(rows),
            "full_spectrum_lin_kk": dict(collections.Counter(str(result[2]) for result in rows)),
            "sweep_drift": sum(result[3] for result in rows),
            "stored_data_invalid": sum(result[4] for result in rows),
            "full_spectrum_invalid": sum(result[5] for result in rows),
        }
    summary["differences"] = [
        {"set": name, "bank": row["bank"], "spectrum_id": row["spectrum_id"],
         "stored_state": row["state"], "full_spectrum_lin_kk": status}
        for name, row, status, _, stored, full in results if stored != full
    ]
    summary["notes"] = ("eis diagnose runs quality control, Lin-KK and the sweep-drift test on the full "
                        "ingested spectrum, as the engine does for the stored state.")
    (EVIDENCE / "linkk_scope.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: value for key, value in summary.items() if key != "notes"}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
