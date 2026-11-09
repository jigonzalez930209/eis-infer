#!/usr/bin/env python3
"""Sealed test 5: physical circuits of known topology (`paper/protocols/test-5/PROTOCOL.md`).

Three subcommands, one per phase of the seal (protocol §7):

    python3 scripts/test5/physical.py freeze
    python3 scripts/test5/physical.py bind --binary target/release/eis
    python3 scripts/test5/physical.py open --binary target/release/eis --out <run directory> [--workers 28]

`freeze` records the protocol, the analysis code and the D1 source hash.
`bind` records the imported banks, their sources, the importer and the engine
binary; it refuses to run if the protocol or the analysis code changed since
the freeze. `open` refuses to run unless every bound hash still matches, runs
the engine (11 seeds, no split), and writes `paper/evidence/test-5/` and
`paper/manifests/test-5-opened.json`. Nothing but `open` runs an engine.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test3"))
sys.path.insert(0, str(ROOT / "scripts" / "evaluation"))
import endpoints  # noqa: E402
import reports  # noqa: E402
import runs  # noqa: E402

PROTOCOL = ROOT / "paper" / "protocols" / "test-5" / "PROTOCOL.md"
MANIFEST = ROOT / "paper" / "manifests" / "test-5-manifest.json"
OPENED = ROOT / "paper" / "manifests" / "test-5-opened.json"
EVIDENCE = ROOT / "paper" / "evidence" / "test-5"
IMPORTER = "scripts/test5/import_sources.py"
ENGINE_SHA256 = "79d228d68ff0842d0941347587d1e7aafb83fd7e34c84354ad59d53de5b10ec5"
ENGINE_COMMIT = "f848220fba10a885f65289bc1351c39797758da9"
ANALYSIS_FILES = (
    "scripts/test5/physical.py",
    "scripts/test3/endpoints.py",
    "scripts/test3/runs.py",
    "scripts/evaluation/reports.py",
)
D1_SOURCE_SHA256 = "fe1696549bf7a28c8747260afccbb9ace0fda4a880752b90c46e41b707909eb7"

# Population -> bank. The constructed topology and the nominal values of each
# spectrum are in the bank's `truth.csv` and `manifest.json` (`nominal`).
POPULATIONS = {
    "D1": "dummy-randles-miranda",
    "D2": "dummy-beaunier-lentka",
    "D3": "dummy-diode-lentka",
}
GATED = ("D1", "D2")
SEEDS = runs.STABILITY_SEEDS
PRIMARY_SEED = 42
P1_SHARE = 0.75
TOLERANCE = {"R": 0.05, "C": 0.20}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def head_commit() -> str:
    return subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT, capture_output=True, text=True,
                          check=True).stdout.strip()


def analysis_hashes() -> dict[str, str]:
    return {name: sha256(ROOT / name) for name in ANALYSIS_FILES}


def bank_dir(population: str) -> Path:
    return ROOT / "datasets" / "banks" / POPULATIONS[population]


def bank_hashes(population: str) -> dict[str, str]:
    folder = bank_dir(population)
    files = sorted(path for path in folder.rglob("*") if path.is_file())
    return {str(path.relative_to(ROOT)): sha256(path) for path in files}


def load_manifest() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def write_json(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ------------------------------------------------------------------ seal

def freeze(_: argparse.Namespace) -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists: the test is already frozen")
    write_json(MANIFEST, {
        "manifest": "test-5",
        "status": "frozen_unbound",
        "frozen_at": now(),
        "repository_commit_before_freeze": head_commit(),
        "protocol": str(PROTOCOL.relative_to(ROOT)),
        "protocol_sha256": sha256(PROTOCOL),
        "analysis_sha256": analysis_hashes(),
        "engine": {"binary_sha256": ENGINE_SHA256, "source_commit": ENGINE_COMMIT},
        "sources": {"D1": {"doi": "10.5281/zenodo.22178264", "archive_sha256": D1_SOURCE_SHA256}},
    })
    print(f"wrote {MANIFEST}")
    return 0


def require_frozen_state(manifest: dict) -> None:
    if sha256(PROTOCOL) != manifest["protocol_sha256"]:
        raise SystemExit("the protocol changed after the freeze")
    if analysis_hashes() != manifest["analysis_sha256"]:
        raise SystemExit("the analysis code changed after the freeze")


def bind(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    if manifest["status"] != "frozen_unbound":
        raise SystemExit(f"status is {manifest['status']}, not frozen_unbound")
    require_frozen_state(manifest)
    if sha256(args.binary) != ENGINE_SHA256:
        raise SystemExit("the binary is not the released engine")
    populations = {}
    for population in POPULATIONS:
        folder = bank_dir(population)
        if not folder.exists():
            continue
        bank = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        populations[population] = {
            "bank": POPULATIONS[population],
            "spectra": bank["spectra"],
            "source_sha256": bank["source_sha256"],
            "files_sha256": bank_hashes(population),
        }
    if "D1" not in populations:
        raise SystemExit("D1 is not imported")
    d1_sources = {entry["sha256"] for entry in populations["D1"]["source_sha256"]}
    if D1_SOURCE_SHA256 not in d1_sources:
        raise SystemExit("D1 was imported from another archive than the frozen one")
    manifest.update({
        "status": "bound_unopened",
        "bound_at": now(),
        "repository_commit_before_binding": head_commit(),
        "importer_sha256": sha256(ROOT / IMPORTER),
        "populations": populations,
    })
    write_json(MANIFEST, manifest)
    print(f"bound {', '.join(f'{k} ({v['spectra']})' for k, v in populations.items())} into {MANIFEST}")
    return 0


# ------------------------------------------------------------------ analysis

def parse(expression: str):
    """A circuit as a tree: ('s', [children]), ('p', [children]) or ('e', kind, label)."""
    expression = expression.strip()
    if expression.startswith("p(") and expression.endswith(")") and \
            len(reports.split_top(expression[2:-1], ",")) >= 1 and reports.is_parallel_group(expression):
        return ("p", [parse(part) for part in reports.split_top(expression[2:-1], ",")])
    parts = reports.split_top(expression, "-")
    if len(parts) > 1:
        return ("s", [parse(part) for part in parts])
    match = re.fullmatch(r"([A-Za-z]+)(\d*)", expression)
    if not match:
        raise ValueError(f"unknown element {expression!r}")
    return ("e", match.group(1), expression)


def key(node) -> str:
    if node[0] == "e":
        return node[1]
    inner = sorted(key(child) for child in node[1])
    return ("p(" + ",".join(inner) + ")") if node[0] == "p" else "-".join(inner)


def leaves(node, path=()) -> dict[tuple, str]:
    """Element labels by their position in the canonically ordered tree."""
    if node[0] == "e":
        return {path: node[2]}
    out = {}
    for index, child in enumerate(sorted(node[1], key=key)):
        out.update(leaves(child, path + (index,)))
    return out


def drop_series_resistance(node, reference) -> tuple:
    """Removes a top-level series resistance that the constructed topology lacks."""
    if node[0] == "s" and not (reference[0] == "s" and any(c[0] == "e" and c[1] == "R" for c in reference[1])):
        kept = [child for child in node[1] if not (child[0] == "e" and child[1] == "R")]
        if len(kept) == 1:
            return kept[0], [child[2] for child in node[1] if child[0] == "e" and child[1] == "R"]
        if len(kept) < len(node[1]):
            return ("s", kept), [child[2] for child in node[1] if child[0] == "e" and child[1] == "R"]
    return node, []


def align(selected: str, constructed: str) -> tuple[dict[str, str], list[str]] | None:
    """Maps constructed element labels to fitted labels, or None when the trees differ."""
    reference = parse(constructed)
    fitted, extra = drop_series_resistance(parse(selected), reference)
    if key(fitted) != key(reference):
        return None
    a, b = leaves(reference), leaves(fitted)
    if set(a) != set(b):
        return None
    return {a[path]: b[path] for path in a}, extra


def match_ignoring_series_inductance(selected: str | None, constructed: str) -> bool:
    """Topology match after removing top-level series inductances (wiring)."""
    if not selected:
        return False
    node = parse(selected)
    if node[0] == "s":
        kept = [part for part, child in zip(reports.split_top(selected, "-"), node[1])
                if not (child[0] == "e" and child[1] == "L")]
        selected = "-".join(kept) if kept else selected
    return reports.canonical(selected) == reports.canonical(constructed)


def read_parameters(final_report: dict, circuit: str) -> dict[str, dict]:
    for fit in final_report.get("fits") or []:
        if fit["circuit"] == circuit:
            return {p["name"]: p for p in fit["parameters"]}
    return {}


def run_one(binary: Path, spectrum: Path, target: Path, seed: int) -> float:
    report = target / "final_report.json"
    if report.exists():
        return float(json.loads((target / "timing.json").read_text())["seconds"]) if (target / "timing.json").exists() else math.nan
    start = time.monotonic()
    result = subprocess.run([str(binary), "analyze", "--input", str(spectrum), "--output", str(target),
                             *runs.STABILITY_ARGS, "--seed", str(seed)], capture_output=True, text=True)
    seconds = time.monotonic() - start
    if result.returncode != 0:
        raise RuntimeError(f"{spectrum.name} seed {seed}: {result.stderr[-400:]}")
    (target / "timing.json").write_text(json.dumps({"seconds": seconds}), encoding="utf-8")
    return seconds


def jaccard(a: set, b: set) -> float:
    return len(a & b) / len(a | b) if a | b else 1.0


def wilson_text(k: int, n: int) -> dict:
    if n == 0:
        return {"k": 0, "n": 0}
    low, high = endpoints.wilson(k, n)
    return {"k": k, "n": n, "rate": k / n, "wilson95": [low, high]}


def open_test(args: argparse.Namespace) -> int:
    manifest = load_manifest()
    if manifest["status"] != "bound_unopened":
        raise SystemExit(f"status is {manifest['status']}, not bound_unopened")
    require_frozen_state(manifest)
    if sha256(args.binary) != ENGINE_SHA256:
        raise SystemExit("the binary is not the released engine")
    if sha256(ROOT / IMPORTER) != manifest["importer_sha256"]:
        raise SystemExit("the importer changed after the binding")
    for population, bound in manifest["populations"].items():
        if bank_hashes(population) != bound["files_sha256"]:
            raise SystemExit(f"{population}: the imported bank changed after the binding")

    jobs, truth, nominal = [], {}, {}
    for population, bound in manifest["populations"].items():
        folder = bank_dir(population)
        bank = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
        with (folder / "truth.csv").open(encoding="utf-8") as handle:
            for row in csv.DictReader(handle):
                spectrum = folder / "spectra" / f"{row['id']}.csv"
                truth[(population, row["id"])] = row["expression"]
                nominal[(population, row["id"])] = (bank.get("nominal") or {}).get(row["id"], {})
                jobs.extend(((population, row["id"]), spectrum, seed) for seed in SEEDS)

    out = args.out
    started = now()

    def work(job):
        (population, spectrum_id), spectrum, seed = job
        return job, run_one(args.binary, spectrum, out / population / spectrum_id / f"seed-{seed}", seed)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        timings = {(job[0], job[2]): seconds for job, seconds in pool.map(work, jobs)}

    rows, per_spectrum = [], {}
    for (population, spectrum_id), constructed in sorted(truth.items()):
        seeds = {}
        for seed in SEEDS:
            target = out / population / spectrum_id / f"seed-{seed}"
            seeds[seed] = (endpoints.read_run(spectrum_id, target / "final_report.json"),
                           json.loads((target / "final_report.json").read_text(encoding="utf-8")))
        run, report = seeds[PRIMARY_SEED]
        match = endpoints.truth_match(run, constructed)
        in_top5 = any(reports.canonical(c) == reports.canonical(constructed) for c in run.top5)
        parameters = read_parameters(report, run.selected) if run.selected else {}
        recovery = {}
        aligned = align(run.selected, constructed) if (match and run.selected) else None
        if aligned:
            mapping, extra = aligned
            for label, value in nominal[(population, spectrum_id)].items():
                fitted = parameters.get(mapping.get(label, ""), {})
                if "value" in fitted:
                    kind = re.match(r"[A-Za-z]+", label).group(0)
                    error = fitted["value"] / value - 1.0
                    recovery[label] = {
                        "fitted_label": mapping[label], "nominal": value, "fitted": fitted["value"],
                        "relative_error": error, "tolerance": TOLERANCE.get(kind),
                        "within_tolerance": abs(error) <= TOLERANCE[kind] if kind in TOLERANCE else None,
                        "identifiable": fitted.get("identifiable"), "at_bound": fitted.get("at_bound"),
                    }
            extra_values = {label: parameters.get(label, {}).get("value") for label in extra}
        else:
            extra_values = {}
        canonical_top1 = [reports.canonical(seeds[s][0].selected or "") for s in SEEDS]
        top5_sets = [set(seeds[s][0].top5) for s in SEEDS]
        lin_kk = report.get("lin_kk") or {}
        selected_fit = next((f for f in report.get("fits") or [] if f["circuit"] == run.selected), {})
        record = {
            "population": population,
            "spectrum": spectrum_id,
            "constructed": constructed,
            "selected": run.selected,
            "top5": list(run.top5),
            "top1_match": match,
            "top1_match_ignoring_series_inductance": match_ignoring_series_inductance(run.selected, constructed),
            "top5_contains": in_top5,
            "state": run.state,
            "resolved": run.resolved,
            "answered": run.answered,
            "noise_free_flag": run.noise_free,
            "false_certainty": run.resolved and not match,
            "lin_kk_status": lin_kk.get("status"),
            "lin_kk_relative_rms": lin_kk.get("relative_rms"),
            "top1_relative_rmse": selected_fit.get("relative_rmse"),
            "top1_has_inductance": bool(run.selected and re.search(r"(^|[-,(])L\d", run.selected)),
            "extra_series_resistance": extra_values,
            "parameter_recovery": recovery,
            "parameter_states": {name: {"identifiable": p.get("identifiable"), "at_bound": p.get("at_bound")}
                                 for name, p in parameters.items()},
            "canonical_top1_stable_11": len(set(canonical_top1)) == 1,
            "canonical_top1_by_seed": canonical_top1,
            "raw_top5_stable_11": all(s == top5_sets[0] for s in top5_sets),
            "raw_top5_mean_jaccard": sum(jaccard(a, b) for a, b in itertools.combinations(top5_sets, 2))
            / math.comb(len(top5_sets), 2),
            "seconds_primary": timings.get(((population, spectrum_id), PRIMARY_SEED)),
        }
        per_spectrum[(population, spectrum_id)] = record
        rows.append(record)

    gated = [r for r in rows if r["population"] in GATED]
    p1 = sum(r["top1_match"] for r in gated)
    p2 = sum(r["top5_contains"] for r in gated)
    p3 = sum(r["false_certainty"] for r in gated)
    p4 = sum(r["noise_free_flag"] for r in gated)
    gates = {
        "P1_top1_match": {**wilson_text(p1, len(gated)), "gate": f">= {P1_SHARE:.0%}",
                          "pass": bool(gated) and p1 / len(gated) >= P1_SHARE},
        "P2_top5_contains": {**wilson_text(p2, len(gated)), "gate": "all", "pass": bool(gated) and p2 == len(gated)},
        "P3_false_certainty": {"count": p3, "n": len(gated), "gate": "none", "pass": p3 == 0},
        "P4_noise_free_flag": {"count": p4, "n": len(gated), "gate": "none", "pass": p4 == 0},
    }
    by_population = {}
    for population in sorted({r["population"] for r in rows}):
        members = [r for r in rows if r["population"] == population]
        states = {}
        for r in members:
            states[r["state"]] = states.get(r["state"], 0) + 1
        by_population[population] = {
            "spectra": len(members),
            "top1_match": wilson_text(sum(r["top1_match"] for r in members), len(members)),
            "top1_match_ignoring_series_inductance": wilson_text(
                sum(r["top1_match_ignoring_series_inductance"] for r in members), len(members)),
            "top5_contains": wilson_text(sum(r["top5_contains"] for r in members), len(members)),
            "resolved": sum(r["resolved"] for r in members),
            "states": states,
            "canonical_top1_stable_11": sum(r["canonical_top1_stable_11"] for r in members),
            "raw_top5_stable_11": sum(r["raw_top5_stable_11"] for r in members),
        }
    summary = {
        "test": "test-5",
        "engine_binary_sha256": ENGINE_SHA256,
        "opened_at": started,
        "passed": all(gate["pass"] for gate in gates.values()),
        "gates": gates,
        "by_population": by_population,
        "spectra": rows,
    }
    write_json(EVIDENCE / "summary.json", summary)
    flat = ["population", "spectrum", "constructed", "selected", "top1_match", "top5_contains", "state",
            "resolved", "noise_free_flag", "lin_kk_status", "top1_relative_rmse", "canonical_top1_stable_11",
            "raw_top5_stable_11", "seconds_primary"]
    with (EVIDENCE / "per_spectrum.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=flat)
        writer.writeheader()
        for r in rows:
            writer.writerow({k: r[k] for k in flat})
    write_json(OPENED, {
        "manifest": "test-5",
        "opened_at": started,
        "repository_commit_at_opening": head_commit(),
        "manifest_sha256": sha256(MANIFEST),
        "engine_binary_sha256": ENGINE_SHA256,
        "evidence": {name: sha256(EVIDENCE / name) for name in ("summary.json", "per_spectrum.csv")},
        "passed": summary["passed"],
    })
    print(json.dumps({"passed": summary["passed"], "gates": gates}, indent=2))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("freeze").set_defaults(func=freeze)
    b = sub.add_parser("bind")
    b.add_argument("--binary", type=Path, required=True)
    b.set_defaults(func=bind)
    o = sub.add_parser("open")
    o.add_argument("--binary", type=Path, required=True)
    o.add_argument("--out", type=Path, required=True)
    o.add_argument("--workers", type=int, default=28)
    o.set_defaults(func=open_test)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
