#!/usr/bin/env python3
"""Reorders paper/references.json by first citation (manuscript, then supplement).

    python3 scripts/paper/reference_order.py

Each document numbers its own list by first citation (make_pdf.py), so the
catalogue order only keeps the consistency check simple; entries are moved,
never edited.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import references  # noqa: E402

TEXTS = ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md")


def main() -> int:
    payload = json.loads(references.REFERENCES.read_text(encoding="utf-8"))
    order: list[str] = []
    for relative in TEXTS:
        for match in references.MARKER.finditer((ROOT / relative).read_text(encoding="utf-8")):
            for part in match.group(1).split(";"):
                key = part.strip().lstrip("@").strip()
                if key not in order:
                    order.append(key)
    rank = {key: index for index, key in enumerate(order)}
    payload["entries"].sort(key=lambda entry: rank.get(entry["key"], len(rank)))
    references.REFERENCES.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"ordered {len(payload['entries'])} references ({len(order)} cited)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
