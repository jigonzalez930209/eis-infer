#!/usr/bin/env python3
"""Why almost no spectrum is `Resolved`: the validity cascade, re-run offline.

For every stored single-seed report (``report.json``) the script rebuilds the
validity cascade of ``crates/eis-pipeline/src/report/model/analysis/decision.rs``
from the stored Top-5 (no refit), checks that it reproduces the engine's state,
and then measures

* the share of runs stopped by each check, per dataset;
* the `Resolved` rate under three variants of the engine's cascade: the
  topology-dependence check over the whole Top-5 instead of the AICc support
  set (ΔAICc <= 8), that check removed, and, in addition, the
  identifiability check removed;
* on the 300-spectrum, 11-seed design sample, how often a spectrum gets the
  same validity state in every seed.

Writes ``paper/evidence/state_analysis.json``. Run in the mirror root:
    EIS_MIRROR=<mirror> python3 scripts/campaigns_v03/state_analysis.py
"""

from __future__ import annotations

import collections
import json
import os
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
MIRROR = Path(os.environ["EIS_MIRROR"])
OUT = REPO / "paper" / "evidence" / "state_analysis.json"
SPREAD_LIMIT = 0.2
FIT_LIMIT = 0.1
SUPPORT = 8.0
ENGINE_RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
# `single-dispersion` is measured bioimpedance (Zenodo 15795175), not synthetic.
SYNTHETIC = {"frozen500"}
HELD_OUT = {"batterydev-all"}
EXTERNAL = {"mustafa-lfp", "buchicchio", "bronze-conservation", "realhyfc-pem", "siox-pdms",
            "cobalt-corrosion", "wisconsin-panasonic"}
ORDER = ("data_invalid", "train_subset_insufficient", "library_insufficient", "prediction_unstable",
         "parameters_not_identifiable", "topology_dependent", "predictively_equivalent", "resolved")


def max_spread(report: dict) -> float | None:
    """The engine's spread: |ΔZ| over |Z| of the Top-5 envelope at each point."""
    envelope = (report.get("split") or {}).get("top5_prediction") or {}
    values = [point["relative_spread"] for point in envelope.get("points") or []
              if point.get("relative_spread") is not None]
    return max(values) if values else None


def cascade(report: dict, variant: str = "engine") -> str:
    decision = report.get("decision") or {}
    if decision.get("data_valid") is False:
        return "data_invalid"
    sufficiency = ((report.get("split") or {}).get("train_sufficiency") or {})
    if sufficiency.get("state") == "insufficient":
        return "train_subset_insufficient"
    raw = [model for model in report["ranking"]["raw_top5"]["models"] if not model.get("discarded")]
    canon = {model["canonical"] for model in raw}
    policy_only = [model for model in report["ranking"]["policy_top5"]["models"]
                   if model["canonical"] not in canon and not model.get("discarded")]
    models = raw + policy_only
    if not models or not any(model.get("certified") for model in models):
        return "library_insufficient"
    fits = [model["relative_rmse"] for model in raw if model.get("relative_rmse") is not None]
    limit = decision.get("effective_max_relative_rmse") or FIT_LIMIT
    if fits and min(fits) > limit:
        return "library_insufficient"
    spread = max_spread(report)
    if spread is not None and spread > SPREAD_LIMIT:
        return "prediction_unstable"
    if not raw:
        return "library_insufficient"
    if variant != "no_identifiability" and not raw[0].get("identifiable"):
        return "parameters_not_identifiable"
    if variant not in ("no_topology", "no_identifiability"):
        pool = raw if variant == "full_top5" else [model for model in raw
                                                   if (model.get("delta_aicc") or 0.0) <= SUPPORT]
        flags = {bool(model.get("identifiable")) for model in pool}
        if len(pool) > 1 and flags == {True, False}:
            return "topology_dependent"
    classes = {model["class"] for model in models}
    if len(classes) > 1 and spread is not None and spread <= SPREAD_LIMIT:
        return "predictively_equivalent"
    return "resolved"


def stored(report: dict) -> str:
    state = (report.get("model_set_decision") or {}).get("state")
    return "resolved" if state in ENGINE_RESOLVED else state


def datasets() -> dict[str, list[Path]]:
    groups: dict[str, list[Path]] = collections.defaultdict(list)
    for path in sorted(MIRROR.glob("benchmarks/*/pipeline*_v03/results/*/report.json")):
        bank = path.parts[-5]
        name = ("synthetic development" if bank in SYNTHETIC else "held-out" if bank in HELD_OUT
                else "external" if bank in EXTERNAL else "measured development")
        groups[name].append(path)
    dev = MIRROR / "paper-evaluation" / "development"
    for label, folder in (("re-evaluation sets", "v3_1_confirmation_r2_replay"),
                          ("re-evaluation sets", "v3_1_final_test_replay"),
                          ("re-evaluation sets", "v3_1_confirmation_replay"),
                          ("prospective replay", "prospective_test_replay"),
                          ("prospective test 2", "prospective_test_2")):
        groups[label] += [path for path in (dev / folder / "runs").rglob("report.json")
                          if "uncertainty" not in path.parts]
    groups["design 300 x 11"] = [path for path in (dev / "representative300" / "runs").rglob("report.json")
                                 if "uncertainty" not in path.parts]
    return groups


def main() -> int:
    variants = ("engine", "full_top5", "no_topology", "no_identifiability")
    result: dict = {"datasets": {}, "rules": {
        "engine": "topology-dependence checked among the Top-5 models within dAICc 8 of the best",
        "full_top5": "topology-dependence checked among every Top-5 model",
        "no_topology": "topology-dependence check removed",
        "no_identifiability": "topology-dependence and primary-identifiability checks removed",
    }}
    agreement = collections.Counter()
    per_spectrum: dict[str, list[str]] = collections.defaultdict(list)
    for name, paths in datasets().items():
        states = {variant: collections.Counter() for variant in variants}
        for path in paths:
            report = json.loads(path.read_text())
            if "ranking" not in report:
                continue
            engine_state = cascade(report)
            agreement[engine_state == stored(report)] += 1
            for variant in variants:
                states[variant][cascade(report, variant)] += 1
            if name == "design 300 x 11":
                per_spectrum[path.parent.name].append(engine_state)
        total = sum(states["engine"].values())
        result["datasets"][name] = {
            "runs": total,
            "engine_states": {state: states["engine"][state] for state in ORDER if states["engine"][state]},
            "resolved": {variant: states[variant]["resolved"] for variant in variants},
        }
    same = sum(1 for values in per_spectrum.values() if len(set(values)) == 1)
    result["design_state_reproducibility"] = {
        "spectra": len(per_spectrum), "same_state_in_every_seed": same,
        "seeds": max((len(values) for values in per_spectrum.values()), default=0),
    }
    result["reproduces_engine_state"] = {"yes": agreement[True], "no": agreement[False]}
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
