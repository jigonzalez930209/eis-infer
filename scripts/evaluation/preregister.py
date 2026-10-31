#!/usr/bin/env python3
"""Seal the protocol files with hashes and the freeze tag.

The file is written once, before the certified-reference analysis is opened.
Running this script after a protocol edit is a new registration, not an
update; keep the old file under version control to preserve the history.
"""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PROTOCOL = ROOT / "paper-evaluation" / "protocol"
OUT = PROTOCOL / "preregistration.json"
TAG = "jes-eval-freeze-2026-10-26"
FILES = [
    "RESEARCH_QUESTIONS.md",
    "TERMINOLOGY_AND_CLAIMS.md",
    "ENDPOINTS.md",
    "DATA_SPLITS.md",
    "CLAIM_EVIDENCE_MATRIX.csv",
]


def main() -> int:
    hashes = {
        name: hashlib.sha256((PROTOCOL / name).read_bytes()).hexdigest()
        for name in FILES
        if (PROTOCOL / name).exists()
    }
    payload = {
        "protocol_version": "1.0",
        "sealed_on": date.today().isoformat(),
        "freeze_tag": TAG,
        "status": "registered-after-exploratory-reanalysis",
        "primary_endpoint": {
            "id": "CPR",
            "name": "certified positive response relation",
            "numerator": [
                "identity",
                "canonical-equivalence",
                "indistinguishability",
                "certified dominance",
            ],
            "denominator": "answered spectra with a reference",
            "abstention_in_numerator": False,
            "certification": [
                "reference converged with finite delta AICc",
                "selected converged and not stalled",
                "selected inside the acceptance band",
                "at least 8 AICc units better than the reference for dominance",
            ],
        },
        "secondary_endpoints": [
            "coverage",
            "canonical label agreement",
            "class agreement",
            "response equivalence",
            "certified dominance",
            "inconclusive comparison",
            "non-identifiable parameter vector",
        ],
        "sensitivity_analyses": [
            "historical rule",
            "uncertified as failure",
            "uncertified as inconclusive",
            "all reports vs answered denominator",
            "AICc window",
            "RMSE floor",
            "weighting",
            "multistart budget",
            "seed stability",
            "frequency holdout",
        ],
        "file_hashes": hashes,
        "note": (
            "The first exploratory reanalysis of the stored reports predates "
            "this registration; it is not a preregistration. Any later change "
            "is a protocol amendment recorded in "
            "paper-evaluation/CHANGELOG.md."
        ),
    }
    OUT.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
