#!/usr/bin/env python3
"""Test 7 scored with and without the series-resistor allowance of the class match.

The class match of the test-7 protocol (`physical_set.matches(selected,
constructed, True, lossy=True)`, frozen at `afeb446`) compares canonical
forms, and the canonical form drops a leading series resistor. A selected
`L0-R0-p(R1,CPE1)` therefore matches the built `p(R1,C1)`: the lead
inductance and the lossy capacitor are allowed by the protocol's prose, the
series resistor only by its code. This script rescores the stored seed-42
rows of `paper/evidence/test-7/results.json` requiring, in addition, the
same number of top-level series resistors as the built network (strict
rule), and reports both. The protocol's own result is unchanged.

    python3 scripts/paper/test7_strict.py --out paper/evidence/test-7/strict.json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))

import physical_set  # noqa: E402
import reports  # noqa: E402

GATED = {"N1", "N2", "N3", "N4", "N5"}
COMMITMENTS = {"stable_selection", "ambiguous_selection"}


def series_resistors(expression: str) -> int:
    return sum(1 for part in reports.split_top(expression, "-") if re.fullmatch(r"R\d*", part.strip()))


def strict(selected: str | None, constructed: str) -> bool:
    return (bool(selected) and physical_set.matches(selected, constructed, True, lossy=True)
            and series_resistors(selected) == series_resistors(constructed))


def tally(rows: list[dict]) -> dict:
    return {
        "n": len(rows),
        "class": sum(physical_set.matches(r["selected"], r["constructed"], True, lossy=True) for r in rows),
        "class_strict": sum(strict(r["selected"], r["constructed"]) for r in rows),
        "top5": sum(any(physical_set.matches(c, r["constructed"], True, lossy=True) for c in r["top5"]) for r in rows),
        "top5_strict": sum(any(strict(c, r["constructed"]) for c in r["top5"]) for r in rows),
        "commitments": sum(r["state"] in COMMITMENTS for r in rows),
        "wrong_commitment": sum(r["state"] in COMMITMENTS
                                and not physical_set.matches(r["selected"], r["constructed"], True, lossy=True)
                                for r in rows),
        "wrong_commitment_strict": sum(r["state"] in COMMITMENTS and not strict(r["selected"], r["constructed"])
                                       for r in rows),
    }


def series_r_values(final_path: Path) -> list[float]:
    """Fitted values of the top-level series resistors of the selected circuit."""
    final = json.loads(final_path.read_text(encoding="utf-8"))
    selected = final["decision"].get("selected_circuit") or ""
    fit = next((f for f in final["fits"] if f["circuit"] == selected), None)
    names = {p.strip() for p in reports.split_top(selected, "-") if re.fullmatch(r"R\d*", p.strip())}
    return [p["value"] for p in (fit or {}).get("parameters", []) if p["name"] in names]


def calibrated(summary: Path, accwin: Path | None) -> dict:
    """Strict rescoring of the chain and noise-floor rules on the laboratory arms."""
    rows = json.loads(summary.read_text(encoding="utf-8"))["rows"]
    out: dict = {}
    for arm in ("lab-calibrated", "lab-raw"):
        for rule in ("chain_rule", "noise_rule"):
            picked = [{"id": r["id"], "constructed": r["built"], "selected": r[rule]["selected"],
                       "state": r[rule]["state"], "top5": []}
                      for r in rows if r["arm"] == arm and r.get(rule)]
            if not picked:
                continue
            entry = {k: v for k, v in tally(picked).items() if not k.startswith("top5")}
            dropped = [p for p in picked if physical_set.matches(p["selected"], p["constructed"], True, lossy=True)
                       and not strict(p["selected"], p["constructed"])]
            entry["matched_by_series_resistor"] = len(dropped)
            if accwin is not None:
                values = []
                for p in dropped:
                    found = sorted((accwin / arm / rule.replace("_", "-") / p["id"]).rglob("final_report.json"))
                    if found:
                        values += series_r_values(found[0])
                if values:
                    entry["series_resistor_ohm"] = [min(values), max(values)]
            out[f"{arm}/{rule}"] = entry
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--results", type=Path, default=ROOT / "paper/evidence/test-7/results.json")
    parser.add_argument("--accuracy-window", type=Path, default=ROOT / "paper/evidence/accuracy-window/summary.json")
    parser.add_argument("--accwin-runs", type=Path, default=None,
                        help="run folder of accuracy_window.py, to read the fitted series resistances")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rows = json.loads(args.results.read_text(encoding="utf-8"))["rows"]
    gated = [r for r in rows if r["population"] in GATED]
    changed = [{"id": r["id"], "constructed": r["constructed"], "selected": r["selected"], "state": r["state"]}
               for r in rows
               if physical_set.matches(r["selected"], r["constructed"], True, lossy=True) != strict(r["selected"], r["constructed"])]
    default_r = [v["value"] for c in changed for r in rows if r["id"] == c["id"]
                 for k, v in r["fitted_top1"].items() if re.fullmatch(r"R0", k)]
    payload = {"rule": "strict = protocol class match and the same number of top-level series resistors",
               "gated": tally(gated), "all": tally(rows), "changed": changed,
               "changed_series_resistor_ohm": [min(default_r), max(default_r)] if default_r else None,
               "post_hoc_rules": calibrated(args.accuracy_window, args.accwin_runs)}
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps({k: payload[k] for k in ("gated", "all", "changed_series_resistor_ohm", "post_hoc_rules")}, indent=1))
    print(len(changed), "rows change:", [c["id"] for c in changed])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
