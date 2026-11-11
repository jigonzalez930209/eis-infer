#!/usr/bin/env python3
"""Three recomputations on the stored reports of the 300 x 11 design campaign (no refit).

1. Ranking criterion: the raw winner under the effective AICc of the paper
   (stored), the nominal AICc, the effective BIC (stored) and the nominal BIC,
   all from the same stored RSS, n and k.
2. Co-occurrence of the validity conditions that the cascade records only once
   (first that holds): undetermined primary, several supported topologies,
   mixed identifiability among them, correlated residuals.
3. `Resolved` as a function of the support window (ΔAICc 2 to 16), recomputed
   from the stored ranking; at the production window 8 it is compared with the
   state the engine recorded.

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
WINDOWS = (2.0, 4.0, 8.0, 12.0, 16.0)


def nominal(stat: dict) -> tuple[float, float]:
    n, k, rss = stat["observations"], stat["parameters"], stat["rss"]
    loglik = n * math.log(rss / n)
    aicc = loglik + 2 * k + 2 * k * (k + 1) / (n - k - 1)
    return aicc, loglik + k * math.log(n)


def main() -> int:
    runs = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development" / "representative300" / "runs"
    winners = collections.Counter()
    cooc = collections.Counter()
    by_window = {w: 0 for w in WINDOWS}
    agree8 = collections.Counter()
    total = 0
    for report_path in sorted(runs.glob("seed-*/*/report.json")):
        report = json.loads(report_path.read_text())
        final = json.loads((report_path.parent / "final_report.json").read_text())
        state = report["model_set_decision"]["state"]
        engine_resolved = state in {"stable_selection", "ambiguous_selection", "no_consensus"}
        total += 1
        ranked = [e for e in final["ranked"] if not e.get("discarded") and e["statistics"]["observations"] - e["statistics"]["parameters"] - 1 > 0]
        if not ranked:
            agree8[(engine_resolved, False)] += 1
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
        # Resolved by window, from the stored ranking.
        best = min(e["statistics"]["aicc"] for e in ranked)
        for window in WINDOWS:
            support = [e for e in ranked if e["statistics"]["aicc"] - best <= window]
            canon = {e["circuit"] for e in support}
            lead = min(support, key=lambda e: e["statistics"]["aicc"])
            resolved = (valid and len(canon) == 1 and lead.get("identifiable", False) and not correlated)
            by_window[window] += resolved
            if window == 8.0:
                agree8[(engine_resolved, resolved)] += 1
    result = {
        "runs": total,
        "ranking_criterion_agreement_with_effective_aicc": dict(winners),
        "validity_condition_cooccurrence_on_valid_runs": dict(cooc.most_common()),
        "resolved_by_support_window": {str(w): c for w, c in by_window.items()},
        "window8_recomputed_vs_engine": {f"engine={a},recomputed={b}": c for (a, b), c in agree8.items()},
        "note": "Conditions and windows recomputed from stored fields; the support set of the engine also sets aside unsupported extensions of a determined primary, which this recomputation does not.",
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
