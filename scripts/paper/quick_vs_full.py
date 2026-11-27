#!/usr/bin/env python3
"""Full mode against quick mode on the measured spectra of the public corpus.

The full-corpus pass (Section S8) ran in quick mode (32 starts per
candidate). The measured, non-reserved spectra were analysed again in full
mode (1 024 starts) with the same build and flags otherwise
(``corpus_run.py --mode full``). This script pairs the two passes spectrum by
spectrum and writes the full-mode endpoints, their quick-mode counterparts and
the agreement of state, selected circuit and validity.

    python3 scripts/paper/quick_vs_full.py --quick <quick run dir> --full <full run dir> \
        --out paper/evidence/equivalence/quick-vs-full.json

The full-mode rows are kept gzipped in ``paper/evidence/equivalence/quick-vs-full/rows``;
``--full`` accepts that directory directly.
"""

from __future__ import annotations

import argparse
import collections
import csv
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "benchmark"))
from corpus_run import MODEL_GENERATED, RESOLVED  # noqa: E402


def load(run: Path) -> dict:
    paths = sorted((run / "rows").glob("*.csv")) + sorted((run / "rows").glob("*.csv.gz"))
    return {(r["bank"], r["id"]): r for path in paths
            for r in csv.DictReader(gzip.open(path, "rt", newline="") if path.suffix == ".gz" else path.open(newline=""))
            if r["sector"] != "synthetic" and r["bank"] not in MODEL_GENERATED}


def endpoints(rows: list[dict]) -> dict:
    n = len(rows)
    return {"n": n,
            "errors": sum(1 for r in rows if r.get("error")),
            "coverage": sum(1 for r in rows if r["status"] and r["status"] != "Rejected"),
            "states": sum(1 for r in rows if r["state"] in RESOLVED),
            "kk_fail": sum(1 for r in rows if (r["kk_status"] or "").lower() == "fail"),
            "data_invalid": sum(1 for r in rows if r["state"] == "data_invalid"),
            "state_counts": dict(collections.Counter(r["state"] or "none" for r in rows).most_common())}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", type=Path, required=True)
    parser.add_argument("--full", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    quick, full = load(args.quick), load(args.full)
    keys = sorted(set(quick) & set(full))
    q, f = [quick[k] for k in keys], [full[k] for k in keys]
    both = lambda test: sum(1 for a, b in zip(q, f) if test(a, b))  # noqa: E731
    transitions = collections.Counter((a["state"] in RESOLVED, b["state"] in RESOLVED) for a, b in zip(q, f))
    by_sector = {}
    for sector in sorted({r["sector"] for r in f}):
        idx = [i for i, r in enumerate(f) if r["sector"] == sector]
        by_sector[sector] = {"quick": endpoints([q[i] for i in idx]), "full": endpoints([f[i] for i in idx])}
    payload = {"quick_run": json.loads((args.quick / "run.json").read_text()),
               "full_run": json.loads((args.full / "run.json").read_text()),
               "paired": len(keys), "quick_only": len(set(quick) - set(full)), "full_only": len(set(full) - set(quick)),
               "quick": endpoints(q), "full": endpoints(f),
               "agreement": {"state": both(lambda a, b: a["state"] == b["state"]),
                             "selected": both(lambda a, b: a["selected"] == b["selected"]),
                             "selected_when_both_states": both(lambda a, b: a["state"] in RESOLVED and b["state"] in RESOLVED
                                                               and a["selected"] == b["selected"]),
                             "data_invalid": both(lambda a, b: (a["state"] == "data_invalid") == (b["state"] == "data_invalid")),
                             "kk_status": both(lambda a, b: a["kk_status"] == b["kk_status"])},
               "selection_state_transitions": {"quick_and_full": transitions[(True, True)],
                                               "quick_only": transitions[(True, False)],
                                               "full_only": transitions[(False, True)],
                                               "neither": transitions[(False, False)]},
               "by_sector": by_sector}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    print(json.dumps({k: payload[k] for k in ("paired", "quick", "full", "agreement", "selection_state_transitions")},
                     indent=1, default=str)[:2500])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
