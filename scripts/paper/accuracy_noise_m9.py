#!/usr/bin/env python3
"""The noise-floor accuracy rule on the independent-simulator spectra (M9).

M9 spectra carry constant-phase and distributed structure by construction, so
they measure what the rule costs on spectra whose generating circuit is not a
network of ideal parts. For each spectrum the declared accuracy is
``max(RULE_MINIMUM, RULE_FACTOR * Lin-KK relative residual)``, the residual
being read from the default-configuration report of the same spectrum; the
engine then runs with that value for ``--accuracy-floor`` and
``--instrument-accuracy`` and ``--accuracy-all-candidates``.

    python3 scripts/paper/accuracy_noise_m9.py \
        --panel a ~/eis-dev-work/m9/bank ~/eis-dev-work/m9/runs-1dda2ea \
        --panel b ~/eis-dev-work/m9/bank-b ~/eis-dev-work/m9/runs-b-1dda2ea \
        --work <scratch> --out paper/evidence/accuracy-window/m9-noise-rule.json

Full mode, seed 42, no uncertainty analysis. Scoring is exact canonical
topology (top-1) and the generating circuit among the five best.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
import physical_set  # noqa: E402
from accuracy_window import RULE_FACTOR, RULE_MINIMUM  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--panel", nargs=3, action="append", metavar=("NAME", "BANK", "DEFAULT_RUNS"), required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    jobs, rows = [], []
    for name, bank, default_runs in args.panel:
        bank, default_runs = Path(bank).expanduser(), Path(default_runs).expanduser()
        for record in csv.DictReader((bank / "truth.csv").open()):
            report = json.loads((default_runs / record["id"] / "final_report.json").read_text())
            residual = (report.get("lin_kk") or {}).get("relative_rms")
            default = (report.get("decision") or {}).get("selected_circuit") or ""
            level = max(RULE_MINIMUM, RULE_FACTOR * residual)
            output = args.work / name / record["id"]
            rows.append({"panel": name, "id": record["id"], "family": record["label"], "truth": record["expression"],
                         "linkk_rms": residual, "level": level, "default_selected": default,
                         "default_top1": bool(physical_set.matches(default, record["expression"], False))})
            jobs.append((bank / "spectra" / f"{record['id']}.csv", output, level))

    def run(job):
        source, output, level = job
        if (output / "final_report.json").is_file():
            return
        command = [str(args.binary), "analyze", "--input", str(source), "--output", str(output), "--no-uncertainty",
                   "--seed", "42", "--mode", "full", "--accuracy-floor", repr(level),
                   f"--instrument-accuracy={level!r}", "--accuracy-all-candidates"]
        subprocess.run(command, check=True, capture_output=True, text=True,
                       env={**os.environ, "RAYON_NUM_THREADS": "2"})

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(run, jobs))

    for row in rows:
        report = json.loads((args.work / row["panel"] / row["id"] / "final_report.json").read_text())
        selected = (report.get("decision") or {}).get("selected_circuit") or ""
        ranked = [entry.get("circuit", "") for entry in (report.get("ranked") or [])[:5]]
        row.update(selected=selected, top1=bool(physical_set.matches(selected, row["truth"], False)),
                   top5=any(physical_set.matches(circuit, row["truth"], False) for circuit in ranked))
    panels = {}
    for name, _, _ in args.panel:
        members = [row for row in rows if row["panel"] == name]
        panels[name] = {"n": len(members), "default_top1": sum(r["default_top1"] for r in members),
                        "rule_top1": sum(r["top1"] for r in members), "rule_top5": sum(r["top5"] for r in members),
                        "median_level": sorted(r["level"] for r in members)[len(members) // 2]}
    payload = {"rule": {"factor": RULE_FACTOR, "minimum": RULE_MINIMUM}, "panels": panels, "rows": rows}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps(panels, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
