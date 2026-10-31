#!/usr/bin/env python3
"""Record the reproducible scientific build.

The build script (`scripts/build-eval.sh`) compiles the `eval` profile with
locked dependencies, no default features and the workspace toolchain, then
calls this script. The manifest binds the binary hash to the source commit,
the lockfiles, the compiler triple, the profile and the command.

Usage:
    python3 scripts/evaluation/build_manifest.py \
        --binary target/eval/eis \
        --output docs/paper/build_manifest.json
    python3 scripts/evaluation/build_manifest.py --check
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_BINARY = ROOT / "target" / "eval" / "eis"
DEFAULT_OUTPUT = ROOT / "docs" / "paper" / "build_manifest.json"


def run(*args: str) -> str:
    """Run a command and return its stripped stdout, or ``unknown``."""
    try:
        result = subprocess.run(
            args, cwd=ROOT, check=True, capture_output=True, text=True
        )
        return result.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def sha256(path: Path) -> str | None:
    """SHA-256 of a file, or ``None`` when it does not exist."""
    if not path.exists():
        return None
    return hashlib.sha256(path.read_bytes()).hexdigest()


def target_triple() -> str:
    """Host triple reported by rustc."""
    for line in run("rustc", "-vV").splitlines():
        if line.startswith("host:"):
            return line.split(":", 1)[1].strip()
    return "unknown"


def manifest(binary: Path) -> dict:
    """Build the manifest for one compiled binary."""
    environment_path = ROOT / "docs" / "paper" / "environment-lock.json"
    environment = (
        json.loads(environment_path.read_text(encoding="utf-8"))
        if environment_path.exists()
        else {}
    )
    status = subprocess.run(
        ("git", "status", "--porcelain"),
        cwd=ROOT,
        capture_output=True,
        text=True,
    ).stdout.rstrip()
    return {
        "schema_version": 1,
        "built_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "git_commit": run("git", "rev-parse", "HEAD"),
        "git_dirty": bool(status),
        "dirty_paths": status.splitlines() if status else [],
        "profile": "eval",
        "features": {
            "default": False,
            "gpu": False,
            "command": "cargo build --locked --profile eval --no-default-features -p eis-pipeline --bin eis",
        },
        "compiler": {
            "rustc": run("rustc", "--version"),
            "cargo": run("cargo", "--version"),
            "target_triple": target_triple(),
            "toolchain_file": "rust-toolchain.toml",
            "toolchain_sha256": sha256(ROOT / "rust-toolchain.toml"),
        },
        "lockfiles": {
            "Cargo.lock": sha256(ROOT / "Cargo.lock"),
            "rust-toolchain.toml": sha256(ROOT / "rust-toolchain.toml"),
        },
        "binary": {
            "path": str(binary.relative_to(ROOT)),
            "sha256": sha256(binary),
            "bytes": binary.stat().st_size if binary.exists() else None,
        },
        "environment_lock": {
            "path": "docs/paper/environment-lock.json",
            "sha256": sha256(environment_path),
            "tag": environment.get("tag"),
            "tag_commit": environment.get("tag_commit"),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--binary", type=Path, default=DEFAULT_BINARY)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    binary = args.binary if args.binary.is_absolute() else ROOT / args.binary
    output = args.output if args.output.is_absolute() else ROOT / args.output
    if not binary.is_file():
        print(f"missing binary: {binary}", file=sys.stderr)
        return 2
    payload = manifest(binary)
    if args.check:
        if not output.is_file():
            print(f"missing manifest: {output}", file=sys.stderr)
            return 1
        recorded = json.loads(output.read_text(encoding="utf-8"))
        comparable = ("profile", "features", "lockfiles", "binary")
        differences = [
            key
            for key in comparable
            if recorded.get(key) != payload.get(key)
        ]
        if differences:
            print(
                "stale build manifest: " + ", ".join(differences),
                file=sys.stderr,
            )
            return 1
        print(f"build manifest current: {payload['binary']['sha256']}")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {output.relative_to(ROOT)}")
    print(f"binary sha256: {payload['binary']['sha256']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
