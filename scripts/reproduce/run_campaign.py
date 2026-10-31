#!/usr/bin/env python3
"""Run the frozen engine on one committed campaign sample.

The public release ships the exact input spectra and the aggregate evidence.
This wrapper regenerates the per-spectrum reports from those inputs; it does
not retype or re-rank anything. Use it for a spot check or for a full local
reproduction.

Examples:
    python3 scripts/reproduce/run_campaign.py --campaign datasets/campaigns/stability_100x20 --limit 2
    python3 scripts/reproduce/run_campaign.py --campaign datasets/banks/batterydev500 --mode full
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BINARY = ROOT / "target" / "release" / "eis"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=ROOT / "runs" / "campaign")
    parser.add_argument("--mode", default="quick", choices=["diagnose", "quick", "full"])
    parser.add_argument("--starts", type=int, default=32)
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()
    if not BINARY.is_file():
        raise SystemExit(f"missing binary {BINARY}; run cargo build --release -p eis-pipeline --bin eis")
    campaign = args.campaign if args.campaign.is_absolute() else ROOT / args.campaign
    spectra = sorted(campaign.glob("spectra/*.csv")) or sorted(campaign.glob("*.csv"))
    if args.limit:
        spectra = spectra[: args.limit]
    if not spectra:
        raise SystemExit(f"no CSV spectra under {campaign}")
    args.output.mkdir(parents=True, exist_ok=True)
    rows = []
    for source in spectra:
        name = source.stem
        destination = args.output / name
        destination.mkdir(parents=True, exist_ok=True)
        command = [
            str(BINARY),
            "analyze",
            "--input",
            str(source),
            "--output",
            str(destination),
            "--mode",
            args.mode,
            "--multistarts",
            str(args.starts),
        ]
        process = subprocess.run(command, capture_output=True, text=True, timeout=3600)
        report = destination / "report.json"
        try:
            report_name = str(report.relative_to(ROOT))
        except ValueError:
            report_name = str(report)
        rows.append(
            {
                "source": str(source.relative_to(ROOT)),
                "status": "ok" if process.returncode == 0 else "failed",
                "returncode": process.returncode,
                "report": report_name if report.is_file() else None,
                "report_sha256": sha256(report) if report.is_file() else None,
                "stderr_tail": process.stderr[-500:] if process.returncode != 0 else "",
            }
        )
    payload = {
        "campaign": str(campaign.relative_to(ROOT)),
        "binary": str(BINARY.relative_to(ROOT)),
        "binary_sha256": sha256(BINARY),
        "mode": args.mode,
        "starts": args.starts,
        "spectra": len(rows),
        "ok": sum(1 for row in rows if row["status"] == "ok"),
        "rows": rows,
    }
    (args.output / "manifest.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(f"{payload['ok']}/{payload['spectra']} ok; manifest {args.output / 'manifest.json'}")
    return 0 if payload["ok"] == payload["spectra"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
