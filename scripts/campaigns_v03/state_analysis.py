#!/usr/bin/env python3
"""How often a spectrum is `Resolved`: the engine's validity states, per dataset.

For every stored single-seed report (``report.json``) the script reads the
state the engine assigned (``model_set_decision.state``; the engine reports a
run that passes every validity check under its consensus label, counted here
as `resolved`) and measures

* the number of runs that stop at each validity state, per dataset;
* on the 300-spectrum, 11-seed design sample, how often a spectrum gets the
  same state in every seed.

The states are read, not recomputed, so the counts are the engine's own.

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
ENGINE_RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
# `single-dispersion` is measured bioimpedance (Zenodo 15795175), not synthetic.
SYNTHETIC = {"frozen500"}
# Not measurements: BatteryDEV curves without measurement noise and the
# published corrosion set generated from three circuits with 2 % noise.
NOT_MEASURED = {"batterydev500", "corrosion-bayesian-sets"}
HELD_OUT = {"batterydev-all"}
EXTERNAL = {"mustafa-lfp", "buchicchio", "bronze-conservation", "realhyfc-pem", "siox-pdms",
            "cobalt-corrosion", "wisconsin-panasonic"}
ORDER = ("data_invalid", "train_subset_insufficient", "library_insufficient", "prediction_unstable",
         "parameters_not_identifiable", "topology_dependent", "predictively_equivalent", "noise_correlated",
         "resolved")


def state(report: dict) -> str:
    value = (report.get("model_set_decision") or {}).get("state")
    return "resolved" if value in ENGINE_RESOLVED else value


def datasets() -> dict[str, list[Path]]:
    groups: dict[str, list[Path]] = collections.defaultdict(list)
    for path in sorted(MIRROR.glob("benchmarks/*/pipeline*_v03/results/*/report.json")):
        bank = path.parts[-5]
        name = ("synthetic development" if bank in SYNTHETIC
                else "noise-free and generated development" if bank in NOT_MEASURED
                else "held-out" if bank in HELD_OUT
                else "external" if bank in EXTERNAL else "measured development")
        groups[name].append(path)
    dev = MIRROR / "paper-evaluation" / "development"
    for label, folder in (("re-evaluation sets", "v3_1_confirmation_r2_replay"),
                          ("re-evaluation sets", "v3_1_final_test_replay"),
                          ("re-evaluation sets", "v3_1_confirmation_replay")):
        groups[label] += [path for path in (dev / folder / "runs").rglob("report.json")
                          if "uncertainty" not in path.parts]
    groups["design 300 x 11"] = [path for path in (dev / "representative300" / "runs").rglob("report.json")
                                 if "uncertainty" not in path.parts]
    return groups


def main() -> int:
    result: dict = {"datasets": {}}
    per_spectrum: dict[str, list[str]] = collections.defaultdict(list)
    for name, paths in datasets().items():
        states = collections.Counter()
        for path in paths:
            report = json.loads(path.read_text())
            if "model_set_decision" not in report:
                continue
            value = state(report)
            states[value] += 1
            if name == "design 300 x 11":
                per_spectrum[path.parent.name].append(value)
        unknown = set(states) - set(ORDER)
        assert not unknown, f"states outside the validity order: {unknown}"
        result["datasets"][name] = {
            "runs": sum(states.values()),
            "engine_states": {value: states[value] for value in ORDER if states[value]},
        }
    same = sum(1 for values in per_spectrum.values() if len(set(values)) == 1)
    result["design_state_reproducibility"] = {
        "spectra": len(per_spectrum), "same_state_in_every_seed": same,
        "seeds": max((len(values) for values in per_spectrum.values()), default=0),
    }
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
