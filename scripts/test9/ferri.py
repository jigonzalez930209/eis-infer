#!/usr/bin/env python3
"""Test 9: prospective test on ferricyanide at a glassy-carbon and a gold disc.

Protocol: ``paper/protocols/test-9/PROTOCOL.md`` (frozen with this script, the
importer and the bank before any engine run). The bank
(``datasets/banks/ferri-lab-test9``, written by ``scripts/test9/import_ferri.py``)
holds ``truth.csv`` and ``spectra/<id>.csv``, frozen with ``spectra.sha256``.

Each spectrum is run at the default configuration (the gated arm) and at the
noise-floor rule ``a = max(RULE_MINIMUM, RULE_FACTOR * eps_KK)`` of
``accuracy_window.py`` (secondary); full mode, seed 42, no uncertainty
analysis, no calibration.

    python3 scripts/test9/ferri.py --binary <eis> --work <scratch> \
        --out paper/evidence/test-9/result.json
"""

from __future__ import annotations

import argparse
import cmath
import csv
import hashlib
import json
import math
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
import accuracy_window  # noqa: E402

BINARY_SHA256 = "b6ed5638259e4a38f84e203d986231e0e45a1da0652c4c8da2d9e574b79a7c1a"
# Confirmation run with graded drift (CONFIRMATION.md), engine a058d00.
CONFIRMATION_SHA256 = "7cdf5e4d1afebbed6c10f0896dce1fa4a510cd129a895a4a4b8b5ffc7c68a904"
BANK = ROOT / "datasets" / "banks" / "ferri-lab-test9"
DEFAULT = accuracy_window.LEVELS[0]  # 0.3 %: no accuracy flag
SELECTION_STATES = accuracy_window.SELECTION_STATES
# Diffusion elements of protocol §5: every Warburg form and bounded spherical
# diffusion; the Gerischer family (diffusion with reaction) is not one.
DIFFUSION = re.compile(r"(?<![A-Za-z])(W|Wo|Ws|Wog|Wsg|Wsph)(\d+)")
F_DIFFUSION = 1.0  # Hz, frequency at which the diffusion impedance is read
AREA_RATIO = (3.0 / 0.8) ** 2  # GC over Au geometric area
GATES = {"T1_min": 15, "T2_max": 1, "T4_slope": (-1.5, -0.5), "T4_min_series": 3,
         "T5_ratio": (AREA_RATIO / 2, AREA_RATIO * 2), "T5_min_pairs": 2}


def diffusion_impedance(circuit: str, parameters: dict[str, float], f: float = F_DIFFUSION) -> complex | None:
    """Sum of the impedances of the diffusion elements of the circuit at ``f``."""
    omega = 2 * math.pi * f
    total, found = 0j, False
    for kind, index in DIFFUSION.findall(circuit):
        name = f"{kind}{index}"
        found = True
        try:
            if kind == "W":
                sigma = parameters[name]
                total += (1 - 1j) * sigma / math.sqrt(omega)
                continue
            r, tau = parameters[f"{name}.R"], parameters[f"{name}.tau"]
            phi = parameters.get(f"{name}.phi", 0.5)
            x = (1j * omega * tau) ** (phi if kind in ("Wog", "Wsg") else 0.5)
            if kind in ("Wo", "Wog"):
                total += r / (cmath.tanh(x) * x)
            elif kind in ("Ws", "Wsg"):
                total += r * cmath.tanh(x) / x
            else:  # Wsph
                total += r * cmath.tanh(x) / (x - cmath.tanh(x))
        except KeyError:
            return None
    return total if found else None


def score(folder: Path) -> dict:
    report = json.loads((folder / "final_report.json").read_text())
    schema = json.loads((folder / "report.json").read_text())
    decision = report.get("decision") or {}
    selected = decision.get("selected_circuit") or ""
    state = ((schema.get("model_set_decision") or {}).get("state")) or ""
    ranked = [e.get("circuit", "") for e in (report.get("ranked") or []) if e.get("discarded") is None]
    fit = next((f for f in report.get("fits") or [] if f.get("circuit") == selected), None)
    parameters = {p["name"]: p["value"] for p in (fit or {}).get("parameters", [])}
    z = diffusion_impedance(selected, parameters) if selected else None
    kk = report.get("lin_kk") or {}
    return {"selected": selected, "state": state, "status": decision.get("status"),
            "reason": decision.get("reason"), "committed": state in SELECTION_STATES,
            "diffusion": bool(DIFFUSION.search(selected)),
            "diffusion_top5": any(DIFFUSION.search(c) for c in ranked[:5]),
            "z_diffusion_1hz": abs(z) if z is not None else None,
            "parameters": parameters, "relative_rmse": (fit or {}).get("relative_rmse"),
            "linkk_rms": kk.get("relative_rms"), "linkk_status": kk.get("status")}


def slope(points: list[tuple[float, float]]) -> float | None:
    """Least-squares slope of ln y against ln x."""
    if len(points) < 3:
        return None
    xs = [math.log(x) for x, _ in points]
    ys = [math.log(y) for _, y in points]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx


def endpoints(rows: list[dict], arm: str, group: str = "main") -> dict:
    members = [r for r in rows if r["group"] == group]
    faradaic = [r for r in members if r["concentration_mM"] > 0]
    blank = [r for r in members if r["concentration_mM"] == 0]
    t1 = sum(r[arm]["diffusion"] for r in faradaic)
    wrong = ([r["id"] for r in faradaic if r[arm]["committed"] and not r[arm]["diffusion"]]
             + [r["id"] for r in blank if r[arm]["committed"] and r[arm]["diffusion"]])
    t3 = sum(not r[arm]["diffusion"] for r in blank)
    series = {}
    for r in faradaic:
        series.setdefault(f"{r['electrode']}@{r['potential_mV']}", []).append(r)
    t4 = {}
    for key, members_ in sorted(series.items()):
        points = sorted((r["concentration_mM"], r[arm]["z_diffusion_1hz"]) for r in members_
                        if r[arm]["z_diffusion_1hz"])
        t4[key] = {"concentrations": sorted(r["concentration_mM"] for r in members_), "points": points,
                   "slope": slope(points)}
    evaluable = {k: v for k, v in t4.items() if v["slope"] is not None}
    pairs = {}
    by_key = {(r["electrode"], r["potential_mV"], r["concentration_mM"]): r for r in faradaic}
    for (electrode, potential, concentration), r in sorted(by_key.items()):
        if electrode != "Au" or ("GC", potential, concentration) not in by_key:
            continue
        gc = by_key[("GC", potential, concentration)]
        au_z, gc_z = r[arm]["z_diffusion_1hz"], gc[arm]["z_diffusion_1hz"]
        pairs[f"{concentration}mM@{potential}"] = au_z / gc_z if au_z and gc_z else None
    ratios = [v for v in pairs.values() if v]
    geometric = math.exp(sum(math.log(v) for v in ratios) / len(ratios)) if ratios else None
    lo, hi = GATES["T4_slope"]
    rlo, rhi = GATES["T5_ratio"]
    out = {"F": len(faradaic), "B": len(blank),
           "T1": {"k": t1, "n": len(faradaic)},
           "T2": {"wrong": len(wrong), "n": len(faradaic) + len(blank), "ids": wrong},
           "T3": {"k": t3, "n": len(blank)},
           "T4": {"series": t4, "evaluable": len(evaluable)},
           "T5": {"pairs": pairs, "evaluable": len(ratios), "geometric_mean": geometric, "expected": AREA_RATIO},
           "committed": sum(r[arm]["committed"] for r in members),
           "diffusion_top5": sum(r[arm]["diffusion_top5"] for r in faradaic)}
    out["pass"] = {"T1": t1 >= GATES["T1_min"],
                   "T2": len(wrong) <= GATES["T2_max"],
                   "T3": len(blank) > 0 and t3 == len(blank),
                   "T4": len(evaluable) >= GATES["T4_min_series"]
                   and all(lo <= v["slope"] <= hi for v in evaluable.values()),
                   "T5": len(ratios) >= GATES["T5_min_pairs"] and rlo <= geometric <= rhi}
    out["passed"] = all(out["pass"].values())
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    digest = hashlib.sha256(args.binary.read_bytes()).hexdigest()
    if digest not in (BINARY_SHA256, CONFIRMATION_SHA256):
        raise SystemExit(f"binary {digest} is not the registered engine {BINARY_SHA256}")
    frozen = dict(line.split()[::-1] for line in (BANK / "spectra.sha256").read_text().splitlines() if line)
    truth = list(csv.DictReader((BANK / "truth.csv").open(encoding="utf-8")))
    for record in truth:
        path = BANK / "spectra" / f"{record['id']}.csv"
        if hashlib.sha256(path.read_bytes()).hexdigest() != frozen.get(f"spectra/{record['id']}.csv"):
            raise SystemExit(f"{path} differs from the frozen hash")
        record["concentration_mM"] = int(record["concentration_mM"])
        record["potential_mV"] = int(record["potential_mV"])

    def run(record: dict, arm: str, level: float) -> None:
        accuracy_window.run(args.binary, BANK / "spectra" / f"{record['id']}.csv",
                            args.work / arm / record["id"], level, False, "test9")

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda r: run(r, "default", DEFAULT), truth))
    rows = []
    for record in truth:
        row = {**record, "default": score(args.work / "default" / record["id"])}
        rms = row["default"]["linkk_rms"]
        row["rule_level"] = max(accuracy_window.RULE_MINIMUM, accuracy_window.RULE_FACTOR * rms) if rms is not None else None
        rows.append(row)
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda r: run(r, "rule", r["rule_level"]), [r for r in rows if r["rule_level"] is not None]))
    for row in rows:
        row["rule"] = score(args.work / "rule" / row["id"]) if row["rule_level"] is not None else None

    payload = {"protocol": "paper/protocols/test-9/PROTOCOL.md", "binary_sha256": digest,
               "rule": {"factor": accuracy_window.RULE_FACTOR, "minimum": accuracy_window.RULE_MINIMUM},
               "gates": GATES, "n": len(rows),
               "default": endpoints(rows, "default"),
               "secondary": {"rule": endpoints([r for r in rows if r["rule"]], "rule"),
                             "oldRE_default": endpoints(rows, "default", "oldRE"),
                             "oldRE_rule": endpoints([r for r in rows if r["rule"]], "rule", "oldRE")},
               "rows": rows}
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    d = payload["default"]
    print(f"default: T1 {d['T1']['k']}/{d['T1']['n']}  T2 {d['T2']['wrong']}/{d['T2']['n']}  T3 {d['T3']['k']}/{d['T3']['n']}"
          f"  T4 {d['T4']['evaluable']} series  T5 {d['T5']['geometric_mean']}  "
          f"{'PASS' if d['passed'] else 'FAIL'} {d['pass']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
