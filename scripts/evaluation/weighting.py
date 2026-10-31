#!/usr/bin/env python3
"""D1 — weighting sensitivity, modulus versus unit residuals.

The shipped weighting is modulus (`1/|Z|`). This screen reruns the same
spectra with the unweighted complex residual and reports top-1/class changes,
the RMSE and AICc shifts, the decision transition matrix and the CPR.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import provenance, reports, run, runner
else:
    from . import provenance, reports, run, runner

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "robustness" / "weighting"


def key(result: dict) -> tuple[str, str]:
    return (result["bank"], result["spectrum_id"])


def summarize(results: list[dict]) -> dict:
    grouped = defaultdict(dict)
    for result in results:
        if result["status"] == "ok":
            grouped[key(result)][result["variant"]] = result
    transitions = Counter()
    top1_same = 0
    class_same = 0
    total = 0
    rmse_shift = []
    aicc_shift = []
    cpr_mod = 0
    cpr_unit = 0
    reference = 0
    for variants in grouped.values():
        modulus = variants.get("modulus")
        unit = variants.get("unit")
        if not modulus or not unit:
            continue
        total += 1
        transitions[(modulus["decision_status"], unit["decision_status"])] += 1
        top1_same += int(modulus["selected_circuit"] == unit["selected_circuit"])
        class_same += int(modulus["class"] == unit["class"])
        if isinstance(modulus["relative_rmse"], (int, float)) and isinstance(
            unit["relative_rmse"], (int, float)
        ):
            rmse_shift.append(
                (unit["relative_rmse"] - modulus["relative_rmse"])
                / max(modulus["relative_rmse"], 1e-300)
            )
        if isinstance(modulus["aicc"], (int, float)) and isinstance(unit["aicc"], (int, float)):
            aicc_shift.append(unit["aicc"] - modulus["aicc"])
        if unit.get("reference_converged") is not None:
            reference += 1
            def positive(entry):
                equivalent = reports.canonical(entry.get("selected_circuit") or "") == reports.canonical(
                    entry.get("reference_circuit") or ""
                ) or entry.get("reference_indistinguishable")
                dominance = bool(
                    entry.get("reference_dominates")
                    and entry.get("reference_converged")
                    and entry.get("converged")
                )
                return bool(equivalent or dominance)
            cpr_mod += int(positive(modulus))
            cpr_unit += int(positive(unit))
    return {
        "spectra": total,
        "top1_same": top1_same,
        "class_same": class_same,
        "transition_matrix": {
            f"{left}->{right}": count for (left, right), count in sorted(transitions.items())
        },
        "median_relative_rmse_shift": statistics.median(rmse_shift) if rmse_shift else None,
        "median_aicc_shift": statistics.median(aicc_shift) if aicc_shift else None,
        "modulus_cpr": cpr_mod,
        "unit_cpr": cpr_unit,
        "reference_spectra": reference,
    }


def markdown(summary: dict) -> str:
    lines = [
        "# D1 — modulus vs unit weighting",
        "",
        f"Spectra: {summary['spectra']}.",
        "",
        f"- same top-1: {summary['top1_same']}/{summary['spectra']}",
        f"- same class: {summary['class_same']}/{summary['spectra']}",
        f"- median relative RMSE shift (unit − modulus): {summary['median_relative_rmse_shift']}",
        f"- median AICc shift: {summary['median_aicc_shift']}",
        f"- CPR modulus: {summary['modulus_cpr']}/{summary['reference_spectra']}",
        f"- CPR unit: {summary['unit_cpr']}/{summary['reference_spectra']}",
        "",
        "## Decision transition matrix",
        "",
        "| rows: modulus → columns: unit | count |",
        "| --- | ---: |",
    ]
    for transition, count in summary["transition_matrix"].items():
        lines.append(f"| {transition} | {count} |")
    lines += [
        "",
        "The unit weighting is the closest available alternative to a",
        "component-wise relative weighting; the engine has no per-component",
        "floor variant. A change of top-1 is a scientific sensitivity, not a",
        "bug: the two objectives answer different error models.",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-split", type=int, default=10)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=ROOT / "target" / "release" / "eis")
    args = parser.parse_args()
    rows = run.load_outcomes(reports.discover_banks())
    sample = runner.select_split(rows, args.per_split)
    OUT.mkdir(parents=True, exist_ok=True)
    tasks = [(row, variant, flags) for row in sample for variant, flags in {
        "modulus": [],
        "unit": ["--weighting", "unit"],
    }.items()]

    def work(task):
        row, variant, flags = task
        extra = list(flags)
        if row.get("reference_expression"):
            extra.extend(["--reference-expression", row["reference_expression"]])
        return runner.run_engine(
            binary=args.binary,
            row=row,
            output_root=OUT / "runs",
            variant=variant,
            extra_args=extra,
        )

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(work, tasks))
    summary = summarize(results)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (OUT / "summary.md").write_text(markdown(summary))
    block = provenance.header(
        ROOT,
        inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
        operation_type="weighting-sensitivity-refit",
        refit=True,
        rerank=False,
        notes=f"{len(sample)} spectra x 2 weightings",
    )
    provenance.write_json(OUT / "provenance.json", {"summary": summary}, block)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
