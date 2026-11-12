#!/usr/bin/env python3
"""Ranking-criterion sensitivity and co-occurring validity conditions (no refit).

1. Ranking criterion. The raw winner under the effective AICc of the paper
   (stored), the nominal AICc, the effective BIC (stored) and the nominal BIC,
   all from the same stored RSS, n and k. Counted per run on the 300 x 11
   design campaign and, in the unit of the fixed-pool result, per spectrum on
   the critical 100 x 20 campaign (spectra whose winner changes with the
   criterion in at least one seed).
2. Co-occurrence of the validity conditions that the cascade records only once
   (first that holds). The flags come from the engine's offline `reclassify`
   command, which evaluates each condition on the cascade's own support set
   (certified models of the raw Top-5 aggregate within ΔAICc 8, without the
   unsupported extensions of a determined primary). An earlier version of
   this script read `confidence_set.members`, a different object, and its
   table did not reconcile with the `Resolved` count. Two checks make that
   impossible: every reclassified state must equal the state stored by the
   pipeline, and on the valid runs "none of the conditions" must equal the
   number of `Resolved` runs.
3. The exact `Resolved` rate under alternate thresholds is recomputed by
   `scripts/review/resolved_thresholds.py`.

    EIS_MIRROR=<mirror> EIS_BIN=target/release/eis python3 scripts/review/criteria_states.py
"""

from __future__ import annotations

import collections
import json
import math
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "review"))
from stored_decision import reclassify  # noqa: E402

OUT = ROOT / "paper" / "evidence" / "review" / "criteria_states.json"
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
STOPPED_BEFORE_COMPETITION = {"data_invalid", "train_subset_insufficient", "library_insufficient",
                              "optimization_unresolved"}
CONDITIONS = ("prediction_spread_above_limit", "undetermined_primary", "competing_topologies",
              "mixed_identifiability", "correlated_residuals")
CRITERIA = ("nominal_aicc", "effective_bic", "nominal_bic")


def nominal(stat: dict) -> tuple[float, float]:
    n, k, rss = stat["observations"], stat["parameters"], stat["rss"]
    loglik = n * math.log(rss / n)
    aicc = loglik + 2 * k + 2 * k * (k + 1) / (n - k - 1)
    return aicc, loglik + k * math.log(n)


def winners(final: dict) -> dict[str, str] | None:
    ranked = [e for e in final["ranked"] if not e.get("discarded")
              and e["statistics"]["observations"] - e["statistics"]["parameters"] - 1 > 0]
    if not ranked:
        return None
    pick = lambda key: min(ranked, key=key)["circuit"]
    return {
        "effective_aicc": pick(lambda e: e["statistics"]["aicc"]),
        "nominal_aicc": pick(lambda e: nominal(e["statistics"])[0]),
        "effective_bic": pick(lambda e: e["statistics"]["bic"]),
        "nominal_bic": pick(lambda e: nominal(e["statistics"])[1]),
    }


def design(binary: Path, runs: Path) -> dict:
    paths = sorted(runs.glob("seed-*/*/report.json"))
    same = collections.Counter()
    for path in paths:
        chosen = winners(json.loads((path.parent / "final_report.json").read_text()))
        if chosen:
            for name in CRITERIA:
                same[f"{name}_same_winner"] += chosen[name] == chosen["effective_aicc"]
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 4) - 4)) as pool:
        payloads = list(pool.map(lambda path: reclassify(binary, path), paths))
    mismatched = [str(path) for path, payload in zip(paths, payloads)
                  if payload["state"] != json.loads(path.read_text())["model_set_decision"]["state"]]
    if mismatched:
        raise SystemExit(f"reclassify does not reproduce the stored state in {len(mismatched)} runs, "
                         f"e.g. {mismatched[0]}")
    cooc = collections.Counter()
    present = collections.Counter()
    alone = collections.Counter()
    resolved = 0
    valid = 0
    for payload in payloads:
        state = payload["state"]
        if state in STOPPED_BEFORE_COMPETITION:
            continue
        valid += 1
        resolved += state in RESOLVED
        flags = payload["conditions"]
        held = [name for name in CONDITIONS if flags[name]]
        cooc["+".join(held) or "none"] += 1
        for name in held:
            present[name] += 1
            if len(held) == 1:
                alone[name] += 1
    if cooc["none"] != resolved:
        raise SystemExit(f"co-occurrence does not reconcile: none={cooc['none']} resolved={resolved}")
    return {
        "runs": len(paths),
        "ranking_criterion_agreement_with_effective_aicc": dict(same),
        "valid_runs": valid,
        "resolved_runs": resolved,
        "conditions_present": {name: present[name] for name in CONDITIONS},
        "conditions_alone": {name: alone[name] for name in CONDITIONS},
        "validity_condition_cooccurrence_on_valid_runs": dict(cooc.most_common()),
    }


def critical(campaign: Path) -> dict:
    changed = collections.Counter()
    spectra = 0
    for spectrum in sorted(d for d in campaign.iterdir() if d.is_dir()):
        seeds = [winners(json.loads(p.read_text())) for p in sorted(spectrum.glob("seed-*/final_report.json"))]
        seeds = [s for s in seeds if s]
        if not seeds:
            continue
        spectra += 1
        for name in CRITERIA:
            changed[f"{name}_changes_winner_in_some_seed"] += any(s[name] != s["effective_aicc"] for s in seeds)
    return {"spectra": spectra, **dict(changed)}


def main() -> int:
    mirror = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development"
    binary = Path(os.environ.get("EIS_BIN", ROOT / "target" / "release" / "eis"))
    if not binary.is_file():
        raise SystemExit(f"engine binary not found: {binary}")
    result = {
        "design_300x11": design(binary, mirror / "representative300" / "runs"),
        "critical_100x20": critical(mirror / "stability_100x20_full"),
        "note": ("Conditions from `eis reclassify` (the cascade's own support set); `none` equals the "
                 "Resolved count on the valid runs by construction and is checked. Criterion winners "
                 "recomputed from stored RSS, n and k; no refit."),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
