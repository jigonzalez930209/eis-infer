#!/usr/bin/env python3
"""Thread-count determinism check for the scientific binary.

Runs the same input and seed under RAYON_NUM_THREADS = 1, 2, 4 and 8 and
compares the normalized V1/V2 reports. The seed derivation does not consult
the thread pool; this is the end-to-end check.

Run:
    python3 scripts/evaluation/thread_determinism.py
    python3 scripts/evaluation/thread_determinism.py --check
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BINARY = ROOT / "target" / "eval" / "eis"
INPUT = (
    ROOT
    / "paper-evaluation"
    / "reproduction_capsule"
    / "smoke"
    / "synthetic"
    / "normalized_spectrum.csv"
)
OUT = ROOT / "paper-evaluation" / "robustness" / "thread_determinism.json"
VOLATILE = {"run_id", "started_at", "duration_ms", "generated_at", "wall_time_ms"}


def normalise(value):
    """Remove only documented volatile fields."""
    if isinstance(value, dict):
        return {
            key: normalise(item)
            for key, item in sorted(value.items())
            if key not in VOLATILE
        }
    if isinstance(value, list):
        return [normalise(item) for item in value]
    return value


def stable(value) -> bytes:
    """Stable compact JSON bytes."""
    return json.dumps(
        normalise(value), ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def run(threads: int, output: Path) -> tuple[bytes, bytes]:
    """Run one thread count and return normalized V1/V2 bytes."""
    environment = dict(os.environ)
    environment["RAYON_NUM_THREADS"] = str(threads)
    command = [
        str(BINARY),
        "analyze",
        "--input",
        str(INPUT),
        "--output",
        str(output),
        "--mode",
        "quick",
        "--seed",
        "42",
        "--derived-seeds",
        "--no-uncertainty",
    ]
    process = subprocess.run(
        command, cwd=ROOT, capture_output=True, text=True, env=environment, timeout=600
    )
    if process.returncode != 0:
        raise RuntimeError(process.stderr[-800:])
    v1 = json.loads((output / "final_report.json").read_text(encoding="utf-8"))
    v2 = json.loads((output / "report_v2.json").read_text(encoding="utf-8"))
    return stable(v1), stable(v2)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not BINARY.is_file():
        print(f"missing eval binary: {BINARY}", file=sys.stderr)
        return 2
    if args.check:
        if not OUT.is_file():
            print(f"missing {OUT}", file=sys.stderr)
            return 1
        payload = json.loads(OUT.read_text(encoding="utf-8"))
        if not payload.get("identical") or payload.get("binary_sha256") != hashlib.sha256(
            BINARY.read_bytes()
        ).hexdigest():
            print("thread determinism manifest is stale or failed", file=sys.stderr)
            return 1
        print("thread determinism manifest current")
        return 0
    with tempfile.TemporaryDirectory(prefix="eis-threads-") as temporary:
        base = Path(temporary)
        results = {threads: run(threads, base / f"run-{threads}") for threads in (1, 2, 4, 8)}
    hashes = {
        f"v1_{threads}": hashlib.sha256(pair[0]).hexdigest()
        for threads, pair in results.items()
    }
    hashes.update(
        {
            f"v2_{threads}": hashlib.sha256(pair[1]).hexdigest()
            for threads, pair in results.items()
        }
    )
    v1 = {pair[0] for pair in results.values()}
    v2 = {pair[1] for pair in results.values()}
    payload = {
        "schema_version": 1,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "binary_sha256": hashlib.sha256(BINARY.read_bytes()).hexdigest(),
        "threads": [1, 2, 4, 8],
        "v1_identical": len(v1) == 1,
        "v2_identical": len(v2) == 1,
        "identical": len(v1) == 1 and len(v2) == 1,
        "hashes": hashes,
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))
    return 0 if payload["identical"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
