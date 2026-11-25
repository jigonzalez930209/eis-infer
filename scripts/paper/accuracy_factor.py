#!/usr/bin/env python3
"""Sensitivity of the noise-floor rule to its factor, and leave-one-network-out.

The noise rule of ``accuracy_window.py`` declares, before any circuit is
fitted, a = max(RULE_MINIMUM, k x Lin-KK relative residual) with k = 3, a
factor set after the laboratory spectra were seen. This script reruns the rule
at every factor of FACTORS on every dummy-cell spectrum that has a default run
in ``summary.json`` and reports, per arm and factor, the built-class and
canonical matches and the wrong commitments.

Leave-one-network-out: for each laboratory network (the sweeps of one built network), the factor is chosen on the other networks of the same arm
(most class matches, then fewest wrong commitments, then the smallest factor)
and scored on the held-out network alone. The held-out total estimates the
rule with its factor chosen without the spectra it is scored on.

    python3 scripts/paper/accuracy_factor.py --work <disk dir> \
        --out paper/evidence/accuracy-window/factor-sensitivity.json

Engine ``be536a4``, full mode, seed 42, no uncertainty analysis. Exploratory.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
import accuracy_window as aw  # noqa: E402

FACTORS = [1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 7.0]
LAB_ARMS = {"lab-calibrated", "lab-raw", "lab-earlier"}


def network(identifier: str) -> str:
    """The built network of a sweep: test-7 ids end in ``_S<sweep>_14-Pot_Z``."""
    match = re.match(r"(.+?)_S\d+_14-Pot", identifier)
    return match.group(1) if match else identifier.rsplit("_", 1)[0]


def choose(rows: list[dict]) -> float:
    def key(factor: float):
        scored = [row["factors"][f"{factor:g}"] for row in rows]
        return (-sum(s["class"] for s in scored), sum(s["false_certainty"] for s in scored), factor)
    return min(FACTORS, key=key)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--summary", type=Path, default=ROOT / "paper/evidence/accuracy-window/summary.json")
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()

    summary = json.loads(args.summary.read_text())
    arms = {arm: (bank, calibrated) for arm, bank, calibrated, _ in aw.ARMS}
    rows, jobs = [], []
    for row in summary["rows"]:
        if row.get("linkk_rms") is None or "noise_rule" not in row:
            continue
        bank, calibrated = arms[row["arm"]]
        source = ROOT / "datasets/banks" / bank / "spectra" / f"{row['id']}.csv"
        item = {"arm": row["arm"], "id": row["id"], "built": row["built"],
                "linkk_rms": row["linkk_rms"], "levels": {}}
        for factor in FACTORS:
            level = max(aw.RULE_MINIMUM, factor * row["linkk_rms"])
            item["levels"][f"{factor:g}"] = level
            jobs.append((source, args.work / row["arm"] / f"k{factor:g}" / row["id"], level, calibrated, row["arm"]))
        rows.append(item)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: aw.run(args.binary, *job), jobs))

    def score(folder: Path, built: str) -> dict:
        report = json.loads((folder / "final_report.json").read_text())
        schema = json.loads((folder / "report.json").read_text())
        selected = (report.get("decision") or {}).get("selected_circuit") or ""
        state = ((schema.get("model_set_decision") or {}).get("state")) or ""
        match = bool(aw.physical_set.matches(selected, built, True, lossy=True))
        return {"selected": selected, "state": state, "class": match,
                "canonical": bool(aw.physical_set.matches(selected, built, False)),
                "false_certainty": (not match) and state in aw.SELECTION_STATES}

    for item in rows:
        item["factors"] = {f"{factor:g}": score(args.work / item["arm"] / f"k{factor:g}" / item["id"], item["built"])
                           for factor in FACTORS}

    by_arm = {}
    for arm in dict.fromkeys(item["arm"] for item in rows):
        members = [item for item in rows if item["arm"] == arm]
        block = {"n": len(members), "factors": {}}
        for factor in FACTORS:
            scored = [item["factors"][f"{factor:g}"] for item in members]
            block["factors"][f"{factor:g}"] = {key: sum(s[key] for s in scored)
                                               for key in ("class", "canonical", "false_certainty")}
        if arm in LAB_ARMS:
            held = []
            for name in sorted({network(item["id"]) for item in members}):
                train = [item for item in members if network(item["id"]) != name]
                test = [item for item in members if network(item["id"]) == name]
                factor = choose(train)
                scored = [item["factors"][f"{factor:g}"] for item in test]
                held.append({"network": name, "factor": factor, "n": len(test),
                             "class": sum(s["class"] for s in scored),
                             "false_certainty": sum(s["false_certainty"] for s in scored)})
            block["leave_one_network_out"] = {
                "networks": held,
                "class": sum(h["class"] for h in held),
                "false_certainty": sum(h["false_certainty"] for h in held),
                "factors_chosen": sorted({h["factor"] for h in held}),
            }
        by_arm[arm] = block

    payload = {"factors": FACTORS, "minimum": aw.RULE_MINIMUM, "arms": by_arm, "rows": rows}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    for arm, block in by_arm.items():
        print(arm, block["n"], " ".join(f"k{k}:{v['class']}/{v['false_certainty']}" for k, v in block["factors"].items()),
              block.get("leave_one_network_out", {}).get("class"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
