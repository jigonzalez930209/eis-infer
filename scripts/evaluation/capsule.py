#!/usr/bin/env python3
"""N1–N2 — reproduction capsule smoke test.

Runs the frozen binary on three spectra (synthetic, labelled real, external
unlabelled), verifies that the expected artefacts exist (the twelve V1 files
plus `report_v2.json`), hashes them and writes the capsule manifest. The full
evaluation is a separate, longer command list in the capsule README.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation" / "reproduction_capsule"
EVAL_BINARY = ROOT / "target" / "eval" / "eis"
RELEASE_BINARY = ROOT / "target" / "release" / "eis"
BINARY = EVAL_BINARY if EVAL_BINARY.exists() else RELEASE_BINARY
TAG = "jes-eval-freeze-2026-10-26"

SPECTRA = [
    (
        "synthetic",
        ROOT / "benchmarks" / "frozen500" / "pipeline" / "spectra" / "debye-00.csv",
    ),
    (
        "labelled-real",
        ROOT / "benchmarks" / "batterydev500" / "pipeline" / "spectra" / "L-R-RCPE-000.csv",
    ),
    (
        "external-unlabelled",
        ROOT / "benchmarks" / "cobalt-corrosion" / "pipeline-holdout" / "spectra"
        / "0.3NaCl-2024-04-19.csv",
    ),
]

ARTEFACTS = [
    "final_report.json",
    "final_report.md",
    "quality_report.json",
    "candidates.json",
    "drt.json",
    "ml_predictions.json",
    "kk_residuals.csv",
    "normalized_spectrum.csv",
    "run_config.yaml",
    "run_manifest.json",
    "report_v2.json",
    "fits",
    "uncertainty",
]


def sha256(path: Path) -> str:
    if path.is_dir():
        digest = hashlib.sha256()
        for child in sorted(path.rglob("*")):
            if child.is_file():
                digest.update(str(child.relative_to(path)).encode())
                digest.update(child.read_bytes())
        return digest.hexdigest()
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    if not BINARY.exists():
        raise SystemExit(f"missing frozen binary {BINARY}")
    OUT.mkdir(parents=True, exist_ok=True)
    smoke = OUT / "smoke"
    smoke.mkdir(exist_ok=True)
    results = []
    for name, source in SPECTRA:
        if not source.exists():
            results.append({"name": name, "source": str(source), "status": "missing-source"})
            continue
        output = smoke / name
        output.mkdir(parents=True, exist_ok=True)
        process = subprocess.run(
            [
                str(BINARY),
                "analyze",
                "--input",
                str(source),
                "--output",
                str(output),
            ],
            capture_output=True,
            text=True,
            timeout=600,
        )
        present = {artefact: (output / artefact).exists() for artefact in ARTEFACTS}
        hashes = {
            artefact: sha256(output / artefact)
            for artefact, exists in present.items()
            if exists
        }
        results.append(
            {
                "name": name,
                "source": str(source.relative_to(ROOT)),
                "status": "ok" if process.returncode == 0 else "failed",
                "returncode": process.returncode,
                "artefacts": present,
                "all_artifacts_present": all(present.values()),
                "all_twelve_present": all(present.values()),
                "hashes": hashes,
                "stderr_tail": process.stderr[-500:] if process.returncode != 0 else "",
            }
        )
    payload = {
        "tag": TAG,
        "binary": str(BINARY.relative_to(ROOT)),
        "binary_sha256": sha256(BINARY),
        "spectra": results,
        "smoke_ok": all(entry.get("all_artifacts_present") for entry in results),
        "commands": {
            "smoke": "python3 scripts/evaluation/capsule.py",
            "normalise": "python3 scripts/evaluation/run.py all",
            "tables": "python3 scripts/evaluation/tables.py --write",
            "sensitivity": "python3 scripts/evaluation/sensitivity.py --write",
            "statistics": "python3 -m scripts.evaluation.denominators --write",
        },
    }
    (OUT / "manifest.json").write_text(json.dumps(payload, indent=2) + "\n")
    print(json.dumps({entry["name"]: entry["status"] for entry in results}, indent=2))
    print(f"smoke_ok={payload['smoke_ok']}")
    return 0 if payload["smoke_ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
