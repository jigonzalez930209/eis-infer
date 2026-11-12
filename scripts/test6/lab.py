#!/usr/bin/env python3
"""Sealed test 6: laboratory dummy cells (`paper/protocols/test-6/PROTOCOL.md`).

    python3 scripts/test6/lab.py freeze
    python3 scripts/test6/lab.py bind --binary target/release/eis --comparator <c7r binary>
    python3 scripts/test6/lab.py open --out <run directory> [--workers 28]

`freeze` records the protocol, the source hashes, the importer and the
analysis code. `bind` records the imported bank and both binaries; it refuses
to run if anything frozen changed. `open` refuses to run unless every bound
hash matches, runs both engines once (11 seeds, no split), and writes
`paper/evidence/test-6/` and `paper/manifests/test-6-opened.json`. Nothing but
`open` runs an engine.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for folder in ("test3", "test5", "fastsuite", "evaluation"):
    sys.path.insert(0, str(ROOT / "scripts" / folder))
import endpoints  # noqa: E402
import physical as test5  # noqa: E402
import physical_set  # noqa: E402
import runs  # noqa: E402

PROTOCOL = ROOT / "paper" / "protocols" / "test-6" / "PROTOCOL.md"
SOURCES = ROOT / "paper" / "protocols" / "test-6" / "source-sha256.txt"
MANIFEST = ROOT / "paper" / "manifests" / "test-6-manifest.json"
OPENED = ROOT / "paper" / "manifests" / "test-6-opened.json"
EVIDENCE = ROOT / "paper" / "evidence" / "test-6"
BANK = ROOT / "datasets" / "banks" / "dummy-lab-20260505"
IMPORTER = "scripts/test6/import_teq4z.py"
ANALYSIS_FILES = (
    "scripts/test6/lab.py",
    "scripts/fastsuite/physical_set.py",
    "scripts/test5/physical.py",
    "scripts/test3/endpoints.py",
    "scripts/test3/runs.py",
    "scripts/evaluation/reports.py",
)
GATED = ("L1", "L2", "L3")
Q1_SHARE = 0.75
Q2_SHARE = 0.90
PRIMARY_SEED = 42
ARMS = ("engine", "comparator")


def frozen_hashes() -> dict:
    return {
        "protocol_sha256": test5.sha256(PROTOCOL),
        "sources_sha256": test5.sha256(SOURCES),
        "importer_sha256": test5.sha256(ROOT / IMPORTER),
        "analysis_sha256": {name: test5.sha256(ROOT / name) for name in ANALYSIS_FILES},
    }


def bank_hashes() -> dict[str, str]:
    return {str(p.relative_to(ROOT)): test5.sha256(p) for p in sorted(BANK.rglob("*")) if p.is_file()}


def load() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def require(manifest: dict, status: str) -> None:
    if manifest["status"] != status:
        raise SystemExit(f"status is {manifest['status']}, not {status}")
    current = frozen_hashes()
    for key, value in current.items():
        if manifest[key] != value:
            raise SystemExit(f"{key} changed after the freeze")


def freeze(_: argparse.Namespace) -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists: the test is already frozen")
    test5.write_json(MANIFEST, {"manifest": "test-6", "status": "frozen_unbound", "frozen_at": test5.now(),
                                "repository_commit_before_freeze": test5.head_commit(), **frozen_hashes()})
    print(f"wrote {MANIFEST}")
    return 0


def bind(args: argparse.Namespace) -> int:
    manifest = load()
    require(manifest, "frozen_unbound")
    bank = json.loads((BANK / "manifest.json").read_text(encoding="utf-8"))
    listed = {line.split(maxsplit=1)[1]: line.split()[0] for line in SOURCES.read_text().splitlines() if line}
    if any(listed.get(entry["file"]) != entry["sha256"] for entry in bank["source_sha256"]):
        raise SystemExit("the bank was imported from other files than the frozen sources")
    manifest.update({
        "status": "bound_unopened", "bound_at": test5.now(),
        "repository_commit_before_binding": test5.head_commit(),
        "engine": {"binary": str(args.binary), "binary_sha256": test5.sha256(args.binary),
                   "source_commit": test5.head_commit()},
        "comparator": {"binary": str(args.comparator), "binary_sha256": test5.sha256(args.comparator)},
        "bank": {"name": BANK.name, "spectra": bank["spectra"], "files_sha256": bank_hashes()},
    })
    test5.write_json(MANIFEST, manifest)
    print(f"bound {bank['spectra']} spectra into {MANIFEST}")
    return 0


def truth() -> list[dict]:
    with (BANK / "truth.csv").open(encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def run_all(binary: Path, out: Path, workers: int) -> None:
    jobs = [(row["id"], seed) for row in truth() for seed in runs.STABILITY_SEEDS]

    def one(job: tuple[str, int]) -> None:
        key, seed = job
        target = out / key / f"seed-{seed}"
        if (target / "final_report.json").exists():
            return
        result = subprocess.run([str(binary), "analyze", "--input", str(BANK / "spectra" / f"{key}.csv"),
                                 "--output", str(target), *runs.STABILITY_ARGS, "--seed", str(seed)],
                                capture_output=True, text=True)
        if result.returncode != 0:
            raise RuntimeError(f"{key} seed {seed}: {result.stderr[-400:]}")

    with ThreadPoolExecutor(workers) as pool:
        list(pool.map(one, jobs))


def score(out: Path) -> dict:
    rows = []
    for row in truth():
        constructed = row["expression"] or None
        seeds = {seed: endpoints.read_run(row["id"], out / row["id"] / f"seed-{seed}" / "final_report.json")
                 for seed in runs.STABILITY_SEEDS}
        primary = seeds[PRIMARY_SEED]
        final = json.loads((out / row["id"] / f"seed-{PRIMARY_SEED}" / "final_report.json").read_text())
        report = json.loads((out / row["id"] / f"seed-{PRIMARY_SEED}" / "report.json").read_text())
        klass = (lambda c: physical_set.matches(c, constructed, True, lossy=True)) if constructed else (lambda c: False)
        top1_class = klass(primary.selected)
        rows.append({
            "id": row["id"], "population": row["population"], "constructed": constructed,
            "selected": primary.selected, "state": primary.state, "resolved": primary.resolved,
            "top1_canonical": bool(constructed) and physical_set.matches(primary.selected, constructed, False),
            "top1_class": top1_class,
            "top5_class": any(klass(c) for c in primary.top5),
            "top5": list(primary.top5),
            "false_certainty": bool(constructed) and primary.resolved and not top1_class,
            "noise_free": primary.noise_free,
            "lin_kk": {k: final["lin_kk"].get(k) for k in ("status", "relative_rms", "residual_runs_z")},
            "accuracy_rule_applied": report["decision"].get("accuracy_primary") is not None,
            "fitted_top1": test5.read_parameters(final, primary.selected) if primary.selected else {},
            "top1_stable_11_seeds": len({physical_set.reports.canonical(r.selected or "") for r in seeds.values()}) == 1,
            "top1_class_seeds": sum(klass(r.selected) for r in seeds.values()),
        })
    gated = [r for r in rows if r["population"] in GATED]

    def share(key: str, members: list[dict]) -> dict:
        return test5.wilson_text(sum(r[key] for r in members), len(members))

    q1 = sum(r["top1_class"] for r in gated) / len(gated)
    q2 = sum(r["top5_class"] for r in gated) / len(gated)
    gates = {
        "Q1_top1_class": {"value": share("top1_class", gated), "gate": f">= {Q1_SHARE}", "pass": q1 >= Q1_SHARE},
        "Q2_top5_class": {"value": share("top5_class", gated), "gate": f">= {Q2_SHARE}", "pass": q2 >= Q2_SHARE},
        "Q3_false_certainty": {"value": sum(r["false_certainty"] for r in rows), "gate": "0",
                               "pass": not any(r["false_certainty"] for r in rows)},
        "Q4_noise_free": {"value": sum(r["noise_free"] for r in rows), "gate": "0",
                          "pass": not any(r["noise_free"] for r in rows)},
    }
    populations = sorted({r["population"] for r in rows})
    return {
        "gates": gates, "passes": all(g["pass"] for g in gates.values()),
        "secondary": {
            "top1_canonical_gated": share("top1_canonical", gated),
            "by_population": {p: {key: share(key, [r for r in rows if r["population"] == p])
                                  for key in ("top1_canonical", "top1_class", "top5_class", "resolved",
                                              "top1_stable_11_seeds", "accuracy_rule_applied")}
                              for p in populations},
        },
        "rows": rows,
    }


def mcnemar_exact(b: int, c: int) -> float:
    from math import comb
    n = b + c
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, k) for k in range(0, min(b, c) + 1)) / 2 ** n)


def open_test(args: argparse.Namespace) -> int:
    manifest = load()
    require(manifest, "bound_unopened")
    if bank_hashes() != manifest["bank"]["files_sha256"]:
        raise SystemExit("the bank changed after the binding")
    binaries = {arm: Path(manifest[arm]["binary"]) for arm in ARMS}
    for arm, binary in binaries.items():
        if test5.sha256(binary) != manifest[arm]["binary_sha256"]:
            raise SystemExit(f"the {arm} binary changed after the binding")
    started = test5.now()
    timing = {}
    for arm, binary in binaries.items():
        clock = time.monotonic()
        run_all(binary, args.out / arm, args.workers)
        timing[arm] = round(time.monotonic() - clock, 1)
    results = {arm: score(args.out / arm) for arm in ARMS}
    pairs = list(zip(results["engine"]["rows"], results["comparator"]["rows"]))
    gated = [(a, b) for a, b in pairs if a["population"] in GATED]
    b = sum(a["top1_class"] and not c["top1_class"] for a, c in gated)
    c = sum(c["top1_class"] and not a["top1_class"] for a, c in gated)
    summary = {
        "test": "test-6", "opened_at": started, "closed_at": test5.now(), "wall_seconds": timing,
        "passes": results["engine"]["passes"],
        "engine": results["engine"], "comparator": results["comparator"],
        "q1_paired": {"engine_only": b, "comparator_only": c, "mcnemar_exact_p": mcnemar_exact(b, c)},
    }
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    test5.write_json(EVIDENCE / "results.json", summary)
    test5.write_json(OPENED, {"manifest": "test-6", "opened_at": started, "closed_at": summary["closed_at"],
                              "manifest_sha256": test5.sha256(MANIFEST), "results_sha256":
                              test5.sha256(EVIDENCE / "results.json"), "passes": summary["passes"]})
    print(json.dumps({k: v for k, v in summary["engine"]["gates"].items()}, indent=1))
    print("PASS" if summary["passes"] else "FAIL", summary["q1_paired"])
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("freeze").set_defaults(func=freeze)
    b = sub.add_parser("bind")
    b.add_argument("--binary", type=Path, required=True)
    b.add_argument("--comparator", type=Path, required=True)
    b.set_defaults(func=bind)
    o = sub.add_parser("open")
    o.add_argument("--out", type=Path, required=True)
    o.add_argument("--workers", type=int, default=26)
    o.set_defaults(func=open_test)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
