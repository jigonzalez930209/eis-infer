#!/usr/bin/env python3
"""Exact circuit, class and five best on the synthetic sets, one rule for all.

The paper scores synthetic spectra by the exact generating circuit and dummy
cells by the class match (a response-equivalent form, a series inductance
and a constant-phase element read as a capacitor accepted). This script
reports both metrics, and the generating circuit among the five best ranked
circuits and among all fitted candidates, on the stored default runs of S3
(the 200 in-library, Kramers–Kronig-consistent spectra) and of the two M9
panels, so that every set is scored the same way.

    python3 scripts/paper/synthetic_metrics.py \
        --s3 ~/eis-dev-work/score/sw4/S3 --m9a ~/eis-dev-work/m9/runs-1dda2ea \
        --m9b ~/eis-dev-work/m9/runs-b-1dda2ea --out paper/evidence/engine/synthetic-metrics.json
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
from m9_noise_score import score  # noqa: E402

S3_TRUTH = ROOT / "evidence/archive/paper-development/manifests/test-3/synthetic/truth.csv"
KK_CONSISTENT = {"none", "proportional", "floor", "correlated"}
KEYS = ("exact", "class", "top5", "fitted", "committed", "wrong_commitment")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--s3", type=Path, required=True)
    parser.add_argument("--m9a", type=Path, required=True)
    parser.add_argument("--m9b", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    sets = {
        "S3": score(S3_TRUTH, args.s3.expanduser(),
                    keep=lambda r: r["class"] == "in_library" and r["stratum"] in KK_CONSISTENT),
        "M9A": score(ROOT / "datasets/banks/m9-impedancepy-a", args.m9a.expanduser()),
        "M9B": score(ROOT / "datasets/banks/m9-impedancepy-b", args.m9b.expanduser()),
    }
    payload = {name: {"n": s["n"], **{k: s[k] for k in KEYS}} for name, s in sets.items()}
    args.out.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
