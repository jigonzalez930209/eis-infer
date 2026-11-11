#!/usr/bin/env python3
"""Seed stability by layer, and the cause of each change of the selected circuit.

Reads stored single-seed reports (no refit) of the critical 100 x 20 campaign,
the fixed-pool rerun of it (`scripts/review/union_rerun.py`), the 300 x 11
design campaign and the 150 x 11 replication campaign, and writes
`paper/evidence/review/stability_layers.json`.

Every topology is compared by `scripts/evaluation/reports.canonical`, the
convention of the results registry. Layers, each "stable" when identical in
every seed of a spectrum:

* `selected`: the selected circuit, after the parsimony window (the registry's
  "canonical Top-1" of the design and replication samples);
* `raw_rank_k`: the circuit at rank k of the raw Top-5 (AICc order, before the
  parsimony window), k = 1..5; `raw_rank_1` is the registry's raw Top-1 of the
  critical campaign;
* `raw_top5_set`: the raw Top-5 as a set (the engine's admissible Top-5, the
  registry's Top-5 of the critical campaign);
* `ranked_top5_set`: the first five distinct circuits of the full stored
  ranking (the registry's Top-5 of the design and replication samples, which
  can include circuits that are not admissible);
* `support_set`: the canonical topologies of the cascade's support set, as
  `eis reclassify` evaluates it (needs EIS_BIN; skipped otherwise).

Cause of a change of the selected circuit between two seeds a and b, over
ordered pairs (each unordered pair with a change counts twice), with w_a the
selected circuit of a:

* `not_generated`: w_a was never fitted in b;
* `not_certified`: it was fitted in b but not certified there;
* `ranked_lower_new_candidate`: it was certified in b, and b's selection w_b
  was not certified in a (b's search found a candidate that a lacked);
* `ranked_lower_same_candidates`: both were certified in both seeds; the
  deterministic criterion ordered them differently because their fitted values
  differ between the seeds.

The unordered count of pairs with a change equals the pairs that the engine's
causal taxonomy (Table 4) classifies as candidate-set or AICc-order changes.

    EIS_MIRROR=<mirror> [EIS_BIN=target/release/eis] python3 scripts/review/stability_layers.py
"""

from __future__ import annotations

import collections
import itertools
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))
import reports  # noqa: E402

OUT = ROOT / "paper" / "evidence" / "review" / "stability_layers.json"
K = 5


def ranked_top5(final: dict) -> list[str]:
    seen: list[str] = []
    for entry in final.get("ranked") or []:
        if entry.get("discarded") is not None:
            continue
        canonical = reports.canonical(entry.get("circuit") or "")
        if canonical not in seen:
            seen.append(canonical)
        if len(seen) == K:
            break
    return seen


def support(binary: Path | None, path: Path) -> list[str] | None:
    """Canonical topologies of the cascade's support set, from `eis reclassify`."""
    if binary is None:
        return None
    result = subprocess.run([str(binary), "reclassify", "--input", str(path)],
                            capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{path}: {result.stderr.strip()}")
    members = (json.loads(result.stdout).get("conditions") or {}).get("support_members") or []
    return sorted({reports.canonical(circuit) for circuit in members})


def summary(path: Path, binary: Path | None) -> dict:
    report = json.loads(path.read_text())
    final_path = path.parent / "final_report.json"
    final = json.loads(final_path.read_text()) if final_path.is_file() else {}
    raw = [reports.canonical(m["circuit"]) for m in report["ranking"]["raw_top5"]["models"]]
    certified = {reports.canonical(a["circuit"]) for a in report["fit"]["attempts"] if a.get("fit_certified")}
    return {
        "selected": reports.canonical(report["decision"].get("selected_circuit") or ""),
        "raw": raw,
        "ranked": ranked_top5(final) if final else None,
        "support": support(binary, path),
        "fitted": {reports.canonical(m["circuit"]) for m in report["fit"]["fitted"]},
        "certified": certified,
    }


def analyse(groups: dict[str, list[dict]]) -> dict:
    stable = collections.Counter()
    causes = collections.Counter()
    for runs in groups.values():
        same = lambda key: len({json.dumps(key(r)) for r in runs}) == 1
        stable["selected"] += same(lambda r: r["selected"])
        stable["raw_top5_set"] += same(lambda r: sorted(set(r["raw"])))
        if all(r["ranked"] is not None for r in runs):
            stable["ranked_top5_set"] += same(lambda r: sorted(r["ranked"]))
        if all(r["support"] is not None for r in runs):
            stable["support_set"] += same(lambda r: r["support"])
        for k in range(K):
            stable[f"raw_rank_{k + 1}"] += same(lambda r, k=k: r["raw"][k] if len(r["raw"]) > k else None)
        for a, b in itertools.permutations(runs, 2):
            if a["selected"] == b["selected"]:
                continue
            if a["selected"] not in b["fitted"]:
                causes["not_generated"] += 1
            elif a["selected"] not in b["certified"]:
                causes["not_certified"] += 1
            elif b["selected"] not in a["certified"]:
                causes["ranked_lower_new_candidate"] += 1
            else:
                causes["ranked_lower_same_candidates"] += 1
    ordered = sum(causes.values())
    return {
        "spectra": len(groups),
        "stable": dict(stable),
        "ordered_pairs_with_a_change": ordered,
        "unordered_pairs_with_a_change": ordered // 2,
        "change_causes": dict(causes),
    }


def load(groups: dict[str, list[Path]], binary: Path | None) -> dict[str, list[dict]]:
    paths = [p for files in groups.values() for p in files]
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 4) - 4)) as pool:
        loaded = dict(zip(paths, pool.map(lambda p: summary(p, binary), paths)))
    return {name: [loaded[p] for p in sorted(files)] for name, files in groups.items()}


def per_spectrum_dirs(campaign: Path) -> dict[str, list[Path]]:
    if not campaign.is_dir():
        return {}
    return {d.name: list(d.glob("seed-*/report.json")) for d in campaign.iterdir() if d.is_dir()}


def per_seed_dirs(runs: Path) -> dict[str, list[Path]]:
    groups: dict[str, list[Path]] = collections.defaultdict(list)
    if not runs.is_dir():
        return groups
    for path in runs.glob("seed-*/*/report.json"):
        groups[path.parent.name].append(path)
    return groups


def main() -> int:
    dev = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development"
    binary = Path(os.environ["EIS_BIN"]) if os.environ.get("EIS_BIN") else None
    campaigns = {
        "critical_100x20": per_spectrum_dirs(dev / "stability_100x20_full"),
        "critical_100x20_fixed_union_pool": per_spectrum_dirs(dev / "stability_100x20_union"),
        "design_300x11": per_seed_dirs(dev / "representative300" / "runs"),
        "replication_150x11": per_seed_dirs(dev / "replication150" / "runs"),
    }
    result = {}
    for name, groups in campaigns.items():
        if groups:
            result[name] = analyse(load(groups, binary))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
