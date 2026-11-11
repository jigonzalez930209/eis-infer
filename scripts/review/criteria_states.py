#!/usr/bin/env python3
"""Three recomputations on the stored reports of the 300 x 11 design campaign (no refit).

1. Ranking criterion: the raw winner under the effective AICc of the paper
   (stored), the nominal AICc, the effective BIC (stored) and the nominal BIC,
   all from the same stored RSS, n and k.
2. Co-occurrence of the validity conditions that the cascade records only once
   (first that holds): undetermined primary, several supported topologies,
   mixed identifiability among them, correlated residuals.
3. The exact `Resolved` rate under alternate thresholds is recomputed separately
   by `scripts/review/resolved_thresholds.py`, which uses the engine's offline
   `reclassify` command; it is not approximated here.

    EIS_MIRROR=<mirror> python3 scripts/review/criteria_states.py
"""

from __future__ import annotations

import collections
import json
import math
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper" / "evidence" / "review" / "criteria_states.json"


def nominal(stat: dict) -> tuple[float, float]:
    n, k, rss = stat["observations"], stat["parameters"], stat["rss"]
    loglik = n * math.log(rss / n)
    aicc = loglik + 2 * k + 2 * k * (k + 1) / (n - k - 1)
    return aicc, loglik + k * math.log(n)


def main() -> int:
    runs = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development" / "representative300" / "runs"
    winners = collections.Counter()
    cooc = collections.Counter()
    total = 0
    for report_path in sorted(runs.glob("seed-*/*/report.json")):
        report = json.loads(report_path.read_text())
        final = json.loads((report_path.parent / "final_report.json").read_text())
        state = report["model_set_decision"]["state"]
        total += 1
        ranked = [e for e in final["ranked"] if not e.get("discarded") and e["statistics"]["observations"] - e["statistics"]["parameters"] - 1 > 0]
        if not ranked:
            continue
        pick = lambda key: min(ranked, key=key)["circuit"]
        effective_aicc = pick(lambda e: e["statistics"]["aicc"])
        choices = {
            "nominal_aicc": pick(lambda e: nominal(e["statistics"])[0]),
            "effective_bic": pick(lambda e: e["statistics"]["bic"]),
            "nominal_bic": pick(lambda e: nominal(e["statistics"])[1]),
        }
        for name, circuit in choices.items():
            winners[f"{name}_same_winner"] += circuit == effective_aicc
        # Conditions, read from the stored fields.
        valid = state not in {"data_invalid", "train_subset_insufficient", "library_insufficient"}
        members = report["confidence_set"]["members"]
        primary = report["model_set_decision"].get("primary_model")
        primary_member = next((m for m in members if m["circuit"] == primary), None)
        undetermined = primary_member is not None and not primary_member.get("identifiable", False)
        topologies = {m["canonical"] for m in members}
        competing = len(topologies) > 1
        mixed = competing and len({m.get("identifiable", False) for m in members}) > 1
        correlated = not report["decision"].get("residuals_independent", True)
        if valid:
            flags = {"undetermined_primary": undetermined, "competing_topologies": competing,
                     "mixed_identifiability": mixed, "correlated_residuals": correlated}
            key = "+".join(sorted(k for k, v in flags.items() if v)) or "none"
            cooc[key] += 1
    result = {
        "runs": total,
        "ranking_criterion_agreement_with_effective_aicc": dict(winners),
        "validity_condition_cooccurrence_on_valid_runs": dict(cooc.most_common()),
        "note": "Conditions recomputed from stored fields (the cascade records only the first). Exact `Resolved` threshold curves are in resolved_thresholds.json.",
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
