#!/usr/bin/env python3
"""Run configuration of sealed test 3 (`PROTOCOL.md` §5), shared by the
development runs and the opening.

* Single runs: the frozen configuration of the re-evaluation sets and of the
  earlier prospective tests (`v3_1_confirmation.run_one`): full mode, 1 024
  starts, seed 42, report artefacts, random-log-frequency 20 % split with
  split seed 7.
* Stability runs: full mode, seeds 42 and 1-10, no split.

Development use (the synthetic validation draw only):

    python3 scripts/test3/runs.py dev-synthetic --binary <eis> --name <tag> \
        --draw <dir written by synthetic.py --draw validation> --workers 4 [--baseline <tag>]
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import endpoints  # noqa: E402

SINGLE_ARGS = ["--mode", "full", "--multistarts", "1024", "--seed", "42", "--artifacts", "report",
               "--split-scheme", "random-log-frequency", "--split-fraction", "0.2", "--split-seed", "7"]
STABILITY_SEEDS = (42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)
STABILITY_ARGS = ["--mode", "full", "--multistarts", "1024", "--artifacts", "report"]


def run_single(binary: Path, inputs: dict[str, Path], out: Path, workers: int) -> dict[str, endpoints.Run]:
    def one(key: str) -> endpoints.Run:
        target = out / key
        report = target / "final_report.json"
        if not report.exists():
            result = subprocess.run([str(binary), "analyze", "--input", str(inputs[key]), "--output", str(target),
                                     *SINGLE_ARGS], capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"{key}: {result.stderr[-400:]}")
        return endpoints.read_run(key, report)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        return dict(zip(inputs, pool.map(one, list(inputs))))


def run_stability(binary: Path, inputs: dict[str, Path], out: Path, workers: int) -> dict[str, list[endpoints.Run]]:
    jobs = [(key, seed) for key in inputs for seed in STABILITY_SEEDS]

    def one(job: tuple[str, int]) -> tuple[str, endpoints.Run]:
        key, seed = job
        target = out / key / f"seed-{seed}"
        report = target / "final_report.json"
        if not report.exists():
            result = subprocess.run([str(binary), "analyze", "--input", str(inputs[key]), "--output", str(target),
                                     *STABILITY_ARGS, "--seed", str(seed)], capture_output=True, text=True)
            if result.returncode != 0:
                raise RuntimeError(f"{key} seed {seed}: {result.stderr[-400:]}")
        return key, endpoints.read_run(key, report)

    runs: dict[str, list[endpoints.Run]] = defaultdict(list)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for key, run in pool.map(one, jobs):
            runs[key].append(run)
    return dict(runs)


def synthetic_inputs(draw: Path, work: Path) -> tuple[dict[str, Path], dict[str, dict]]:
    """Writes one CSV per spectrum of a synthetic draw; returns inputs and truth."""
    truth = {row["id"]: row for row in csv.DictReader((draw / "truth.csv").open(newline=""))}
    points: dict[str, list[str]] = defaultdict(list)
    with (draw / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            points[row["id"]].append(f"{row['frequency_hz']},{row['z_re']},{row['z_im']}")
    inputs = {}
    for key, rows in points.items():
        path = work / "inputs" / f"{key}.csv"
        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("frequency_hz,z_re,z_im\n" + "\n".join(rows) + "\n", encoding="utf-8")
        inputs[key] = path
    assert set(inputs) == set(truth)
    return inputs, truth


def dev_synthetic(args: argparse.Namespace) -> int:
    draw = Path(args.draw)
    manifest = json.loads((draw / "manifest.json").read_text())
    if manifest["draw"] != "validation":
        raise SystemExit("development runs use the validation draw only")
    # One directory per draw: spectrum ids repeat across draws.
    root = Path(os.environ["EIS_DEV_WORK"]) / "synthetic" / f"seed-{manifest['seed']}"
    inputs, truth = synthetic_inputs(draw, root)
    candidate = run_single(Path(args.binary), inputs, root / args.name, args.workers)
    baseline = None
    if args.baseline:
        baseline = run_single(Path(args.baseline_binary), inputs, root / args.baseline, args.workers)
    result = endpoints.synthetic_endpoints(truth, candidate, baseline)
    print(json.dumps(result, indent=1))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    d = sub.add_parser("dev-synthetic")
    d.add_argument("--binary", required=True)
    d.add_argument("--name", required=True)
    d.add_argument("--draw", required=True)
    d.add_argument("--workers", type=int, required=True)
    d.add_argument("--baseline")
    d.add_argument("--baseline-binary")
    args = parser.parse_args()
    return dev_synthetic(args)


if __name__ == "__main__":
    sys.exit(main())
