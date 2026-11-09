#!/usr/bin/env python3
"""Physical-circuit set of the fast suite: dummy cells of known topology.

Reads the runs of one engine on the measured dummy-cell banks
(`datasets/banks/dummy-*`) and scores them against the constructed networks.
The banks are those of sealed test 5, which is opened: here they are
development data.

Endpoints (primary run, seed 42):
* `top1`: canonical Top-1 equal to the constructed topology;
* `top1_equiv`: the same, accepting a response-equivalent form
  (`EQUIVALENT_CLASSES`: the Foster and Cauer realisations of one RC network
  have the same impedance for every parameter set) and a top-level series
  inductance (leads);
* `top1_class`: `top1_equiv` with every CPE read as a capacitor (a capacitor
  with dielectric loss is a CPE with n close to 1);
* `top5`: the constructed topology (or its equivalent) in the raw Top-5;
* `false_certainty`: a `Resolved` run whose Top-1 does not match (`top1_equiv`);
* `false_certainty_class`: the same against `top1_class`;
* `noise_free`: the noise-free flag on a physical measurement.

    python3 scripts/fastsuite/physical_set.py --runs <dir>/<tag> [--ref <dir>/<ref>]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
sys.path.insert(0, str(ROOT / "scripts" / "test5"))
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))
import endpoints  # noqa: E402
import physical as test5  # noqa: E402
import reports  # noqa: E402

BANKS = tuple(ROOT / "datasets" / "banks" / name
              for name in ("dummy-randles-miranda", "dummy-beaunier-lentka", "dummy-diode-lentka"))
# Response-equivalent forms (Foster and Cauer realisations of the same RC
# network): one reproduces the other exactly for every parameter set (checked
# numerically to 1e-15). The leading series resistance is dropped by the
# canonical form.
EQUIVALENT_CLASSES = (
    ("R0-p(C1,R1-p(R2,C2))", "R0-p(R1,C1)-p(R2,C2)"),
    ("R0-p(R1,C1)-C2", "R0-p(C1,R1-C2)"),
)
EQUIVALENT: dict[str, set[str]] = {}
for _forms in EQUIVALENT_CLASSES:
    _canon = {reports.canonical(form) for form in _forms}
    for _form in _canon:
        EQUIVALENT.setdefault(_form, set()).update(_canon - {_form})


def truth(banks: tuple[Path, ...]) -> dict[tuple[str, str], str]:
    out = {}
    for bank in banks:
        with (bank / "truth.csv").open(encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                out[(bank.name, row["id"])] = row["expression"]
    return out


def as_capacitors(expression: str) -> str:
    """The expression with every CPE read as a capacitor (a lossy capacitor is a CPE)."""
    return re.sub(r"CPE(\d+)", r"C\1", expression)


def matches(selected: str | None, constructed: str, equivalent: bool, lossy: bool = False) -> bool:
    if not selected:
        return False
    if lossy:
        selected = as_capacitors(selected)
    target = reports.canonical(constructed)
    if reports.canonical(selected) == target:
        return True
    if not equivalent:
        return False
    if reports.canonical(selected) in EQUIVALENT.get(target, set()):
        return True
    forms = [constructed] + [form for forms in EQUIVALENT_CLASSES for form in forms
                             if reports.canonical(form) in EQUIVALENT.get(target, set())]
    return any(test5.match_ignoring_series_inductance(selected, form) for form in forms)


def score(runs: Path, banks: tuple[Path, ...] = BANKS) -> dict:
    rows = []
    for (bank, spectrum), constructed in sorted(truth(banks).items()):
        report = runs / bank / spectrum / "final_report.json"
        if not report.exists():
            rows.append({"bank": bank, "spectrum": spectrum, "missing": True})
            continue
        run = endpoints.read_run(spectrum, report)
        payload = json.loads(report.read_text(encoding="utf-8"))
        selected_fit = next((f for f in payload.get("fits") or [] if f["circuit"] == run.selected), {})
        top1 = matches(run.selected, constructed, False)
        rows.append({
            "bank": bank, "spectrum": spectrum, "constructed": constructed, "selected": run.selected,
            "state": run.state, "top1": top1, "top1_equiv": matches(run.selected, constructed, True),
            "top1_class": matches(run.selected, constructed, True, lossy=True),
            "top5": any(matches(c, constructed, True) for c in run.top5),
            "false_certainty": run.resolved and not matches(run.selected, constructed, True),
            "false_certainty_class": run.resolved and not matches(run.selected, constructed, True, lossy=True),
            "noise_free": run.noise_free, "relative_rmse": selected_fit.get("relative_rmse"),
        })
    done = [r for r in rows if not r.get("missing")]
    totals = {k: sum(r[k] for r in done) for k in ("top1", "top1_equiv", "top1_class", "top5", "false_certainty",
                                               "false_certainty_class", "noise_free")}
    totals["n"] = len(done)
    totals["missing"] = len(rows) - len(done)
    return {"totals": totals, "rows": rows}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--ref", type=Path)
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--banks", type=Path, nargs="*", help="bank directories (default: the measured dummy cells)")
    parser.add_argument("--quiet", action="store_true", help="totals only")
    args = parser.parse_args()
    banks = tuple(args.banks) if args.banks else BANKS
    result = score(args.runs, banks)
    if args.json:
        print(json.dumps(result, indent=1))
        return 0
    ref = score(args.ref, banks)["rows"] if args.ref else None
    for i, r in enumerate([] if args.quiet else result["rows"]):
        if r.get("missing"):
            print(f"{r['bank']}/{r['spectrum']}: missing")
            continue
        line = (f"{r['spectrum']:26s} {str(r['selected']):42s} {r['state']:28s} "
                f"top1={int(r['top1'])} eq={int(r['top1_equiv'])} top5={int(r['top5'])} rmse={r['relative_rmse'] or 0:.2e}")
        if ref and not ref[i].get("missing"):
            line += f"   | ref {ref[i]['selected']} eq={int(ref[i]['top1_equiv'])}"
        print(line)
    print("totals", result["totals"])
    if args.ref:
        print("ref   ", score(args.ref, banks)["totals"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
