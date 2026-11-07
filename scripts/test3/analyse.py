#!/usr/bin/env python3
"""Opening and analysis of a sealed test (`paper/protocols/<test>/PROTOCOL.md`, test 3 or 4).

    EIS_MIRROR=<mirror> python3 scripts/test3/analyse.py open --test test-4 --candidate <eis> --workers 28

Before any run it checks:
* the manifest is bound (`bind.py`) and was never opened;
* the protocol, the analysis code and both binaries match their recorded
  SHA-256;
* the sealed synthetic files and the points of every measured spectrum match
  their recorded SHA-256.

It then runs both engines with the configuration of `runs.py` (§5):
* S, M and U: one run each;
* the stability subset: 11 seeds.

It computes the primary endpoints with `endpoints.py` (§6) and the secondary
endpoints listed there, and writes:
* `paper/evidence/<test>/summary.json`;
* `per_run.csv` and `stability.csv` in the same directory;
* the opening record `paper/manifests/<test>-opened.json`.

For test 4, E7 uses the coverage gate amended on 2026-11-07 (superiority over
the baseline, `paper/protocols/test-4/DEVIATIONS.md`); the frozen gate is
reported with it as `gate_as_frozen`.

It refuses to run twice. Engine outputs go to
`$EIS_MIRROR/paper-evaluation/<test>/`, which must not exist yet.

A run that exits with an error is kept as an unanswered run in the state
`engine_error` (a new state: not `Resolved`, not answered), so one failing
spectrum cannot stop the opening.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import os
import statistics
import subprocess
import sys
import time
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import endpoints  # noqa: E402
import runs  # noqa: E402
from bind import ANALYSIS_FILES, TESTS, analysis_hashes, manifest_path, protocol_path, sha256  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ENGINES = ("candidate", "baseline")


def points_hash(points: list[tuple[str, str, str]]) -> str:
    """The point hash of `freeze.py`."""
    return hashlib.sha256("\n".join(",".join(point) for point in points).encode()).hexdigest()


# ---------------------------------------------------------------- checks

def synthetic_dir(test: str) -> Path:
    return ROOT / "paper" / "manifests" / test / "synthetic"


def opened_path(test: str) -> Path:
    return ROOT / "paper" / "manifests" / f"{test}-opened.json"


def check(test: str, manifest: dict, binaries: dict[str, Path]) -> None:
    if opened_path(test).exists():
        raise SystemExit(f"{test} was already opened; it runs once (a re-run is a replay)")
    if manifest["status"] != "bound_unopened":
        raise SystemExit(f"manifest status is {manifest['status']!r}; run bind.py first")
    if manifest["protocol"] != f"paper/protocols/{test}/PROTOCOL.md":
        raise SystemExit(f"the manifest names the protocol {manifest['protocol']!r}, not that of {test}")
    if sha256(protocol_path(test)) != manifest["protocol_sha256"]:
        raise SystemExit("PROTOCOL.md changed since the freeze")
    if analysis_hashes() != manifest["analysis"]["sha256"]:
        changed = [name for name in ANALYSIS_FILES
                   if sha256(ROOT / name) != manifest["analysis"]["sha256"].get(name)]
        raise SystemExit(f"analysis code changed since the binding: {changed}")
    expected = {"candidate": manifest["engines"]["candidate_binary_sha256"],
                "baseline": manifest["engines"]["baseline_binary_sha256"]}
    for engine, path in binaries.items():
        if sha256(path) != expected[engine]:
            raise SystemExit(f"the {engine} binary {path} differs from the bound one")
    for name, digest in manifest["synthetic"]["sha256"].items():
        if sha256(synthetic_dir(test) / name) != digest:
            raise SystemExit(f"sealed synthetic file {name} changed since the freeze")


def measured_inputs(manifest: dict, mirror: Path, directory: Path) -> tuple[dict[str, Path], dict[str, dict]]:
    """Verifies the points of every measured spectrum and writes its input file."""
    banks: dict[str, dict[str, list[tuple[str, str, str]]]] = {}
    for bank in sorted({item["bank"] for item in manifest["spectra"]}):
        points: dict[str, list[tuple[str, str, str]]] = defaultdict(list)
        with (mirror / "benchmarks" / bank / "spectra.csv").open(newline="") as handle:
            for row in csv.DictReader(handle):
                points[row["id"]].append((row["frequency_hz"], row["z_re"], row["z_im"]))
        banks[bank] = points
    inputs: dict[str, Path] = {}
    items: dict[str, dict] = {}
    for item in manifest["spectra"]:
        points = banks[item["bank"]].get(item["spectrum_id"], [])
        if points_hash(points) != item["sha256"]:
            raise SystemExit(f"points of {item['bank']}/{item['spectrum_id']} changed since the freeze")
        key = f"{item['bank']}__{item['spectrum_id']}"
        path = directory / f"{item['bank']}__{hashlib.sha1(item['spectrum_id'].encode()).hexdigest()[:12]}.csv"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("frequency_hz,z_re,z_im\n" + "\n".join(",".join(p) for p in points) + "\n",
                        encoding="utf-8")
        inputs[key] = path
        items[key] = item
    return inputs, items


# ---------------------------------------------------------------- runs

def failed(key: str) -> endpoints.Run:
    return endpoints.Run(key=key, answered=False, state="engine_error", selected=None, top5=(),
                         noise_free=False, test_relative_rmse=None)


def run_one(binary: Path, source: Path, target: Path, key: str, args: list[str]) -> tuple[endpoints.Run, float]:
    started = time.monotonic()
    result = subprocess.run([str(binary), "analyze", "--input", str(source), "--output", str(target), *args],
                            capture_output=True, text=True)
    elapsed = time.monotonic() - started
    report = target / "final_report.json"
    if result.returncode != 0 or not report.exists():
        (target / "engine_error.txt").parent.mkdir(parents=True, exist_ok=True)
        (target / "engine_error.txt").write_text(result.stderr, encoding="utf-8")
        return failed(key), elapsed
    return endpoints.read_run(key, report), elapsed


def run_single(binary: Path, inputs: dict[str, Path], out: Path, workers: int) -> tuple[dict, dict]:
    def one(key: str):
        return run_one(binary, inputs[key], out / key, key, runs.SINGLE_ARGS)

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = dict(zip(inputs, pool.map(one, list(inputs))))
    return {k: r for k, (r, _) in results.items()}, {k: t for k, (_, t) in results.items()}


def run_stability(binary: Path, inputs: dict[str, Path], out: Path, workers: int) -> tuple[dict, dict]:
    jobs = [(key, seed) for key in inputs for seed in runs.STABILITY_SEEDS]

    def one(job: tuple[str, int]):
        key, seed = job
        return run_one(binary, inputs[key], out / key / f"seed-{seed}", key,
                       [*runs.STABILITY_ARGS, "--seed", str(seed)])

    with ThreadPoolExecutor(max_workers=workers) as pool:
        results = list(pool.map(one, jobs))
    per_key: dict[str, list[endpoints.Run]] = defaultdict(list)
    times: dict[str, float] = defaultdict(float)
    for (key, _), (run, elapsed) in zip(jobs, results):
        per_key[key].append(run)
        times[key] += elapsed
    return dict(per_key), dict(times)


# ---------------------------------------------------------------- secondary endpoints

def top5_match(run: endpoints.Run, truth: str) -> bool:
    target = endpoints.reports.canonical(truth)
    return any(endpoints.reports.canonical(circuit) == target for circuit in run.top5)


def synthetic_secondary(truth: dict[str, dict], engine: dict[str, endpoints.Run]) -> dict:
    in_library = [key for key, row in truth.items() if row["class"] == "in_library"]
    in_kk = [key for key in in_library if truth[key]["stratum"] in endpoints.KK_CONSISTENT]
    by_stratum: dict[str, list[bool]] = defaultdict(list)
    for key in in_library:
        by_stratum[truth[key]["stratum"]].append(endpoints.truth_match(engine[key], truth[key]["expression"]))
    resolved: dict[str, list[bool]] = defaultdict(list)
    for key, row in truth.items():
        resolved[f"{row['class']}/{row['stratum']}"].append(engine[key].resolved)
    return {
        "top5_truth_in_kk": sum(top5_match(engine[k], truth[k]["expression"]) for k in in_kk),
        "top5_truth_in_library": sum(top5_match(engine[k], truth[k]["expression"]) for k in in_library),
        "top1_truth_by_stratum": {s: [sum(v), len(v)] for s, v in sorted(by_stratum.items())},
        "resolved_by_class_stratum": {s: [sum(v), len(v)] for s, v in sorted(resolved.items())},
        "states": dict(Counter(run.state for run in engine.values()).most_common()),
    }


def measured_secondary(items: dict[str, dict], engine: dict[str, endpoints.Run]) -> dict:
    banks: dict[str, list[str]] = defaultdict(list)
    for key in engine:
        banks[items[key]["bank"]].append(key)
    per_bank = {}
    for bank, keys in sorted(banks.items()):
        errors = [engine[k].test_relative_rmse for k in keys
                  if engine[k].answered and engine[k].test_relative_rmse is not None]
        per_bank[bank] = {"population": len(keys), "answered": sum(engine[k].answered for k in keys),
                          "coverage": sum(engine[k].answered for k in keys) / len(keys),
                          "median_test_relative_rmse": statistics.median(errors) if errors else None,
                          "resolved": sum(engine[k].resolved for k in keys)}
    medians = [b["median_test_relative_rmse"] for b in per_bank.values() if b["median_test_relative_rmse"] is not None]
    return {
        "per_bank": per_bank,
        "bank_macro_coverage": statistics.fmean(b["coverage"] for b in per_bank.values()),
        "bank_macro_median_test_relative_rmse": statistics.fmean(medians) if medians else None,
        "states": dict(Counter(run.state for run in engine.values()).most_common()),
    }


def stability_secondary(engine: dict[str, list[endpoints.Run]]) -> dict:
    raw_identical = 0
    jaccards = []
    for runs_ in engine.values():
        sets = [set(run.top5) for run in runs_]
        raw_identical += len({run.top5 for run in runs_}) == 1
        pairs = [len(a & b) / len(a | b) if a | b else 1.0 for a, b in itertools.combinations(sets, 2)]
        jaccards.append(statistics.fmean(pairs))
    return {"raw_top5_identical": raw_identical, "population": len(engine),
            "mean_pairwise_top5_jaccard": statistics.fmean(jaccards),
            "states": dict(Counter(run.state for runs_ in engine.values() for run in runs_).most_common())}


# ---------------------------------------------------------------- opening

def open_test(args: argparse.Namespace) -> int:
    test = args.test
    mirror = Path(os.environ["EIS_MIRROR"])
    manifest_file = manifest_path(test)
    evidence = ROOT / "paper" / "evidence" / test
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    binaries = {"candidate": Path(args.candidate).resolve(),
                "baseline": Path(args.baseline or mirror / "target" / "eval" / "eis").resolve()}
    check(test, manifest, binaries)
    work = mirror / "paper-evaluation" / test
    if work.exists():
        raise SystemExit(f"{work} exists; the opening starts from an empty work directory")
    measured, items = measured_inputs(manifest, mirror, work / "inputs")
    started_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    synthetic, truth = runs.synthetic_inputs(synthetic_dir(test), work / "S")
    parts = {
        "M": {k: p for k, p in measured.items() if items[k]["part"] == "M"},
        "U": {k: p for k, p in measured.items() if items[k]["part"] == "U"},
    }
    stability_inputs = {k: p for k, p in measured.items() if items[k].get("stability")}

    results: dict[str, dict] = {engine: {} for engine in ENGINES}
    seconds: dict[str, dict] = {engine: {} for engine in ENGINES}
    for engine in ENGINES:
        binary = binaries[engine]
        results[engine]["S"], seconds[engine]["S"] = run_single(binary, synthetic, work / "S" / engine, args.workers)
        for part, inputs in parts.items():
            results[engine][part], seconds[engine][part] = run_single(binary, inputs, work / part / engine,
                                                                      args.workers)
        results[engine]["stability"], seconds[engine]["stability"] = run_stability(
            binary, stability_inputs, work / "stability" / engine, args.workers)

    cand, base = results["candidate"], results["baseline"]
    primary = endpoints.synthetic_endpoints(truth, cand["S"], base["S"])
    primary["E2"] = endpoints.stability_endpoint(cand["stability"], base["stability"])
    primary["E6"] = endpoints.coverage_endpoint(cand["M"], base["M"])
    # Test 4: E7 coverage by superiority over the baseline (DEVIATIONS.md, 2026-11-07).
    primary["E7"] = endpoints.coverage_endpoint(cand["U"], base["U"], superiority=test == "test-4")
    primary = {key: primary[key] for key in sorted(primary)}
    adopted = all(value["gate"] for value in primary.values())

    secondary = {engine: {
        "S": synthetic_secondary(truth, results[engine]["S"]),
        "M": measured_secondary(items, results[engine]["M"]),
        "U": measured_secondary(items, results[engine]["U"]),
        "stability": stability_secondary(results[engine]["stability"]),
        "run_seconds": {part: sum(times.values()) for part, times in seconds[engine].items()},
        "engine_errors": sum(run.state == "engine_error" for part in ("S", "M", "U")
                             for run in results[engine][part].values())
        + sum(run.state == "engine_error" for runs_ in results[engine]["stability"].values() for run in runs_),
    } for engine in ENGINES}
    # The candidate-only E8 means nothing for the baseline; E1 and E6/E7 hold the paired values.
    baseline_only = endpoints.synthetic_endpoints(truth, base["S"], None)
    secondary["baseline"]["S"]["E3_E4_E5_as_candidate"] = {k: baseline_only[k] for k in ("E3", "E4", "E5")}
    secondary["baseline"]["M"]["E6_as_candidate"] = endpoints.coverage_endpoint(base["M"], None)
    secondary["baseline"]["U"]["E7_as_candidate"] = endpoints.coverage_endpoint(base["U"], None)

    manifest_sha256 = sha256(manifest_file)
    summary = {
        "test": test, "manifest_sha256": manifest_sha256, "protocol_sha256": manifest["protocol_sha256"],
        "binaries": {engine: {"path": str(path), "sha256": sha256(path)} for engine, path in binaries.items()},
        "started_at": started_at, "finished_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "adopted": adopted, "failed_gates": [key for key, value in primary.items() if not value["gate"]],
        "primary": primary, "secondary": secondary,
    }
    evidence.mkdir(parents=True, exist_ok=True)
    with (evidence / "per_run.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["part", "key", "engine", "answered", "state", "selected", "top5", "noise_free",
                         "test_relative_rmse", "truth", "stratum", "top1_truth", "seconds"])
        for engine in ENGINES:
            for part in ("S", "M", "U"):
                for key, run in sorted(results[engine][part].items()):
                    row = truth.get(key, {}) if part == "S" else {}
                    hit = endpoints.truth_match(run, row["expression"]) if row.get("expression") else ""
                    writer.writerow([part, key, engine, run.answered, run.state, run.selected or "",
                                     " | ".join(run.top5), run.noise_free, run.test_relative_rmse,
                                     row.get("expression", ""), row.get("stratum", ""), hit,
                                     round(seconds[engine][part][key], 3)])
    with (evidence / "stability.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["key", "engine", "seed", "state", "selected", "canonical", "top5"])
        for engine in ENGINES:
            for key, runs_ in sorted(results[engine]["stability"].items()):
                for seed, run in zip(runs.STABILITY_SEEDS, runs_):
                    writer.writerow([key, engine, seed, run.state, run.selected or "",
                                     endpoints.reports.canonical(run.selected or ""), " | ".join(run.top5)])
    (evidence / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    opened_path(test).write_text(json.dumps({
        "manifest": test, "opened": True, "opened_at": started_at,
        "manifest_sha256": manifest_sha256, "adopted": adopted, "failed_gates": summary["failed_gates"],
    }, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"adopted": adopted, "failed_gates": summary["failed_gates"],
                      **{key: value["gate"] for key, value in primary.items()}}, indent=1))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    o = sub.add_parser("open")
    o.add_argument("--test", required=True, choices=TESTS)
    o.add_argument("--candidate", required=True)
    o.add_argument("--baseline", help="default: $EIS_MIRROR/target/eval/eis")
    o.add_argument("--workers", type=int, required=True)
    args = parser.parse_args()
    return open_test(args)


if __name__ == "__main__":
    sys.exit(main())
