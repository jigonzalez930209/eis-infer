#!/usr/bin/env python3
"""F2 — refit baselines B1, B2 and B5 on a fixed screening sample.

- B1: fixed library + one start, no structural enumeration.
- B2: fixed library + 1 024 starts, no structural enumeration.
- B5: full heuristics + DRT + structural? B5 is *without* structural; the
  production B8 keeps it. B5 is therefore the same command as B2 but with
  the DRT/heuristic candidates already present; the difference from B2 is
  the multistart budget only. The naming follows the roadmap.
- B8: stored production answer, read from the outcomes of the same spectra.

B3 disables the `drt` source and B4 the `heuristic` source through the
evaluation-only `--no-drt-source` / `--no-heuristic-source` switches; the
production default is empty.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from evaluation import metrics, provenance, reports, run, runner
else:
    from . import metrics, provenance, reports, run, runner

ROOT = reports.ROOT
OUT = ROOT / "paper-evaluation" / "internal_baselines" / "refit"
VARIANTS = {
    "B1_single_start_no_structural": ["--multistarts", "1", "--no-structural"],
    "B2_multistart_no_structural": ["--multistarts", "1024", "--no-structural"],
    "B3_no_drt": ["--multistarts", "1024", "--no-drt-source"],
    "B4_no_heuristics": ["--multistarts", "1024", "--no-heuristic-source"],
    "B5_full_pipeline": ["--multistarts", "1024"],
}


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


def evaluate(result: dict, row: dict) -> dict:
    if result.get("status") != "ok":
        return {"status": result.get("status"), "variant": result.get("variant")}
    selected = result.get("selected_circuit") or ""
    label = row.get("reference_expression") or ""
    label_eligible = as_bool(row.get("label_eligible")) and bool(label)
    canonical = bool(selected) and reports.canonical(selected) == reports.canonical(label)
    reference_available = result.get("reference_converged") is not None
    equivalent = bool(selected) and (
        reports.canonical(selected) == reports.canonical(
            (result.get("reference_circuit") or label)
        )
        or result.get("reference_indistinguishable")
    )
    certified_dominance = bool(
        reference_available
        and result.get("reference_dominates")
        and result.get("reference_converged")
        and result.get("converged")
    )
    return {
        "status": "ok",
        "variant": result["variant"],
        "bank": result["bank"],
        "spectrum_id": result["spectrum_id"],
        "split": row["split"],
        "answered": not result.get("abstain"),
        "canonical": canonical if label_eligible else None,
        "label_eligible": label_eligible,
        "reference_available": reference_available,
        "cpr": (equivalent or certified_dominance) if reference_available else None,
        "runtime_ms": result.get("runtime_ms"),
        "candidates": result.get("candidates"),
        "identifiable": result.get("identifiable"),
        "selected": selected,
    }


def summarize(rows: list[dict]) -> dict:
    by_variant = defaultdict(list)
    for row in rows:
        if row.get("status") == "ok":
            by_variant[row["variant"]].append(row)
    summary = {}
    for variant, entries in by_variant.items():
        by_split = defaultdict(list)
        for entry in entries:
            by_split[entry["split"]].append(entry)
        summary[variant] = {}
        for split, values in sorted(by_split.items()):
            answered = sum(1 for value in values if value["answered"])
            label = [value for value in values if value["label_eligible"]]
            reference = [value for value in values if value["reference_available"]]
            summary[variant][split] = {
                "spectra": len(values),
                "coverage": metrics.rate(answered, len(values)),
                "canonical": metrics.rate(
                    sum(1 for value in label if value["canonical"]), len(label)
                ),
                "cpr": metrics.rate(
                    sum(1 for value in reference if value["cpr"]), len(reference)
                ),
                "median_runtime_ms": statistics.median(
                    value["runtime_ms"]
                    for value in values
                    if isinstance(value["runtime_ms"], (int, float))
                )
                if any(isinstance(value["runtime_ms"], (int, float)) for value in values)
                else None,
                "median_candidates": statistics.median(
                    value["candidates"]
                    for value in values
                    if isinstance(value["candidates"], (int, float))
                )
                if any(isinstance(value["candidates"], (int, float)) for value in values)
                else None,
                "non_identifiable": metrics.rate(
                    sum(1 for value in values if value["identifiable"] is False), answered
                ),
            }
    return summary


def markdown(summary: dict) -> str:
    lines = [
        "# F2 — refit baselines (screening sample)",
        "",
        "| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |",
        "| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |",
    ]
    for variant, splits in summary.items():
        for split, entry in splits.items():
            lines.append(
                f"| {variant} | {split} | {entry['spectra']} | "
                f"{_pct(entry['coverage'])} | {_pct(entry['canonical'])} | "
                f"{_pct(entry['cpr'])} | {_fmt(entry['median_runtime_ms'])} | "
                f"{_fmt(entry['median_candidates'])} | {_pct(entry['non_identifiable'])} |"
            )
    lines += [
        "",
        "The 20-per-split sample is a screen; the held-out front is confirmed",
        "on all 80 spectra and development on 140 spectra. B1/B2 disable the",
        "structural enumeration; B3/B4 use the evaluation-only source switches;",
        "B5 is the full pipeline.",
        "",
    ]
    return "\n".join(lines)


def _pct(value: dict) -> str:
    if value["rate"] is None:
        return f"NA (0/{value['denominator']})"
    return f"{100.0 * value['rate']:.1f} % ({value['numerator']}/{value['denominator']})"


def _fmt(value) -> str:
    return "NA" if value is None else f"{value:.4g}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--per-split", type=int, default=20)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--binary", type=Path, default=ROOT / "target" / "release" / "eis")
    parser.add_argument("--bank", action="append", default=[], help="run all answered rows of this bank")
    parser.add_argument("--max-per-bank", type=int, default=0, help="cap the rows per --bank")
    parser.add_argument("--variant", action="append", default=[], help="restrict to this variant")
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    out = args.out
    rows = run.load_outcomes(reports.discover_banks())
    variants = {
        name: flags
        for name, flags in VARIANTS.items()
        if not args.variant or name in args.variant
    }
    if args.bank:
        wanted = set(args.bank)
        grouped = {}
        for row in rows:
            if row["bank"] in wanted and as_bool(row["answered"]):
                grouped.setdefault(row["bank"], []).append(row)
        sample = []
        for bank in sorted(grouped):
            pool = grouped[bank]
            if args.max_per_bank:
                pool = pool[: args.max_per_bank]
            sample.extend(pool)
    else:
        sample = runner.select_split(rows, args.per_split)
    out.mkdir(parents=True, exist_ok=True)
    tasks = [(row, name, flags) for row in sample for name, flags in variants.items()]

    def work(task):
        row, name, flags = task
        extra = list(flags)
        if row.get("reference_expression"):
            extra.extend(["--reference-expression", row["reference_expression"]])
        result = runner.run_engine(
            binary=args.binary,
            row=row,
            output_root=out / "runs",
            variant=name,
            extra_args=extra,
        )
        return evaluate(result, row)

    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(work, tasks))
    summary = summarize(results)
    (out / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    (out / "summary.md").write_text(markdown(summary))
    with (out / "results.jsonl").open("w") as handle:
        for result in results:
            handle.write(json.dumps(result) + "\n")
    block = provenance.header(
        ROOT,
        inputs=[ROOT / "paper-evaluation" / "reevaluation" / "outcomes.csv"],
        operation_type="baseline-refit-screening",
        refit=True,
        rerank=False,
        notes=f"{len(sample)} spectra x {len(variants)} variants",
    )
    provenance.write_json(out / "provenance.json", {"summary": summary}, block)
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
