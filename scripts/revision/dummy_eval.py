#!/usr/bin/env python3
"""Development harness: the dummy cells of known construction.

Runs one engine binary on every dummy-cell spectrum already opened (public D1,
D2 and the laboratory cells of test 6), with the constructed network as the
reference circuit, and reports per spectrum: the best-ranked circuit, whether
its structural class equals the constructed one, the rank of the constructed
class among the hypotheses, the ΔAICc of the constructed network against the
selection, and the validity state.

These spectra are development data in the unsealed revision; the laboratory
spectra of test 7 are not touched here.

    python3 scripts/revision/dummy_eval.py --binary target/release/eis --out <dir> [-- <extra eis args>]
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BANKS = ("dummy-randles-miranda", "dummy-beaunier-lentka", "dummy-lab-20260505")
ROW = re.compile(r"^\| (\d+) \| ([^|]+) \| `([^`]+)` \| ([^|]+) \| ([-\d.]+) \|")


def effective(cls: str | None) -> str | None:
    """Structural class read as an effective network: a series lead inductance
    is dropped and a coil with its winding resistance counts as a coil (the
    class already reads a CPE as a capacitor)."""
    if cls is None:
        return None
    cls = cls.replace("s(R-L)", "L")
    cls = re.sub(r"^s\(L-", "s(", cls)
    cls = re.sub(r"-L-", "-", cls)
    cls = re.sub(r"^s\((R|p\([^()]*\))\)$", r"\1", cls)
    return cls


# Response-equivalent forms: the Beaunier ladder and its Foster form.
EQUIVALENT = {"p(C,s(R-p(R,C)))": "s(p(R,C)-p(R,C))"}


def same_network(selected: str, truth: str) -> bool:
    """Effective-network match; a series lead resistance may be added."""
    sel, tru = effective(selected), effective(truth)
    tru = EQUIVALENT.get(tru, tru)
    if sel == tru:
        return True
    inner = tru[2:-1] if tru.startswith("s(") else tru
    return sel == f"s(R-{inner})"


def spectra():
    for bank in BANKS:
        with open(ROOT / "datasets" / "banks" / bank / "truth.csv", newline="", encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                expression = row.get("expression", "").strip()
                path = ROOT / "datasets" / "banks" / bank / "spectra" / f"{row['id']}.csv"
                if expression and path.is_file():
                    yield bank, row["id"], expression, path


def run(binary: Path, path: Path, expression: str, out: Path, extra: list[str]) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    command = [str(binary), "analyze", "--input", str(path), "--output", str(out),
               "--no-uncertainty", "--reference-expression", expression, *extra]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        return {"error": result.stderr.strip().splitlines()[-1:]}
    rows = []
    for line in (out / "final_report.md").read_text(encoding="utf-8").splitlines():
        match = ROW.match(line)
        # The ranked-candidates table has 13 columns; the summary table above it fewer.
        if match and line.count("|") == 14:
            status = line.rstrip(" |").rsplit("|", 1)[-1]
            rows.append({"name": match.group(2).strip(), "circuit": match.group(3),
                         "class": match.group(4).strip(), "delta": float(match.group(5)), "status": status})
    reference = next((r for r in rows if "reference" in r["status"]), None)
    ranked = rows
    selected = next((r for r in ranked if "selected" in r["status"]), None)
    report = json.loads((out / "report.json").read_text(encoding="utf-8"))
    state = (report.get("model_set_decision") or {}).get("state")
    best = min(ranked, key=lambda r: r["delta"]) if ranked else None
    classes = []
    for r in sorted(ranked, key=lambda r: r["delta"]):
        if r["class"] not in classes:
            classes.append(r["class"])
    truth_class = reference["class"] if reference else None
    return {
        "selected": selected["circuit"] if selected else None,
        "best_aicc": best["circuit"] if best else None,
        "selected_matches": bool(selected and truth_class and selected["class"] == truth_class),
        "effective_match": bool(selected and truth_class and same_network(selected["class"], truth_class)),
        "truth_class_rank": classes.index(truth_class) + 1 if truth_class in classes else None,
        "truth_delta_vs_selection": reference["delta"] if reference else None,
        "state": state,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("extra", nargs="*")
    args = parser.parse_args()
    results = []
    for bank, ident, expression, path in spectra():
        row = {"bank": bank, "id": ident, "constructed": expression,
               **run(args.binary, path, expression, args.out / bank / ident, args.extra)}
        results.append(row)
        print(f"{bank[:14]:14} {ident[:34]:34} {expression:22} sel={str(row.get('selected')):40} "
              f"match={row.get('selected_matches')!s:5} rank={row.get('truth_class_rank')!s:4} "
              f"dAICc_truth={row.get('truth_delta_vs_selection')!s:9} {row.get('state')}", flush=True)
    (args.out / "summary.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    n = len(results)
    match = sum(1 for r in results if r.get("selected_matches"))
    top5 = sum(1 for r in results if r.get("truth_class_rank") and r["truth_class_rank"] <= 5)
    resolved = sum(1 for r in results if r.get("state") == "resolved")
    eff = sum(1 for r in results if r.get("effective_match"))
    print(f"\n{n} spectra: selection = constructed class {match}; effective network {eff}; "
          f"constructed class in top-5 classes {top5}; resolved {resolved}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
