#!/usr/bin/env python3
"""Cross-checks between the manuscript, the registry and the evidence.

The registry gate only proves that tokens resolve. This module checks the
properties that a resolving token does not guarantee:

* every rate numerator is stored in a source file of its entry, or the entry
  carries a ``derivation`` that says how it was obtained;
* a class-agreement count is not below the canonical count unless the entry
  declares that the two are not nested;
* the manuscript prose does not retype a registry count (``k/n``) that has a
  token;
* every reference is cited and the numbering follows first appearance.

Usage:
    python3 scripts/paper/consistency.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import references  # noqa: E402

REGISTRY = ROOT / "paper" / "results_registry.json"
TEXTS = ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md")
MIN_DENOMINATOR = 100


def entries() -> dict[str, dict]:
    payload = json.loads(REGISTRY.read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in payload["entries"]}


def stored(entry: dict) -> bool:
    """Whether the numerator appears verbatim in one of the source files."""
    pattern = re.compile(r"(?<![\d.])%d(?![\d])" % entry["numerator"])
    for relative in entry["source"]["files"]:
        path = ROOT / relative
        if path.is_file() and pattern.search(path.read_text(encoding="utf-8", errors="replace")):
            return True
    return False


def check_numerators(registry: dict[str, dict]) -> list[str]:
    problems = []
    for identifier, entry in registry.items():
        if entry.get("numerator") is None or entry.get("derivation"):
            continue
        if not stored(entry):
            problems.append(f"{identifier}: numerator {entry['numerator']} is not in its sources and has no derivation")
    return problems


def check_nesting(registry: dict[str, dict]) -> list[str]:
    problems = []
    pairs = (("R-SEED-CLASS", "R-SEED-CANONICAL"),)
    for narrow, wide in pairs:
        if narrow in registry and wide in registry:
            small, large = registry[narrow], registry[wide]
            if small["numerator"] < large["numerator"] and "not nested" not in small.get("notes", ""):
                problems.append(f"{narrow} is below {wide} without a 'not nested' note")
    return problems


def check_retyped(registry: dict[str, dict]) -> list[str]:
    """Counts in the prose that a token could carry verbatim (display ``k/n``)."""
    problems = []
    needles = {}
    for identifier, entry in registry.items():
        k, n = entry.get("numerator"), entry.get("denominator")
        plain = entry.get("display") == f"{k}/{n}"
        if plain and n >= MIN_DENOMINATOR:
            needles.setdefault(f"{k}/{n}", []).append(identifier)
    for relative in TEXTS:
        text = (ROOT / relative).read_text(encoding="utf-8")
        text = re.sub(r"\{\{R-[A-Z0-9-]+(?::ci)?\}\}", "", text)
        prose = "\n".join(line for line in text.splitlines() if not line.startswith("|"))
        for needle, ids in needles.items():
            if re.search(r"(?<![\d/])%s(?![\d/])" % re.escape(needle), prose):
                problems.append(f"{relative}: retyped {needle} (token {ids[0]})")
    return problems


def check_references() -> list[str]:
    catalogue = references.load()
    keys = [entry["key"] for entry in catalogue["entries"]]
    order, problems = [], []
    for relative in TEXTS:
        text = (ROOT / relative).read_text(encoding="utf-8")
        for marker in references.MARKER.finditer(text):
            for raw in marker.group(1).split(";"):
                key = raw.strip().lstrip("@").strip()
                if key not in order:
                    order.append(key)
    uncited = [key for key in keys if key not in order]
    if uncited:
        problems.append(f"uncited references: {uncited}")
    if [key for key in keys if key in order] != order:
        problems.append("reference numbers do not follow first appearance")
    return problems


def main() -> int:
    registry = entries()
    problems = (
        check_numerators(registry)
        + check_nesting(registry)
        + check_retyped(registry)
        + check_references()
    )
    for problem in problems:
        print(f"FAIL: {problem}", file=sys.stderr)
    if problems:
        return 1
    print("consistency: numerators, nesting, retyped counts and references")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
