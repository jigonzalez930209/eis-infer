#!/usr/bin/env python3
"""Lin-KK screen of the effective sample fraction on development sets.

Runs the engine in diagnose mode (Lin-KK only, milliseconds per spectrum) and
counts, per set, the spectra each `n_eff` variant can change:

* `off` changes every spectrum with a fraction below one;
* a floor `f` changes only those with a fraction below `f`;
* `correlated` keeps `n_eff` only where `residual_runs_z < -1.96`.

    python3 scripts/test4/screen_neff.py --binary <eis> --sets S3,M3,U3 [--floor 0.5]

Writes `<EIS_DEV_WORK>/score/screen/<set>.json` with the per-spectrum values.
Development sets only (`score.py`); it never reads test-4 sealed data.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import score  # noqa: E402

STRUCTURED_RUNS_Z = -1.96


def find(node, key):
    if isinstance(node, dict):
        if key in node:
            return node
        node = list(node.values())
    if isinstance(node, list):
        for value in node:
            found = find(value, key)
            if found is not None:
                return found
    return None


def screen_one(binary: Path, source: Path, out: Path) -> dict:
    report = out / "final_report.json"
    if not report.exists():
        subprocess.run([str(binary), "analyze", "--input", str(source), "--output", str(out),
                        "--mode", "diagnose", "--artifacts", "report",
                        "--split-scheme", "random-log-frequency", "--split-fraction", "0.2",
                        "--split-seed", "7"], capture_output=True, text=True)
    if not report.exists():
        return {"error": True}
    kk = find(json.loads(report.read_text(encoding="utf-8")), "effective_sample_fraction") or {}
    return {"fraction": kk.get("effective_sample_fraction"),
            "runs_z": kk.get("residual_runs_z"),
            "noise_free": kk.get("noise_free")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--binary", required=True, type=Path)
    parser.add_argument("--sets", required=True)
    parser.add_argument("--floor", type=float, default=0.5)
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()
    for name in args.sets.split(","):
        if name in score.STABILITY:
            print(f"{name}: stability sets are not screened", file=sys.stderr)
            continue
        inputs, _ = score.set_inputs(name)
        base = score.WORK / "screen" / name
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            values = dict(zip(inputs, pool.map(
                lambda key: screen_one(args.binary, inputs[key], base / key), list(inputs))))
        base.parent.mkdir(parents=True, exist_ok=True)
        (base.parent / f"{name}.json").write_text(json.dumps(values, indent=1), encoding="utf-8")
        fractions = [v["fraction"] for v in values.values() if v.get("fraction") is not None]
        correlated = [v for v in values.values()
                      if v.get("fraction") is not None and v.get("fraction") < 1
                      and v.get("runs_z") is not None and v["runs_z"] < STRUCTURED_RUNS_Z]
        print(f"{name}: {len(values)} spectra, errors {sum(1 for v in values.values() if v.get('error'))}, "
              f"no fraction {len(values) - len(fractions)}, "
              f"fraction < 1: {sum(1 for f in fractions if f < 1)} (changed by off), "
              f"< {args.floor}: {sum(1 for f in fractions if f < args.floor)} (changed by the floor), "
              f"correlated with fraction < 1: {len(correlated)} (kept by correlated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
