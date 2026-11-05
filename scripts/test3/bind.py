#!/usr/bin/env python3
"""Phase 2 of the seal of test 3: bind the candidate engine and the analysis code.

Writes into `paper/manifests/test-3-manifest.json`:
* the SHA-256 of the candidate binary and the commit it was built from;
* the SHA-256 of the analysis code (`analyse.py`, `runs.py`, `endpoints.py`
  and `scripts/evaluation/reports.py`, which provides the canonical function).

`analyse.py open` refuses to run unless the binaries and these files still
match. The binding goes in its own commit, pushed before the opening
(`PROTOCOL.md` §2). Nothing here runs an engine.

    python3 scripts/test3/bind.py --candidate <eis binary>
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANIFEST = ROOT / "paper" / "manifests" / "test-3-manifest.json"
PROTOCOL = ROOT / "paper" / "protocols" / "test-3" / "PROTOCOL.md"
ANALYSIS_FILES = (
    "scripts/test3/analyse.py",
    "scripts/test3/runs.py",
    "scripts/test3/endpoints.py",
    "scripts/evaluation/reports.py",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def analysis_hashes() -> dict[str, str]:
    return {name: sha256(ROOT / name) for name in ANALYSIS_FILES}


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--candidate", required=True, help="the candidate eis binary")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if manifest["status"] != "frozen_unopened":
        raise SystemExit(f"manifest status is {manifest['status']!r}; binding happens once, before the opening")
    if manifest["engines"]["candidate_binary_sha256"] is not None:
        raise SystemExit("a candidate is already bound")
    if sha256(PROTOCOL) != manifest["protocol_sha256"]:
        raise SystemExit("PROTOCOL.md changed since the freeze")
    # The candidate must be reproducible from a commit: no engine change may
    # sit outside version control.
    if git("status", "--porcelain", "--", "crates", "Cargo.toml", "Cargo.lock"):
        raise SystemExit("uncommitted engine changes; commit them and rebuild the candidate first")
    if git("status", "--porcelain", "--", *ANALYSIS_FILES):
        raise SystemExit("uncommitted analysis code; commit it first")

    candidate = Path(args.candidate).resolve()
    manifest["engines"].update({
        "candidate_binary_sha256": sha256(candidate),
        "candidate_source_commit": git("rev-parse", "HEAD"),
        "candidate_binding": "bound by scripts/test3/bind.py",
        "bound_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    })
    manifest["analysis"] = {"sha256": analysis_hashes(), "entry_point": "scripts/test3/analyse.py open"}
    manifest["status"] = "bound_unopened"
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"candidate": str(candidate), **manifest["engines"], **manifest["analysis"]}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
