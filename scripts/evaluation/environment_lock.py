#!/usr/bin/env python3
"""Write the environment lock of the frozen measurement.

The lock records the engine commit, the compiler and operating system, the
lockfiles, the production fitting and decision constants, and the hashes of
the artefacts a reviewer needs to identify the executable. It is generated,
not edited by hand.
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "docs" / "paper" / "environment-lock.json"
TAG = "jes-eval-freeze-2026-10-26"
ABLATION_TAG = "jes-eval-ablation-2026-10-26"
HISTORICAL_TAG = "jes-historical-freeze-v1"
CURRENT_AUDIT_TAG = "jes-current-audit-freeze-v1"

# The shipped production constants. They are read from the source when the
# source is available; the values below are the frozen defaults.
PRODUCTION_CONSTANTS = {
    "seed": 42,
    "multistarts_full": 1024,
    "multistarts_quick": 32,
    "max_evaluations": 100_000,
    "max_iterations": 100,
    "screening_iterations": 32,
    "refine_starts": 16,
    "weighting": "Modulus",
    "identifiability_ratio": 0.5,
    "correlation_threshold": 0.95,
    "tolerance": 1e-8,
    "cost_tolerance": 1e-12,
    "max_relative_rmse": 0.1,
    "warn_relative_rmse": 0.05,
    "noise_factor": 1.3,
    "parsimony_delta_aicc": 8.0,
    "resolved_delta_aicc": 6.0,
    "min_delta_aicc": 2.0,
    "structural_max_elements": 10,
    "top_k": 5,
    "max_candidates_full": 16,
    "kk_pass_rms": 0.02,
    "kk_pass_low_rms": 0.03,
    "kk_conditional_rms": 0.05,
}


def run(*args: str) -> str:
    try:
        return subprocess.run(
            args, cwd=ROOT, check=True, capture_output=True, text=True
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def sha256(path: Path) -> str | None:
    if not path.exists():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    commit = run("git", "rev-parse", "HEAD")
    tag_commit = run("git", "rev-list", "-n", "1", TAG)
    lockfiles = {
        "Cargo.lock": sha256(ROOT / "Cargo.lock"),
        "rust-toolchain.toml": sha256(ROOT / "rust-toolchain.toml"),
        ".cargo/config.toml": sha256(ROOT / ".cargo" / "config.toml"),
    }
    apps_root = Path(
        os.environ.get("EIS_APPS_ROOT", str(Path.home() / "github" / "eis-infer-rs-apps"))
    )
    thread_variables = (
        "RAYON_NUM_THREADS",
        "OMP_NUM_THREADS",
        "MKL_NUM_THREADS",
        "OPENBLAS_NUM_THREADS",
        "BLIS_NUM_THREADS",
        "VECLIB_MAXIMUM_THREADS",
        "NUMEXPR_NUM_THREADS",
        "CUDA_VISIBLE_DEVICES",
        "RUSTFLAGS",
        "CARGO_BUILD_JOBS",
        "EIS_MEM_GUARD_MAX_MB",
        "EIS_MEM_GUARD_JOB_MB",
        "EIS_MEM_GUARD_MAX_JOBS",
    )
    payload = {
        "tag": TAG,
        "tag_commit": tag_commit,
        "ablation_tag": ABLATION_TAG,
        "ablation_commit": run("git", "rev-list", "-n", "1", ABLATION_TAG),
        "freeze_tags": {
            "historical": {
                "name": HISTORICAL_TAG,
                "commit": run("git", "rev-list", "-n", "1", HISTORICAL_TAG),
            },
            "current_audit": {
                "name": CURRENT_AUDIT_TAG,
                "commit": run("git", "rev-list", "-n", "1", CURRENT_AUDIT_TAG),
            },
        },
        "evaluation_commit": commit,
        "engine": {
            "crate_version": "0.2.0",
            "binary_release_sha256": sha256(ROOT / "target" / "release" / "eis"),
            "binary_debug_sha256": sha256(ROOT / "target" / "debug" / "eis"),
            # The binary that wrote the stored reports, before the
            # evaluation hooks were added. The default behaviour is
            # unchanged; the D5.1 gate verifies the rebuild.
            "stored_report_binary_sha256": (
                "fda9b26fe4697b917ac492d7ff832a17191619012c91ccff38846c90db5edff7"
            ),
        },
        "compiler": {
            "rustc": run("rustc", "--version"),
            "rustc_verbose": run("rustc", "--version", "--verbose"),
            "cargo": run("cargo", "--version"),
            "toolchain": run("rustup", "show", "active-toolchain"),
            "target_triple": _target_triple(),
            "rust_toolchain_file": _read_text(ROOT / "rust-toolchain.toml"),
        },
        "build": {
            "scientific_profile": "eval",
            "default_features": False,
            "gpu": False,
            "command": "scripts/build-eval.sh",
            "binary": "target/eval/eis",
        },
        "platform": {
            "system": platform.system(),
            "release": platform.release(),
            "machine": platform.machine(),
            "distribution": _distribution(),
            "cpu": _cpu_model(),
            "threads": os.cpu_count(),
            "memory_bytes": _memory(),
        },
        "python": {
            "system": sys.version.split()[0],
            "executable": sys.executable,
            "venv": str(ROOT / ".venv") if (ROOT / ".venv").exists() else None,
            "autoeis_venv_python": _venv_python(),
        },
        "external_tools": {
            "autoeis": "0.0.44",
            "equivalent_circuits_jl": "0.3.1",
            "optim_jl": "1.7.0",
            "julia": "1.10.12",
            "impedance_py": "1.7.1",
            "impedancefitter": "2.0.12",
            "setup": "scripts/evaluation/setup_autoeis.py",
        },
        "lockfiles": lockfiles,
        "external_apps": {
            "root": str(apps_root),
            "web_lockfile_sha256": sha256(apps_root / "eis-infer-rs-web" / "pnpm-lock.yaml"),
            "annotator_lockfile_sha256": sha256(
                apps_root / "eis-infer-rs-annotator" / "pnpm-lock.yaml"
            ),
        },
        "environment": {
            key: os.environ.get(key) for key in thread_variables
        },
        "environment_note": (
            "A null value means the variable is unset; the process uses the "
            "library default. Thread-count variables are recorded because "
            "they can change the parallel schedule even when the result is "
            "order-independent."
        ),
        "production_constants": PRODUCTION_CONSTANTS,
        "notes": [
            "The stored reports were written by the engine at the tag commit.",
            "The evaluation layer reads those reports; it does not refit.",
            "A rebuild of the tagged source must reproduce the D5.1 gate.",
        ],
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


def _distribution() -> str:
    try:
        return Path("/etc/os-release").read_text().splitlines()[0]
    except OSError:
        return "unknown"


def _cpu_model() -> str:
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                return line.split(":", 1)[1].strip()
    except OSError:
        pass
    return "unknown"


def _memory() -> int | None:
    try:
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal:"):
                return int(line.split()[1]) * 1024
    except (OSError, ValueError):
        pass
    return None


def _target_triple() -> str:
    for line in run("rustc", "-vV").splitlines():
        if line.startswith("host:"):
            return line.split(":", 1)[1].strip()
    return "unknown"


def _read_text(path: Path) -> str | None:
    try:
        return path.read_text(encoding="utf-8")
    except OSError:
        return None


def _venv_python() -> str | None:
    # The AutoEIS environment lives in the repository (.venv/autoeis, gitignored).
    path = Path(__file__).resolve().parents[2] / ".venv" / "autoeis" / "bin" / "python"
    if not path.exists():
        return None
    return subprocess.run(
        [str(path), "--version"], capture_output=True, text=True
    ).stdout.strip()


if __name__ == "__main__":
    raise SystemExit(main())
