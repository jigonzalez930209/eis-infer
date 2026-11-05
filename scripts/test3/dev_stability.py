#!/usr/bin/env python3
"""Development harness: seed stability of an engine binary and its causes.

Development data only (`paper/protocols/test-4/PROTOCOL.md` §4): the spectra
are given by bank and id and must not belong to the sealed test 4; the script
refuses its sample and every unopened spectrum of its M banks.

For every spectrum it runs the binary once per seed and records the selected
circuit, the raw Top-5 and every ranked entry. It then classifies each run whose
selection differs from the modal one:

* `not_generated` - the modal circuit is absent from the run's ranked entries
  (candidate discovery);
* `worse_fit` - the modal circuit was fitted, but its RSS is above the best RSS
  that any seed reached for it by more than `--fit-tolerance` (relative):
  the optimiser missed its optimum;
* `ranking` - the modal circuit reached its best fit, yet another circuit
  ranked first (a genuine tie in AICc or the parsimony policy).

    python3 scripts/test3/dev_stability.py run --binary <eis> --name <tag> \
        --spectra <file with bank__id per line> --seeds 42,1,2,3,4,5,6,7,8,9,10 --mode full
    python3 scripts/test3/dev_stability.py summary --name <tag>
"""

from __future__ import annotations

import argparse
import collections
import csv
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation import reports  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
MIRROR = Path(os.environ["EIS_MIRROR"])
WORK = Path(os.environ["EIS_DEV_WORK"])
SEALED = ROOT / "paper" / "manifests" / "test-4-manifest.json"
# Test 3 is opened: its spectra are development data. Of the two test-4 M
# banks, only the spectra that test 3 opened are (`test-4/PROTOCOL.md` §4).
OPENED_TEST3 = ROOT / "paper" / "manifests" / "test-3-manifest.json"
SEALED_BANKS = ("soec-graz-stack", "metsupercap-edlc")


def manifest_ids(path: Path) -> set[str]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    return {f"{item['bank']}__{item['spectrum_id']}" for item in manifest["spectra"]}


def forbidden(keys: list[str]) -> list[str]:
    """The keys that test 4 seals: its sample and every unopened spectrum of its M banks."""
    sealed, opened = manifest_ids(SEALED), manifest_ids(OPENED_TEST3)
    return sorted(key for key in keys
                  if key in sealed or (key.partition("__")[0] in SEALED_BANKS and key not in opened))


def write_input(key: str, directory: Path) -> Path:
    bank, _, spectrum = key.partition("__")
    path = directory / "inputs" / f"{key}.csv"
    if path.exists():
        return path
    rows = []
    with (MIRROR / "benchmarks" / bank / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["id"] == spectrum:
                rows.append(f"{row['frequency_hz']},{row['z_re']},{row['z_im']}")
    assert rows, f"no points for {key}"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("frequency_hz,z_re,z_im\n" + "\n".join(rows) + "\n", encoding="utf-8")
    return path


def run(args: argparse.Namespace) -> int:
    keys = [line.strip() for line in Path(args.spectra).read_text().splitlines() if line.strip()]
    refused = forbidden(keys)
    if refused:
        raise SystemExit(f"sealed test-4 spectra in the development list: {refused[:5]}")
    seeds = [int(seed) for seed in args.seeds.split(",")]
    directory = WORK / args.name
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "meta.json").write_text(json.dumps(
        {"binary": str(Path(args.binary).resolve()), "mode": args.mode, "seeds": seeds, "spectra": keys,
         "extra": args.extra}, indent=1) + "\n")
    jobs = [(key, seed) for key in keys for seed in seeds]
    inputs = {key: write_input(key, directory) for key in keys}  # written once, before any worker reads

    def one(job: tuple[str, int]) -> None:
        key, seed = job
        out = directory / "runs" / key / f"seed-{seed}"
        if (out / "report.json").exists():
            return
        command = [args.binary, "analyze", "--input", str(inputs[key]), "--output", str(out),
                   "--mode", args.mode, "--seed", str(seed), "--no-uncertainty"] + args.extra
        result = subprocess.run(command, capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"{key} seed {seed}: {result.stderr[-500:]}")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(one, jobs))
    print(f"{len(jobs)} runs in {directory}")
    return 0


def load_runs(directory: Path) -> dict[str, dict[int, dict]]:
    meta = json.loads((directory / "meta.json").read_text())
    runs: dict[str, dict[int, dict]] = {}
    for key in meta["spectra"]:
        runs[key] = {}
        for seed in meta["seeds"]:
            report = json.loads((directory / "runs" / key / f"seed-{seed}" / "report.json").read_text())
            top5 = report["ranking"]["raw_top5"]["models"]
            names = {model["circuit"]: model["name"] for model in top5}
            selected = report["decision"]["selected_circuit"]
            runs[key][seed] = {
                "selected": selected,
                "selected_name": names.get(selected, ""),
                # The canonical of the endpoint (E2), not the Top-5 text:
                # a selection outside the raw Top-5 would otherwise be
                # compared as a raw spelling.
                "selected_canonical": reports.canonical(selected or ""),
                "top5": sorted(model["canonical"] for model in top5),
                "entries": {entry["circuit"]: entry for entry in report["ranking"]["entries"]},
                "rss": {fit["circuit"]: fit.get("rss") for fit in report["ranking"]["raw_top5"]["models"]},
                "state": report["model_set_decision"]["state"],
            }
    return runs


def summary(args: argparse.Namespace) -> int:
    directory = WORK / args.name
    runs = load_runs(directory)
    stable_top1 = stable_top5 = 0
    causes = collections.Counter()
    for key, by_seed in runs.items():
        selections = collections.Counter(run["selected_canonical"] for run in by_seed.values())
        modal, _ = selections.most_common(1)[0]
        stable_top1 += len(selections) == 1
        stable_top5 += len({tuple(run["top5"]) for run in by_seed.values()}) == 1
        modal_run = next(run for run in by_seed.values() if run["selected_canonical"] == modal)
        modal_circuit = modal_run["selected"]
        modal_origin = "neighbour" if "[" in modal_run["selected_name"] else "library"
        # the best AICc any seed reached for the modal circuit
        best = min(run["entries"][modal_circuit]["aicc"] for run in by_seed.values() if modal_circuit in run["entries"])
        for run in by_seed.values():
            if run["selected_canonical"] == modal:
                continue
            entry = run["entries"].get(modal_circuit)
            if entry is None:
                causes[f"not_generated:{modal_origin}"] += 1
            elif entry["aicc"] > best + args.aicc_tolerance:
                causes["worse_fit"] += 1
            else:
                causes["ranking"] += 1
    total = len(runs)
    print(f"{args.name}: {total} spectra x {len(next(iter(runs.values())))} seeds")
    print(f"  canonical Top-1 identical in all seeds: {stable_top1}/{total}")
    print(f"  raw Top-5 identical in all seeds:       {stable_top5}/{total}")
    print(f"  non-modal runs by cause: {dict(sorted(causes.items()))}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--binary", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--spectra", required=True)
    r.add_argument("--seeds", required=True)
    r.add_argument("--mode", required=True, choices=("quick", "full"))
    r.add_argument("--workers", type=int, required=True)
    r.add_argument("extra", nargs="*", help="extra engine arguments after --")
    s = sub.add_parser("summary")
    s.add_argument("--name", required=True)
    s.add_argument("--aicc-tolerance", type=float, required=True,
                   help="AICc units above the best seed's AICc that count as a missed optimum")
    args = parser.parse_args()
    return run(args) if args.command == "run" else summary(args)


if __name__ == "__main__":
    sys.exit(main())
