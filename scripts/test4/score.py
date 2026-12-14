#!/usr/bin/env python3
"""Development scorecard for the revision judged by sealed test 4.

Runs an engine binary (with optional extra flags) on the development sets and
scores it with the endpoint code of the sealed tests (`scripts/test3/endpoints.py`),
paired against a reference run of the same sets.

Sets (development data only, `paper/protocols/test-4/PROTOCOL.md` §4):

| set | content | runs |
| --- | --- | --- |
| `S3` | the opened sealed synthetic draw of test 3 (330) | single |
| `V1`, `V2` | the synthetic validation draws, seeds 118294061 and 772201944 (in `development/draws/`) | single |
| `M3`, `U3` | the opened measured parts of test 3 (150 + 150) | single |
| `ST3` | the opened stability subset of test 3 (60 x 11 seeds) | stability |
| `DA`, `DB` | dev-A and dev-B (50 x 11 seeds each) | stability |

Tiers: `T1` = S3, M3, U3; `T2` = V1, V2, ST3; `T3` = DA, DB.

The test-3 outputs of c5 and of the baseline are imported as the references
`c5` and `baseline` (no re-run):

    EIS_MIRROR=<mirror> EIS_DEV_WORK=<dir> python3 scripts/test4/score.py import
    python3 scripts/test4/score.py run --binary <eis> --name <tag> --sets S3,M3,U3 --workers 14 [-- <flags>]
    python3 scripts/test4/score.py compare --name <tag> --ref c5 --sets S3,M3,U3
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import statistics
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "test3"))
import analyse  # noqa: E402
import endpoints  # noqa: E402
import runs  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
MIRROR = Path(os.environ.get("EIS_MIRROR", Path.home() / "github" / "eis-infer-final-eval"))
WORK = Path(os.environ.get("EIS_DEV_WORK", Path.home() / "eis-dev-work")) / "score"
TEST3 = MIRROR / "paper-evaluation" / "test-3"
ARCHIVE = ROOT / "evidence" / "archive" / "paper-development"


def located(*parts: str) -> Path:
    """A test-3/test-4 file under paper/, or where the package pruning archived it."""
    path = ROOT.joinpath("paper", *parts)
    return path if path.exists() else ARCHIVE.joinpath(*parts)


TEST3_MANIFEST = located("manifests", "test-3-manifest.json")
DRAWS = {"S3": located("manifests", "test-3", "synthetic"),
         "V1": located("protocols", "test-4", "development", "draws", "V1"),
         "V2": located("protocols", "test-4", "development", "draws", "V2")}
DEV_LISTS = {"DA": located("protocols", "test-3", "development", "devA.txt"),
             "DB": located("protocols", "test-3", "development", "devB.txt")}
SINGLE = ("S3", "V1", "V2", "M3", "U3")
STABILITY = ("ST3", "DA", "DB")
TIERS = {"T1": ("S3", "M3", "U3"), "T2": ("V1", "V2", "ST3"), "T3": ("DA", "DB")}


# ---------------------------------------------------------------- inputs

def measured_items() -> dict[str, dict]:
    manifest = json.loads(TEST3_MANIFEST.read_text(encoding="utf-8"))
    return {f"{item['bank']}__{item['spectrum_id']}": item for item in manifest["spectra"]}


def measured_path(item: dict) -> Path:
    return TEST3 / "inputs" / f"{item['bank']}__{hashlib.sha1(item['spectrum_id'].encode()).hexdigest()[:12]}.csv"


def dev_inputs(name: str) -> dict[str, Path]:
    keys = [line.strip() for line in DEV_LISTS[name].read_text().splitlines() if line.strip()]
    directory = WORK / "inputs" / name
    inputs = {}
    for key in keys:
        bank, _, spectrum = key.partition("__")
        path = directory / f"{hashlib.sha1(key.encode()).hexdigest()[:16]}.csv"
        if not path.exists():
            rows = [f"{r['frequency_hz']},{r['z_re']},{r['z_im']}"
                    for r in csv.DictReader((MIRROR / "benchmarks" / bank / "spectra.csv").open(newline=""))
                    if r["id"] == spectrum]
            assert rows, key
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("frequency_hz,z_re,z_im\n" + "\n".join(rows) + "\n", encoding="utf-8")
        inputs[key] = path
    return inputs


def set_inputs(name: str) -> tuple[dict[str, Path], dict]:
    """Inputs of a set, and its truth table (synthetic) or items (measured)."""
    if name in DRAWS:
        return runs.synthetic_inputs(DRAWS[name], WORK / "inputs" / name)
    if name in ("M3", "U3", "ST3"):
        items = measured_items()
        keep = {"M3": lambda i: i["part"] == "M", "U3": lambda i: i["part"] == "U",
                "ST3": lambda i: bool(i.get("stability"))}[name]
        chosen = {key: item for key, item in items.items() if keep(item)}
        return {key: measured_path(item) for key, item in chosen.items()}, chosen
    return dev_inputs(name), {}


# ---------------------------------------------------------------- runs

def target(name: str, tag: str, key: str) -> Path:
    return WORK / tag / name / key


def run_set(binary: Path, tag: str, name: str, extra: list[str], workers: int,
            seeds: tuple[int, ...] = runs.STABILITY_SEEDS) -> None:
    inputs, _ = set_inputs(name)
    if name in SINGLE:
        jobs = [(key, None) for key in inputs]
    else:
        jobs = [(key, seed) for key in inputs for seed in seeds]

    def one(job: tuple[str, int | None]) -> None:
        key, seed = job
        out = target(name, tag, key) if seed is None else target(name, tag, key) / f"seed-{seed}"
        if (out / "final_report.json").exists() or (out / "engine_error.txt").exists():
            return
        args = runs.SINGLE_ARGS if seed is None else [*runs.STABILITY_ARGS, "--seed", str(seed)]
        analyse.run_one(binary, inputs[key], out, key, [*args, *extra])

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one, jobs))


def read(directory: Path, key: str) -> endpoints.Run:
    report = directory / "final_report.json"
    if report.exists():
        return endpoints.read_run(key, report)
    if (directory / "engine_error.txt").exists():
        return analyse.failed(key)
    # Neither a report nor an engine error: the run never happened (a reference that was
    # not imported, or a set that was not run). Scoring it as a failure would be silent.
    raise SystemExit(f"no output for {key} in {directory}: run the set or import the reference first")


def load(tag: str, name: str, seeds: tuple[int, ...] = runs.STABILITY_SEEDS) -> dict:
    inputs, _ = set_inputs(name)
    if name in SINGLE:
        return {key: read(target(name, tag, key), key) for key in inputs}
    return {key: [read(target(name, tag, key) / f"seed-{seed}", key) for seed in seeds]
            for key in inputs}


# ---------------------------------------------------------------- scoring

def mcnemar(pairs: list[tuple[bool, bool]]) -> dict:
    """Paired counts and two one-sided exact p-values (candidate better / worse)."""
    better, worse, p_better = endpoints.mcnemar_one_sided(pairs)
    _, _, p_worse = endpoints.mcnemar_one_sided([(y, x) for x, y in pairs])
    return {"gained": better, "lost": worse, "p_better": round(p_better, 4), "p_worse": round(p_worse, 4)}


def score_set(name: str, tag: str, ref: str, seeds: tuple[int, ...] = runs.STABILITY_SEEDS) -> dict:
    _, meta = set_inputs(name)
    cand, base = load(tag, name, seeds), load(ref, name, seeds)
    if name in DRAWS:
        truth = meta
        out = endpoints.synthetic_endpoints(truth, cand, base)
        in_kk = [k for k, r in truth.items() if r["class"] == "in_library" and r["stratum"] in endpoints.KK_CONSISTENT]
        out["E1"]["mcnemar"] = mcnemar([(endpoints.truth_match(cand[k], truth[k]["expression"]),
                                         endpoints.truth_match(base[k], truth[k]["expression"])) for k in in_kk])
        out["top5_in_kk"] = [sum(analyse.top5_match(r[k], truth[k]["expression"]) for k in in_kk)
                             for r in (cand, base)]
        ref_only = endpoints.synthetic_endpoints(truth, base, None)
        out["ref"] = {k: {x: ref_only[k][x] for x in ("resolved", "correct", "detected", "flagged") if x in ref_only[k]}
                      for k in ("E3", "E4", "E5", "E8")}
        return out
    if name in ("M3", "U3"):
        # E7 (U) uses the amended superiority gate (test-4 DEVIATIONS.md, 2026-11-07); E6 (M) is unchanged.
        out = endpoints.coverage_endpoint(cand, base, superiority=name == "U3")
        out["mcnemar_answered"] = mcnemar([(cand[k].answered, base[k].answered) for k in sorted(cand)])
        errors = [base[k].test_relative_rmse for k in base if base[k].answered and base[k].test_relative_rmse]
        out["ref_median_test_relative_rmse"] = statistics.median(errors) if errors else None
        common = [k for k in cand if cand[k].answered and base[k].answered
                  and cand[k].test_relative_rmse and base[k].test_relative_rmse]
        out["paired_rmse_ratio_median"] = statistics.median(
            cand[k].test_relative_rmse / base[k].test_relative_rmse for k in common) if common else None
        out["resolved"] = [sum(r[k].resolved for k in r) for r in (cand, base)]
        return out
    out = endpoints.stability_endpoint(cand, base)
    out["mcnemar"] = mcnemar([(len({endpoints.reports.canonical(r.selected or "") for r in cand[k]}) == 1,
                               len({endpoints.reports.canonical(r.selected or "") for r in base[k]}) == 1)
                              for k in sorted(cand)])
    return out


def expand(sets: str) -> list[str]:
    out: list[str] = []
    for token in sets.split(","):
        for name in TIERS.get(token, (token,)):
            if name not in out:
                out.append(name)
    return out


# ---------------------------------------------------------------- commands

def link(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    if not destination.exists() and source.exists():
        destination.symlink_to(source)


def import_references() -> int:
    """Links the stored c5 and baseline outputs as the references."""
    items = measured_items()
    for tag, engine in (("c5", "candidate"), ("baseline", "baseline")):
        for key in set_inputs("S3")[0]:
            link(TEST3 / "S" / engine / key, target("S3", tag, key))
        for key, item in items.items():
            name = "M3" if item["part"] == "M" else "U3"
            link(TEST3 / item["part"] / engine / key, target(name, tag, key))
            if item.get("stability"):
                link(TEST3 / "stability" / engine / key, target("ST3", tag, key))
        for name, seed in (("V1", 118294061), ("V2", 772201944)):
            for key in set_inputs(name)[0]:
                link(WORK.parent / "synthetic" / f"seed-{seed}" / tag / key, target(name, tag, key))
        for name, run in (("DA", f"{tag}-A"), ("DB", f"{tag}-B")):
            for key in set_inputs(name)[0]:
                link(WORK.parent / run / "runs" / key, target(name, tag, key))
    print(f"references linked under {WORK}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("import")
    r = sub.add_parser("run")
    r.add_argument("--binary", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--sets", required=True)
    r.add_argument("--workers", type=int, required=True)
    r.add_argument("extra", nargs="*", help="extra engine flags after --")
    c = sub.add_parser("compare")
    c.add_argument("--name", required=True)
    c.add_argument("--ref", required=True)
    c.add_argument("--sets", required=True)
    args = parser.parse_args()
    if args.command == "import":
        return import_references()
    if args.command == "run":
        tag_dir = WORK / args.name
        tag_dir.mkdir(parents=True, exist_ok=True)
        meta = {"binary": str(Path(args.binary).resolve()), "sha256": analyse.sha256(Path(args.binary)),
                "extra": args.extra}
        previous = tag_dir / "meta.json"
        if previous.exists() and json.loads(previous.read_text()) != meta:
            raise SystemExit(f"{args.name} was run with another binary or flags; pick a new name")
        previous.write_text(json.dumps(meta, indent=1) + "\n")
        for name in expand(args.sets):
            run_set(Path(args.binary), args.name, name, args.extra, args.workers)
            print(f"{args.name}: {name} done", flush=True)
        return 0
    result = {name: score_set(name, args.name, args.ref) for name in expand(args.sets)}
    out = WORK / args.name / f"compare-{args.ref}.json"
    previous = json.loads(out.read_text()) if out.exists() else {}
    previous.update(result)
    out.write_text(json.dumps(previous, indent=1) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
