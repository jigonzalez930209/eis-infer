#!/usr/bin/env python3
"""Counts of sealed test 6 for the paper, per arm, from its sealed results.

Reads `paper/evidence/test-6/results.json` (written once by `lab.py open`) and
writes `paper/evidence/test-6/summary.json`; it recomputes nothing but counts.
The paper's engine is the comparator arm of the protocol (the released engine,
c7r); the protocol's engine arm is the instrument-accuracy mode.

    python3 scripts/test6/summary.py
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "paper" / "evidence" / "test-6"
GATED = ("L1", "L2", "L3")
OUT_OF_LIBRARY = ("L4", "L5")
ARMS = {"released": "comparator", "accuracy_mode": "engine"}


def counts(rows: list[dict], keys: tuple[str, ...]) -> dict:
    return {key: {"k": sum(bool(r[key]) for r in rows), "n": len(rows)} for key in keys}


def main() -> int:
    results = json.loads((EVIDENCE / "results.json").read_text(encoding="utf-8"))
    summary = {"source": "results.json", "arms": {}}
    for name, arm in ARMS.items():
        rows = results[arm]["rows"]
        gated = [r for r in rows if r["population"] in GATED]
        known = [r for r in rows if r["constructed"]]
        outside = [r for r in rows if r["population"] in OUT_OF_LIBRARY]
        summary["arms"][name] = {
            "protocol_arm": arm,
            "passes": results[arm]["passes"],
            "gates": {key: value["pass"] for key, value in results[arm]["gates"].items()},
            "gated": counts(gated, ("top1_canonical", "top1_class", "top5_class", "resolved")),
            "known_network": counts(known, ("false_certainty", "resolved")),
            "out_of_library": counts(outside, ("resolved", "top5_class")),
            "all": counts(rows, ("noise_free", "resolved")),
        }
    summary["q1_paired"] = results["q1_paired"]
    (EVIDENCE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary["arms"], indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
