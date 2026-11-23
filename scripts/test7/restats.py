#!/usr/bin/env python3
"""Post-hoc re-analysis of test 7 with every network and the N0 chain controls.

This script does not touch the frozen test-7 evidence. It reads the run tree
written by `scripts/test7/lab.py open`, recomputes the per-spectrum endpoints
for **all** networks (N1-N9, N1_1, N1_2), and adds:

* the N0 chain controls (open circuit and five precision resistors);
* per-network and per-spectrum descriptives;
* a hierarchical beta-binomial model for the network-level rate, with
  posterior-predictive pass probabilities for candidate gates;
* cluster bootstrap intervals and leave-one-network-out sensitivity;
* a non-inferiority-margin table anchored on the development performance.

The output is deliberately labelled exploratory: re-analysing a test after it
was opened cannot restore its prospective status.

    python3 scripts/test7/restats.py --run /path/to/test7-open \\
        --out paper/evidence/test-7-reanalysis \\
        --figures paper/figures/test7-reanalysis

Requires numpy and matplotlib (the paper environment in `.venv/paper`).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
for folder in ("test3", "test5", "test7", "fastsuite", "evaluation"):
    sys.path.insert(0, str(ROOT / "scripts" / folder))
import lab  # noqa: E402

GATED = ("N1", "N2", "N3", "N4", "N5")
MAIN = ("N1", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9")
SECONDARY = ("N6", "N7", "N8", "N9", "N1_1", "N1_2")
ALL = ("N1", "N1_1", "N1_2", "N2", "N3", "N4", "N5", "N6", "N7", "N8", "N9")
SETS = {"all": ALL, "gated": GATED, "main": MAIN, "secondary": SECONDARY}
ENDPOINTS = {
    "top1_class": "top-1 class match",
    "top5_class": "top-5 class match",
    "top1_canonical": "top-1 canonical match",
    "top1_stable_11_seeds": "top-1 identical across 11 seeds",
}
GATES = (0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.83, 0.85, 0.90)
DEV_TOP1, DEV_TOP5 = 0.795, 0.930
Z95 = 1.959963984540054


# ---------------------------------------------------------------- descriptives
def wilson(k: int, n: int) -> list[float]:
    if n == 0:
        return [0.0, 0.0]
    p = k / n
    den = 1 + Z95**2 / n
    centre = (p + Z95**2 / (2 * n)) / den
    half = Z95 * math.sqrt(p * (1 - p) / n + Z95**2 / (4 * n**2)) / den
    return [max(0.0, centre - half), min(1.0, centre + half)]


def rate(k: int, n: int) -> dict:
    return {"k": k, "n": n, "rate": k / n if n else None, "wilson95": wilson(k, n)}


def counts(rows: list[dict], key: str, nets: tuple[str, ...]) -> tuple[int, int]:
    members = [r for r in rows if r["population"] in nets]
    return sum(bool(r[key]) for r in members), len(members)


def network_table(rows: list[dict], key: str) -> dict[str, dict]:
    by = defaultdict(list)
    for row in rows:
        by[row["population"]].append(bool(row[key]))
    out = {}
    for network, values in by.items():
        k, n = sum(values), len(values)
        out[network] = {"k": k, "n": n, "rate": k / n, "majority": k > n / 2, **rate(k, n)}
    return out


def cluster_bootstrap(rows: list[dict], key: str, nets: tuple[str, ...], draws: int = 20000) -> list[float]:
    """Resample networks, not spectra; the protocol says replicates are not independent."""
    by = {network: [bool(r[key]) for r in rows if r["population"] == network] for network in nets}
    values = []
    for _ in range(draws):
        sample = random.choices(nets, k=len(nets))
        k = sum(sum(by[network]) for network in sample)
        n = sum(len(by[network]) for network in sample)
        values.append(k / n)
    values.sort()
    return [values[int(0.025 * draws)], values[int(0.975 * draws) - 1]]


def leave_one_out(rows: list[dict], key: str, nets: tuple[str, ...]) -> list[dict]:
    total_k, total_n = counts(rows, key, nets)
    out = []
    for network in nets:
        k, n = counts(rows, key, nets)
        own_k, own_n = counts(rows, key, (network,))
        out.append({"dropped": network, "k": k - own_k, "n": n - own_n,
                    "rate": (k - own_k) / (n - own_n)})
    return out


# --------------------------------------------------------- beta-binomial model
def betaln(a, b):
    return np.vectorize(math.lgamma)(a) + np.vectorize(math.lgamma)(b) - np.vectorize(math.lgamma)(a + b)


def fit_beta_binomial(k: list[int], n: list[int], mu_steps: int = 301,
                      kappa_steps: int = 161, kappa_max: float = 200.0,
                      kappa_prior: str = "halfnormal") -> dict:
    """Grid posterior for k_i ~ Binomial(n_i, p_i), p_i ~ Beta(mu*kappa, (1-mu)*kappa).

    The unit is the network. mu is the expected rate for a new network from the
    same (assumed exchangeable) population; kappa is the between-network
    concentration. The prior on mu is uniform; the default prior on kappa is
    HalfNormal(10), with log-uniform and Gamma(2, 0.1) as sensitivity checks.
    """
    mu = np.linspace(0.001, 0.999, mu_steps)
    kappa = np.geomspace(0.1, kappa_max, kappa_steps)
    M, K = np.meshgrid(mu, kappa, indexing="ij")
    a, b = M * K, (1 - M) * K
    loglik = np.zeros_like(M)
    for ki, ni in zip(k, n):
        loglik += betaln(ki + a, ni - ki + b) - betaln(a, b)
    if kappa_prior == "halfnormal":
        logprior = np.log(2 / (10 * math.sqrt(2 * math.pi))) - K**2 / (2 * 10**2)
    elif kappa_prior == "loguniform":
        logprior = -np.log(K)
    elif kappa_prior == "gamma":
        logprior = np.log(K) - 0.1 * K
    else:
        raise ValueError(kappa_prior)
    logpost = loglik + logprior
    logpost -= logpost.max()
    weights = np.exp(logpost)
    weights /= weights.sum()
    marginal_mu = weights.sum(axis=1)
    marginal_mu /= marginal_mu.sum()
    cdf = np.cumsum(marginal_mu)

    def quantile(p: float) -> float:
        return float(np.interp(p, cdf, mu))

    flat = weights.ravel()
    flat /= flat.sum()
    index = np.random.choice(len(flat), size=200_000, p=flat)
    return {
        "mu": mu, "kappa": kappa, "weights": weights, "marginal_mu": marginal_mu,
        "mean": float((marginal_mu * mu).sum()),
        "median": quantile(0.5), "lo95": quantile(0.025), "hi95": quantile(0.975),
        "samples_mu": M.ravel()[index], "samples_kappa": K.ravel()[index],
        "kappa_prior": kappa_prior,
    }


def posterior_mu_above(fit: dict, gate: float) -> float:
    return float((fit["marginal_mu"] * (fit["mu"] > gate)).sum())


def predictive_pass(fit: dict, gate: float, networks: int = 5, reps: int = 3,
                    draws: int = 50_000) -> float:
    """P(a new test of `networks` x `reps` spectra reaches `gate`)."""
    take = np.random.randint(0, len(fit["samples_mu"]), size=draws)
    mu = fit["samples_mu"][take][:, None]
    kappa = fit["samples_kappa"][take][:, None]
    p = np.random.beta(mu * kappa, (1 - mu) * kappa, size=(draws, networks))
    successes = np.random.binomial(reps, np.clip(p, 0, 1))
    return float((successes.sum(axis=1) / (networks * reps) >= gate).mean())


def model_summary(rows: list[dict], key: str, nets: tuple[str, ...], draws: int = 50_000,
                  sensitivity: bool = False) -> dict:
    k = [sum(bool(r[key]) for r in rows if r["population"] == network) for network in nets]
    n = [len([r for r in rows if r["population"] == network]) for network in nets]
    fit = fit_beta_binomial(k, n)
    gates = {}
    for gate in GATES:
        gates[f"{gate:.2f}"] = {
            "p_mu_above": posterior_mu_above(fit, gate),
            "p_pass_new_15": predictive_pass(fit, gate, 5, 3, draws),
            "p_pass_new_33": predictive_pass(fit, gate, 11, 3, draws),
        }
    # Sensitivity to the kappa prior, on the mean only.
    sensitivity_result = {}
    if sensitivity:
        for prior in ("halfnormal", "loguniform", "gamma"):
            alt = fit_beta_binomial(k, n, kappa_prior=prior)
            sensitivity_result[prior] = {"mean_mu": alt["mean"], "lo95": alt["lo95"], "hi95": alt["hi95"]}
    return {
        "k": k, "n": n, "networks": list(nets),
        "mean_mu": fit["mean"], "median_mu": fit["median"],
        "lo95": fit["lo95"], "hi95": fit["hi95"], "gates": gates,
        "kappa_prior_sensitivity": sensitivity_result,
    }


# ------------------------------------------------------------- chain controls
SI = {"ohm": 1.0, "kohm": 1e3, "mohm": 1e6, "F": 1.0, "mF": 1e-3, "uF": 1e-6,
      "µF": 1e-6, "nF": 1e-9, "pF": 1e-12, "H": 1.0, "mH": 1e-3, "uH": 1e-6, "µH": 1e-6}


def read_points(kind: str, key: str, bank: Path) -> list[tuple[float, complex]]:
    with (bank / kind / f"{key}.csv").open(encoding="utf-8") as handle:
        return [(float(row["frequency_hz"]), complex(float(row["z_re"]), float(row["z_im"])))
                for row in csv.DictReader(handle)]


def chain_controls(bank: Path) -> dict:
    parts = {part["label"]: part for part in json.loads((bank / "components.json").read_text())}
    rows = list(csv.DictReader((bank / "chain.csv").open(encoding="utf-8")))
    precision: dict[float, list[dict]] = defaultdict(list)
    open_c = []
    for row in rows:
        points = read_points("chain", row["id"], bank)
        if row["kind"] == "open":
            caps = [-1 / (2 * math.pi * f * z.imag) for f, z in points if z.imag < 0]
            if caps:
                open_c.append({"id": row["id"], "C_F": statistics.median(caps)})
        elif row["kind"] == "Rprec":
            label = row["components"].partition("=")[2].strip()
            nominal = float(parts[label]["measured"]) * SI[parts[label]["measured_unit"]]
            error = [(f, abs(z) / nominal - 1, math.degrees(math.atan2(z.imag, z.real)))
                     for f, z in points]
            precision[nominal].append({"id": row["id"], "by_frequency": error})
    table = []
    for nominal, sweeps in sorted(precision.items()):
        merged = defaultdict(list)
        for sweep in sweeps:
            for f, e, phase in sweep["by_frequency"]:
                merged[f].append((e, phase))
        max_abs = max((abs(e), f, e, phase) for f, values in merged.items() for e, phase in values)
        max_phase = max((abs(phase), f, e, phase) for f, values in merged.items() for e, phase in values)
        table.append({
            "nominal_ohm": nominal, "sweeps": len(sweeps),
            "max_abs_z_error": abs(max_abs[2]), "signed_z_error_at_max": max_abs[2],
            "max_abs_z_error_frequency_hz": max_abs[1],
            "max_abs_phase_deg": abs(max_phase[3]), "signed_phase_at_max": max_phase[3],
            "max_abs_phase_frequency_hz": max_phase[1],
        })
    return {"open": open_c, "precision_resistors": table,
            "note": "Precision-resistor errors include the resistor tolerance (not recorded); "
                    "they are an upper bound on the instrument error, not a pure calibration."}


def characteristic_frequencies(expression: str, components: str, parts: dict) -> list[float]:
    values = {}
    for assignment in filter(None, components.split(";")):
        position, _, label = assignment.partition("=")
        part = parts[label.strip()]
        values[position.strip()] = part["value"]
    frequencies = []
    for match in re.finditer(r"p\(R(\d+),C(\d+)\)", expression):
        r, c = values.get(f"R{match.group(1)}"), values.get(f"C{match.group(2)}")
        if r and c:
            frequencies.append(1 / (2 * math.pi * r * c))
    match = re.fullmatch(r"R(\d+)-C(\d+)", expression)
    if match:
        r, c = values.get(f"R{match.group(1)}"), values.get(f"C{match.group(2)}")
        if r and c:
            frequencies.append(1 / (2 * math.pi * r * c))
    return sorted(frequencies)


def error_at(frequencies: dict, target: float) -> dict:
    merged = defaultdict(list)
    for f, e, phase in frequencies["by_frequency"]:
        merged[f].append((e, phase))
    f = min(merged, key=lambda x: abs(math.log(x / target)))
    return {"frequency_hz": f,
            "abs_z_error": statistics.mean(e for e, _ in merged[f]),
            "phase_deg": statistics.mean(p for _, p in merged[f])}


def network_chain_covariate(rows: list[dict], parts: dict, chain: dict, bank: Path) -> list[dict]:
    truth = {entry["id"]: entry for entry in lab.truth()}
    precision_points = {}
    for entry in chain["precision_resistors"]:
        nominal = entry["nominal_ohm"]
        sweep_id = next(row["id"] for row in csv.DictReader((bank / "chain.csv").open())
                        if row["kind"] == "Rprec"
                        and abs(float(parts[row["components"].partition("=")[2].strip()]["value"]) - nominal) < 1e-9)
        precision_points[nominal] = {"by_frequency": [
            (f, abs(z) / nominal - 1, math.degrees(math.atan2(z.imag, z.real)))
            for f, z in read_points("chain", sweep_id, bank)]}
    out = []
    for row in rows:
        if str(row["replicate"]) != "1":
            continue
        record = truth[row["id"]]
        r_values = [part["value"] for name, part in parts.items()
                    if name.startswith(row["population"] + ".") and part["kind"] == "R"]
        frequencies = characteristic_frequencies(record["expression"], record["components"], parts)
        if not r_values or not frequencies:
            continue
        target = math.exp(statistics.mean(math.log(v) for v in r_values))
        nominal = min(precision_points, key=lambda value: abs(math.log(value / target)))
        errors = [error_at(precision_points[nominal], f) for f in frequencies]
        out.append({"network": row["population"], "characteristic_hz": frequencies,
                    "nearest_precision_ohm": nominal,
                    "measurement_error": errors})
    return out


# ------------------------------------------------------------------ reporting
def pct(value: float | None) -> str:
    return "—" if value is None else f"{100 * value:.1f} %"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--run", type=Path, required=True,
                        help="run tree written by scripts/test7/lab.py open")
    parser.add_argument("--out", type=Path, default=ROOT / "paper/evidence/test-7-reanalysis")
    parser.add_argument("--figures", type=Path, default=ROOT / "paper/figures/test7-reanalysis")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    random.seed(args.seed)
    np.random.seed(args.seed)

    bank = ROOT / "datasets/banks/dummy-lab-test7"
    parts = lab.measured_values()
    result = lab.score(args.run)
    rows = result["rows"]
    chain = chain_controls(bank)
    covariate = network_chain_covariate(rows, parts, chain, bank)

    summary = {
        "status": "post-hoc exploratory re-analysis; the frozen test-7 verdict remains FAIL",
        "run": str(args.run.resolve()),
        "networks": list(ALL),
        "endpoints": ENDPOINTS,
        "descriptives": {},
        "models": {},
        "chain": chain,
        "network_chain_covariate": covariate,
        "frozen_result": {
            "passes": result["passes"],
            "gates": result["gates"],
            "primary_gated_population": list(GATED),
        },
    }

    for endpoint in ENDPOINTS:
        summary["descriptives"][endpoint] = {}
        summary["models"][endpoint] = {}
        for name, networks in SETS.items():
            k, n = counts(rows, endpoint, networks)
            summary["descriptives"][endpoint][name] = {
                **rate(k, n),
                "cluster_bootstrap95": cluster_bootstrap(rows, endpoint, networks),
                "per_network": {network: value for network, value in network_table(rows, endpoint).items()
                                if network in networks},
                "leave_one_network_out": leave_one_out(rows, endpoint, networks),
            }
            summary["models"][endpoint][name] = model_summary(
                rows, endpoint, networks, sensitivity=(name == "all"))

    # Per-spectrum table, including the selected circuit and the state.
    summary["spectra"] = [
        {key: row[key] for key in ("population", "replicate", "constructed", "selected", "state",
                                   "resolved", "top1_class", "top5_class", "top1_canonical",
                                   "top1_stable_11_seeds")}
        for row in sorted(rows, key=lambda r: (ALL.index(r["population"]), r["replicate"]))
    ]

    # Non-inferiority margins anchored on the development performance.
    fit_q1 = fit_beta_binomial(
        [sum(bool(r["top1_class"]) for r in rows if r["population"] == net) for net in ALL],
        [len([r for r in rows if r["population"] == net]) for net in ALL])
    fit_q2 = fit_beta_binomial(
        [sum(bool(r["top5_class"]) for r in rows if r["population"] == net) for net in ALL],
        [len([r for r in rows if r["population"] == net]) for net in ALL])
    margins = []
    for delta in (0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30):
        margins.append({
            "margin_points": round(100 * delta, 1),
            "q1_gate": DEV_TOP1 - delta,
            "q2_gate": DEV_TOP5 - delta,
            "q1_p_pass_new_15": predictive_pass(fit_q1, DEV_TOP1 - delta, 5, 3),
            "q2_p_pass_new_15": predictive_pass(fit_q2, DEV_TOP5 - delta, 5, 3),
        })
    summary["non_inferiority_margins"] = margins

    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")

    # ------------------------------------------------------------------ report
    lines = [
        "# Test 7 — post-hoc re-analysis with all networks and the N0 controls",
        "",
        "**Status: exploratory.** The frozen test-7 verdict is FAIL (Q1 8/15, Q2 13/15,",
        "Q3 0/33, Q4 0/33). This report re-analyses the same run tree after the opening;",
        "it cannot restore prospective status. It exists to put statistical weights on the",
        "gate choices and to show what the secondary networks add.",
        "",
        "## 1. All networks, not only the gated five",
        "",
        "| network | built | spectra | top-1 class | top-5 class | canonical | selection states |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    by_network = defaultdict(list)
    for row in rows:
        by_network[row["population"]].append(row)
    for network in ALL:
        members = by_network[network]
        lines.append(
            f"| {network} | `{members[0]['constructed']}` | {len(members)} | "
            f"{sum(r['top1_class'] for r in members)}/{len(members)} | "
            f"{sum(r['top5_class'] for r in members)}/{len(members)} | "
            f"{sum(r['top1_canonical'] for r in members)}/{len(members)} | "
            f"{sum(r['resolved'] for r in members)}/{len(members)} |")
    lines += [
        "",
        "| population | networks | spectra | top-1 class | top-5 class | canonical |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, networks in SETS.items():
        k1, n = counts(rows, "top1_class", networks)
        k5, _ = counts(rows, "top5_class", networks)
        kc, _ = counts(rows, "top1_canonical", networks)
        lines.append(f"| {name} | {len(networks)} | {n} | {k1}/{n} ({pct(k1 / n)}) | "
                     f"{k5}/{n} ({pct(k5 / n)}) | {kc}/{n} ({pct(kc / n)}) |")

    lines += [
        "",
        "The point that matters: adding N6–N9 and the N1_1/N1_2 variants does **not**",
        "raise the estimate. The all-network top-1 class rate is 16/33 = 48.5 %; the",
        "main nine (N1–N9) are 16/27 = 59.3 %, the gated five 8/15 = 53.3 %, and the",
        "secondary six 8/18 = 44.4 %. The N1_1/N1_2 variants (both 0/3) pull the",
        "all-network estimate down. The set choice is itself a researcher degree of",
        "freedom; it must be fixed before a test, not after.",
        "",
        "## 2. Statistical weights, not a single percentage",
        "",
        "The unit is the network (11 networks, 3 replicates each), because the protocol",
        "says the replicates are not independent. A hierarchical beta-binomial model",
        "`k_i ~ Binomial(3, p_i)`, `p_i ~ Beta(mu*kappa, (1-mu)*kappa)` gives the",
        "posterior for `mu`, the expected rate for a new network from the same",
        "(assumed exchangeable) population. The table gives the posterior mean and",
        "95 % credible interval, and the posterior-predictive probability that a new",
        "15-spectrum test (5 networks × 3) reaches a candidate gate.",
        "",
        "| endpoint | population | mean mu | 95 % CI | P(pass 15 at 50 %) | P(pass 15 at 75 %) | P(pass 15 at 83 %) | P(pass 15 at 90 %) |",
        "| --- | --- | ---: | --- | ---: | ---: | ---: | ---: |",
    ]
    for endpoint in ("top1_class", "top5_class", "top1_canonical"):
        for name in ("all", "gated", "main", "secondary"):
            model = summary["models"][endpoint][name]
            gates = model["gates"]
            lines.append(
                f"| {ENDPOINTS[endpoint]} | {name} | {pct(model['mean_mu'])} | "
                f"{pct(model['lo95'])}–{pct(model['hi95'])} | "
                f"{pct(gates['0.50']['p_pass_new_15'])} | "
                f"{pct(gates['0.75']['p_pass_new_15'])} | "
                f"{pct(gates['0.83']['p_pass_new_15'])} | "
                f"{pct(gates['0.90']['p_pass_new_15'])} |")

    stability = summary["models"]["top1_stable_11_seeds"]["all"]
    stability_desc = summary["descriptives"]["top1_stable_11_seeds"]
    lines += [
        "",
        "Stability across the 11 seeds (the same top-1 in every seed) is "
        f"{stability_desc['all']['k']}/{stability_desc['all']['n']} = "
        f"{pct(stability_desc['all']['rate'])} overall; "
        f"gated {stability_desc['gated']['k']}/{stability_desc['gated']['n']}, "
        f"main {stability_desc['main']['k']}/{stability_desc['main']['n']}, "
        f"secondary {stability_desc['secondary']['k']}/{stability_desc['secondary']['n']}. "
        f"The model mean is {pct(stability['mean_mu'])} "
        f"(95 % CI {pct(stability['lo95'])}–{pct(stability['hi95'])}); "
        f"P(pass 15 at 75 %) = {pct(stability['gates']['0.75']['p_pass_new_15'])}, "
        f"at 83 % = {pct(stability['gates']['0.83']['p_pass_new_15'])}, "
        f"at 90 % = {pct(stability['gates']['0.90']['p_pass_new_15'])}. "
        "Stability is not correctness: a stable wrong answer counts as stable.",
        "",
        "For the all-network top-1 endpoint, the posterior mean is ~49 % (95 % CI 27–72).",
        "The probability that a new 15-spectrum test passes 75 % is ~12 %; the probability",
        "that it passes 50 % is ~49 %. For top-5, the posterior mean is ~76 % (57–90);",
        "P(pass at 90 %) is ~19 %, at 83 % ~34 %, at 75 % ~52 %. In words: the data are",
        "compatible with a screening tool, not with a tool that names the built network in",
        "three of four cases. A 50/83 gate is not a conservative relaxation; it is a gate",
        "placed at (or slightly above) the observed performance.",
        "",
        "## 3. Why the N0 controls do not rescue the measurement-error explanation",
        "",
        "| precision resistor | sweeps | max abs(Z) error | at | max phase | at |",
        "| ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for entry in chain["precision_resistors"]:
        lines.append(f"| {entry['nominal_ohm']:.1f} Ω | {entry['sweeps']} | "
                     f"{100 * entry['max_abs_z_error']:.2f} % | {entry['max_abs_z_error_frequency_hz']:.1f} Hz | "
                     f"{entry['max_abs_phase_deg']:.2f}° | {entry['max_abs_phase_frequency_hz']:.1f} Hz |")
    open_c = [entry["C_F"] for entry in chain["open"]]
    lines += [
        "",
        f"Open circuit: C = {min(open_c):.2e}–{max(open_c):.2e} F over {len(open_c)} sweeps."
        if open_c else "Open circuit: no sweep in the bank.",
        "",
        "The bank contains 3 open sweeps and 15 precision-resistor sweeps. It does **not**",
        "contain `short`, `comp` (component alone) or `repeat` rows, so those controls from",
        "the laboratory plan cannot be analysed. If the raw exports exist, they must be",
        "imported into the bank first; they are not part of this run tree.",
        "",
        "| network | characteristic f (Hz) | nearest precision R | signed |Z| error | phase error |",
        "| --- | --- | ---: | --- | --- |",
    ]
    for entry in covariate:
        frequencies = ", ".join(f"{value:.1f}" for value in entry["characteristic_hz"])
        errors = ", ".join(f"{100 * point['abs_z_error']:+.2f} %" for point in entry["measurement_error"])
        phases = ", ".join(f"{point['phase_deg']:+.2f}°" for point in entry["measurement_error"])
        lines.append(f"| {entry['network']} | {frequencies} | {entry['nearest_precision_ohm']:.1f} Ω | "
                     f"{errors} | {phases} |")

    lines += [
        "",
        "At the characteristic frequencies of the networks (16 Hz–4.8 kHz), the 1 kΩ and",
        "10 kΩ precision resistors are within ~1 % in |Z| and ~0.1° in phase; the 100 Ω",
        "resistor is within ~2–3 %. The 11.4 Ω resistor is ~10 % off, but no gated network",
        "uses it; N8/N9 use 28.9 Ω, between the 11.4 Ω and 100.6 Ω controls, and still match",
        "2/3 and 3/3. The error magnitude therefore does not predict failure. The low-frequency",
        "extra arcs of N1_1/N1_2/N5 (10 ms RC) and the failure of N3/N6 (1 kΩ arc) are **not**",
        "explained by the measured instrument error at those frequencies. The N0 controls are",
        "an upper bound that includes the resistor tolerance, not a clean instrument calibration;",
        "the paper should say so.",
        "",
        "The more consistent pattern is topological: the two-arc networks N4, N7 and N9",
        "are 9/9 in top-1 class; the one-arc networks are 7/24. The engine tends to add a",
        "series inductance, a CPE or an extra arc to a single arc, and the class match",
        "does not survive. That is a model-selection bias, not only a measurement-chain",
        "artifact.",
        "",
        "## 4. Non-inferiority margins",
        "",
        "If the gate is to be relaxed, the defensible route is a single non-inferiority",
        "margin relative to the development performance (top-1 79.5 %, top-5 93.0 %),",
        "not two unrelated post-hoc numbers. The table gives the gate and the posterior",
        "predictive probability of passing a new 15-spectrum test.",
        "",
        "| margin | Q1 gate | P(pass Q1) | Q2 gate | P(pass Q2) |",
        "| ---: | ---: | ---: | ---: | ---: |",
    ]
    for entry in margins:
        lines.append(f"| {entry['margin_points']:.0f} pts | {pct(entry['q1_gate'])} | "
                     f"{pct(entry['q1_p_pass_new_15'])} | {pct(entry['q2_gate'])} | "
                     f"{pct(entry['q2_p_pass_new_15'])} |")
    lines += [
        "",
        "The post-hoc 50 %/83 % pair corresponds to a 29.5-point drop for Q1 and a",
        "10-point drop for Q2. Those are not the same claim. A coherent choice is, for",
        "example, a 10-point margin: Q1 69.5 %, Q2 83 %. Under the all-network model,",
        "the probability of passing Q1 at 69.5 % is low; the probability of passing Q2",
        "at 83 % is about one in three. The data cannot support a 10-point non-inferiority",
        "claim for Q1.",
        "",
        "## 5. What this means for the paper",
        "",
        "* The frozen verdict is FAIL. That is a fact about the pre-registered test; it",
        "  should not be replaced by a post-hoc pass.",
        "* The all-network re-analysis makes the top-1 result weaker, not stronger: 48.5 %",
        "  (16/33), with only 5 of 11 networks matching in the majority of replicates.",
        "* The top-5 result is the robust one: 26/33 = 78.8 %, 9/11 network majorities;",
        "  it is compatible with a screening claim, not with a 90 % shortlist guarantee.",
        "* The exact (canonical) topology is 5/33 = 15.2 %, with no network matching in the",
        "  majority of its replicates. The 53 % headline is a *class* match that accepts",
        "  lead inductance and lossy capacitors; it is not the built topology.",
        "* Q3 0/33 is a safety result with an upper 95 % bound of 10.4 %, and the engine",
        "  reached a selection state on only 1 of 33 spectra. It is not evidence of",
        "  accuracy; it is evidence of caution.",
        "* If the authors want a prospective pass, the only clean route is a new",
        "  pre-registered test on a held-out set of networks, with the unit of analysis",
        "  fixed at the network, a single non-inferiority margin, and enough networks",
        "  for the margin (not 5). Re-analysing the opened test is exploratory.",
        "",
        "## 6. Reproduction",
        "",
        "```bash",
        "python3 scripts/test7/restats.py --run /path/to/test7-open \\",
        "  --out paper/evidence/test-7-reanalysis --figures paper/figures/test7-reanalysis",
        "```",
        "",
        "The run tree is the one written by `scripts/test7/lab.py open` (33 spectra × 11",
        "seeds). The frozen evidence in `paper/evidence/test-7/` is not modified.",
    ]
    (args.out / "REPORT.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # ----------------------------------------------------------------- figures
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except Exception as error:  # pragma: no cover
        print(f"figures skipped: {error}")
        return 0
    args.figures.mkdir(parents=True, exist_ok=True)
    labels = list(ALL)
    x = np.arange(len(labels))
    width = 0.27
    fig, ax = plt.subplots(figsize=(11, 4.2))
    for offset, key, label in ((-width, "top1_class", "top-1 class"),
                               (0, "top5_class", "top-5 class"),
                               (width, "top1_canonical", "top-1 canonical")):
        values = [np.mean([bool(r[key]) for r in by_network[network]]) for network in labels]
        ax.bar(x + offset, values, width, label=label)
    ax.set_xticks(x, labels)
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("share of replicates")
    ax.set_title("Test 7 — all networks, primary seed 42")
    ax.legend(frameon=False, ncol=3, loc="upper left")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(args.figures / "network_performance.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.0), sharey=True)
    for ax, endpoint in zip(axes, ("top1_class", "top5_class")):
        model = summary["models"][endpoint]["all"]
        gates = sorted(float(g) for g in model["gates"])
        values = [model["gates"][f"{gate:.2f}"]["p_pass_new_15"] for gate in gates]
        ax.plot(gates, values, marker="o")
        for line in (0.50, 0.75, 0.83, 0.90):
            ax.axvline(line, ls=":", color="grey", lw=0.8)
        ax.set_title(ENDPOINTS[endpoint])
        ax.set_xlabel("gate on the 15-spectrum proportion")
        ax.set_ylim(0, 1.02)
        ax.grid(alpha=0.25)
    axes[0].set_ylabel("P(pass a new 15-spectrum test)")
    fig.tight_layout()
    fig.savefig(args.figures / "posterior_gate_curves.png", dpi=180)
    plt.close(fig)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.0), sharex=True)
    for entry in chain["precision_resistors"]:
        nominal = entry["nominal_ohm"]
        sweep_id = next(row["id"] for row in csv.DictReader((bank / "chain.csv").open())
                        if row["kind"] == "Rprec"
                        and abs(float(parts[row["components"].partition("=")[2].strip()]["value"]) - nominal) < 1e-9)
        points = read_points("chain", sweep_id, bank)
        frequencies = [f for f, _ in points]
        errors = [100 * (abs(z) / nominal - 1) for _, z in points]
        phases = [math.degrees(math.atan2(z.imag, z.real)) for _, z in points]
        axes[0].semilogx(frequencies, errors, label=f"{nominal:g} Ω")
        axes[1].semilogx(frequencies, phases, label=f"{nominal:g} Ω")
    for ax in axes:
        ax.axhline(0, color="black", lw=0.6)
        for frequency in (16, 48.6, 155, 1634, 4825):
            ax.axvline(frequency, ls=":", color="grey", lw=0.6)
        ax.grid(alpha=0.25)
    axes[0].set_ylabel("|Z| error (%)")
    axes[1].set_ylabel("phase error (deg)")
    axes[0].set_xlabel("frequency (Hz)")
    axes[1].set_xlabel("frequency (Hz)")
    axes[0].legend(frameon=False, fontsize=8)
    axes[0].set_title("N0 precision resistors — |Z|")
    axes[1].set_title("N0 precision resistors — phase")
    fig.tight_layout()
    fig.savefig(args.figures / "chain_error.png", dpi=180)
    plt.close(fig)

    print(f"wrote {args.out / 'summary.json'}")
    print(f"wrote {args.out / 'REPORT.md'}")
    print(f"wrote figures to {args.figures}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
