#!/usr/bin/env python3
"""Freeze the sample of sealed test 3 (`paper/protocols/test-3/PROTOCOL.md`).

Phase 1 of a two-phase seal. This script runs no engine. It writes
`paper/manifests/test-3-manifest.json` with:

* S - the sealed synthetic draw (`scripts/test3/synthetic.py --draw sealed`),
  written to `paper/manifests/test-3/synthetic/` with its SHA-256;
* M - spectra of the four new measured banks, which no part of the work has
  used (`soec-graz-stack`, `pouch-wind-64ah`, `perovskite-urjc`,
  `metsupercap-edlc`);
* U - never-opened spectra of measured banks that earlier campaigns used, after
  excluding every spectrum that any per-spectrum campaign of this work opened;
* the stability subset, drawn from M and U;
* the protocol's SHA-256 and the baseline engine binary hash. The candidate
  binary hash is bound by `scripts/test3/bind.py` in a later commit, before the
  test is opened (phase 2).

M and U allocation: proportional to the square root of the bank size, at
least two per bank, largest-remainder rounding (as in the earlier
prospective tests).

    EIS_MIRROR=<mirror> python3 scripts/test3/freeze.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import random
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MIRROR = Path(os.environ["EIS_MIRROR"])
PROTOCOL = ROOT / "paper" / "protocols" / "test-3" / "PROTOCOL.md"
MANIFEST = ROOT / "paper" / "manifests" / "test-3-manifest.json"
SYNTHETIC = ROOT / "paper" / "manifests" / "test-3" / "synthetic"

SEED = 902_317_455
BASELINE_BINARY_SHA256 = "24fb770971ed609d36e606d16afd0b116716766ccbf6ea989383e5cc49d414ec"
M_BANKS = ("metsupercap-edlc", "perovskite-urjc", "pouch-wind-64ah", "soec-graz-stack")
M_SIZE = 150
U_BANKS_USED = ("bronze-conservation", "buchicchio", "single-dispersion", "wisconsin-panasonic", "zenodo-21700-eis",
                "lg3500-cathode-eis")
PROSPECTIVE_POOL = (
    "ammonia-gas-sensor", "candida-aptasensor", "cavallaro-pathogens", "copper-inhibitors",
    "flexum-soec", "gas-evolution-eis", "graphene-epoxy-corrosion", "jaric-mmp2",
    "kana-aptasensor", "liion-100kcycles", "multistage-aging", "nasa-pcoe",
    "neural-electrode-eis", "oect-il6", "organ-on-chip", "porous-microelectrode-eis",
    "rgo-egt-immunosensor", "skin-contact-impedance", "textrode-mxene", "tissue-bioimpedance",
    "tullii-p3ht", "zhu-zenodo", "zr-alloys-14981665",
)
U_SIZE = 150
STABILITY_PER_PART = 30


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def bank_spectra(bank: str) -> dict[str, list[tuple[str, str, str]]]:
    points: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    with (MIRROR / "benchmarks" / bank / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            points[row["id"]].append((row["frequency_hz"], row["z_re"], row["z_im"]))
    return points


def points_hash(points: list[tuple[str, str, str]]) -> str:
    return sha256("\n".join(",".join(point) for point in points).encode())


def opened_spectra() -> set[tuple[str, str]]:
    """Every (bank, spectrum) that a per-spectrum campaign of this work opened."""
    opened: set[tuple[str, str]] = set()
    for bank_dir in (ROOT / "datasets" / "banks").iterdir():
        spectra_dir = bank_dir / "spectra"
        if spectra_dir.is_dir():
            opened |= {(bank_dir.name, path.stem) for path in spectra_dir.glob("*.csv")}
    for manifest in (ROOT / "paper" / "manifests").rglob("*.json"):
        if SYNTHETIC.parent in manifest.parents:
            continue  # test 3 itself
        payload = json.loads(manifest.read_text(encoding="utf-8"))
        items = payload.get("spectra", []) if isinstance(payload, dict) else []
        assert isinstance(items, list), manifest
        for item in items:
            if isinstance(item, dict) and "bank" in item and "spectrum_id" in item:
                opened.add((item["bank"], item["spectrum_id"]))

    def add_joined(identifier: str) -> None:
        bank, _, spectrum = identifier.partition("__")
        assert spectrum, identifier
        opened.add((bank, spectrum))

    sample = json.loads((MIRROR / "paper-evaluation" / "development" / "large_campaign_sample.json").read_text())
    for identifier in sample["design"] + sample["confirmation"]:
        add_joined(identifier)
    critical = json.loads((ROOT / "paper" / "evidence" / "stability_100x20_full" / "summary.json").read_text())
    for item in critical["detail"]:
        add_joined(item["spectrum"])
    with (ROOT / "evidence" / "v0.3" / "real_truth.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            add_joined(row["id"])
    with (MIRROR / "benchmarks" / "expert-100" / "manifest.csv").open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter=";"):
            add_joined(Path(row["file"]).stem)
    return opened


def allocate(sizes: dict[str, int], total: int) -> dict[str, int]:
    weights = {bank: math.sqrt(size) for bank, size in sizes.items()}
    base = {bank: min(2, sizes[bank]) for bank in sizes}
    remaining = total - sum(base.values())
    assert remaining >= 0, (sizes, total)
    scale = sum(weights.values())
    raw = {bank: remaining * weights[bank] / scale for bank in sizes}
    allocation = {bank: base[bank] + int(raw[bank]) for bank in sizes}
    # Largest remainder, then redistribute what the size caps leave over.
    for bank in sorted(sizes, key=lambda b: (-(raw[b] - int(raw[b])), b))[: total - sum(allocation.values())]:
        allocation[bank] += 1
    allocation = {bank: min(count, sizes[bank]) for bank, count in allocation.items()}
    while sum(allocation.values()) < total:
        room = [bank for bank in sorted(sizes) if allocation[bank] < sizes[bank]]
        assert room, "pool smaller than the requested sample"
        bank = max(room, key=lambda b: (weights[b] / (allocation[b] + 1), b))
        allocation[bank] += 1
    return allocation


def draw(rng: random.Random, pool: dict[str, dict[str, list]], total: int, part: str) -> tuple[list[dict], dict]:
    sizes = {bank: len(spectra) for bank, spectra in pool.items() if len(spectra) >= 2}
    allocation = allocate(sizes, total)
    sample = []
    for bank in sorted(allocation):
        for identifier in sorted(rng.sample(sorted(pool[bank]), allocation[bank])):
            sample.append({"part": part, "bank": bank, "spectrum_id": identifier,
                           "points": len(pool[bank][identifier]),
                           "sha256": points_hash(pool[bank][identifier])})
    return sample, allocation


def main() -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists; the sample is frozen once")
    rng = random.Random(SEED)

    # S: the sealed synthetic draw, generated with the independent library.
    generator = [str(ROOT / ".venv" / "autoeis" / "bin" / "python"), "-I", str(ROOT / "scripts" / "test3" / "synthetic.py"),
                 "--draw", "sealed", "--out", str(SYNTHETIC)]
    subprocess.run(generator, check=True)
    synthetic = json.loads((SYNTHETIC / "manifest.json").read_text())

    # M: new measured banks, never used by the work.
    m_pool = {bank: bank_spectra(bank) for bank in M_BANKS}
    m_sample, m_allocation = draw(rng, m_pool, M_SIZE, "M")

    # U: never-opened spectra of measured banks that the work used.
    opened = opened_spectra()
    u_pool = {}
    for bank in U_BANKS_USED + PROSPECTIVE_POOL:
        spectra = bank_spectra(bank)
        u_pool[bank] = {identifier: points for identifier, points in spectra.items() if (bank, identifier) not in opened}
    u_sample, u_allocation = draw(rng, u_pool, U_SIZE, "U")
    overlap = {(item["bank"], item["spectrum_id"]) for item in u_sample} & opened
    assert not overlap, overlap

    stability = sorted(rng.sample(range(len(m_sample)), STABILITY_PER_PART))
    stability_u = sorted(rng.sample(range(len(u_sample)), STABILITY_PER_PART))
    for index in stability:
        m_sample[index]["stability"] = True
    for index in stability_u:
        u_sample[index]["stability"] = True

    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    payload = {
        "manifest": "test-3",
        "status": "frozen_unopened",
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repository_commit": commit,
        "protocol": "paper/protocols/test-3/PROTOCOL.md",
        "protocol_sha256": sha256(PROTOCOL.read_bytes()),
        "seed": SEED,
        "engines": {
            "baseline_binary_sha256": BASELINE_BINARY_SHA256,
            "candidate_binary_sha256": None,
            "candidate_binding": "set by scripts/test3/bind.py in a separate commit before the opening",
        },
        "synthetic": {"path": "paper/manifests/test-3/synthetic", "spectra": synthetic["spectra"],
                      "sha256": synthetic["sha256"], "seed": synthetic["seed"]},
        "measured_new": {"banks": list(M_BANKS), "allocation": m_allocation, "size": len(m_sample)},
        "measured_unseen": {"banks": sorted(u_allocation), "allocation": u_allocation, "size": len(u_sample),
                            "excluded_opened_spectra": len(opened)},
        "stability_subset": STABILITY_PER_PART * 2,
        "spectra": m_sample + u_sample,
    }
    MANIFEST.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"S {synthetic['spectra']}, M {len(m_sample)} {m_allocation}")
    print(f"U {len(u_sample)} {u_allocation}")
    print(f"excluded opened spectra: {len(opened)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
