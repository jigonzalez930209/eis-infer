#!/usr/bin/env python3
"""Check exact reproducibility of the scientific binary.

Runs the same `eval` binary twice on the same normalised spectrum with the
same seed, mode and thread count, removes only the documented volatile fields
(run id, wall-clock timestamps and duration), and compares the JSON
byte-for-byte. The normalised reports and their hashes are kept under
`paper-evaluation/robustness/build_determinism/`.

Usage:
    python3 scripts/evaluation/determinism_check.py
    python3 scripts/evaluation/determinism_check.py --check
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
OUT = ROOT / "paper-evaluation" / "robustness" / "build_determinism"
MANIFEST = ROOT / "paper-evaluation" / "robustness" / "build_determinism.json"

VOLATILE = {"run_id", "started_at", "duration_ms", "generated_at", "wall_time_ms"}


def sha256(path: Path) -> str:
    """SHA-256 of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _stable(value) -> bytes:
    """Stable compact JSON bytes for one normalised report."""
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def normalise(value):
    """Remove only the documented volatile fields, recursively."""
    if isinstance(value, dict):
        return {
            key: normalise(item)
            for key, item in sorted(value.items())
            if key not in VOLATILE
        }
    if isinstance(value, list):
        return [normalise(item) for item in value]
    return value


def run_once(binary: Path, output: Path) -> tuple[dict, dict]:
    """Run the binary once and return the V1 and V2 reports."""
    command = [
        str(binary),
        "analyze",
        "--input",
        str(INPUT),
        "--output",
        str(output),
        "--mode",
        "quick",
        "--seed",
        "42",
        "--multistarts",
        "32",
        "--no-uncertainty",
    ]
    environment = dict(os.environ)
    environment["RAYON_NUM_THREADS"] = "1"
    process = subprocess.run(
        command,
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=600,
        env=environment,
    )
    if process.returncode != 0:
        raise RuntimeError(
            f"binary failed ({process.returncode}): {process.stderr[-800:]}"
        )
    report = output / "final_report.json"
    schema = output / "report_v2.json"
    if not report.is_file():
        raise RuntimeError(f"missing {report}")
    if not schema.is_file():
        raise RuntimeError(f"missing {schema}")
    return (
        json.loads(report.read_text(encoding="utf-8")),
        json.loads(schema.read_text(encoding="utf-8")),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    if not BINARY.is_file():
        print(f"missing eval binary: {BINARY}", file=sys.stderr)
        return 2
    if not INPUT.is_file():
        print(f"missing input: {INPUT}", file=sys.stderr)
        return 2
    if args.check:
        if not MANIFEST.is_file():
            print(f"missing manifest: {MANIFEST}", file=sys.stderr)
            return 1
        payload = json.loads(MANIFEST.read_text(encoding="utf-8"))
        current = sha256(BINARY)
        if not payload.get("identical") or payload.get("binary_sha256") != current:
            print("determinism manifest is stale or failed", file=sys.stderr)
            return 1
        print(f"determinism manifest current: {current}")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="eis-determinism-") as temporary:
        root = Path(temporary)
        first, first_v2 = run_once(BINARY, root / "run1")
        second, second_v2 = run_once(BINARY, root / "run2")
    first_normal = normalise(first)
    second_normal = normalise(second)
    first_v2_normal = normalise(first_v2)
    second_v2_normal = normalise(second_v2)
    first_bytes = _stable(first_normal)
    second_bytes = _stable(second_normal)
    first_v2_bytes = _stable(first_v2_normal)
    second_v2_bytes = _stable(second_v2_normal)
    (OUT / "run1_normalized.json").write_bytes(first_bytes + b"\n")
    (OUT / "run2_normalized.json").write_bytes(second_bytes + b"\n")
    (OUT / "run1_v2_normalized.json").write_bytes(first_v2_bytes + b"\n")
    (OUT / "run2_v2_normalized.json").write_bytes(second_v2_bytes + b"\n")
    selected = first_normal.get("decision", {}).get("selected_circuit")
    status = first_normal.get("decision", {}).get("status")
    payload = {
        "schema_version": 1,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "binary": str(BINARY.relative_to(ROOT)),
        "binary_sha256": sha256(BINARY),
        "input": str(INPUT.relative_to(ROOT)),
        "input_sha256": sha256(INPUT),
        "command": [
            str(BINARY.relative_to(ROOT)),
            "analyze",
            "--mode",
            "quick",
            "--seed",
            "42",
            "--multistarts",
            "32",
            "--no-uncertainty",
        ],
        "threads": 1,
        "volatile_fields_removed": sorted(VOLATILE),
        "run1_sha256": hashlib.sha256(first_bytes).hexdigest(),
        "run2_sha256": hashlib.sha256(second_bytes).hexdigest(),
        "run1_v2_sha256": hashlib.sha256(first_v2_bytes).hexdigest(),
        "run2_v2_sha256": hashlib.sha256(second_v2_bytes).hexdigest(),
        "identical": first_bytes == second_bytes and first_v2_bytes == second_v2_bytes,
        "v2_identical": first_v2_bytes == second_v2_bytes,
        "selected_circuit": selected,
        "decision_status": status,
    }
    MANIFEST.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: payload[key] for key in (
        "identical", "v2_identical", "binary_sha256", "run1_sha256",
        "run2_sha256", "run1_v2_sha256", "run2_v2_sha256",
        "selected_circuit", "decision_status",
    )}, indent=2))
    return 0 if payload["identical"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
