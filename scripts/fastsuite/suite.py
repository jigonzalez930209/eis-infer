#!/usr/bin/env python3
"""Fast suite: one engine, every endpoint of the sealed tests, in under two hours on 28 threads.

The suite runs a candidate binary on the development sets and compares it,
paired spectrum by spectrum, with a stored reference run (no reference re-run):

| step | set | runs | endpoints | time (28 threads) |
| --- | --- | --- | --- | --- |
| 1 | `PH` measured dummy cells (12) + `PS` synthetic physical bank (40) | 52 | physical P1-P4 | 4.5 min |
| 2 | `S3` labelled synthetic draw (330) | 330 | E1, Top-5, E3, E4, E5, E8 | 12.6 min |
| 3 | `M3`, `U3` measured spectra (150 + 150) | 300 | E6, E7, held-out RMSE | 25.6 min |
| 4 | `ST3` stability subset (60 x 6 seeds) | 360 | E2 | 37.6 min |

Total 80 minutes for the released build on an idle machine (14 workers x 2 threads).

They are the sets of the sealed tests' design (same sizes, same endpoint code
`scripts/test3/endpoints.py`, same paired McNemar tests), so each decision has
the power of a sealed-test opening. The larger development tiers add nothing
the suite misses: in the 23 stored scorecards (`paper/protocols/test-4/
development/scorecards`), V1/V2 never disagreed with S3 and dev-A/dev-B never
disagreed with ST3 on a significant verdict (`concordance` below prints it).

A step that is significantly worse than the reference (one-sided exact
McNemar p < 0.05 on a guarded endpoint, or fewer physical matches) stops the
suite: the change is reverted (`--keep-going` runs every step anyway).

    python3 scripts/fastsuite/suite.py run --binary <eis> --name <tag> --ref c7r [--workers 14] [-- <flags>]
    python3 scripts/fastsuite/suite.py concordance
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test4"))
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
import physical_set as physical  # noqa: E402
import score  # noqa: E402

WORK = score.WORK.parent
PHYS = WORK / "phys"
PS_BANK = WORK / "inputs" / "PS"
PS_SEED = 20261109
SCORECARDS = ROOT / "paper" / "protocols" / "test-4" / "development" / "scorecards"
STEPS = ("PH", "S3", "M3", "U3", "ST3")
PHYSICAL_ARGS = ["--mode", "full", "--multistarts", "1024", "--seed", "42", "--artifacts", "report"]
# Seeds of the stability step: the first six of the sealed tests' eleven. On the
# stored ST3 runs of three engines, 569 of 600 random six-seed subsets gave the
# eleven-seed verdict, and none a spurious loss (the rest lose significance).
SUITE_SEEDS = (42, 1, 2, 3, 4, 5)


def physical_banks() -> tuple[Path, ...]:
    if not (PS_BANK / "truth.csv").exists():
        subprocess.run([sys.executable, str(ROOT / "scripts" / "fastsuite" / "physical_synth.py"),
                        "--out", str(PS_BANK), "--seed", str(PS_SEED)], check=True)
    return (*physical.BANKS, PS_BANK)


def run_physical(binary: Path, tag: str, extra: list[str], workers: int) -> None:
    jobs = [(bank, spectrum) for bank in physical_banks() for spectrum in sorted((bank / "spectra").glob("*.csv"))]

    def one(job: tuple[Path, Path]) -> None:
        bank, spectrum = job
        out = PHYS / tag / bank.name / spectrum.stem
        if (out / "final_report.json").exists():
            return
        out.mkdir(parents=True, exist_ok=True)
        result = subprocess.run([str(binary), "analyze", "--input", str(spectrum), "--output", str(out),
                                 *PHYSICAL_ARGS, *extra], capture_output=True, text=True)
        if result.returncode != 0:
            (out / "engine_error.txt").write_text(result.stderr, encoding="utf-8")

    with ThreadPoolExecutor(max_workers=workers) as pool:
        list(pool.map(one, jobs))


def physical_verdict(tag: str, ref: str) -> dict:
    banks = physical_banks()
    cand, base = physical.score(PHYS / tag, banks), physical.score(PHYS / ref, banks)
    out = {"candidate": cand["totals"], "reference": base["totals"]}
    for name, key in (("measured", ("dummy-randles-miranda", "dummy-beaunier-lentka", "dummy-diode-lentka")),
                      ("synthetic", (PS_BANK.name,))):
        rows = lambda result: [r for r in result["rows"] if r["bank"] in key and not r.get("missing")]  # noqa: E731
        out[name] = {k: [sum(r[k] for r in rows(cand)), sum(r[k] for r in rows(base))]
                     for k in ("top1", "top1_equiv", "top1_class", "top5", "false_certainty",
                               "false_certainty_class", "noise_free")}
    pairs = [(c["top1_class"], b["top1_class"]) for c, b in zip(cand["rows"], base["rows"])
             if not c.get("missing") and not b.get("missing")]
    out["mcnemar_top1_class"] = score.mcnemar(pairs)
    worse = (out["mcnemar_top1_class"]["p_worse"] < 0.05
             or cand["totals"]["false_certainty_class"] > base["totals"]["false_certainty_class"]
             or cand["totals"]["noise_free"] > base["totals"]["noise_free"])
    out["worse"] = bool(worse)
    return out


def set_worse(result: dict) -> list[str]:
    """Guarded endpoints of a scored set that are significantly worse than the reference."""
    reasons = []
    for key in ("mcnemar", "mcnemar_answered"):
        if key in result and result[key]["p_worse"] < 0.05:
            reasons.append(f"{key} p_worse={result[key]['p_worse']}")
    e1 = result.get("E1", {}).get("mcnemar")
    if e1 and e1["p_worse"] < 0.05:
        reasons.append(f"E1 p_worse={e1['p_worse']}")
    for gate in ("E3", "E4", "E5", "E8"):
        if gate in result and result[gate].get("gate") is False:
            reasons.append(f"{gate} gate fails")
    if "top5_in_kk" in result:
        cand, base = result["top5_in_kk"]
        if cand < base - 5:
            reasons.append(f"Top-5 truth {cand} vs {base}")
    ratio = result.get("paired_rmse_ratio_median")
    if ratio is not None and ratio > 1.05:
        reasons.append(f"held-out RMSE ratio {ratio:.3f}")
    return reasons


def run(args: argparse.Namespace) -> int:
    tag_dir = score.WORK / args.name
    tag_dir.mkdir(parents=True, exist_ok=True)
    meta = {"binary": str(Path(args.binary).resolve()), "sha256": score.analyse.sha256(Path(args.binary)),
            "extra": args.extra}
    previous = tag_dir / "meta.json"
    if previous.exists() and json.loads(previous.read_text()) != meta:
        raise SystemExit(f"{args.name} was run with another binary or flags; pick a new name")
    previous.write_text(json.dumps(meta, indent=1) + "\n")
    # A partial run (--steps) keeps the steps an earlier run recorded.
    stored = tag_dir / f"suite-{args.ref}.json"
    report = json.loads(stored.read_text()) if stored.exists() else {}
    report = {"name": args.name, "ref": args.ref, "steps": report.get("steps", {})}
    started = time.monotonic()
    verdict = "promote"
    for step in args.steps.split(","):
        t0 = time.monotonic()
        if step == "PH":
            run_physical(Path(args.binary), args.name, args.extra, args.workers)
            result = physical_verdict(args.name, args.ref)
            reasons = ["physical top-1 (class), false certainty or noise-free flag worse"] if result["worse"] else []
        else:
            score.run_set(Path(args.binary), args.name, step, args.extra, args.workers, SUITE_SEEDS)
            result = score.score_set(step, args.name, args.ref, SUITE_SEEDS)
            reasons = set_worse(result)
        result["minutes"] = round((time.monotonic() - t0) / 60, 1)
        result["worse_reasons"] = reasons
        report["steps"][step] = result
        print(f"{args.name} {step}: {result['minutes']} min, {'WORSE ' + '; '.join(reasons) if reasons else 'ok'}",
              flush=True)
        (tag_dir / f"suite-{args.ref}.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
        if reasons:
            verdict = "revert"
            if not args.keep_going:
                break
    if any(step.get("worse_reasons") for step in report["steps"].values()):
        verdict = "revert"
    report["verdict"] = verdict
    report["minutes"] = round((time.monotonic() - started) / 60, 1)
    (tag_dir / f"suite-{args.ref}.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    print(f"{args.name}: {verdict} after {report['minutes']} min")
    return 0 if verdict == "promote" else 1


def concordance(_: argparse.Namespace) -> int:
    """Significant verdicts of the larger tiers against the suite's sets, from the stored scorecards."""
    discordant = 0
    for directory in sorted(p for p in SCORECARDS.iterdir() if p.is_dir()):
        for compare in sorted(directory.glob("compare-*.json")):
            data = json.loads(compare.read_text())
            def sig(name: str) -> tuple[bool, bool]:  # noqa: E306
                if name not in data:
                    return (False, False)
                tests = [data[name].get(k) or (data[name].get("E1") or {}).get("mcnemar")
                         for k in ("mcnemar", "mcnemar_answered")]
                tests = [t for t in tests if t]
                return (any(t["p_worse"] < 0.05 for t in tests), any(t["p_better"] < 0.05 for t in tests))
            suite = [sig(s) for s in ("S3", "M3", "U3", "ST3")]
            larger = [sig(s) for s in ("V1", "V2", "DA", "DB")]
            missed_worse = any(w for w, _ in larger) and not any(w for w, _ in suite)
            missed_better = any(b for _, b in larger) and not any(b for _, b in suite)
            discordant += missed_worse
            print(f"{directory.name:7s} {compare.stem:20s} suite worse={any(w for w, _ in suite)!s:5} "
                  f"better={any(b for _, b in suite)!s:5} | larger worse={any(w for w, _ in larger)!s:5} "
                  f"better={any(b for _, b in larger)!s:5}{'  MISSED' if missed_worse or missed_better else ''}")
    print(f"comparisons where a larger tier found a significant loss the suite missed: {discordant}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--binary", required=True)
    r.add_argument("--name", required=True)
    r.add_argument("--ref", required=True)
    r.add_argument("--workers", type=int, default=14)
    r.add_argument("--steps", default=",".join(STEPS))
    r.add_argument("--keep-going", action="store_true")
    r.add_argument("extra", nargs="*", help="extra engine flags after --")
    sub.add_parser("concordance")
    args = parser.parse_args()
    os.environ.setdefault("RAYON_NUM_THREADS", "2")
    return run(args) if args.command == "run" else concordance(args)


if __name__ == "__main__":
    raise SystemExit(main())
