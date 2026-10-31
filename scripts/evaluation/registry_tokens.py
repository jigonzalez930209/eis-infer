#!/usr/bin/env python3
"""Render registry tokens in manuscript text.

A token is ``{{R-IDENTIFIER}}`` for the plain display or
``{{R-IDENTIFIER:ci}}`` for the display with its 95 % interval. Unknown
identifiers are an error: the PDF build must not silently leave a token or
invent a value.

Usage:
    python3 scripts/evaluation/registry_tokens.py --check
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REGISTRY = ROOT / "paper-evaluation" / "registry" / "results_registry.json"
MANUSCRIPT = ROOT / "paper-evaluation" / "manuscript" / "MAIN.md"
TOKEN = re.compile(r"\{\{(R-[A-Z0-9-]+)(:ci)?\}\}")


def load(path: Path = REGISTRY) -> dict[str, dict]:
    """Load the registry as an identifier-to-entry mapping."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    return {entry["id"]: entry for entry in payload["entries"]}


def render(text: str, entries: dict[str, dict]) -> str:
    """Replace every token with its registered display."""
    def replacement(match: re.Match) -> str:
        identifier, with_ci = match.group(1), match.group(2)
        entry = entries.get(identifier)
        if entry is None:
            raise KeyError(f"unknown registry token: {identifier}")
        if with_ci:
            value = entry.get("display_ci") or entry["display"]
        else:
            value = entry["display"]
        return value

    return TOKEN.sub(replacement, text)


def unresolved(text: str, entries: dict[str, dict]) -> list[str]:
    """Return tokens that cannot be resolved."""
    return [
        match.group(0)
        for match in TOKEN.finditer(text)
        if match.group(1) not in entries
    ]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=MANUSCRIPT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    entries = load()
    text = args.input.read_text(encoding="utf-8")
    missing = unresolved(text, entries)
    if missing:
        for token in missing:
            print(f"unresolved token: {token}", file=sys.stderr)
        return 1
    if args.check:
        print(f"tokens resolve: {len(TOKEN.findall(text))}")
        return 0
    print(render(text, entries))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
