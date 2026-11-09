#!/usr/bin/env python3
"""Check the chain of the sealed test sets.

Every opening record pins the SHA-256 of its manifest. The pinned bytes are
either the manifest in ``paper/manifests/`` or its sealed original in
``paper/manifests/sealed-originals/``; in the second case the relabelled
copy must sample exactly the same spectra.

Run:
    python3 scripts/paper/seal_check.py
"""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
MANIFESTS = ROOT / "paper" / "manifests"
ORIGINALS = MANIFESTS / "sealed-originals"
SETS = (
    "confirmation-set-a",
    "confirmation-set-b",
    "sealed-final-test",
    "prospective-test",
    "prospective-test-2",
    "test-3",
    "test-4",
    "test-5",
)
PIN_KEYS = ("manifest_sha256", "sealed_manifest_sha256", "sealed_sha256")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check(name: str) -> str | None:
    record = json.loads((MANIFESTS / f"{name}-opened.json").read_text(encoding="utf-8"))
    pin = next((record[key] for key in PIN_KEYS if key in record), None)
    if pin is None:
        return f"{name}: the opening record pins no manifest"
    copy = MANIFESTS / f"{name}-manifest.json"
    if sha256(copy) == pin:
        return None
    original = ORIGINALS / copy.name
    if not original.is_file():
        return f"{name}: the manifest does not match its pin and no sealed original exists"
    if sha256(original) != pin:
        return f"{name}: neither the manifest nor its sealed original matches the pin"
    sample = lambda path: json.loads(path.read_text(encoding="utf-8"))["spectra"]
    if sample(copy) != sample(original):
        return f"{name}: the relabelled manifest samples other spectra than the sealed original"
    return None


def main() -> int:
    problems = [problem for problem in map(check, SETS) if problem]
    for problem in problems:
        print(problem, file=sys.stderr)
    if problems:
        return 1
    print(f"sealed chain: {len(SETS)} opening records match their manifests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
