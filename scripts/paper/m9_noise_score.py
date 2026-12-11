#!/usr/bin/env python3
"""M9 scored with the rules of the paper, for the stored runs and the noise variants.

Arms (``--arm name=<bank>:<runs>``): the stored default runs of the two M9
panels (proportional noise, the error model the engine assumes) and the runs
of the variants written by ``scripts/benchmark/m9_noise_variants.py``
(Orazem error structure; the same through the measured laboratory chain), and
the chain variants run with the noise-floor rule by ``scripts/paper/accuracy_noise_m9.py``.

Per arm: the exact generating circuit selected (canonical match), the class
match of the paper (a series inductance and a CPE read as a capacitor
accepted, ``physical_set.matches`` lossy), the generating circuit among the
fitted candidates and among the raw Top-5, the commitments and the
commitments to a wrong class.

    python3 scripts/paper/m9_noise_score.py --arm proportional-a=datasets/banks/m9-impedancepy-a:<runs> ... \
        --out paper/evidence/engine/m9_noise.json
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import physical_set  # noqa: E402

SELECTION_STATES = {"stable_selection", "ambiguous_selection", "no_consensus"}


def without_series_inductance(circuit: str) -> str:
    """The circuit without its top-level series inductances."""
    if not circuit:
        return circuit
    node = physical_set.test5.parse(circuit)
    if node[0] != "s":
        return circuit
    kept = [part for part, child in zip(physical_set.reports.split_top(circuit, "-"), node[1])
            if not (child[0] == "e" and child[1] == "L")]
    return "-".join(kept) if kept else circuit


def score(bank: Path, runs: Path, keep=None) -> dict:
    """Scores the runs against ``bank/truth.csv`` (or ``bank`` itself when it is a CSV file).

    ``keep`` filters the truth records (S3: the in-library, Kramers–Kronig-consistent spectra).
    """
    rows = []
    truth_csv = bank if bank.suffix == ".csv" else bank / "truth.csv"
    for record in csv.DictReader(truth_csv.open(encoding="utf-8")):
        if keep is not None and not keep(record):
            continue
        folder = runs / record["id"]
        report = json.loads((folder / "final_report.json").read_text())
        state = (json.loads((folder / "report.json").read_text()).get("model_set_decision") or {}).get("state", "")
        truth = record["expression"]
        selected = (report.get("decision") or {}).get("selected_circuit") or ""
        ranked = [entry for entry in report.get("ranked") or [] if entry.get("discarded") is None]
        fitted = [entry.get("circuit", "") for entry in report.get("ranked") or []]
        exact = bool(physical_set.matches(selected, truth, False))
        # The class match of the paper applied to the selected circuit with its top-level
        # series inductances (the leads) removed: ``matches`` removes them only on its last
        # branch, which a CPE truth or its Foster form does not reach.
        cls = exact or any(bool(physical_set.matches(form, truth, True, lossy=lossy))
                           for form in {selected, without_series_inductance(selected)} for lossy in (False, True))
        rows.append({"id": record["id"], "label": record.get("label", record.get("family", "")), "truth": truth, "selected": selected,
                     "state": state, "exact": exact, "class": cls,
                     "top5": any(physical_set.matches(e.get("circuit", ""), truth, False) for e in ranked[:5]),
                     "fitted": any(physical_set.matches(c, truth, False) for c in fitted),
                     "committed": state in SELECTION_STATES,
                     "wrong_commitment": state in SELECTION_STATES and not cls})
    keys = ("exact", "class", "top5", "fitted", "committed", "wrong_commitment")
    return {"n": len(rows), **{key: sum(r[key] for r in rows) for key in keys}, "rows": rows}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--arm", action="append", required=True, help="name=<bank dir>:<runs dir>")
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    arms = {}
    for item in args.arm:
        name, paths = item.split("=", 1)
        bank, runs = paths.split(":", 1)
        arms[name] = score(Path(bank).expanduser(), Path(runs).expanduser())
        block = arms[name]
        print(name, " ".join(f"{k} {block[k]}/{block['n']}" for k in
                             ("exact", "class", "top5", "fitted", "committed", "wrong_commitment")))
    args.out.write_text(json.dumps({"arms": arms}, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
