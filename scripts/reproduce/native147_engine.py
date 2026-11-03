#!/usr/bin/env python3
"""Engine side of the 147-spectrum native-workflow comparison.

The AutoEIS side of the comparison is frozen in
``paper/evidence/autoeis_native_147/summary.json``. This script regenerates the
engine side from the committed ``frozen500`` spectra: the 147 spectra are the
first 21 identifiers (sorted) of each of the seven supported families, exactly
as in ``scripts/evaluation/autoeis_native.py``; each is analysed in ``full``
mode with the production budget and the selected circuit is compared with the
generating circuit after canonicalisation.

    python3 scripts/reproduce/native147_engine.py --runs runs/native147 --jobs 4

It writes ``paper/evidence/autoeis_native_147/engine_rows.csv`` and
``engine_summary.json``. Existing run directories are reused.
"""

from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT))

from scripts.evaluation.reports import canonical  # noqa: E402

BANK = ROOT / "datasets" / "banks" / "frozen500"
OUT = ROOT / "paper" / "evidence" / "autoeis_native_147"
BINARY = ROOT / "target" / "release" / "eis"
FAMILIES = {"debye", "zarc", "debye2", "zarc2", "mixed", "blocking_c", "blocking_cpe"}
PER_FAMILY = 21


def select(truth: dict[str, dict]) -> list[str]:
    counts: dict[str, int] = {}
    chosen = []
    for identifier in sorted(truth):
        family = truth[identifier]["family"]
        if family not in FAMILIES or counts.get(family, 0) >= PER_FAMILY:
            continue
        counts[family] = counts.get(family, 0) + 1
        chosen.append(identifier)
    return chosen


def analyse(identifier: str, runs: Path) -> None:
    target = runs / identifier
    if (target / "report.json").is_file():
        return
    subprocess.run(
        [str(BINARY), "analyze", "--input", str(BANK / "spectra" / f"{identifier}.csv"),
         "--output", str(target), "--mode", "full"],
        check=True, capture_output=True,
    )


def main() -> int:
    global BINARY
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, default=ROOT / "runs" / "native147")
    parser.add_argument("--jobs", type=int, default=4)
    parser.add_argument("--binary", type=Path, default=BINARY)
    args = parser.parse_args()
    BINARY = args.binary
    with (BANK / "truth.csv").open(newline="") as handle:
        truth = {row["id"]: row for row in csv.DictReader(handle)}
    ids = select(truth)
    args.runs.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(args.jobs) as pool:
        list(pool.map(lambda identifier: analyse(identifier, args.runs), ids))
    rows = []
    for identifier in ids:
        report = json.loads((args.runs / identifier / "report.json").read_text())
        decision = report["decision"]
        selected = decision.get("selected_circuit") or ""
        expected = canonical(truth[identifier]["expression"])
        rows.append({
            "id": identifier,
            "family": truth[identifier]["family"],
            "truth": truth[identifier]["expression"],
            "selected": selected,
            "status": decision["status"],
            "answered": bool(selected),
            "canonical_match": bool(selected) and canonical(selected) == expected,
        })
    OUT.mkdir(parents=True, exist_ok=True)
    with (OUT / "engine_rows.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        "spectra": len(rows),
        "answered": sum(row["answered"] for row in rows),
        "canonical_matches": sum(row["canonical_match"] for row in rows),
        "per_family": PER_FAMILY,
        "mode": "full",
        "note": "Engine side of the 147-spectrum comparison, regenerated from the committed frozen500 spectra.",
    }
    (OUT / "engine_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
