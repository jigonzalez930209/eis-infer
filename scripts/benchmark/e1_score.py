#!/usr/bin/env python3
"""E1 score: AutoEIS against the engine on the same spectra.

Reads the sample (`sample.csv`: id, path, truth, set), the AutoEIS results
(`runs/<set>/<id>.json` from `e1_autoeis.py`) and the engine's stored runs of
the same spectra, and prints, per set and overall:

- answered: a circuit was returned;
- exact: canonical topology equal to the truth (`reports.canonical`);
- class: same structural class (`reports.structural_class`: inductance,
  diffusion family and arc count). AutoEIS has no diffusion elements, so a
  Warburg or Gerischer truth is matched on its class with a CPE in its place;
- seconds: median wall time per spectrum.

    python3 scripts/benchmark/e1_score.py --e1 ~/eis-dev-work/e1 \
        --engine S3=~/eis-dev-work/score/m9d/S3 --engine M9a=~/eis-dev-work/m9/runs-m9d \
        --engine M9b=~/eis-dev-work/m9/runs-b-m9d
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from evaluation.reports import canonical  # noqa: E402

DISTRIBUTED = ("W", "Wo", "Ws", "G", "Gf", "Gs", "Wog", "Wsg", "Wsph", "La")


def arc_class(expression: str | None) -> str:
    """Number of time constants (parallel groups, distributed elements and
    C/CPE on the series spine), prefixed with `L-` when an inductance is
    present. A Warburg tail and a series CPE count alike, so a tool without
    diffusion elements is not penalised for the element kind."""
    if not expression:
        return ""
    tokens = re.findall(r"[A-Za-z]+", expression)
    inductive = "L" in tokens
    arcs = expression.count("p(") + sum(token in DISTRIBUTED for token in tokens)
    series_cpe = 0
    # A CPE or C on the series spine (outside every parallel group) is a
    # blocking / diffusion-like branch: one more time constant.
    depth = 0
    for match in re.finditer(r"p\(|\(|\)|[A-Za-z]+", expression):
        text = match.group()
        if text in ("p(", "("):
            depth += 1
        elif text == ")":
            depth -= 1
        elif depth == 0 and text in ("CPE", "C"):
            series_cpe += 1
    return f"{'L-' if inductive else ''}{arcs + series_cpe}"


def engine_selected(directory: Path, identifier: str) -> tuple[str | None, float | None]:
    report = directory / identifier / "final_report.json"
    if not report.exists():
        return None, None
    text = report.read_text(encoding="utf-8")
    decision = json.loads(text).get("decision") or {}
    # Run time: `duration_ms` of the report, else the `wall_seconds.txt` the
    # bank runner writes beside it.
    found = re.search(r'"duration_ms":\s*([0-9]+)', text)
    wall = directory / identifier / "wall_seconds.txt"
    seconds = int(found.group(1)) / 1000 if found else (float(wall.read_text().split()[0]) if wall.exists() else None)
    return decision.get("selected_circuit"), seconds


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--e1", type=Path, required=True)
    parser.add_argument("--engine", action="append", default=[], help="SET=DIR of engine runs")
    args = parser.parse_args()
    engines = dict(item.split("=", 1) for item in args.engine)
    with (args.e1 / "sample.csv").open(newline="", encoding="utf-8") as handle:
        sample = list(csv.DictReader(handle))

    tally: dict[str, dict[str, list]] = {}
    rows = []
    for item in sample:
        result_path = args.e1 / "runs" / item["set"] / f"{item['id']}.json"
        if not result_path.exists():
            continue
        result = json.loads(result_path.read_text(encoding="utf-8"))
        tool = result.get("selected")
        engine, engine_seconds = engine_selected(Path(engines[item["set"]]).expanduser(), item["id"]) if item["set"] in engines else (None, None)
        truth = item["truth"]
        row = {
            "id": item["id"], "set": item["set"], "truth": truth, "autoeis": tool, "engine": engine,
            "autoeis_seconds": result.get("seconds"), "engine_seconds": engine_seconds,
        }
        for name, chosen in (("autoeis", tool), ("engine", engine)):
            row[f"{name}_exact"] = bool(chosen) and canonical(chosen) == canonical(truth)
            row[f"{name}_class"] = bool(chosen) and arc_class(chosen) == arc_class(truth)
        rows.append(row)
        for key in (item["set"], "all"):
            bucket = tally.setdefault(key, {})
            for name in ("autoeis", "engine"):
                bucket.setdefault(f"{name}_answered", []).append(bool(row[name]))
                bucket.setdefault(f"{name}_exact", []).append(row[f"{name}_exact"])
                bucket.setdefault(f"{name}_class", []).append(row[f"{name}_class"])
            if result.get("seconds") is not None:
                bucket.setdefault("autoeis_seconds", []).append(result["seconds"])

    for key, bucket in tally.items():
        n = len(bucket["autoeis_answered"])
        line = [f"{key:4s} n={n:3d}"]
        for name in ("autoeis", "engine"):
            line.append(
                f"{name}: answered {sum(bucket[f'{name}_answered']):3d} exact {sum(bucket[f'{name}_exact']):3d}"
                f" class {sum(bucket[f'{name}_class']):3d}"
            )
        seconds = bucket.get("autoeis_seconds") or [0.0]
        line.append(f"autoeis median {statistics.median(seconds):.0f} s")
        print(" | ".join(line))
    (args.e1 / "score.json").write_text(json.dumps(rows, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
