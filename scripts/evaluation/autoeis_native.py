#!/usr/bin/env python3
"""G2 Track 1 — AutoEIS native workflow on a smoke sample.

AutoEIS 0.0.44's ``perform_full_analysis`` raises ``NotImplementedError``.
This script implements the documented step-by-step workflow:
``generate_equivalent_circuits`` (EquivalentCircuits.jl gene-expression
programming), then Bayesian inference on each generated circuit, then a
fitness comparison. The workflow is reduced-budget and labelled as such.

Environment requirements are created by
``scripts/evaluation/setup_autoeis.py``: EquivalentCircuits.jl 0.3.1 and
Optim 1.7.0. The Julia ``evaluate_fitness!`` method is overridden at runtime
to avoid the ``@suppress`` macro, which terminates the embedded interpreter
in this environment. The circuit evolution itself is the package's own.

Run:
    ~/.cache/eis-autoeis-venv/bin/python scripts/evaluation/autoeis_native.py
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import statistics
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation import reports  # noqa: E402

BANK = ROOT / "benchmarks" / "frozen500"
OUT = ROOT / "paper-evaluation" / "external_tools" / "autoeis_native"
SEED = 42


def install_runtime_patches(autoeis, julia_ec):
    """Fix the embedded-Julia evaluation and the optional kwargs.

    The patch is applied in memory; the installed package is not edited.
    """
    autoeis.jl.seval(
        r'''
function EquivalentCircuits.evaluate_fitness!(population, measurements, frequencies, bounds)
    for circuit in population
        params, fit, param_inds = EquivalentCircuits.circuitfitness(circuit, measurements, frequencies, bounds)
        circuit.fitness = fit
        circuit.parameters[param_inds] = params
    end
end
'''
    )
    import autoeis.core as core

    class ECProxy:
        def __getattr__(self, name):
            return getattr(julia_ec, name)

        def circuit_evolution(self, Z, freq, **kwargs):
            kwargs.pop("quiet", None)
            kwargs.pop("verbose", None)
            return julia_ec.circuit_evolution(Z, freq, **kwargs)

        def circuit_evolution_batch(self, *args, **kwargs):
            kwargs.pop("quiet", None)
            kwargs.pop("verbose", None)
            return julia_ec.circuit_evolution_batch(*args, **kwargs)

    core.ec = ECProxy()


def to_our_syntax(expression: str) -> str:
    """AutoEIS CDC (`a-[b,c]`, `P`) to the workspace DSL (`p(b,c)`, `CPE`)."""
    text = expression.strip()
    # Parallel groups are recursive: find the outermost [ ... ].
    while "[" in text:
        start = text.index("[")
        depth = 0
        end = None
        for index in range(start, len(text)):
            if text[index] == "[":
                depth += 1
            elif text[index] == "]":
                depth -= 1
                if depth == 0:
                    end = index
                    break
        if end is None:
            break
        inner = text[start + 1 : end]
        parts = []
        depth = 0
        current = ""
        for character in inner:
            if character == "[":
                depth += 1
            elif character == "]":
                depth -= 1
            if character == "," and depth == 0:
                parts.append(current)
                current = ""
            else:
                current += character
        parts.append(current)
        replacement = "p(" + ",".join(to_our_syntax(part) for part in parts) + ")"
        text = text[:start] + replacement + text[end + 1 :]
    # AutoEIS uses P for CPE.
    import re

    return re.sub(r"\bP(\d+)\b", r"CPE\1", text)


def read_spectrum(identifier: str):
    import numpy as np

    points = []
    with (BANK / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["id"] == identifier:
                points.append(
                    (
                        float(row["frequency_hz"]),
                        complex(float(row["z_re"]), float(row["z_im"])),
                    )
                )
    points.sort(key=lambda item: item[0])
    return (
        np.asarray([point[0] for point in points]),
        np.asarray([point[1] for point in points]),
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iters", type=int, default=1)
    parser.add_argument("--generations", type=int, default=3)
    parser.add_argument("--population", type=int, default=20)
    parser.add_argument("--head", type=int, default=6)
    parser.add_argument("--tolerance", type=float, default=0.1)
    parser.add_argument("--warmup", type=int, default=100)
    parser.add_argument("--samples", type=int, default=100)
    parser.add_argument("--ids", nargs="*", default=[
        "debye-00", "zarc-00", "debye2-00", "zarc2-00", "mixed-00", "blocking_cpe-00"
    ])
    parser.add_argument(
        "--per-family",
        type=int,
        default=0,
        help="select this many spectra per family instead of --ids",
    )
    parser.add_argument(
        "--families",
        nargs="*",
        default=[],
        help="restrict the per-family selection to these frozen500 families",
    )
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    out = args.out

    import numpy as np
    import autoeis
    from autoeis import parser as autoeis_parser
    from autoeis import utils as autoeis_utils
    from autoeis.core import ec as julia_ec

    install_runtime_patches(autoeis, julia_ec)
    out.mkdir(parents=True, exist_ok=True)
    truth = {}
    with (BANK / "truth.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            truth[row["id"]] = row

    selected = list(args.ids)
    if args.per_family > 0:
        selected = []
        counts: dict[str, int] = {}
        for identifier in sorted(truth):
            family = truth[identifier]["family"]
            if counts.get(family, 0) >= args.per_family:
                continue
            counts[family] = counts.get(family, 0) + 1
            selected.append(identifier)
        if args.families:
            allowed = set(args.families)
            selected = [
                identifier
                for identifier in selected
                if truth[identifier]["family"] in allowed
            ]
    results = []
    for identifier in selected:
        if identifier not in truth:
            continue
        frequencies, measured = read_spectrum(identifier)
        started = time.perf_counter()
        try:
            circuits = autoeis.generate_equivalent_circuits(
                frequencies,
                measured,
                iters=args.iters,
                complexity=args.head,
                tol=args.tolerance,
                parallel=False,
                generations=args.generations,
                population_size=args.population,
                terminals="RLP",
                seed=SEED,
            )
        except Exception as error:  # noqa: BLE001 - record the tool failure
            elapsed = time.perf_counter() - started
            results.append(
                {
                    "id": identifier,
                    "family": truth[identifier]["family"],
                    "truth": truth[identifier]["expression"],
                    "status": f"generation: {type(error).__name__}: {error}",
                    "generation_seconds": elapsed,
                    "inference_seconds": 0.0,
                    "total_seconds": elapsed,
                    "seconds": elapsed,
                }
            )
            continue
        generation_seconds = time.perf_counter() - started
        if circuits is None or len(circuits) == 0:
            results.append(
                {
                    "id": identifier,
                    "family": truth[identifier]["family"],
                    "truth": truth[identifier]["expression"],
                    "status": "no_candidate",
                    "generation_seconds": generation_seconds,
                    "inference_seconds": 0.0,
                    "total_seconds": generation_seconds,
                    "seconds": generation_seconds,
                }
            )
            continue
        candidates = []
        inference_seconds = 0.0
        for _, row in circuits.iterrows():
            circuit = row["circuitstring"]
            p0 = {name: float(value) for name, value in row["Parameters"].items()}
            inference_started = time.perf_counter()
            try:
                inference = autoeis.perform_bayesian_inference(
                    circuit,
                    frequencies,
                    measured,
                    p0=p0,
                    num_warmup=args.warmup,
                    num_samples=args.samples,
                    num_chains=1,
                    parallel=False,
                    progress_bar=False,
                    seed=SEED,
                    refine_p0=False,
                )[0]
                labels = autoeis_parser.get_parameter_labels(circuit)
                means = [float(np.mean(inference.samples[label])) for label in labels]
                predicted = autoeis_utils.eval_circuit(
                    circuit, frequencies, [np.array([value]) for value in means]
                )
                rmse = math.sqrt(
                    float(np.mean(np.abs(measured - predicted) ** 2 / np.abs(measured) ** 2))
                )
                candidates.append(
                    {
                        "circuit": circuit,
                        "our_syntax": to_our_syntax(circuit),
                        "parameters": means,
                        "rmse": rmse,
                        "converged": bool(inference.converged),
                    }
                )
            except Exception as error:  # noqa: BLE001
                candidates.append(
                    {"circuit": circuit, "status": f"inference: {type(error).__name__}: {error}"}
                )
            inference_seconds += time.perf_counter() - inference_started
        total_seconds = time.perf_counter() - started
        ok = [candidate for candidate in candidates if "rmse" in candidate]
        best = min(ok, key=lambda candidate: candidate["rmse"]) if ok else None
        results.append(
            {
                "id": identifier,
                "family": truth[identifier]["family"],
                "truth": truth[identifier]["expression"],
                "status": "ok" if best else "no_converged_candidate",
                "candidates": len(candidates),
                "selected_circuit": best["circuit"] if best else None,
                "selected_our_syntax": best["our_syntax"] if best else None,
                "canonical_match": (
                    reports.canonical(best["our_syntax"])
                    == reports.canonical(truth[identifier]["expression"])
                    if best
                    else None
                ),
                "class_match": (
                    reports.structural_class(best["our_syntax"])
                    == reports.structural_class(truth[identifier]["expression"])
                    if best
                    else None
                ),
                "relative_rmse": best["rmse"] if best else None,
                "generation_seconds": generation_seconds,
                "inference_seconds": inference_seconds,
                "total_seconds": total_seconds,
                "seconds": total_seconds,
            }
        )
    fieldnames = [
        "id",
        "family",
        "truth",
        "status",
        "candidates",
        "selected_circuit",
        "selected_our_syntax",
        "canonical_match",
        "class_match",
        "relative_rmse",
        "generation_seconds",
        "inference_seconds",
        "total_seconds",
        "seconds",
    ]
    with (out / "results.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(results)
    ok = [row for row in results if row.get("status") == "ok"]
    summary = {
        "attempted": len(results),
        "successful": len(ok),
        "no_candidate": sum(1 for row in results if row.get("status") == "no_candidate"),
        "median_relative_rmse": statistics.median(row["relative_rmse"] for row in ok)
        if ok
        else None,
        "median_seconds": statistics.median(row["total_seconds"] for row in ok)
        if ok
        else None,
        "median_generation_seconds": statistics.median(
            row["generation_seconds"] for row in ok
        )
        if ok
        else None,
        "median_inference_seconds": statistics.median(
            row["inference_seconds"] for row in ok
        )
        if ok
        else None,
        "canonical_matches": sum(1 for row in ok if row.get("canonical_match")),
        "class_matches": sum(1 for row in ok if row.get("class_match")),
        "iters": args.iters,
        "generations": args.generations,
        "population": args.population,
        "head": args.head,
        "tolerance": args.tolerance,
        "warmup": args.warmup,
        "samples": args.samples,
        "seed": SEED,
        "note": (
            "Reduced-budget native workflow. perform_full_analysis is not "
            "implemented in AutoEIS 0.0.44; this is the documented step-by-step "
            "path with EquivalentCircuits.jl 0.3.1 and Optim 1.7.0."
        ),
    }
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
