#!/usr/bin/env python3
"""Checks that the paper pipeline reads only from inside the repository.

Scans the scripts that build the manuscript (figures, tables, PDF, registry,
references, checksums) for absolute or home-relative paths and for references
to the v0.2 archive. A non-zero exit means the paper cannot be rebuilt on a
machine that does not have those locations.

    python3 scripts/paper/selfcontained.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGETS = sorted((ROOT / "scripts" / "paper").glob("*.py"))
FORBIDDEN = re.compile(r"/home/|/Users/|~/|Downloads|eis-mirror|eis-infer-rs-v0\.2|/tmp/")


def scan() -> list[str]:
    problems = []
    for path in TARGETS:
        if path.name == "selfcontained.py":
            continue
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if FORBIDDEN.search(line):
                problems.append(f"{path.relative_to(ROOT)}:{number}: {line.strip()[:120]}")
    return problems


def main() -> int:
    problems = scan()
    if problems:
        print("paper pipeline reads outside the repository:")
        print("\n".join(problems))
        return 1
    print(f"paper pipeline self-contained: {len(TARGETS)} scripts checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
