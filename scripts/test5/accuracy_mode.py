#!/usr/bin/env python3
"""Instrument-accuracy mode (`--instrument-accuracy`) on physical circuits and on the sealed sets.

The mode is off in the default engine, whose reports it leaves byte-identical.
This script documents what it changes. It is not a sealed test: the mode was
designed with the dummy-cell spectra of the physical-circuit test in view, so
its results on them are a re-evaluation, not a prospective measurement.

    # 12 dummy-cell spectra x 11 seeds, the physical-circuit test's run configuration plus the mode
    python3 scripts/test5/accuracy_mode.py run --binary target/release/eis --out <dir> [--workers 14]
    # evidence: the runs above, the fast suite's physical runs (default and mode) of the synthetic
    # bank PS, the replay of the sealed test-4 sets with the mode, and the clean battery sample
    python3 scripts/test5/accuracy_mode.py evidence --runs <dir> --ps-default <phys/default tag> \
        --ps-mode <phys/mode tag> --replay <replay json> --battery <battery dir> --binary <eis> --commit <sha>

    # the clean battery sample: 80 spectra drawn from the stored runs of the released engine
    python3 scripts/test5/accuracy_mode.py battery --mirror <paper mirror> --default <eis> --mode <eis> --out <dir>
    # data of the physical-circuit figure (one D1 spectrum: default run of the opening and mode run)
    python3 scripts/test5/accuracy_mode.py figure --opening <opening run dir> --runs <mode run dir>
    # how many stored campaign runs meet the mode's precondition
    python3 scripts/test5/accuracy_mode.py precondition --mirror <paper mirror>

Writes `paper/evidence/accuracy-mode/summary.json` (`evidence`) and
`paper/evidence/accuracy-mode/precondition.json` (`precondition`).
"""

from __future__ import annotations

import argparse
import csv
import glob
import json
import math
import os
import random
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for folder in ("test3", "test5", "evaluation", "fastsuite"):
    sys.path.insert(0, str(ROOT / "scripts" / folder))
import endpoints  # noqa: E402
import physical as test5  # noqa: E402
import physical_set  # noqa: E402
import reports  # noqa: E402
import runs  # noqa: E402

MODE = ["--instrument-accuracy"]
RELEASED = ROOT / "paper" / "evidence" / "test-5" / "summary.json"
OUT = ROOT / "paper" / "evidence" / "accuracy-mode" / "summary.json"
PS_BANK = Path.home() / "eis-dev-work" / "inputs" / "PS"
PRECONDITION = OUT.with_name("precondition.json")
# Banks of the clean battery sample and spectra drawn from each (seed 7).
BATTERY_BANKS = (("batterydev500", 30), ("mustafa-lfp", 15), ("galeotti-lipo", 10), ("batterydev-all", 10),
                 ("buchicchio", 10), ("single-dispersion", 5))
# The mode's precondition at the default accuracy (`pipeline::accuracy::resolves_below_accuracy`).
CLEAN_RESIDUAL = 0.25 * 0.003


def clean(lin_kk: dict) -> bool:
    return (not lin_kk.get("noise_free") and lin_kk.get("status") != "fail"
            and lin_kk.get("relative_rms") is not None and lin_kk["relative_rms"] <= CLEAN_RESIDUAL)


def spectra() -> list[tuple[str, str, Path, str]]:
    rows = []
    for population, bank in test5.POPULATIONS.items():
        folder = ROOT / "datasets" / "banks" / bank
        for (_, spectrum), constructed in physical_set.truth((folder,)).items():
            rows.append((population, spectrum, folder / "spectra" / f"{spectrum}.csv", constructed))
    return rows


def run(args: argparse.Namespace) -> int:
    jobs = [(population, spectrum, source, seed) for population, spectrum, source, _ in spectra()
            for seed in test5.SEEDS]

    def one(job):
        population, spectrum, source, seed = job
        target = args.out / population / spectrum / f"seed-{seed}"
        if (target / "final_report.json").exists():
            return
        result = subprocess.run([str(args.binary), "analyze", "--input", str(source), "--output", str(target),
                                 *runs.STABILITY_ARGS, "--seed", str(seed), *MODE, *args.flags],
                                capture_output=True, text=True, env={**os.environ, "RAYON_NUM_THREADS": "2"})
        if result.returncode != 0:
            raise RuntimeError(f"{spectrum} seed {seed}: {result.stderr[-400:]}")

    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(one, jobs))
    return 0


def nominal_recovery(report: dict, selected: str, constructed: str, nominal: dict) -> dict | None:
    """Relative error of each built element in a Top-1 that equals the built network up to CPE -> C."""
    aligned = test5.align(physical_set.as_capacitors(selected), constructed)
    if not aligned:
        return None
    mapping, _ = aligned
    lossy = {label.replace("CPE", "C"): label for label in test5.read_parameters(report, selected)}
    parameters = test5.read_parameters(report, selected)
    out = {}
    for label, value in nominal.items():
        fitted = parameters.get(lossy.get(mapping.get(label, ""), mapping.get(label, "")), {})
        if "value" in fitted:
            out[label] = fitted["value"] / value - 1.0
    return out


def physical(runs_dir: Path) -> dict:
    released = {(r["population"], r["spectrum"]): r for r in json.loads(RELEASED.read_text())["spectra"]}
    rows = []
    for population, spectrum, _, constructed in spectra():
        folder = runs_dir / population / spectrum
        bank = json.loads((ROOT / "datasets" / "banks" / test5.POPULATIONS[population] / "manifest.json")
                          .read_text())
        seeds = {seed: endpoints.read_run(spectrum, folder / f"seed-{seed}" / "final_report.json")
                 for seed in test5.SEEDS}
        primary = seeds[test5.PRIMARY_SEED]
        report = json.loads((folder / f"seed-{test5.PRIMARY_SEED}" / "final_report.json").read_text())
        selection = report.get("accuracy_selection") or {}
        fit = next((f for f in report.get("fits") or [] if f["circuit"] == primary.selected), {})
        recovery = (nominal_recovery(report, primary.selected, constructed,
                                     (bank.get("nominal") or {}).get(spectrum, {}))
                    if primary.selected and physical_set.matches(primary.selected, constructed, True, lossy=True)
                    else None)
        old = released[(population, spectrum)]
        rows.append({
            "population": population, "spectrum": spectrum, "constructed": constructed,
            "selected": primary.selected, "state": primary.state,
            "rule_applied": bool(selection), "aicc_winner_replaced": selection.get("aicc_winner"),
            "lin_kk_relative_rms": (report.get("lin_kk") or {}).get("relative_rms"),
            "top1_relative_rmse": fit.get("relative_rmse"),
            "top1": endpoints.truth_match(primary, constructed),
            "top1_equiv": physical_set.matches(primary.selected, constructed, True),
            "top1_class": physical_set.matches(primary.selected, constructed, True, lossy=True),
            "top5": any(reports.canonical(c) == reports.canonical(constructed) for c in primary.top5),
            "top5_equiv": any(physical_set.matches(c, constructed, True) for c in primary.top5),
            "resolved": primary.resolved,
            "false_certainty_class": primary.resolved
            and not physical_set.matches(primary.selected, constructed, True, lossy=True),
            "noise_free": primary.noise_free,
            "canonical_top1_stable_11": len({reports.canonical(seeds[s].selected or "") for s in seeds}) == 1,
            "built_element_error": recovery,
            "released": {
                "selected": old["selected"], "state": old["state"],
                "top1_class": physical_set.matches(old["selected"], constructed, True, lossy=True),
                "top1_equiv": physical_set.matches(old["selected"], constructed, True),
                "canonical_top1_stable_11": old["canonical_top1_stable_11"],
            },
        })
    gated = [r for r in rows if r["population"] in test5.GATED]

    def count(key: str, members: list[dict]) -> dict:
        return {"k": sum(bool(r[key]) for r in members), "n": len(members)}

    totals = {
        "gated": {key: count(key, gated) for key in ("top1", "top1_equiv", "top1_class", "top5", "top5_equiv",
                                                    "resolved", "false_certainty_class", "noise_free",
                                                    "canonical_top1_stable_11", "rule_applied")},
        "gated_released_top1_class": {"k": sum(r["released"]["top1_class"] for r in gated), "n": len(gated)},
        "gated_released_top1_equiv": {"k": sum(r["released"]["top1_equiv"] for r in gated), "n": len(gated)},
        "by_population": {
            population: {key: count(key, [r for r in rows if r["population"] == population])
                         for key in ("top1", "top1_equiv", "top1_class", "rule_applied", "resolved")}
            for population in test5.POPULATIONS},
        "gates_as_protocol": {
            "P1": {**count("top1", gated), "pass": sum(r["top1"] for r in gated) / len(gated) >= test5.P1_SHARE},
            "P2": {**count("top5", gated), "pass": all(r["top5"] for r in gated)},
            "P3": {"count": sum(r["resolved"] and not r["top1"] for r in gated),
                   "pass": not any(r["resolved"] and not r["top1"] for r in gated)},
            "P4": {"count": sum(r["noise_free"] for r in gated), "pass": not any(r["noise_free"] for r in gated)},
        },
    }
    errors = [abs(e) for r in gated if r["built_element_error"] for e in r["built_element_error"].values()]
    totals["built_element_abs_error_max"] = max(errors) if errors else None
    totals["built_element_abs_error_max_percent"] = 100 * max(errors) if errors else None
    return {"totals": totals, "spectra": rows}


def synthetic_bank(default: Path, mode: Path) -> dict:
    banks = (PS_BANK,)
    off, on = physical_set.score(default, banks), physical_set.score(mode, banks)
    gained, lost, p_better = endpoints.mcnemar_one_sided(
        [(b["top1_class"], a["top1_class"]) for a, b in zip(off["rows"], on["rows"])])
    return {"seed": 20261109, "default": off["totals"], "mode": on["totals"],
            "top1_class_mcnemar": {"gained": gained, "lost": lost, "p_better": p_better}}


def battery(folder: Path, arm: str = "mode") -> dict:
    sample = json.loads((folder / "sample.json").read_text())
    rows = []
    for item in sample:
        default = folder / "out" / "default" / item["key"] / "final_report.json"
        mode = folder / "out" / arm / item["key"] / "final_report.json"
        a, b = endpoints.read_run(item["key"], default), endpoints.read_run(item["key"], mode)
        selection = json.loads(mode.read_text()).get("accuracy_selection")
        rows.append({"key": item["key"], "bank": item["bank"], "truth": item["truth"],
                     "applied": bool(selection), "default": a.selected, "mode": b.selected,
                     "default_label": endpoints.truth_match(a, item["truth"]),
                     "mode_label": endpoints.truth_match(b, item["truth"]),
                     "default_answered": a.answered, "mode_answered": b.answered,
                     "default_resolved": a.resolved, "mode_resolved": b.resolved,
                     "mode_test_rmse": b.test_relative_rmse,
                     "arcs_removed": bool(selection)
                     and (b.selected or "").count("p(") < (a.selected or "").count("p(")})
    fired = [r for r in rows if r["applied"]]
    rmse = [r["mode_test_rmse"] for r in fired if r["mode_test_rmse"] is not None]
    return {
        "n": len(rows), "banks": sorted({r["bank"] for r in rows}), "applied": len(fired),
        "label_agreement": {"default": sum(r["default_label"] for r in rows), "mode": sum(r["mode_label"] for r in rows)},
        "answered": {"default": sum(r["default_answered"] for r in rows), "mode": sum(r["mode_answered"] for r in rows)},
        "resolved": {"default": sum(r["default_resolved"] for r in rows), "mode": sum(r["mode_resolved"] for r in rows)},
        "applied_held_out_rmse": {"n": len(rmse), "median": statistics.median(rmse) if rmse else None,
                                  "max": max(rmse) if rmse else None,
                                  "above_accuracy": sum(v > 0.003 for v in rmse)},
        "applied_fewer_arcs": sum(r["arcs_removed"] for r in fired),
        "rows": rows,
    }


def battery_sample(args: argparse.Namespace) -> int:
    """Draws the clean battery sample from the released engine's stored bank runs and runs both builds."""
    random.seed(7)
    inputs, sample = args.out / "inputs", []
    inputs.mkdir(parents=True, exist_ok=True)
    benchmarks = args.mirror / "benchmarks"
    for bank, n in BATTERY_BANKS:
        eligible = sorted({Path(f).parent.name for f in glob.glob(f"{benchmarks}/{bank}/*/results/*/final_report.json")
                           if clean(json.loads(Path(f).read_text())["lin_kk"])})
        pick = random.sample(eligible, min(n, len(eligible)))
        points: dict[str, list[str]] = {}
        with (benchmarks / bank / "spectra.csv").open() as handle:
            for row in csv.DictReader(handle):
                if row["id"] in pick:
                    points.setdefault(row["id"], []).append(f"{row['frequency_hz']},{row['z_re']},{row['z_im']}")
        with (benchmarks / bank / "truth.csv").open() as handle:
            truth = {row["id"]: row for row in csv.DictReader(handle)}
        for index, spectrum in enumerate(pick):
            if spectrum not in points:
                continue
            key = f"{bank}__{index:03d}"
            (inputs / f"{key}.csv").write_text("frequency_hz,z_re,z_im\n" + "\n".join(points[spectrum]) + "\n")
            sample.append({"key": key, "bank": bank, "id": spectrum,
                           "truth": truth.get(spectrum, {}).get("expression")})
    (args.out / "sample.json").write_text(json.dumps(sample, indent=1))
    jobs = [(item["key"], tag, binary) for item in sample
            for tag, binary in (("default", args.default), ("mode", args.mode))]

    def one(job):
        key, tag, binary = job
        target = args.out / "out" / tag / key
        if (target / "final_report.json").exists():
            return
        extra = MODE if tag == "mode" else []
        subprocess.run([str(binary), "analyze", "--input", str(inputs / f"{key}.csv"), "--output", str(target),
                        *runs.SINGLE_ARGS, *extra], capture_output=True, text=True,
                       env={**os.environ, "RAYON_NUM_THREADS": "2"}, check=True)

    with ThreadPoolExecutor(14) as pool:
        list(pool.map(one, jobs))
    return 0


FIGURE = OUT.with_name("figure_d1.json")
FIGURE_SPECTRUM = ("D1", "r-1kohm")
BUILT = "R0-p(R1,C1)"


def curve(fit: dict, frequencies: list[float], observed: list[complex]) -> dict:
    """A stored fit as model impedance (observed minus residual) and relative residual per frequency."""
    residuals = {point["frequency_hz"]: point for point in fit["residuals"]}
    model, relative = [], []
    for frequency, z in zip(frequencies, observed):
        point = residuals[frequency]
        model.append([z.real - point["residual_re"], z.imag - point["residual_im"]])
        relative.append(point["relative"])
    return {"circuit": fit["circuit"], "relative_rmse": fit["relative_rmse"],
            "parameters": {p["name"]: p["value"] for p in fit["parameters"]},
            "model": model, "relative_residual": relative}


def figure(args: argparse.Namespace) -> int:
    population, spectrum = FIGURE_SPECTRUM
    bank = ROOT / "datasets" / "banks" / test5.POPULATIONS[population]
    with (bank / "spectra" / f"{spectrum}.csv").open() as handle:
        rows = [(float(r["frequency_hz"]), complex(float(r["z_re"]), float(r["z_im"]))) for r in csv.DictReader(handle)]
    frequencies, observed = [f for f, _ in rows], [z for _, z in rows]
    default = json.loads((args.opening / population / spectrum / "seed-42" / "final_report.json").read_text())
    mode = json.loads((args.runs / population / spectrum / "seed-42" / "final_report.json").read_text())
    default_fits = {fit["circuit"]: fit for fit in default["fits"]}
    mode_fits = {fit["circuit"]: fit for fit in mode["fits"]}
    selected = default["decision"]["selected_circuit"]
    ranked = [e["circuit"] for e in default["ranked"] if e.get("discarded") is None]
    payload = {
        "spectrum": f"{test5.POPULATIONS[population]}/{spectrum}",
        "nominal": json.loads((bank / "manifest.json").read_text())["nominal"][spectrum],
        "frequency_hz": frequencies, "observed": [[z.real, z.imag] for z in observed],
        "lin_kk_relative_rms": default["lin_kk"]["relative_rms"],
        "accuracy_floor": 0.003,
        "default_top1": curve(default_fits[selected], frequencies, observed),
        "built_in_default_run": {**curve(default_fits[BUILT], frequencies, observed),
                                 "rank": ranked.index(BUILT) + 1, "ranked": len(ranked)},
        "mode_top1": curve(mode_fits[mode["decision"]["selected_circuit"]], frequencies, observed),
        "mode_state": (mode.get("accuracy_selection") or {}),
    }
    FIGURE.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(selected, payload["mode_top1"]["circuit"], payload["built_in_default_run"]["rank"])
    return 0


def precondition(args: argparse.Namespace) -> int:
    """Stored campaign runs of the released engine whose Lin-KK meets the mode's precondition."""
    by_tree: dict[str, list[int]] = {}
    for tree in ("paper-evaluation", "benchmarks"):
        for path in (args.mirror / tree).rglob("final_report.json"):
            relative = path.relative_to(args.mirror).parts
            group = "/".join(relative[:2])
            lin_kk = json.loads(path.read_text()).get("lin_kk") or {}
            counts = by_tree.setdefault(group, [0, 0])
            counts[0] += clean(lin_kk)
            counts[1] += 1
    total = [sum(v[0] for v in by_tree.values()), sum(v[1] for v in by_tree.values())]
    payload = {"criterion": f"Lin-KK not failed, not noise-free, relative residual <= {CLEAN_RESIDUAL}",
               "runs_meeting": total[0], "runs": total[1],
               "by_tree": {k: {"meeting": v[0], "runs": v[1]} for k, v in sorted(by_tree.items())}}
    PRECONDITION.parent.mkdir(parents=True, exist_ok=True)
    PRECONDITION.write_text(json.dumps(payload, indent=1) + "\n", encoding="utf-8")
    print(total)
    return 0


ARMS = ("rule", "reserve")
SENSITIVITY = ("0.001", "0.003", "0.005", "0.01")


def ablation(args: argparse.Namespace) -> dict:
    """The mode's two interventions alone (`--accuracy-parts rule|reserve`) beside both and neither."""
    arms = {}
    for arm in ARMS:
        physical_arm = physical(args.work / f"acc5-{arm}")["totals"]
        ps = physical_set.score(args.work / "phys" / f"{args.phys_prefix}-{arm}", (PS_BANK,))["totals"]
        cells = battery(args.work / "battery", arm)
        arms[arm] = {"physical_gated": physical_arm["gated"], "synthetic_bank": ps,
                     "clean_battery_sample": {k: v for k, v in cells.items() if k != "rows"}}
    return arms


def sensitivity(args: argparse.Namespace) -> dict:
    """The rule at several declared accuracy floors: primary runs of the dummy cells and the synthetic bank."""
    out = {}
    for value in SENSITIVITY:
        tag = f"{args.phys_prefix}-acc" if value == "0.003" else f"{args.phys_prefix}-a{value}"
        runs_dir = args.work / "phys" / tag
        dummy = physical_set.score(runs_dir)["totals"]
        ps = physical_set.score(runs_dir, (PS_BANK,))["totals"]
        out[value] = {"dummy_cells": dummy, "synthetic_bank": ps}
    return out


def evidence(args: argparse.Namespace) -> int:
    # `scripts/fastsuite/replay_test4.py` (REPLAY_SEEDS=all) with the mode on, paired against the stored
    # outputs of the released default engine; pairs are [mode, default].
    replay = json.loads(args.replay.read_text())
    replay["E2"]["population"] = json.loads((ROOT / "paper" / "evidence" / "test-4" / "summary.json")
                                            .read_text())["primary"]["E2"]["population"]
    payload = {
        "note": "The instrument-accuracy mode is off in the default engine. Its results on the dummy cells are a "
                "re-evaluation: the mode was designed with these spectra in view. The sealed test-4 sets are "
                "replayed with the mode against the released default outputs. The replay and the battery runs come "
                "from a build of the same source in which the mode was the default; on the 52 spectra of the "
                "physical step its reports are byte-identical to `--instrument-accuracy`.",
        "flag": "--instrument-accuracy (relative accuracy 0.003, rule when the Lin-KK residual <= 0.25 x accuracy)",
        "engine": {"commit": args.commit, "binary_sha256": test5.sha256(args.binary),
                   "default_byte_identical_to_released": "52 physical-set and 150 measured (M3) spectra"},
        "physical": physical(args.runs),
        "synthetic_bank": synthetic_bank(args.ps_default, args.ps_mode),
        "sealed_sets_replay": replay,
        "clean_battery_sample": battery(args.battery),
        "ablation": ablation(args),
        "accuracy_floor_sensitivity": sensitivity(args),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=1, default=lambda v: None if isinstance(v, float) and math.isnan(v)
                              else v) + "\n", encoding="utf-8")
    print(json.dumps({k: payload["physical"]["totals"] if k == "physical" else
                      {kk: vv for kk, vv in payload[k].items() if kk != "rows"} if isinstance(payload[k], dict)
                      else payload[k] for k in ("physical", "synthetic_bank", "clean_battery_sample")}, indent=1))
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    r = sub.add_parser("run")
    r.add_argument("--binary", type=Path, required=True)
    r.add_argument("--out", type=Path, required=True)
    r.add_argument("--workers", type=int, default=14)
    r.add_argument("flags", nargs="*", help="extra engine flags after -- (e.g. --accuracy-parts rule)")
    e = sub.add_parser("evidence")
    e.add_argument("--runs", type=Path, required=True)
    e.add_argument("--ps-default", type=Path, required=True)
    e.add_argument("--ps-mode", type=Path, required=True)
    e.add_argument("--replay", type=Path, required=True)
    e.add_argument("--battery", type=Path, required=True)
    e.add_argument("--binary", type=Path, required=True, help="the engine that produced the mode runs")
    e.add_argument("--work", type=Path, default=Path.home() / "eis-dev-work",
                   help="root of the ablation runs (acc5-rule, acc5-reserve, battery/out/<arm>, phys/<prefix>-*)")
    e.add_argument("--phys-prefix", default="main3", help="tag prefix of the fast-suite physical runs")
    e.add_argument("--commit", required=True, help="its source commit")
    b = sub.add_parser("battery")
    b.add_argument("--mirror", type=Path, required=True)
    b.add_argument("--default", type=Path, required=True)
    b.add_argument("--mode", type=Path, required=True)
    b.add_argument("--out", type=Path, required=True)
    f = sub.add_parser("figure")
    f.add_argument("--opening", type=Path, required=True, help="run directory of the physical-circuit test")
    f.add_argument("--runs", type=Path, required=True, help="run directory of the mode (the `run` command)")
    c = sub.add_parser("precondition")
    c.add_argument("--mirror", type=Path, required=True)
    args = parser.parse_args()
    return {"run": run, "evidence": evidence, "battery": battery_sample, "precondition": precondition,
            "figure": figure}[args.command](args)


if __name__ == "__main__":
    raise SystemExit(main())
