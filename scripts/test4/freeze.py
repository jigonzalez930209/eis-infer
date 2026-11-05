#!/usr/bin/env python3
"""Freeze the sample of sealed test 4 (`paper/protocols/test-4/PROTOCOL.md`).

Phase 1 of the two-phase seal, as for test 3. This script runs no engine. It
writes `paper/manifests/test-4-manifest.json` with:

* S - a new sealed synthetic draw (`scripts/test3/synthetic.py --draw sealed
  --config paper/protocols/test-4/synthetic.json`), written to
  `paper/manifests/test-4/synthetic/` with its SHA-256;
* M - never-opened spectra of the new measured banks of test 3 that still have
  any (`soec-graz-stack`, `metsupercap-edlc`);
* U - never-opened spectra of the measured banks used by the work, after
  excluding every spectrum any campaign opened, test 3 included;
* the stability subset, drawn from M and U;
* the SHA-256 of the protocol and of the baseline binary. The candidate is
  bound by `scripts/test3/bind.py --test test-4` before the opening.

The sampling rules (square-root allocation, at least two per bank,
largest-remainder rounding) are those of `scripts/test3/freeze.py`, imported
from it.

    EIS_MIRROR=<mirror> python3 scripts/test4/freeze.py
"""

from __future__ import annotations

import hashlib
import json
import random
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "test3"))
import freeze as t3  # noqa: E402

ROOT = t3.ROOT
PROTOCOL = ROOT / "paper" / "protocols" / "test-4" / "PROTOCOL.md"
CONFIG = ROOT / "paper" / "protocols" / "test-4" / "synthetic.json"
MANIFEST = ROOT / "paper" / "manifests" / "test-4-manifest.json"
SYNTHETIC = ROOT / "paper" / "manifests" / "test-4" / "synthetic"

SEED = 311_752_086
M_BANKS = ("metsupercap-edlc", "soec-graz-stack")


def main() -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists; the sample is frozen once")
    rng = random.Random(SEED)
    opened = t3.opened_spectra()

    generator = [str(ROOT / ".venv" / "autoeis" / "bin" / "python"), "-I",
                 str(ROOT / "scripts" / "test3" / "synthetic.py"),
                 "--draw", "sealed", "--config", str(CONFIG), "--out", str(SYNTHETIC)]
    subprocess.run(generator, check=True)
    synthetic = json.loads((SYNTHETIC / "manifest.json").read_text())

    m_pool = {bank: {i: p for i, p in t3.bank_spectra(bank).items() if (bank, i) not in opened} for bank in M_BANKS}
    m_sample, m_allocation = t3.draw(rng, m_pool, t3.M_SIZE, "M")

    u_pool = {}
    for bank in t3.U_BANKS_USED + t3.PROSPECTIVE_POOL:
        u_pool[bank] = {i: p for i, p in t3.bank_spectra(bank).items() if (bank, i) not in opened}
    u_sample, u_allocation = t3.draw(rng, u_pool, t3.U_SIZE, "U")

    sampled = {(item["bank"], item["spectrum_id"]) for item in m_sample + u_sample}
    assert not sampled & opened, "a sampled spectrum was opened before"

    for sample in (m_sample, u_sample):
        for index in sorted(rng.sample(range(len(sample)), t3.STABILITY_PER_PART)):
            sample[index]["stability"] = True

    manifest = {
        "manifest": "test-4",
        "status": "frozen_unopened",
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repository_commit": subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True,
                                            text=True, check=True).stdout.strip(),
        "protocol": "paper/protocols/test-4/PROTOCOL.md",
        "protocol_sha256": hashlib.sha256(PROTOCOL.read_bytes()).hexdigest(),
        "seed": SEED,
        "engines": {
            "baseline_binary_sha256": t3.BASELINE_BINARY_SHA256,
            "candidate_binary_sha256": None,
            "candidate_binding": "set by scripts/test3/bind.py --test test-4 in a separate commit before the opening",
        },
        "synthetic": {"path": "paper/manifests/test-4/synthetic", "spectra": synthetic["spectra"],
                      "sha256": synthetic["sha256"], "seed": synthetic["seed"]},
        "measured_new": {"banks": list(M_BANKS), "allocation": m_allocation, "size": len(m_sample)},
        "measured_unseen": {"banks": sorted(u_allocation), "allocation": u_allocation, "size": len(u_sample)},
        "stability_subset": 2 * t3.STABILITY_PER_PART,
        "spectra": m_sample + u_sample,
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in manifest.items() if k != "spectra"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
