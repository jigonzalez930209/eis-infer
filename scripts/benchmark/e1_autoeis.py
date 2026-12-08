#!/usr/bin/env python3
"""E1: AutoEIS on the same spectra as the engine, one spectrum per call.

Runs the documented AutoEIS workflow (evolutionary ECM generation, the
plausibility filter, Bayesian inference, WAIC) and keeps the circuit with the
lowest WAIC (sum of its two components) among the converged fits. The result is one JSON
per spectrum with the selected circuit in the engine's notation, the candidate
list and the wall time.

    ~/eis-dev-work/e1-venv/bin/python -I scripts/benchmark/e1_autoeis.py \
        --spectrum <csv> --out <json> [--seed 42] [--iters 36] [--no-filter]

AutoEIS builds circuits from R, L, C and CPE only (terminals "RLCP"): a
Warburg or Gerischer truth can only be matched by its structural class.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
# The environment fixes and the notation converter of the earlier harness
# (EquivalentCircuits.jl 0.3.1 + Optim 1.7.0 from `setup_autoeis.py`).
from evaluation.autoeis_native import install_runtime_patches, to_our_syntax  # noqa: E402


def read_spectrum(path: Path) -> tuple[np.ndarray, np.ndarray]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = [(float(r["frequency_hz"]), float(r["z_re"]), float(r["z_im"])) for r in csv.DictReader(handle)]
    rows.sort(key=lambda row: -row[0])
    freq = np.array([row[0] for row in rows])
    z = np.array([complex(row[1], row[2]) for row in rows])
    return freq, z


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--spectrum", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--iters", type=int, default=36)
    parser.add_argument("--warmup", type=int, default=2500)
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--no-filter", action="store_true",
                        help="skip filter_implausible_circuits (second configuration)")
    args = parser.parse_args()

    import autoeis as ae
    from autoeis.core import ec as julia_ec

    install_runtime_patches(ae, julia_ec)

    freq, z = read_spectrum(args.spectrum)
    started = time.time()
    result: dict = {"spectrum": str(args.spectrum), "seed": args.seed, "iters": args.iters,
                    "filter": not args.no_filter, "autoeis": ae.__version__}
    try:
        circuits = ae.core.generate_equivalent_circuits(
            freq, z, iters=args.iters, complexity=12, terminals="RLCP", tol=1e-2,
            parallel=False, seed=args.seed)
        result["generated"] = len(circuits)
        result["generated_circuits"] = sorted({to_our_syntax(c) for c in circuits["circuitstring"]}) if len(circuits) else []
        if not args.no_filter:
            circuits = ae.core.filter_implausible_circuits(circuits)
        result["plausible"] = len(circuits)
        if len(circuits) == 0:
            result["selected"] = None
        else:
            inference = ae.core.perform_bayesian_inference(
                circuits, freq, z, num_warmup=args.warmup, num_samples=args.samples,
                seed=args.seed, progress_bar=False)
            circuits["InferenceResult"] = inference
            circuits = ae.core.compute_fitness_metrics(circuits, freq, z)
            # The default objective ("bode") reports WAIC on magnitude and
            # phase, the "nyquist" one on the real and imaginary parts.
            waic = [column for column in circuits.columns if column.startswith("WAIC (")]
            circuits["WAIC"] = circuits[waic].sum(axis=1)
            ranked = circuits.sort_values("WAIC")
            converged = ranked[ranked["converged"]]
            best = converged.iloc[0] if len(converged) else None
            result["selected"] = None if best is None else to_our_syntax(best["circuitstring"])
            result["candidates"] = [
                {"circuit": to_our_syntax(row.circuitstring), "waic": float(row.WAIC),
                 "converged": bool(row.converged), "parameters": int(row.n_params)}
                for row in ranked.itertuples()
            ]
    except Exception as error:  # noqa: BLE001 - a failed run is a result, not a crash
        result["error"] = repr(error)
        result["selected"] = None
    result["seconds"] = time.time() - started
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(args.spectrum.name, result.get("selected"), f"{result['seconds']:.0f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
