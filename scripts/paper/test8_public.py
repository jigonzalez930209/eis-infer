#!/usr/bin/env python3
"""Test 8P: blind test of the declared-accuracy rule on public measured networks.

Protocol: ``paper/protocols/test-8-public/PROTOCOL.md`` (frozen before the
sources were downloaded). The bank holds ``truth.csv`` (``id, source, group,
expression``; group A, B or D) and ``spectra/<id>.csv``, frozen with the
SHA-256 of every spectrum in ``spectra.sha256`` before any run.

Each spectrum is run at the default declared accuracy and at the rule
``a = max(RULE_MINIMUM, RULE_FACTOR * eps_KK)`` (``accuracy_window.py``), with
``eps_KK`` the Lin-KK relative residual of the default run; full mode, seed 42,
no uncertainty analysis, no calibration.

    python3 scripts/paper/test8_public.py --bank datasets/banks/test8-public \
        --work <scratch> --out paper/evidence/test-8-public/result.json
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import accuracy_window  # noqa: E402
import physical_set  # noqa: E402

BINARY_SHA256 = "7cdf5e4d1afebbed6c10f0896dce1fa4a510cd129a895a4a4b8b5ffc7c68a904"
DEFAULT = accuracy_window.LEVELS[0]  # 0.3 %: no accuracy flag
SELECTION_STATES = accuracy_window.SELECTION_STATES
WARBURG = re.compile(r"\bW[os]?\d*\b")
GATES = {"Q1_wilson_lower": 0.70, "Q2_share": 0.90, "Q3_max": 1, "Q4_max": 0}


def wilson_lower(k: int, n: int, z: float = 1.959964) -> float:
    if n == 0:
        return 0.0
    p = k / n
    centre = p + z * z / (2 * n)
    margin = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (centre - margin) / (1 + z * z / n)


def score(folder: Path, built: str) -> dict:
    report = json.loads((folder / "final_report.json").read_text())
    schema = json.loads((folder / "report.json").read_text())
    selected = (report.get("decision") or {}).get("selected_circuit") or ""
    ranked = report.get("ranked") or []
    state = ((schema.get("model_set_decision") or {}).get("state")) or ""
    match = bool(physical_set.matches(selected, built, True, lossy=True))
    return {"selected": selected, "state": state, "class": match,
            "canonical": bool(physical_set.matches(selected, built, False)),
            "top5": any(physical_set.matches(e.get("circuit", ""), built, True, lossy=True) for e in ranked[:5]),
            "committed": state in SELECTION_STATES,
            "wrong_commitment": state in SELECTION_STATES and not match,
            "warburg": bool(WARBURG.search(selected)),
            "noise_free": bool((report.get("lin_kk") or {}).get("noise_free")),
            "linkk_rms": (report.get("lin_kk") or {}).get("relative_rms")}


def endpoints(rows: list[dict], arm: str) -> dict:
    gated = [r for r in rows if r["group"] in ("A", "B")]
    every = [r for r in rows if r["group"] in ("A", "B", "D")]
    b = [r for r in rows if r["group"] == "B"]
    d = [r for r in rows if r["group"] == "D"]
    q1 = sum(r[arm]["class"] for r in gated)
    q2 = sum(r[arm]["top5"] for r in gated)
    out = {"G": len(gated),
           "Q1": {"k": q1, "n": len(gated), "wilson_lower": wilson_lower(q1, len(gated))},
           "Q2": {"k": q2, "n": len(gated), "share": q2 / len(gated) if gated else 0.0},
           "Q3": {"wrong": sum(r[arm]["wrong_commitment"] for r in every), "n": len(every)},
           "Q4": {"wrong": sum(r[arm]["wrong_commitment"] for r in b), "n": len(b)},
           "Q5": {"k": sum(r[arm]["warburg"] for r in d), "n": len(d)},
           "canonical": sum(r[arm]["canonical"] for r in gated),
           "committed": sum(r[arm]["committed"] for r in every),
           "noise_free": sum(r[arm]["noise_free"] for r in every)}
    out["pass"] = {"Q1": out["Q1"]["wilson_lower"] >= GATES["Q1_wilson_lower"],
                   "Q2": out["Q2"]["share"] >= GATES["Q2_share"],
                   "Q3": out["Q3"]["wrong"] <= GATES["Q3_max"],
                   "Q4": out["Q4"]["wrong"] <= GATES["Q4_max"],
                   "Q5": out["Q5"]["n"] > 0 and out["Q5"]["k"] == out["Q5"]["n"]}
    out["passed"] = all(out["pass"].values())
    return out


def by(rows: list[dict], key: str, arm: str) -> dict:
    groups = {}
    for r in rows:
        g = groups.setdefault(r[key], {"n": 0, "class": 0, "top5": 0, "wrong_commitment": 0, "committed": 0})
        g["n"] += 1
        for k in ("class", "top5", "wrong_commitment", "committed"):
            g[k] += r[arm][k]
    return groups


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--bank", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    digest = hashlib.sha256(args.binary.read_bytes()).hexdigest()
    if digest != BINARY_SHA256:
        raise SystemExit(f"binary {digest} is not the registered engine {BINARY_SHA256}")
    frozen = dict(line.split()[::-1] for line in (args.bank / "spectra.sha256").read_text().splitlines() if line)
    truth = list(csv.DictReader((args.bank / "truth.csv").open(encoding="utf-8")))
    for record in truth:
        path = args.bank / "spectra" / f"{record['id']}.csv"
        if hashlib.sha256(path.read_bytes()).hexdigest() != frozen.get(f"spectra/{record['id']}.csv"):
            raise SystemExit(f"{path} differs from the frozen hash")

    def run(record: dict, arm: str, level: float) -> None:
        accuracy_window.run(args.binary, args.bank / "spectra" / f"{record['id']}.csv",
                            args.work / arm / record["id"], level, False, "test8p")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda r: run(r, "default", DEFAULT), truth))
    rows = []
    for record in truth:
        row = {**record, "default": score(args.work / "default" / record["id"], record["expression"])}
        rms = row["default"]["linkk_rms"]
        row["rule_level"] = max(accuracy_window.RULE_MINIMUM, accuracy_window.RULE_FACTOR * rms) if rms is not None else None
        rows.append(row)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda r: run(r, "rule", r["rule_level"]), [r for r in rows if r["rule_level"] is not None]))
    for row in rows:
        folder = args.work / "rule" / row["id"]
        row["rule"] = score(folder, row["expression"]) if row["rule_level"] is not None else \
            {k: False for k in ("class", "canonical", "top5", "committed", "wrong_commitment", "warburg", "noise_free")}

    agree = [r for r in rows if r["group"] in ("A", "B") and r["default"]["selected"] == r["rule"]["selected"]]
    differ = [r for r in rows if r["group"] in ("A", "B") and r["default"]["selected"] != r["rule"]["selected"]]
    payload = {"protocol": "paper/protocols/test-8-public/PROTOCOL.md", "binary_sha256": digest,
               "rule": {"factor": accuracy_window.RULE_FACTOR, "minimum": accuracy_window.RULE_MINIMUM},
               "n": len(rows), "rule_runs": endpoints(rows, "rule"), "default_runs": endpoints(rows, "default"),
               "by_group": {arm: by(rows, "group", arm) for arm in ("rule", "default")},
               "by_source": {arm: by(rows, "source", arm) for arm in ("rule", "default")},
               "agreement": {"agree": len(agree), "agree_class": sum(r["rule"]["class"] for r in agree),
                             "differ": len(differ), "differ_rule_class": sum(r["rule"]["class"] for r in differ),
                             "differ_default_class": sum(r["default"]["class"] for r in differ)},
               "rows": rows}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    r = payload["rule_runs"]
    print(f"rule: Q1 {r['Q1']['k']}/{r['Q1']['n']} (lower {r['Q1']['wilson_lower']:.3f})  Q2 {r['Q2']['k']}/{r['Q2']['n']}"
          f"  Q3 {r['Q3']['wrong']}  Q4 {r['Q4']['wrong']}  Q5 {r['Q5']['k']}/{r['Q5']['n']}  "
          f"{'PASS' if r['passed'] else 'FAIL'} {r['pass']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
