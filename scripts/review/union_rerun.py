#!/usr/bin/env python3
"""Seed stability with the candidate pool fixed to the union of every seed.

For each spectrum of the critical 100 x 20 campaign, the circuits fitted by any
of its 20 seeds are pooled, and the 20 seeds are re-run on that fixed pool
(`--candidates`, no neighbourhood search, quick mode, 1 024 starts). What
instability remains cannot come from candidate discovery.

    EIS_MIRROR=<mirror> python3 scripts/review/union_rerun.py --out <dir> [--workers 28]
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SPECTRA = ROOT / "datasets" / "campaigns" / "stability_100x20" / "spectra"


def union(spectrum_dir: Path) -> list[str]:
    circuits: set[str] = set()
    for report in spectrum_dir.glob("seed-*/report.json"):
        for model in json.loads(report.read_text())["fit"]["fitted"]:
            circuits.add(model["circuit"])
    return sorted(circuits)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=os.cpu_count())
    parser.add_argument("--binary", default=str(ROOT / "target" / "release" / "eis"))
    args = parser.parse_args()
    campaign = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development" / "stability_100x20_full"
    seeds = json.loads((campaign / "campaign.json").read_text())["seeds"]
    jobs = []
    for spectrum_dir in sorted(p for p in campaign.iterdir() if p.is_dir()):
        pool = union(spectrum_dir)
        (args.out / spectrum_dir.name).mkdir(parents=True, exist_ok=True)
        (args.out / spectrum_dir.name / "pool.json").write_text(json.dumps(pool, indent=1))
        for seed in seeds:
            jobs.append((spectrum_dir.name, seed, pool))

    def run(job: tuple[str, int, list[str]]) -> str | None:
        name, seed, pool = job
        out = args.out / name / f"seed-{seed}"
        if (out / "report.json").is_file():
            return None
        result = subprocess.run(
            [args.binary, "analyze", "--input", str(SPECTRA / f"{name}.csv"), "--output", str(out),
             "--mode", "quick", "--seed", str(seed), "--multistarts", "1024", "--no-neighbours",
             "--candidates", ";".join(pool)],
            capture_output=True, text=True)
        return None if result.returncode == 0 else f"{name} seed {seed}: {result.stderr[-200:]}"

    with ThreadPoolExecutor(args.workers) as pool:
        failures = [f for f in pool.map(run, jobs) if f]
    print(f"{len(jobs)} runs, {len(failures)} failures")
    for failure in failures[:10]:
        print(failure)
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
