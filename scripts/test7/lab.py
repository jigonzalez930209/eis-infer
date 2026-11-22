#!/usr/bin/env python3
"""Sealed test 7: laboratory dummy cells with a characterised chain (`paper/protocols/test-7/PROTOCOL.md`).

    python3 scripts/test7/lab.py check  --source datasets/<YYYYMMDD>
    python3 scripts/test7/lab.py freeze --source datasets/<YYYYMMDD>
    #   commit and push the freeze, then archive that commit at Zenodo
    python3 scripts/test7/lab.py bind --binary <frozen eis> (--zenodo-doi 10.5281/zenodo.<n> | --light)
    #   commit and push the binding
    python3 scripts/test7/lab.py open --out <run directory> [--workers 26]

`check` validates the metadata and imports into a temporary folder; it writes
nothing in the repository. `freeze` writes `source-sha256.txt`, imports the
bank and records the protocol, the sources, the importer, the analysis code
and the bank in the manifest. `bind` refuses anything but the released engine
and records the Zenodo DOI of the frozen commit. `open` refuses to run unless
every bound hash matches, runs the engine once (11 seeds, no split) and writes
`paper/evidence/test-7/` and `paper/manifests/test-7-opened.json`. Nothing but
`open` runs an engine.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import re
import statistics
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for folder in ("test3", "test5", "test7", "fastsuite", "evaluation"):
    sys.path.insert(0, str(ROOT / "scripts" / folder))
import endpoints  # noqa: E402
import import_lab  # noqa: E402
import physical as test5  # noqa: E402
import physical_set  # noqa: E402
import runs  # noqa: E402

FOLDER = ROOT / "paper" / "protocols" / "test-7"
PROTOCOL = FOLDER / "PROTOCOL.md"
SOURCES = FOLDER / "source-sha256.txt"
MANIFEST = ROOT / "paper" / "manifests" / "test-7-manifest.json"
OPENED = ROOT / "paper" / "manifests" / "test-7-opened.json"
EVIDENCE = ROOT / "paper" / "evidence" / "test-7"
BANK = ROOT / "datasets" / "banks" / "dummy-lab-test7"
IMPORTER = "scripts/test7/import_lab.py"
ANALYSIS_FILES = (
    "scripts/test7/lab.py",
    "scripts/fastsuite/physical_set.py",
    "scripts/test5/physical.py",
    "scripts/test3/endpoints.py",
    "scripts/test3/runs.py",
    "scripts/evaluation/reports.py",
)
# The frozen engine of the revision (protocol §2 as amended 2026-11-22):
# source commit 1dda2ea, release build.
RELEASED_SHA256 = "d6e14a3c20506e260645ee6d1b6d62b71f2f93845ccc4f8598538e2ec78892ba"
DOI = re.compile(r"^10\.5281/zenodo\.\d+$")
GATED = import_lab.GATED
KNOWN = tuple(import_lab.NETWORKS)
Q1_SHARE = 0.75
Q2_SHARE = 0.90
PRIMARY_SEED = 42
R_WITHIN, C_WITHIN = 0.02, 0.05


def frozen_hashes() -> dict:
    return {
        "protocol_sha256": test5.sha256(PROTOCOL),
        "sources_sha256": test5.sha256(SOURCES),
        "importer_sha256": test5.sha256(ROOT / IMPORTER),
        "analysis_sha256": {name: test5.sha256(ROOT / name) for name in ANALYSIS_FILES},
    }


def bank_hashes() -> dict[str, str]:
    return {str(p.relative_to(BANK.parent)): test5.sha256(p) for p in sorted(BANK.rglob("*")) if p.is_file()}


def load() -> dict:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def require(manifest: dict, status: str) -> None:
    if manifest["status"] != status:
        raise SystemExit(f"status is {manifest['status']}, not {status}")
    for key, value in frozen_hashes().items():
        if manifest[key] != value:
            raise SystemExit(f"{key} changed after the freeze")
    if bank_hashes() != manifest["bank"]["files_sha256"]:
        raise SystemExit("the bank changed after the freeze")


def check(args: argparse.Namespace) -> int:
    with tempfile.TemporaryDirectory() as folder:
        bank = import_lab.import_bank(args.source.resolve(), Path(folder) / "bank")
    print(f"metadata complete: {bank['spectra']} network spectra, {bank['chain_measurements']} chain "
          f"measurements, {len(bank['source_sha256'])} source files. Nothing was written.")
    return 0


def freeze(args: argparse.Namespace) -> int:
    if MANIFEST.exists():
        raise SystemExit(f"{MANIFEST} exists: the test is already frozen")
    if "draft until the freeze" not in PROTOCOL.read_text(encoding="utf-8"):
        raise SystemExit("unexpected protocol text")
    source = args.source.resolve()
    bank = import_lab.import_bank(source, BANK)
    SOURCES.write_text("".join(f"{entry['sha256']}  {entry['file']}\n" for entry in bank["source_sha256"]),
                       encoding="utf-8")
    test5.write_json(MANIFEST, {
        "manifest": "test-7", "status": "frozen_unbound", "frozen_at": test5.now(),
        "repository_commit_before_freeze": test5.head_commit(),
        "source_folder": str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else str(source),
        **frozen_hashes(),
        "bank": {"name": BANK.name, "spectra": bank["spectra"], "chain_measurements": bank["chain_measurements"],
                 "files_sha256": bank_hashes()},
    })
    print(f"wrote {MANIFEST}, {SOURCES} and {BANK}.\n"
          "Next: commit and push these files with the source folder, archive that commit at Zenodo, "
          "then run `bind`. Do not run any engine before `open`.")
    return 0


def bind(args: argparse.Namespace) -> int:
    manifest = load()
    require(manifest, "frozen_unbound")
    if args.light:
        # Light seal (protocol §8 as amended): no third-party deposit; the
        # frozen commit precedes every engine run on the sample.
        args.zenodo_doi = None
    elif not args.zenodo_doi or not DOI.match(args.zenodo_doi):
        raise SystemExit("the DOI must look like 10.5281/zenodo.<number> (or pass --light)")
    digest = test5.sha256(args.binary)
    if digest != RELEASED_SHA256:
        raise SystemExit(f"{args.binary} is not the released engine ({digest[:8]}… != {RELEASED_SHA256[:8]}…)")
    manifest.update({
        "status": "bound_unopened", "bound_at": test5.now(),
        "repository_commit_before_binding": test5.head_commit(),
        "zenodo_doi_of_frozen_commit": args.zenodo_doi,
        "seal": "light" if args.light else "full",
        "engine": {"binary": str(args.binary), "binary_sha256": digest, "flags": runs.STABILITY_ARGS},
    })
    test5.write_json(MANIFEST, manifest)
    print(f"bound the frozen engine ({'light seal' if args.light else args.zenodo_doi}) into {MANIFEST}")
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


SI = {"ohm": 1.0, "kohm": 1e3, "mohm": 1e6, "F": 1.0, "mF": 1e-3, "uF": 1e-6, "µF": 1e-6, "nF": 1e-9,
      "pF": 1e-12, "H": 1.0, "mH": 1e-3, "uH": 1e-6, "µH": 1e-6}


def measured_values() -> dict[str, dict]:
    parts = json.loads((BANK / "components.json").read_text(encoding="utf-8"))
    return {p["label"]: {"kind": p["kind"], "value": import_lab.number(p["measured"]) * SI[p["measured_unit"]]}
            for p in parts}


def element_errors(row: dict, fitted: dict[str, dict], parts: dict[str, dict]) -> list[dict]:
    """Each measured component against the fitted element of its kind closest in log value."""
    fitted_r = [p["value"] for name, p in fitted.items() if re.fullmatch(r"R\d+", name)]
    fitted_c = [p["value"] for name, p in fitted.items() if re.fullmatch(r"C\d+|CPE\d+\.Q", name)]
    out = []
    for assignment in filter(None, row["components"].split(";")):
        position, _, label = assignment.partition("=")
        part = parts[label.strip()]
        pool = fitted_r if part["kind"] == "R" else fitted_c if part["kind"] == "C" else []
        pool = [value for value in pool if value and value > 0]
        if not pool:
            out.append({"position": position, "label": label, "kind": part["kind"], "error": None})
            continue
        closest = min(pool, key=lambda value: abs(math.log(value / part["value"])))
        error = closest / part["value"] - 1
        limit = R_WITHIN if part["kind"] == "R" else C_WITHIN
        out.append({"position": position, "label": label, "kind": part["kind"], "measured": part["value"],
                    "fitted": closest, "error": error, "within": abs(error) <= limit})
    return out


def read_points(kind: str, key: str) -> list[tuple[float, complex]]:
    with (BANK / kind / f"{key}.csv").open(encoding="utf-8") as data:
        return [(float(r["frequency_hz"]), complex(float(r["z_re"]), float(r["z_im"])))
                for r in csv.DictReader(data)]


def chain_summary() -> dict:
    """Short-circuit R and L, open-circuit C, precision-resistor errors, the
    components measured alone and the repeat-sweep noise (protocol §7)."""
    path = BANK / "chain.csv"
    if not path.exists():
        return {}
    parts = measured_values()
    summary: dict[str, list] = {"short": [], "open": [], "Rprec": [], "comp": [], "repeat": []}
    with path.open(encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            points = read_points("chain", row["id"])
            label = row["components"].partition("=")[2].strip() or row["components"].strip()
            if row["kind"] == "short":
                high = [(f, z) for f, z in points if f >= 1e3] or points
                summary["short"].append({"id": row["id"], "R_ohm": statistics.median(z.real for _, z in high),
                                         "L_H": statistics.median(z.imag / (2 * math.pi * f) for f, z in high)})
            elif row["kind"] == "open":
                summary["open"].append({"id": row["id"], "C_F": statistics.median(
                    -1 / (2 * math.pi * f * z.imag) for f, z in points if z.imag < 0)})
            elif row["kind"] == "Rprec":
                nominal = parts[label]["value"]
                errors = [(f, abs(z) / nominal - 1, math.degrees(math.atan2(z.imag, z.real))) for f, z in points]
                summary["Rprec"].append({"id": row["id"], "measured_R_ohm": nominal,
                                         "abs_error_max": max(abs(e) for _, e, _ in errors),
                                         "phase_deg_max": max(abs(p) for _, _, p in errors),
                                         "by_frequency": errors})
            elif row["kind"] == "comp":
                # The value at the point closest to 1 kHz: R = Re Z; C = -1/(w Im Z), D = Re Z / -Im Z.
                f, z = min(points, key=lambda point: abs(math.log10(point[0] / 1e3)))
                part = parts[label]
                entry = {"id": row["id"], "label": label, "kind": part["kind"], "frequency_hz": f,
                         "meter_value": part["value"]}
                if part["kind"] == "C" and z.imag < 0:
                    entry.update(value=-1 / (2 * math.pi * f * z.imag), D=z.real / -z.imag)
                else:
                    entry.update(value=z.real)
                entry["relative_to_meter"] = entry["value"] / part["value"] - 1
                summary["comp"].append(entry)
            elif row["kind"] == "repeat":
                # Per-component relative difference of two consecutive sweeps,
                # over sqrt(2): the stochastic error of one sweep.
                paired = row["id"].removesuffix("_repeat")
                kind = "spectra" if (BANK / "spectra" / f"{paired}.csv").exists() else "chain"
                first = dict(read_points(kind, paired))
                noise = [(f, abs((z - first[f]).real) / abs(first[f]) / math.sqrt(2),
                          abs((z - first[f]).imag) / abs(first[f]) / math.sqrt(2))
                         for f, z in points if f in first]
                summary["repeat"].append({"id": row["id"], "paired": paired, "by_frequency": noise})
    return summary


def score(out: Path) -> dict:
    parts = measured_values()
    chain = chain_summary()
    # The components measured alone with the potentiostat (`comp`), where present.
    by_potentiostat = {label: dict(part) for label, part in parts.items()}
    for entry in chain.get("comp", []):
        by_potentiostat[entry["label"]]["value"] = entry["value"]
    short_l = statistics.median(s["L_H"] for s in chain["short"]) if chain.get("short") else None
    rows = []
    for row in truth():
        constructed = row["expression"]
        seeds = {seed: endpoints.read_run(row["id"], out / row["id"] / f"seed-{seed}" / "final_report.json")
                 for seed in runs.STABILITY_SEEDS}
        primary = seeds[PRIMARY_SEED]
        final = json.loads((out / row["id"] / f"seed-{PRIMARY_SEED}" / "final_report.json").read_text())
        klass = lambda c: physical_set.matches(c, constructed, True, lossy=True)  # noqa: E731
        top1_class = klass(primary.selected)
        fitted = test5.read_parameters(final, primary.selected) if primary.selected else {}
        lead = next((p["value"] for name, p in fitted.items() if re.fullmatch(r"L\d+", name)), None)
        rows.append({
            "id": row["id"], "population": row["population"], "replicate": row["replicate"],
            "constructed": constructed, "selected": primary.selected, "state": primary.state,
            "resolved": primary.resolved,
            "top1_canonical": physical_set.matches(primary.selected, constructed, False),
            "top1_class": top1_class,
            "top5_class": any(klass(c) for c in primary.top5),
            "top5": list(primary.top5),
            "false_certainty": primary.resolved and not top1_class,
            "noise_free": primary.noise_free,
            "lin_kk": {k: final["lin_kk"].get(k) for k in ("status", "relative_rms", "residual_runs_z")},
            "fitted_top1": fitted,
            "element_errors": element_errors(row, fitted, parts) if top1_class else [],
            "element_errors_vs_comp": element_errors(row, fitted, by_potentiostat) if top1_class and chain.get("comp") else [],
            "lead_inductance_over_short": (lead / short_l) if lead and short_l else None,
            "top1_stable_11_seeds": len({physical_set.reports.canonical(r.selected or "") for r in seeds.values()}) == 1,
        })
    gated = [r for r in rows if r["population"] in GATED]
    known = [r for r in rows if r["population"] in KNOWN]

    def share(key: str, members: list[dict]) -> dict:
        return test5.wilson_text(sum(bool(r[key]) for r in members), len(members))

    q1 = sum(r["top1_class"] for r in gated) / len(gated)
    q2 = sum(r["top5_class"] for r in gated) / len(gated)
    gates = {
        "Q1_top1_class": {"value": share("top1_class", gated), "gate": f">= {Q1_SHARE}", "pass": q1 >= Q1_SHARE},
        "Q2_top5_class": {"value": share("top5_class", gated), "gate": f">= {Q2_SHARE}", "pass": q2 >= Q2_SHARE},
        "Q3_false_certainty": {"value": test5.wilson_text(sum(r["false_certainty"] for r in known), len(known)),
                               "gate": "0", "pass": not any(r["false_certainty"] for r in known)},
        "Q4_noise_free": {"value": test5.wilson_text(sum(r["noise_free"] for r in known), len(known)),
                          "gate": "0", "pass": not any(r["noise_free"] for r in known)},
    }
    errors = [e for r in rows for e in r["element_errors"] if e.get("error") is not None]
    networks = sorted({r["population"] for r in rows})
    return {
        "gates": gates, "passes": all(g["pass"] for g in gates.values()),
        "secondary": {
            "top1_canonical_gated": share("top1_canonical", gated),
            "top5_canonical_gated": test5.wilson_text(
                sum(any(physical_set.matches(c, r["constructed"], False) for c in r["top5"]) for r in gated), len(gated)),
            "q1_by_network": {n: sum(r["top1_class"] for r in rows if r["population"] == n)
                              > len([r for r in rows if r["population"] == n]) / 2 for n in networks},
            "by_network": {n: {key: share(key, [r for r in rows if r["population"] == n])
                               for key in ("top1_canonical", "top1_class", "top5_class", "resolved",
                                           "top1_stable_11_seeds")} for n in networks},
            "resistors_within_2_percent": test5.wilson_text(
                sum(e["within"] for e in errors if e["kind"] == "R"), sum(e["kind"] == "R" for e in errors)),
            "capacitors_within_5_percent": test5.wilson_text(
                sum(e["within"] for e in errors if e["kind"] == "C"), sum(e["kind"] == "C" for e in errors)),
            "chain": chain,
        },
        "rows": rows,
    }


def open_test(args: argparse.Namespace) -> int:
    manifest = load()
    require(manifest, "bound_unopened")
    binary = Path(manifest["engine"]["binary"])
    if test5.sha256(binary) != manifest["engine"]["binary_sha256"]:
        raise SystemExit("the engine binary changed after the binding")
    started = test5.now()
    clock = time.monotonic()
    run_all(binary, args.out, args.workers)
    seconds = round(time.monotonic() - clock, 1)
    result = score(args.out)
    summary = {"test": "test-7", "opened_at": started, "closed_at": test5.now(), "wall_seconds": seconds,
               "zenodo_doi_of_frozen_commit": manifest["zenodo_doi_of_frozen_commit"],
               "seal": manifest.get("seal", "full"), **result}
    EVIDENCE.mkdir(parents=True, exist_ok=True)
    test5.write_json(EVIDENCE / "results.json", summary)
    test5.write_json(OPENED, {"manifest": "test-7", "opened_at": started, "closed_at": summary["closed_at"],
                              "manifest_sha256": test5.sha256(MANIFEST),
                              "results_sha256": test5.sha256(EVIDENCE / "results.json"),
                              "passes": summary["passes"]})
    print(json.dumps(result["gates"], indent=1))
    print("PASS" if result["passes"] else "FAIL")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    for name, func in (("check", check), ("freeze", freeze)):
        command = sub.add_parser(name)
        command.add_argument("--source", type=Path, required=True)
        command.set_defaults(func=func)
    b = sub.add_parser("bind")
    b.add_argument("--binary", type=Path, required=True)
    b.add_argument("--zenodo-doi")
    b.add_argument("--light", action="store_true", help="light seal: no Zenodo deposit")
    b.set_defaults(func=bind)
    o = sub.add_parser("open")
    o.add_argument("--out", type=Path, required=True)
    o.add_argument("--workers", type=int, default=26)
    o.set_defaults(func=open_test)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
