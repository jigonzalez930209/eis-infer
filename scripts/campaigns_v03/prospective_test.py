#!/usr/bin/env python3
"""Prospective sealed test on banks that no partition of the paper used.

Two steps, in this order and in separate commits:

1. ``--freeze`` draws the sample and writes the manifest
   (``paper/manifests/prospective-test-manifest.json``): the bank pool, the
   allocation rule, the seed, every spectrum with the SHA-256 of its points,
   the SHA-256 of the frozen engine binary and the GO gates. Nothing is run.
2. ``--open`` checks the manifest and the binary hashes, runs every spectrum
   once with the frozen configuration of the confirmation sets (full mode,
   1 024 starts, seed 42, random-log-frequency 20 % split, seed 7) and writes
   ``paper/evidence/prospective-test/``. It refuses to run twice.

Pool: every measured corpus bank that no development, held-out, external,
stability or confirmation partition used, excluding banks that share a source
with a used bank (``batterydev-unlabeled``, ``buchicchio-allsoc``) and banks
with fewer than two spectra. These spectra entered only the descriptive
full-corpus quick pass, whose results were never inspected per spectrum.
Allocation: proportional to the square root of the bank size, at least two
per bank (largest-remainder rounding), so no single large bank dominates.

Run in the mirror root of the evaluation harness:
    EIS_MIRROR=<mirror> python3 scripts/campaigns_v03/prospective_test.py --freeze
    EIS_MIRROR=<mirror> python3 scripts/campaigns_v03/prospective_test.py --open --workers 6
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import random
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
MIRROR = Path(os.environ["EIS_MIRROR"])
MANIFEST = REPO / "paper" / "manifests" / "prospective-test-manifest.json"
OPENED = REPO / "paper" / "manifests" / "prospective-test-opened.json"
EVIDENCE = REPO / "paper" / "evidence" / "prospective-test"
BINARY = MIRROR / "target" / "eval" / "eis"
SEED = 20261104
SIZE = 100
POOL = (
    "ammonia-gas-sensor", "candida-aptasensor", "cavallaro-pathogens", "copper-inhibitors",
    "flexum-soec", "gas-evolution-eis", "graphene-epoxy-corrosion", "jaric-mmp2",
    "kana-aptasensor", "liion-100kcycles", "multistage-aging", "nasa-pcoe",
    "neural-electrode-eis", "oect-il6", "organ-on-chip", "porous-microelectrode-eis",
    "rgo-egt-immunosensor", "skin-contact-impedance", "textrode-mxene", "tissue-bioimpedance",
    "tullii-p3ht", "zhu-zenodo", "zr-alloys-14981665",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def spectra(bank: str) -> dict[str, list[tuple[str, str, str]]]:
    """Points of every spectrum of a bank, in file order."""
    points: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
    with (MIRROR / "benchmarks" / bank / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            points[row["id"]].append((row["frequency_hz"], row["z_re"], row["z_im"]))
    return points


def points_hash(points: list[tuple[str, str, str]]) -> str:
    return sha256("\n".join(",".join(point) for point in points).encode())


def allocate(sizes: dict[str, int], total: int) -> dict[str, int]:
    weights = {bank: math.sqrt(size) for bank, size in sizes.items()}
    base = {bank: 2 for bank in sizes}
    remaining = total - sum(base.values())
    scale = sum(weights.values())
    raw = {bank: remaining * weight / scale for bank, weight in weights.items()}
    allocation = {bank: base[bank] + int(raw[bank]) for bank in sizes}
    leftover = total - sum(allocation.values())
    for bank in sorted(sizes, key=lambda b: (-(raw[b] - int(raw[b])), b))[:leftover]:
        allocation[bank] += 1
    return {bank: min(allocation[bank], sizes[bank]) for bank in sizes}


def freeze() -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists; the sample is frozen once")
    banks = {bank: spectra(bank) for bank in POOL}
    sizes = {bank: len(points) for bank, points in banks.items() if len(points) >= 2}
    allocation = allocate(sizes, SIZE)
    rng = random.Random(SEED)
    sample = []
    for bank in sorted(allocation):
        for identifier in sorted(rng.sample(sorted(banks[bank]), allocation[bank])):
            sample.append({"bank": bank, "spectrum_id": identifier,
                           "points": len(banks[bank][identifier]),
                           "sha256": points_hash(banks[bank][identifier])})
    commit = subprocess.run(["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True).stdout.strip()
    payload = {
        "manifest": "prospective-test",
        "status": "frozen_unopened",
        "frozen_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "repository_commit": commit,
        "engine_binary_sha256": sha256(BINARY.read_bytes()),
        "rule": __doc__.split("Pool: ")[1].split("\n\nRun in")[0].replace("\n", " "),
        "seed": SEED,
        "size": len(sample),
        "allocation": allocation,
        "configuration": "full mode, 1 024 starts, seed 42, random-log-frequency 20 % split with split seed 7",
        "gates": {"coverage_min": 0.90, "median_test_relative_rmse_max": 1.5 * 5.93e-3, "reason_code_rate_min": 0.99},
        "labels": "none; the banks carry no circuit truth, so no Top-k endpoint is defined",
        "spectra": sample,
    }
    MANIFEST.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"froze {len(sample)} spectra from {len(allocation)} banks: {allocation}")
    return 0


def open_test(workers: int) -> int:
    if OPENED.exists():
        raise SystemExit("the prospective test was already opened; it runs once")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if sha256(BINARY.read_bytes()) != manifest["engine_binary_sha256"]:
        raise SystemExit("the engine binary differs from the frozen one")
    sys.path.insert(0, str(MIRROR / "scripts"))
    from development import v3_1_confirmation as protocol  # noqa: E402
    from evaluation import runner  # noqa: E402
    work = MIRROR / "paper-evaluation" / "development" / "prospective_test"
    inputs = work / "inputs"
    inputs.mkdir(parents=True, exist_ok=True)
    banks = {bank: spectra(bank) for bank in {row["bank"] for row in manifest["spectra"]}}
    rows = []
    for item in manifest["spectra"]:
        points = banks[item["bank"]][item["spectrum_id"]]
        if points_hash(points) != item["sha256"]:
            raise SystemExit(f"points of {item['bank']}/{item['spectrum_id']} changed since the freeze")
        path = inputs / f"{item['bank']}__{hashlib.sha1(item['spectrum_id'].encode()).hexdigest()[:12]}.csv"
        path.write_text("frequency_hz,z_re,z_im\n" + "\n".join(",".join(p) for p in points) + "\n", encoding="utf-8")
        rows.append({"bank": item["bank"], "spectrum_id": item["spectrum_id"], "domain": "prospective",
                     "split": "prospective", "source": str(path)})
    runner.spectrum_path = lambda row: Path(row["source"])  # the frozen input of each spectrum
    with ThreadPoolExecutor(max_workers=max(workers, 1)) as pool:
        results = list(pool.map(lambda row: protocol.run_one(row, {}, BINARY, work, "prospective-test"), rows))
    summary = protocol.summarize(results)
    summary["campaign"] = "prospective-sealed-test"
    summary["manifest_sha256"] = sha256(MANIFEST.read_bytes())
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    keys: list[str] = []
    for row in results:
        keys += [key for key in row if key not in keys]
    with (EVIDENCE / "per_spectrum.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=keys)
        writer.writeheader()
        writer.writerows(results)
    (EVIDENCE / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    OPENED.write_text(json.dumps({
        "manifest": "prospective-test", "opened": True,
        "opened_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "manifest_sha256": summary["manifest_sha256"], "gate_pass": summary.get("gate_pass"),
        "sample": summary.get("sample"),
        "note": ("The first --open stopped in the harness before any result was written (a missing "
                 "row field); it was rerun with the same frozen sample and binary."),
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: summary[key] for key in summary if not isinstance(summary[key], (dict, list))}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--freeze", action="store_true")
    mode.add_argument("--open", action="store_true")
    parser.add_argument("--workers", type=int, default=6)
    args = parser.parse_args()
    return freeze() if args.freeze else open_test(args.workers)


if __name__ == "__main__":
    raise SystemExit(main())
