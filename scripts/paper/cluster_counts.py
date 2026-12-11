#!/usr/bin/env python3
"""Dummy-cell results counted by network or device rather than by sweep.

Sweeps of one network (test 7, three each) or one device (test 8P, 388
sweeps of a single commercial dummy cell) are not independent cells. This
script counts, for each rule, the networks or devices whose sweeps match the
built class in the majority, and those with any wrong commitment, beside the
per-sweep counts the paper reports.

    python3 scripts/paper/cluster_counts.py --out paper/evidence/engine/cluster-counts.json
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMMITMENTS = {"stable_selection", "ambiguous_selection"}


def network_of(row_id: str) -> str:
    """Network name of a test-7 sweep id (n1_1, N1_1_S2_14-Pot_Z, N2_3, N4_S1_14-Pot_Z)."""
    upper = row_id.upper()
    if "_S" in upper:
        return upper.split("_S")[0]
    return upper.rsplit("_", 1)[0]


def clusters(items: list[tuple[str, bool, bool]]) -> dict:
    """items: (cluster, class match, wrong commitment) per sweep."""
    groups: dict[str, list[tuple[bool, bool]]] = defaultdict(list)
    for key, match, wrong in items:
        groups[key].append((match, wrong))
    return {
        "sweeps": len(items),
        "sweeps_class": sum(m for _, m, _ in items),
        "clusters": len(groups),
        "clusters_majority_class": sum(2 * sum(m for m, _ in g) > len(g) for g in groups.values()),
        "clusters_all_class": sum(all(m for m, _ in g) for g in groups.values()),
        "clusters_with_wrong_commitment": sum(any(w for _, w in g) for g in groups.values()),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    payload: dict = {}

    t7 = json.loads((ROOT / "paper/evidence/test-7/results.json").read_text(encoding="utf-8"))["rows"]
    payload["test7_default"] = clusters([(r["population"], r["top1_class"],
                                          r["state"] in COMMITMENTS and not r["top1_class"]) for r in t7])
    gated = [r for r in t7 if r["population"] in {"N1", "N2", "N3", "N4", "N5"}]
    payload["test7_default_gated"] = clusters([(r["population"], r["top1_class"],
                                                r["state"] in COMMITMENTS and not r["top1_class"]) for r in gated])

    window = json.loads((ROOT / "paper/evidence/accuracy-window/summary.json").read_text(encoding="utf-8"))["rows"]
    for arm in ("lab-calibrated", "lab-raw"):
        for rule in ("chain_rule", "noise_rule"):
            rows = [r for r in window if r["arm"] == arm and r.get(rule)]
            if rows:
                payload[f"{arm}/{rule}"] = clusters([(network_of(r["id"]), r[rule]["class"],
                                                      r[rule]["state"] in COMMITMENTS and not r[rule]["class"])
                                                     for r in rows])

    t8 = json.loads((ROOT / "paper/evidence/test-8-public/result.json").read_text(encoding="utf-8"))["rows"]
    rc = [r for r in t8 if r["group"] == "A"]
    for mode in ("rule", "default"):
        payload[f"test8p_{mode}"] = clusters([("udc" if r["source"] == "P1" else r["id"], r[mode]["class"],
                                               r[mode]["wrong_commitment"]) for r in rc])
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
