#!/usr/bin/env python3
"""Case-study spectrum of Results 3.2 (Figure 2).

``--extract`` selects the spectrum and writes ``paper/evidence/case_study/``
from the stored production report (no refit) and the identifiability
campaign. ``--figure`` draws ``fig_case_nyquist_bode`` from that evidence only.

Selection rule (deterministic): the first spectrum, by identifier, of a
measured development bank (``MEASURED``: experimental battery data with a
published DOI; BatteryDEV is excluded because its spectra fit to a relative
RMSE near 1e-7, so they carry no measurement noise) in the identifiability campaign whose primary model has both
``within_model_stable`` and ``topology_dependent`` parameters, and whose
campaign Top-3 equals the Top-3 of its stored production report.

The impedance of each circuit is evaluated with the element formulas of
``crates/eis-core/src/element.rs`` and checked against the stored relative
RMSE of every fit before it is used outside the measured band.

Usage:
    python3 scripts/paper/case_study.py --extract --archive <evaluation root> --pipeline <report tree>
    python3 scripts/paper/case_study.py --figure
"""

from __future__ import annotations

import argparse
import cmath
import csv
import json
import math
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
EVIDENCE = ROOT / "paper" / "evidence" / "case_study"
STATES = ROOT / "paper" / "evidence" / "identifiability_states" / "per_parameter.csv"
DATASETS = ROOT / "datasets" / "banks"
NAME = "fig_case_nyquist_bode"
EXTRAPOLATION_DECADES = 1.0
MEASURED = ("galeotti-lipo", "leonardi-18650q", "nrel-capacity-eis")


# --- circuit evaluation (crates/eis-core/src/element.rs, circuit.rs) ---------

def element(kind: str, p: list[float], w: float) -> complex:
    j = 1j
    if kind == "R":
        return complex(p[0])
    if kind == "C":
        return 1 / (j * w * p[0])
    if kind == "L":
        return j * w * p[0]
    if kind == "CPE":
        return 1 / (p[0] * (j * w) ** p[1])
    if kind == "W":
        return (1 - 1j) * p[0] / math.sqrt(w)
    if kind == "Wo":
        x = cmath.sqrt(j * w * p[1])
        return p[0] / (x * cmath.tanh(x))
    if kind == "Ws":
        x = cmath.sqrt(j * w * p[1])
        return p[0] * cmath.tanh(x) / x
    if kind == "G":
        return p[0] / cmath.sqrt(1 + j * w * p[1])
    raise ValueError(f"element {kind} is not supported by the case-study evaluator")


PARAMS = {"R": [""], "C": [""], "L": [""], "W": [""], "CPE": ["Q", "n"],
          "Wo": ["R", "tau"], "Ws": ["R", "tau"], "G": ["R", "tau"]}
TOKEN = re.compile(r"p\(|\)|,|-|[A-Za-z]+\d+")


def parse(code: str):
    """Circuit expression to a nested ('s'|'p', children) / element-name tree."""
    tokens = [token for token in TOKEN.findall(code)]
    position = 0

    def series():
        nonlocal position
        items = [term()]
        while position < len(tokens) and tokens[position] == "-":
            position += 1
            items.append(term())
        return items[0] if len(items) == 1 else ("s", items)

    def term():
        nonlocal position
        token = tokens[position]
        if token == "p(":
            position += 1
            branches = [series()]
            while tokens[position] == ",":
                position += 1
                branches.append(series())
            position += 1  # ")"
            return ("p", branches)
        position += 1
        return token

    return series()


def impedance(tree, values: dict[str, float], w: float) -> complex:
    if isinstance(tree, str):
        kind = re.match(r"[A-Za-z]+", tree).group(0)
        keys = [tree if suffix == "" else f"{tree}.{suffix}" for suffix in PARAMS[kind]]
        return element(kind, [values[key] for key in keys], w)
    mode, children = tree
    if mode == "s":
        return sum(impedance(child, values, w) for child in children)
    return 1 / sum(1 / impedance(child, values, w) for child in children)


def curve(code: str, values: dict[str, float], frequencies: list[float]) -> list[complex]:
    tree = parse(code)
    return [impedance(tree, values, 2 * math.pi * f) for f in frequencies]


def relative_rmse(measured: list[complex], predicted: list[complex]) -> float:
    return math.sqrt(sum(abs(m - p) ** 2 / abs(m) ** 2 for m, p in zip(measured, predicted)) / len(measured))


# --- extraction ---------------------------------------------------------------

def bank_roles() -> dict:
    sys.path.insert(0, str(ROOT / "scripts"))
    from evaluation import reports
    return reports.BANK_ROLE


def read_spectrum(bank: str, file_name: str):
    with (DATASETS / bank / "spectra" / file_name).open(newline="") as handle:
        rows = sorted((float(r["frequency_hz"]), complex(float(r["z_re"]), float(r["z_im"])))
                      for r in csv.DictReader(handle))
    return [f for f, _ in rows], [z for _, z in rows]


def distinct_top(report: dict, count: int) -> list[str]:
    seen, out = set(), []
    for row in report["ranked"]:
        if row["circuit"] not in seen:
            seen.add(row["circuit"])
            out.append(row["circuit"])
        if len(out) == count:
            break
    return out


def extract(archive: Path, pipeline: str = "pipeline") -> dict:
    roles = bank_roles()
    by_spectrum = defaultdict(list)
    with STATES.open(newline="") as handle:
        for row in csv.DictReader(handle):
            by_spectrum[row["spectrum_id"]].append(row)
    for spectrum_id in sorted(by_spectrum):
        rows = by_spectrum[spectrum_id]
        bank, identifier = spectrum_id.split("__", 1)
        if bank not in MEASURED or roles.get(bank, {}).get("split") != "development":
            continue
        primary = [row for row in rows if row["rank"] == "1"]
        states = {row["state"] for row in primary}
        if not {"within_model_stable", "topology_dependent"} <= states:
            continue
        report_path = archive / "benchmarks" / bank / pipeline / "results" / identifier / "final_report.json"
        if not report_path.is_file():
            continue
        report = json.loads(report_path.read_text(encoding="utf-8"))
        campaign_top = [next(row["circuit"] for row in rows if row["rank"] == str(rank)) for rank in (1, 2, 3)
                        if any(row["rank"] == str(rank) for row in rows)]
        if len(campaign_top) < 3 or campaign_top != distinct_top(report, 3):
            continue
        return build(spectrum_id, bank, report, campaign_top, primary)
    raise SystemExit("no spectrum satisfies the selection rule")


def build(spectrum_id: str, bank: str, report: dict, circuits: list[str], primary: list[dict]) -> dict:
    frequencies, measured = read_spectrum(bank, report["input"]["file_name"])
    ranked = {row["circuit"]: row for row in report["ranked"]}
    fits = {}
    for fit in report["fits"]:
        fits.setdefault(fit["circuit"], fit)
    low, high = min(frequencies), max(frequencies)
    span = [10 ** (math.log10(low) - EXTRAPOLATION_DECADES + k * (math.log10(high / low) + 2 * EXTRAPOLATION_DECADES) / 239)
            for k in range(240)]
    models = []
    for code in circuits:
        values = {parameter["name"]: parameter["value"] for parameter in fits[code]["parameters"]}
        in_band = curve(code, values, frequencies)
        check = relative_rmse(measured, in_band)
        stored = fits[code]["relative_rmse"]
        if not math.isclose(check, stored, rel_tol=1e-3):
            raise SystemExit(f"evaluator does not reproduce {code}: {check} vs stored {stored}")
        models.append({
            "circuit": code,
            "relative_rmse_stored": stored,
            "relative_rmse_check": check,
            "aicc": ranked[code]["statistics"]["aicc"],
            "parameters": values,
            "curve": [[f, z.real, z.imag] for f, z in zip(span, curve(code, values, span))],
        })
    outside = [index for index, f in enumerate(span) if f < low or f > high]
    divergence = max(
        (max(abs(complex(m["curve"][i][1], m["curve"][i][2])) for m in models)
         - min(abs(complex(m["curve"][i][1], m["curve"][i][2])) for m in models))
        / (sum(abs(complex(m["curve"][i][1], m["curve"][i][2])) for m in models) / len(models))
        for i in outside
    )
    states = {row["parameter"]: row["state"] for row in primary}
    decision = report["decision"]
    return {
        "spectrum_id": spectrum_id,
        "bank": bank,
        "file_name": report["input"]["file_name"],
        "points": len(frequencies),
        "band_hz": [low, high],
        "selection_rule": __doc__.split("Selection rule (deterministic): ")[1].split("\n\n")[0].replace("\n", " "),
        "source_report": f"stored production report of {bank}/{spectrum_id.split('__', 1)[1]} (not refitted)",
        "measured": [[f, z.real, z.imag] for f, z in zip(frequencies, measured)],
        "models": models,
        "extrapolation_decades": EXTRAPOLATION_DECADES,
        "max_relative_divergence_abs_z": divergence,
        "primary_parameter_states": states,
        "primary_state_counts": dict(Counter(states.values())),
        "decision_status": decision.get("status"),
        "decision_reason": decision.get("reason"),
        "decision_warnings": decision.get("warnings") or [],
        "selected_circuit": decision.get("selected_circuit"),
    }


# --- figure -------------------------------------------------------------------

def figure() -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import figures
    plt = figures.plt
    case = json.loads((EVIDENCE / "case.json").read_text(encoding="utf-8"))
    colours = (figures.BLUE, figures.ORANGE, figures.GREEN)
    low, high = case["band_hz"]
    fig, axes = plt.subplots(2, 2, figsize=(6.8, 6.0))
    nyquist, bode, extra, table = axes.flat
    f_meas = [row[0] for row in case["measured"]]
    z_meas = [complex(row[1], row[2]) for row in case["measured"]]
    nyquist.plot([z.real for z in z_meas], [-z.imag for z in z_meas], "o", ms=3, color=figures.INK, label="measured")
    primary_curve = [abs(complex(row[1], row[2])) for row in case["models"][0]["curve"]]
    for colour, model in zip(colours, case["models"]):
        inside = [row for row in model["curve"] if low <= row[0] <= high]
        label = f"{model['circuit']} ({model['relative_rmse_stored']:.2e})"
        nyquist.plot([row[1] for row in inside], [-row[2] for row in inside], color=colour, lw=1, label=label)
        fitted = curve(model["circuit"], model["parameters"], f_meas)
        bode.semilogx(f_meas, [100 * abs(z - m) / abs(z) for z, m in zip(z_meas, fitted)],
                      "o-", ms=2, lw=0.8, color=colour)
        extra.semilogx([row[0] for row in model["curve"]],
                       [100 * (abs(complex(row[1], row[2])) - p) / p for row, p in zip(model["curve"], primary_curve)],
                       color=colour, lw=1)
    nyquist.set(xlabel="Z' (Ω)", ylabel="−Z'' (Ω)", title="A  Nyquist (measured band)")
    nyquist.set_aspect("equal", adjustable="datalim")
    nyquist.legend(fontsize=6.5, frameon=False)
    bode.set(xlabel="frequency (Hz)", ylabel=r"$|Z_\mathrm{obs} - Z_\mathrm{model}| \,/\, |Z_\mathrm{obs}|$ (%)", title="B  Residuals in the measured band")
    extra.axvspan(low, high, color=figures.GREY, alpha=0.15, lw=0)
    extra.axhline(0.0, color=figures.GREY, lw=0.6, ls="--")
    extra.set(xlabel="frequency (Hz)", ylabel="difference from the primary in |Z| (%)",
              title=f"C  Difference from the primary (max divergence {100 * case['max_relative_divergence_abs_z']:.1f} %)")
    table.axis("off")
    primary = case["models"][0]
    shown = {"within_model_stable": "within-model stable", "topology_dependent": "cross-topology flag",
             "bound_limited": "bound-limited", "not_identifiable": "not identifiable"}
    rows = [[name, f"{value:.3g}", shown.get(case["primary_parameter_states"].get(name, "—"), "—")]
            for name, value in primary["parameters"].items()]
    cell = table.table(cellText=rows, colLabels=["parameter", "value", "state"], loc="center", cellLoc="left",
                       colWidths=[0.22, 0.22, 0.56])
    cell.auto_set_font_size(False)
    cell.set_fontsize(7.5)
    table.set_title(f"D  Primary model {primary['circuit']}")
    fig.tight_layout()
    figures.save(fig, NAME)
    (figures.OUT / "README.md").write_text(figures.render_index(figures.hashes()), encoding="utf-8")
    print(f"wrote {NAME} and the figure index")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extract", action="store_true")
    parser.add_argument("--archive", type=Path)
    parser.add_argument("--pipeline", default="pipeline", help="report tree under benchmarks/<bank>/")
    parser.add_argument("--figure", action="store_true")
    args = parser.parse_args()
    if args.extract:
        if not args.archive:
            parser.error("--extract needs --archive")
        case = extract(args.archive, args.pipeline)
        EVIDENCE.mkdir(parents=True, exist_ok=True)
        (EVIDENCE / "case.json").write_text(json.dumps(case, indent=1) + "\n", encoding="utf-8")
        summary = {key: case[key] for key in ("spectrum_id", "bank", "points", "band_hz",
                                              "max_relative_divergence_abs_z", "primary_state_counts",
                                              "decision_status", "decision_reason", "decision_warnings")}
        summary["models"] = [{key: model[key] for key in ("circuit", "relative_rmse_stored", "relative_rmse_check")}
                             for model in case["models"]]
        print(json.dumps(summary, indent=1))
    if args.figure:
        figure()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
