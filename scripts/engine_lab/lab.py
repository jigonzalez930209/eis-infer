#!/usr/bin/env python3
"""Nested test tiers for engine changes, scored against the final paper run.

Every engine change goes through the tiers in order: T0 (smoke, minutes), T1
(small), T2 (all bank pipelines and the 100 x 20 stability campaign), and
finally the full paper campaigns. After every run the candidate is compared,
spectrum by spectrum, with the baseline: the reports of the final paper run
in the evaluation mirror, produced by the same commands, seeds and spectra.
A change goes up one tier only when no guarded metric is significantly worse
(paired, p < 0.05) and the target metric improves. The re-evaluation sets and
the sealed prospective tests are never part of a tier.

    python3 scripts/engine_lab/lab.py select
    python3 scripts/engine_lab/lab.py run --tier T0 --binary <eis> --name <change>
    python3 scripts/engine_lab/lab.py compare --tier T0 --name <change>

`run --name baseline` with the paper binary must reproduce the stored reports
(`compare` then shows no difference); it checks the harness itself.
"""

from __future__ import annotations

import argparse
import collections
import csv
import importlib.util
import json
import math
import os
import statistics
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent.parent
MIRROR = Path(os.environ.get("EIS_MIRROR", Path.home() / "github" / "eis-infer-final-eval"))
ARCHIVE = Path(os.environ.get("EIS_ARCHIVE", Path.home() / "github" / "eis-infer-rs-v0.2"))
LAB = MIRROR / "lab"
TIERS = LAB / "tiers.json"
STABILITY = MIRROR / "paper-evaluation" / "development" / "stability_100x20_full"
STABILITY_INPUTS = MIRROR / "benchmarks" / "corpus-eval" / "quick"
STABILITY_SEEDS = [42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19]
# Banks whose truth.csv holds a published or generating circuit expression.
LABELLED = ("frozen500", "batterydev500", "batterydev-all", "corrosion-bayesian-sets")
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
ALPHA = 0.05
THREADS_PER_RUN = 4

sys.path.insert(0, str(REPO / "scripts"))
from evaluation import reports  # noqa: E402


# --------------------------------------------------------------------------- jobs

def bank_jobs() -> list[dict]:
    """Every bank run of the paper (rerun_banks.py), with its exact command."""
    os.environ.setdefault("EIS_MIRROR", str(MIRROR))
    os.environ.setdefault("EIS_ARCHIVE", str(ARCHIVE))
    spec = importlib.util.spec_from_file_location("rerun_banks", REPO / "scripts" / "campaigns_v03" / "rerun_banks.py")
    module = importlib.util.module_from_spec(spec)
    sys.argv, argv = sys.argv[:1], sys.argv
    spec.loader.exec_module(module)
    sys.argv = argv
    jobs = []
    for bank, variant, sid, text, file_name in module.jobs():
        jobs.append({"kind": "bank", "bank": bank, "variant": variant, "sid": sid,
                     "key": f"{bank}/{variant}/{sid}", "config": text, "file_name": file_name})
    return jobs


def bank_command(job: dict, binary: Path, out: Path) -> list[str]:
    import re
    source = next((path for path in (ARCHIVE / "benchmarks" / job["bank"] / job["variant"] / "spectra" / job["file_name"],
                                     ARCHIVE / "benchmarks" / job["bank"] / "spectra" / job["file_name"])
                   if path.is_file()), None)
    if source is None:
        raise SystemExit(f"missing input for {job['key']}")
    text = job["config"]
    mode = re.search(r"^mode: (\w+)", text, re.M).group(1).lower()
    command = [str(binary), "analyze", "--input", str(source), "--output", str(out), "--mode", mode,
               "--artifacts", "report"]
    if re.search(r"^run_uncertainty: false", text, re.M):
        command.append("--no-uncertainty")
    reference = re.search(r'^reference_expression: "?([^"\n]*)"?$', text, re.M)
    if reference and reference.group(1) not in ("", "null"):
        command += ["--reference-expression", reference.group(1)]
    return command


def bank_baseline(job: dict) -> Path:
    return MIRROR / "benchmarks" / job["bank"] / f"{job['variant']}_v03" / "results" / job["sid"]


def stability_jobs(spectra: list[str], seeds: int) -> list[dict]:
    return [{"kind": "stability", "spectrum": spectrum, "seed_index": index, "seed": STABILITY_SEEDS[index - 1],
             "key": f"{spectrum}/seed-{index:02}"}
            for spectrum in spectra for index in range(1, seeds + 1)]


def stability_command(job: dict, binary: Path, out: Path) -> list[str]:
    bank, spectrum = job["spectrum"].split("__", 1)
    source = STABILITY_INPUTS / bank / "spectra" / f"{spectrum}.csv"
    return [str(binary), "analyze", "--input", str(source), "--output", str(out), "--no-uncertainty",
            "--mode", "quick", "--multistarts", "1024", "--seed", str(job["seed"]), "--no-sensitivity",
            "--artifacts", "report"]


def stability_baseline(job: dict) -> Path:
    return STABILITY / job["spectrum"] / f"seed-{job['seed_index']:02}"


# ---------------------------------------------------------------------- tiers

def spread(items: list, count: int) -> list:
    """`count` items evenly spaced through a sorted list (deterministic)."""
    if count >= len(items):
        return list(items)
    step = len(items) / count
    return [items[int(i * step)] for i in range(count)]


def stability_top1(spectrum: str, seeds: int) -> int:
    tops = []
    for index in range(1, seeds + 1):
        report = load(STABILITY / spectrum / f"seed-{index:02}" / "report.json")
        models = (report or {}).get("ranking", {}).get("raw_top5", {}).get("models") or []
        tops.append(models[0]["canonical"] if models else None)
    return len(set(tops))


def select() -> int:
    jobs = bank_jobs()
    by_bank = collections.defaultdict(list)
    for job in jobs:
        by_bank[(job["bank"], job["variant"])].append(job["key"])
    frozen = sorted(by_bank[("frozen500", "pipeline")])
    family = collections.defaultdict(list)
    for key in frozen:
        family[key.rsplit("/", 1)[1].rsplit("-", 1)[0]].append(key)
    t0_frozen = [key for keys in family.values() for key in spread(sorted(keys), 4)]
    t0_dev = [key for bank in ("batterydev500", "corrosion-bayesian-sets", "galeotti-lipo", "nrel-capacity-eis")
              for key in spread(sorted(by_bank[(bank, "pipeline")]), 10)]
    t0_held = spread(sorted(by_bank[("batterydev-all", "pipeline-holdout")]), 16)
    spectra = sorted(path.name for path in STABILITY.iterdir() if (path / "seed-01").is_dir())
    unstable5 = [s for s in spectra if stability_top1(s, 5) > 1]
    stable5 = [s for s in spectra if stability_top1(s, 5) == 1]
    tiers = {
        "T0": {"bank": t0_frozen + t0_dev + t0_held,
               "stability": {"spectra": spread(unstable5, 5) + spread(stable5, 3), "seeds": 3}},
        "T1": {"bank": frozen + sorted(by_bank[("batterydev-all", "pipeline-holdout")]) + t0_dev,
               "stability": {"spectra": spread(unstable5, 20) + spread(stable5, 10), "seeds": 5}},
        "T2": {"bank": sorted(job["key"] for job in jobs),
               "stability": {"spectra": spectra, "seeds": 20}},
    }
    LAB.mkdir(parents=True, exist_ok=True)
    TIERS.write_text(json.dumps(tiers, indent=1) + "\n")
    for name, tier in tiers.items():
        runs = len(tier["bank"]) + len(tier["stability"]["spectra"]) * tier["stability"]["seeds"]
        print(f"{name}: {len(tier['bank'])} bank runs + {len(tier['stability']['spectra'])} x "
              f"{tier['stability']['seeds']} stability runs = {runs}")
    return 0


def tier_jobs(name: str) -> list[dict]:
    tier = json.loads(TIERS.read_text())[name]
    wanted = set(tier["bank"])
    jobs = [job for job in bank_jobs() if job["key"] in wanted]
    return jobs + stability_jobs(tier["stability"]["spectra"], tier["stability"]["seeds"])


# ------------------------------------------------------------------------ run

def out_dir(name: str, job: dict) -> Path:
    return LAB / "runs" / name / job["kind"] / job["key"]


def run(tier: str, binary: Path, name: str, extra: list[str]) -> int:
    jobs = tier_jobs(tier)
    workers = max(1, (os.cpu_count() or 4) // THREADS_PER_RUN)
    env = {**os.environ, "RAYON_NUM_THREADS": str(THREADS_PER_RUN), "OPENBLAS_NUM_THREADS": "1"}
    started = time.monotonic()

    def one(job: dict) -> tuple[str, float]:
        out = out_dir(name, job)
        if (out / "report.json").is_file():
            return "skip", 0.0
        out.mkdir(parents=True, exist_ok=True)
        command = (bank_command if job["kind"] == "bank" else stability_command)(job, binary, out) + extra
        tic = time.monotonic()
        result = subprocess.run(command, capture_output=True, text=True, env=env)
        seconds = time.monotonic() - tic
        (out / "seconds.txt").write_text(f"{seconds:.3f}\n")
        if result.returncode != 0:
            (out / "error.txt").write_text(result.stdout + "\n" + result.stderr)
            return "fail", seconds
        return "ok", seconds

    # Longest jobs (stability, full-mode banks) first so the pool drains evenly.
    order = sorted(jobs, key=lambda job: job["kind"] != "stability")
    done = collections.Counter()
    with ThreadPoolExecutor(workers) as pool:
        for index, (status, _) in enumerate(pool.map(one, order), start=1):
            done[status] += 1
            if index % 50 == 0 or index == len(order):
                print(f"[{index}/{len(order)}] {dict(done)} {(time.monotonic() - started) / 60:.1f} min", flush=True)
    meta = {"tier": tier, "binary": str(binary), "binary_sha256": sha256(binary), "extra_args": extra,
            "workers": workers,
            "threads_per_run": THREADS_PER_RUN, "minutes": round((time.monotonic() - started) / 60, 1),
            "status": dict(done)}
    (LAB / "runs" / name / f"{tier}.meta.json").write_text(json.dumps(meta, indent=1) + "\n")
    print(json.dumps(meta))
    return 0 if not done["fail"] else 1


def sha256(path: Path) -> str:
    import hashlib
    return hashlib.sha256(path.read_bytes()).hexdigest()


# -------------------------------------------------------------------- metrics

def load(path: Path) -> dict | None:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError):
        return None


def truth() -> dict[tuple[str, str], str]:
    table = {}
    for bank in LABELLED:
        path = MIRROR / "benchmarks" / bank / "truth.csv"
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                if row.get("expression"):
                    table[(bank, row["id"])] = reports.canonical(row["expression"])
    return table


def bank_metrics(folder: Path, job: dict, labels: dict) -> dict | None:
    report, final = load(folder / "report.json"), load(folder / "final_report.json")
    if not report or not final or "ranking" not in report:
        return None
    decision = final.get("decision") or {}
    state = (report.get("model_set_decision") or {}).get("state") or "missing"
    models = report["ranking"]["raw_top5"]["models"]
    selected = decision.get("selected_circuit")
    row = {
        "answered": not decision.get("abstain") and state != "train_subset_insufficient",
        "resolved": state in RESOLVED,
        "state": state,
        "rmse": next((m["relative_rmse"] for m in models if m["circuit"] == selected), None),
        "signature": (selected, tuple(m["circuit"] for m in models), state),
    }
    label = labels.get((job["bank"], job["sid"]))
    if label:
        row["top1_truth"] = bool(selected) and reports.canonical(selected) == label
        row["top5_truth"] = label in {reports.canonical(m["circuit"]) for m in models}
    return row


def stability_metrics(root, spectra: list[str], seeds: int) -> dict[str, dict]:
    rows = {}
    for spectrum in spectra:
        tops, sets = [], []
        for index in range(1, seeds + 1):
            report = load(root(spectrum, index) / "report.json")
            models = (report or {}).get("ranking", {}).get("raw_top5", {}).get("models") or []
            tops.append(models[0]["canonical"] if models else None)
            sets.append(frozenset(m["canonical"] for m in models))
        rows[spectrum] = {"top1_stable": len(set(tops)) == 1 and None not in tops,
                          "top5_stable": len(set(sets)) == 1}
    return rows


def mcnemar(pairs: list[tuple[bool, bool]]) -> tuple[int, int, float]:
    """Exact two-sided McNemar test: (gained, lost, p)."""
    gained = sum(1 for base, cand in pairs if cand and not base)
    lost = sum(1 for base, cand in pairs if base and not cand)
    n = gained + lost
    if n == 0:
        return gained, lost, 1.0
    k = min(gained, lost)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return gained, lost, min(1.0, 2 * tail)


def wilcoxon(pairs: list[tuple[float, float]]) -> tuple[float, float]:
    """Paired Wilcoxon signed-rank (normal approximation): (median ratio, p)."""
    diffs = [math.log(cand / base) for base, cand in pairs if base and cand and base > 0 and cand > 0]
    diffs = [d for d in diffs if abs(d) > 1e-12]
    if len(diffs) < 6:
        return 1.0, 1.0
    order = sorted(range(len(diffs)), key=lambda i: abs(diffs[i]))
    ranks = [0.0] * len(diffs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and abs(diffs[order[j + 1]]) == abs(diffs[order[i]]):
            j += 1
        for k in range(i, j + 1):
            ranks[order[k]] = (i + j) / 2 + 1
        i = j + 1
    plus = sum(r for r, d in zip(ranks, diffs) if d > 0)
    n = len(diffs)
    mean, sd = n * (n + 1) / 4, math.sqrt(n * (n + 1) * (2 * n + 1) / 24)
    z = (plus - mean) / sd
    p = math.erfc(abs(z) / math.sqrt(2))
    return math.exp(statistics.median(diffs)), p


def compare(tier: str, name: str, base: str | None) -> int:
    spec = json.loads(TIERS.read_text())[tier]
    jobs = tier_jobs(tier)
    labels = truth()
    base_dir = (lambda job: bank_baseline(job)) if not base else (lambda job: out_dir(base, job))
    rows = []
    for job in (j for j in jobs if j["kind"] == "bank"):
        b = bank_metrics(base_dir(job), job, labels)
        c = bank_metrics(out_dir(name, job), job, labels)
        if b and c:
            rows.append((job, b, c))
    missing = sum(1 for j in jobs if j["kind"] == "bank") - len(rows)
    identical = sum(1 for _, b, c in rows if b["signature"] == c["signature"])
    groups = {
        "synthetic": lambda job: job["bank"] == "frozen500",
        "held-out": lambda job: job["bank"] == "batterydev-all",
        "labelled dev": lambda job: job["bank"] in ("batterydev500", "corrosion-bayesian-sets"),
        "all banks": lambda job: True,
    }
    lines = [f"# {name} vs {base or 'paper baseline'} — {tier}", ""]
    if missing:
        lines.append(f"**{missing} bank runs missing on one side** (excluded).")
    lines.append(f"Identical selection, raw Top-5 and state on {identical} of {len(rows)} bank runs.\n")
    lines += ["| group | metric | n | baseline | candidate | gained | lost | p | verdict |",
              "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |"]
    regressions, improvements = [], []

    trend: list[tuple[int, int]] = []

    def verdict(gained, lost, p, metric):
        if not metric.startswith("all banks") and not metric.endswith(":rmse"):
            trend.append((gained, lost))
        if p < ALPHA and lost > gained:
            regressions.append(metric)
            return "**WORSE**"
        if p < ALPHA and gained > lost:
            improvements.append(metric)
            return "better"
        return "≈"

    for group, member in groups.items():
        subset = [(b, c) for job, b, c in rows if member(job)]
        if not subset:
            continue
        for metric in ("top1_truth", "top5_truth", "answered", "resolved"):
            pairs = [(b[metric], c[metric]) for b, c in subset if metric in b and metric in c]
            if not pairs:
                continue
            gained, lost, p = mcnemar(pairs)
            lines.append(f"| {group} | {metric} | {len(pairs)} | {sum(b for b, _ in pairs)} | "
                         f"{sum(c for _, c in pairs)} | {gained} | {lost} | {p:.3g} | "
                         f"{verdict(gained, lost, p, f'{group}:{metric}')} |")
        pairs = [(b["rmse"], c["rmse"]) for b, c in subset]
        ratio, p = wilcoxon(pairs)
        tag = "≈"
        if p < ALPHA and ratio > 1:
            tag = "**WORSE**"
            regressions.append(f"{group}:rmse")
        elif p < ALPHA and ratio < 1:
            tag = "better"
            improvements.append(f"{group}:rmse")
        lines.append(f"| {group} | selected rmse (median ratio) | {len(pairs)} | 1 | {ratio:.3f} | | | {p:.3g} | {tag} |")
    stab = spec["stability"]
    base_root = (lambda s, i: STABILITY / s / f"seed-{i:02}") if not base else \
        (lambda s, i: LAB / "runs" / base / "stability" / s / f"seed-{i:02}")
    cand_root = lambda s, i: LAB / "runs" / name / "stability" / s / f"seed-{i:02}"  # noqa: E731
    b_stab = stability_metrics(base_root, stab["spectra"], stab["seeds"])
    c_stab = stability_metrics(cand_root, stab["spectra"], stab["seeds"])
    for metric in ("top1_stable", "top5_stable"):
        pairs = [(b_stab[s][metric], c_stab[s][metric]) for s in stab["spectra"]]
        gained, lost, p = mcnemar(pairs)
        lines.append(f"| stability {len(stab['spectra'])}x{stab['seeds']} | {metric} | {len(pairs)} | "
                     f"{sum(b for b, _ in pairs)} | {sum(c for _, c in pairs)} | {gained} | {lost} | {p:.3g} | "
                     f"{verdict(gained, lost, p, f'stability:{metric}')} |")
    seconds = [float((out_dir(name, job) / "seconds.txt").read_text()) for job in jobs
               if (out_dir(name, job) / "seconds.txt").is_file()]
    if seconds:
        lines.append(f"\nCandidate median run time {statistics.median(seconds):.1f} s over {len(seconds)} runs.")
    # A small tier rarely reaches p < 0.05: there a change goes up when nothing is
    # significantly worse and the net count on the guarded binary metrics favours it.
    net = sum(gain - loss for gain, loss in trend)
    if regressions:
        decision = "REVERT"
    elif improvements or net > 0:
        decision = "PROMOTE"
    else:
        decision = "NO EFFECT"
    lines += ["", f"**Decision: {decision}**",
              f"- significantly worse: {', '.join(regressions) or 'none'}",
              f"- significantly better: {', '.join(improvements) or 'none'}",
              f"- net gained minus lost over the group metrics: {net:+d}"]
    text = "\n".join(lines) + "\n"
    (LAB / "runs" / name / f"{tier}.compare.md").write_text(text)
    print(text)
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("select")
    for command in ("run", "compare"):
        p = sub.add_parser(command)
        p.add_argument("--tier", required=True, choices=("T0", "T1", "T2"))
        p.add_argument("--name", required=True)
        if command == "run":
            p.add_argument("--binary", type=Path, required=True)
            p.add_argument("--extra", default="", help="extra `eis analyze` flags, e.g. '--no-neighbours'")
        else:
            p.add_argument("--base", help="another lab run instead of the paper baseline")
    args = parser.parse_args()
    if args.command == "select":
        return select()
    if args.command == "run":
        return run(args.tier, args.binary.resolve(), args.name, args.extra.split())
    return compare(args.tier, args.name, args.base)


if __name__ == "__main__":
    raise SystemExit(main())
