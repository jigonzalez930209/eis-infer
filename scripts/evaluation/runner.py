"""Shared runner for the refit experiments (seeds, budgets, holdout, baselines).

The runner is deliberately thin: it launches the frozen binary on a spectrum
with an explicit argument list, parses the report and writes JSONL. It never
edits a stored report and it never re-uses a fit across variants.
"""

from __future__ import annotations

import csv
import json
import subprocess
import sys
from pathlib import Path

from . import reports

ROOT = reports.ROOT


def spectrum_path(row: dict) -> Path | None:
    """Original or normalised spectrum of a stored outcome row."""
    report_dir = ROOT / row["report_path"]
    normalized = report_dir / "normalized_spectrum.csv"
    if normalized.exists():
        return normalized
    report_path = report_dir / "final_report.json"
    try:
        report = json.loads(report_path.read_text())
    except (OSError, json.JSONDecodeError):
        return None
    file_name = (report.get("input") or {}).get("file_name")
    if not file_name:
        return None
    bank_dir = ROOT / "benchmarks" / row["bank"]
    for pipeline in bank_dir.glob("pipeline*"):
        candidate = pipeline / "spectra" / file_name
        if candidate.exists():
            return candidate
    return None


def write_spectrum(path: Path, points: list[tuple[float, complex]]) -> None:
    """Write a spectrum CSV in the engine's ingest format."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        handle.write("frequency_hz,z_re,z_im\n")
        for frequency, impedance in points:
            handle.write(f"{frequency:.12g},{impedance.real:.12g},{impedance.imag:.12g}\n")


def read_spectrum(path: Path) -> list[tuple[float, complex]]:
    """Read a spectrum CSV."""
    points = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            points.append(
                (
                    float(row["frequency_hz"]),
                    complex(float(row["z_re"]), float(row["z_im"])),
                )
            )
    points.sort(key=lambda item: item[0])
    return points


def run_engine(
    *,
    binary: Path,
    row: dict,
    output_root: Path,
    variant: str,
    extra_args: list[str],
    source: Path | None = None,
    output_dir: Path | None = None,
    timeout: int = 900,
    reuse: bool = False,
    uncertainty: bool = False,
) -> dict:
    """Run one variant on one spectrum and return the parsed report.

    ``source`` overrides the original spectrum path; the frequency-holdout
    experiment passes the train-only CSV here. ``output_dir`` overrides the
    computed output directory (used by the stability campaign to keep the
    ``spectrum/seed`` layout). ``reuse`` re-reads an existing
    ``final_report.json`` instead of launching the engine, which makes long
    campaigns resumable after an interruption. ``uncertainty`` keeps the
    bootstrap/profile/stability block; the default skips it to bound the
    corpus-wide cost.
    """
    source = source or spectrum_path(row)
    if source is None:
        return {
            "bank": row["bank"],
            "spectrum_id": row["spectrum_id"],
            "variant": variant,
            "status": "missing-spectrum",
        }
    output = output_dir or output_root / variant / f"{row['bank']}__{row['spectrum_id']}"
    output.mkdir(parents=True, exist_ok=True)
    report = None
    if reuse:
        try:
            report = json.loads((output / "final_report.json").read_text())
        except (OSError, json.JSONDecodeError):
            report = None
    if report is None:
        command = [
            str(binary),
            "analyze",
            "--input",
            str(source),
            "--output",
            str(output),
        ]
        if not uncertainty:
            command.append("--no-uncertainty")
        command.extend(extra_args)
        try:
            process = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return {
                "bank": row["bank"],
                "spectrum_id": row["spectrum_id"],
                "variant": variant,
                "status": "timeout",
            }
        if process.returncode != 0:
            return {
                "bank": row["bank"],
                "spectrum_id": row["spectrum_id"],
                "variant": variant,
                "status": "failed",
                "error": process.stderr[-500:],
            }
        try:
            report = json.loads((output / "final_report.json").read_text())
        except (OSError, json.JSONDecodeError) as error:
            return {
                "bank": row["bank"],
                "spectrum_id": row["spectrum_id"],
                "variant": variant,
                "status": f"invalid-report: {error}",
            }
    decision = report.get("decision") or {}
    selected = reports.selected_hypothesis(report)
    fit = None
    if selected:
        fit = reports.find_fit(report, selected.get("circuit"))
    ranked = []
    for candidate in (report.get("ranked") or [])[:5]:
        ranked.append(
            {
                "name": candidate.get("name"),
                "circuit": candidate.get("circuit"),
                "aicc": (candidate.get("statistics") or {}).get("aicc"),
                "relative_rmse": candidate.get("relative_rmse"),
            }
        )
    reference = reports.reference_hypothesis(report)
    manifest = report.get("manifest") or {}
    return {
        "bank": row["bank"],
        "spectrum_id": row["spectrum_id"],
        "split": row["split"],
        "domain": row["domain"],
        "variant": variant,
        "status": "ok",
        "decision_status": decision.get("status"),
        "abstain": bool(decision.get("abstain")),
        "selected": decision.get("selected"),
        "selected_circuit": decision.get("selected_circuit"),
        "class": selected.get("class") if selected else None,
        "relative_rmse": selected.get("relative_rmse") if selected else None,
        "aicc": next(
            (
                (candidate.get("statistics") or {}).get("aicc")
                for candidate in (report.get("ranked") or [])
                if candidate.get("name") == decision.get("selected")
            ),
            None,
        ),
        "identifiable": selected.get("identifiable") if selected else None,
        "converged": selected.get("converged") if selected else None,
        "parameters": [
            parameter.get("value") for parameter in (fit or {}).get("parameters") or []
        ],
        "ranked": ranked,
        "candidates": len(report.get("ranked") or []),
        "reference_circuit": reference.get("circuit") if reference else None,
        "reference_converged": bool(reference.get("converged")) if reference else None,
        "reference_dominates": bool(reference.get("dominates_reference")) if reference else None,
        "reference_indistinguishable": bool(reference.get("indistinguishable"))
        if reference
        else None,
        "reference_relative_rmse": reference.get("relative_rmse") if reference else None,
        "reference_delta_aicc": reference.get("delta_aicc") if reference else None,
        "runtime_ms": manifest.get("duration_ms"),
        "lin_kk_rms": (report.get("lin_kk") or {}).get("relative_rms"),
        "report": _relative_or_absolute(output / "final_report.json"),
    }


def _relative_or_absolute(path: Path) -> str:
    """Relative to the repository when possible, absolute otherwise."""
    try:
        return str(path.resolve().relative_to(ROOT))
    except ValueError:
        return str(path)


def select_categories(rows: list[dict], per_category: int) -> list[dict]:
    """Stratified sample by the stored identifiability/bound/tie categories."""
    from . import baselines  # local import to avoid a cycle at module load

    chosen = {"identifiable": [], "non_identifiable": [], "bound": [], "degenerate": []}
    seen = set()
    for row in rows:
        if not row.get("answered") or row.get("bank") == "frozen500":
            continue
        name = baselines.category(row)
        if name is None or len(chosen[name]) >= per_category:
            continue
        key = (row["bank"], row["spectrum_id"])
        if key in seen:
            continue
        seen.add(key)
        chosen[name].append(row)
    return [row for name in chosen for row in chosen[name]]


def select_split(rows: list[dict], per_split: int, *, seed: int = 20261026) -> list[dict]:
    """Deterministic stratified sample across splits."""
    import random

    generator = random.Random(seed)
    grouped: dict[str, list[dict]] = {}
    for row in rows:
        if not row.get("answered") or row.get("bank") == "frozen500":
            continue
        grouped.setdefault(row["split"], []).append(row)
    sample = []
    for split in sorted(grouped):
        pool = grouped[split]
        generator.shuffle(pool)
        sample.extend(pool[:per_split])
    return sample
