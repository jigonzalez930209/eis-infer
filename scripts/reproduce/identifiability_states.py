#!/usr/bin/env python3
"""Per-parameter interpretability states for the full Top-5 campaign.

Reads the 150-spectrum per-model uncertainty campaign and assigns one state to
every parameter of every raw Top-5 model:

- ``within_model_stable``: local fit identifiable, finite profile, bootstrap
  present, and no evidence of a topology-dependent shift;
- ``topology_dependent``: the same parameter name is stable within each model
  but its 95 % profile interval does not overlap between at least two models;
- ``bound_limited``: the fit reports an active bound;
- ``not_identifiable``: the local fit is not identifiable, the profile is open,
  or the bootstrap has no parameter estimate.

Seed sensitivity is a **model-level** diagnostic in the 20-seed campaign; the
150-spectrum confirmation sample has no per-parameter multi-seed campaign, so
this table records it as ``not_measured`` rather than inventing a state.

Run:
    python3 scripts/development/identifiability_states.py --write
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))


RUNS = ROOT / "runs" / "identifiability_raw"
OUT = ROOT / "paper" / "evidence" / "identifiability_states_raw"
STATES = (
    "within_model_stable",
    "topology_dependent",
    "bound_limited",
    "not_identifiable",
)


def reports() -> list[Path]:
    """Final reports of the per-model campaign."""
    return sorted(RUNS.glob("*/final_report.json"))


def profile_map(model: dict) -> dict[str, dict]:
    """Profiles keyed by parameter name."""
    return {
        profile["name"]: profile
        for profile in (model.get("report") or {}).get("profiles") or []
    }


def bootstrap_map(model: dict) -> dict[str, dict]:
    """Bootstrap parameter estimates keyed by name."""
    bootstrap = (model.get("report") or {}).get("bootstrap") or {}
    return {
        parameter["name"]: parameter
        for parameter in bootstrap.get("parameters") or []
    }


def parameter_rows(report: dict, fallback_id: str) -> list[dict]:
    """One row per model parameter, before the topology pass."""
    spectrum_id = report.get("spectrum_id") or fallback_id
    fits = {fit["circuit"]: fit for fit in report.get("fits") or []}
    models = (report.get("top5_uncertainty") or {}).get("models") or []
    rows = []
    for model in models:
        circuit = model.get("circuit")
        fit = fits.get(circuit)
        if fit is None:
            continue
        profiles = profile_map(model)
        bootstrap = bootstrap_map(model)
        for parameter in fit.get("parameters") or []:
            name = parameter.get("name")
            profile = profiles.get(name)
            sampled = bootstrap.get(name)
            value = parameter.get("value")
            std_error = parameter.get("std_error")
            relative_se = (
                abs(std_error / value)
                if value not in (None, 0.0) and std_error is not None
                else None
            )
            if parameter.get("at_bound"):
                state = "bound_limited"
            elif (
                not parameter.get("identifiable", False)
                or profile is None
                or profile.get("ci95") is None
                or sampled is None
                or (relative_se is not None and relative_se > 0.5)
            ):
                state = "not_identifiable"
            else:
                state = "within_model_stable"
            rows.append(
                {
                    "spectrum_id": spectrum_id,
                    "seed": report.get("seed"),
                    "rank": model.get("rank_raw"),
                    "circuit": circuit,
                    "canonical": model.get("canonical"),
                    "class": model.get("class"),
                    "parameter": name,
                    "value": value,
                    "local_std_error": std_error,
                    "relative_se": relative_se,
                    "at_bound": bool(parameter.get("at_bound")),
                    "fit_identifiable": bool(parameter.get("identifiable")),
                    "profile_finite": bool(
                        profile is not None and profile.get("ci95") is not None
                    ),
                    "profile_ci95_low": (
                        profile.get("ci95")[0]
                        if profile is not None and profile.get("ci95")
                        else None
                    ),
                    "profile_ci95_high": (
                        profile.get("ci95")[1]
                        if profile is not None and profile.get("ci95")
                        else None
                    ),
                    "bootstrap_present": sampled is not None,
                    "bootstrap_successful": int(
                        ((model.get("report") or {}).get("bootstrap") or {}).get(
                            "successful", 0
                        )
                    ),
                    "seed_sensitivity": "not_measured",
                    "state": state,
                }
            )
    return rows


def mark_topology(rows: list[dict]) -> None:
    """Mark parameters whose profile intervals differ across models."""
    grouped: dict[tuple[str, str], list[dict]] = defaultdict(list)
    for row in rows:
        grouped[(row["spectrum_id"], row["parameter"])].append(row)
    for values in grouped.values():
        finite = [
            row
            for row in values
            if row["profile_finite"]
            and row["profile_ci95_low"] is not None
            and row["profile_ci95_high"] is not None
        ]
        if len(finite) < 2:
            continue
        nominal = [row["value"] for row in finite if row["value"] not in (None, 0.0)]
        if not nominal or max(nominal) / min(nominal) < 1.5:
            continue
        # Disjoint profile intervals are the conservative cross-topology test.
        disjoint = False
        for left in range(len(finite)):
            for right in range(left + 1, len(finite)):
                if (
                    finite[left]["profile_ci95_high"]
                    < finite[right]["profile_ci95_low"]
                    or finite[right]["profile_ci95_high"]
                    < finite[left]["profile_ci95_low"]
                ):
                    disjoint = True
                    break
            if disjoint:
                break
        if not disjoint:
            continue
        for row in finite:
            if row["state"] == "within_model_stable":
                row["state"] = "topology_dependent"


def summarize(rows: list[dict]) -> dict:
    """Counts by state, rank and parameter family."""
    spectra = {(row["spectrum_id"]) for row in rows}
    by_state = Counter(row["state"] for row in rows)
    by_rank = defaultdict(Counter)
    for row in rows:
        by_rank[str(row["rank"])][row["state"]] += 1
    topology_spectra = {
        row["spectrum_id"] for row in rows if row["state"] == "topology_dependent"
    }
    return {
        "campaign": "top5-identifiability-states",
        "spectra": len(spectra),
        "models": len({(row["spectrum_id"], row["circuit"]) for row in rows}),
        "parameters": len(rows),
        "by_state": dict(by_state),
        "by_rank": {
            rank: dict(counter) for rank, counter in sorted(by_rank.items())
        },
        "topology_dependent_spectra": len(topology_spectra),
        "seed_sensitivity": "not_measured_per_parameter",
        "notes": (
            "Every parameter of every raw-AICc Top-5 model receives a state. "
            "Topology-dependent uses disjoint profile intervals for the same "
            "parameter name across models. Seed sensitivity is not measured "
            "per parameter in this 150-spectrum confirmation campaign."
        ),
    }


def render(summary: dict) -> str:
    """Markdown report."""
    lines = [
        "# Top-5 per-parameter interpretability states",
        "",
        f"**Spectra:** {summary['spectra']}  ",
        f"**Models:** {summary['models']}  ",
        f"**Parameters:** {summary['parameters']}",
        "",
        "| state | parameters |",
        "| --- | ---: |",
    ]
    for state in STATES:
        lines.append(f"| `{state}` | {summary['by_state'].get(state, 0)} |")
    lines.extend(
        [
            "",
            f"Spectra with at least one topology-dependent parameter: "
            f"**{summary['topology_dependent_spectra']}/{summary['spectra']}**.",
            "",
            "`bound_limited` means the local fit reports an active bound.",
            "`not_identifiable` means the local flag is false, the profile is",
            "open, or the bootstrap has no parameter estimate.",
            "Seed sensitivity is a model-level diagnostic in the 20-seed",
            "campaign; it is `not_measured` per parameter here.",
            "",
        ]
    )
    return "\n".join(lines)


def write_csv(path: Path, rows: list[dict]) -> None:
    """Write a CSV with the union of keys."""
    keys = []
    for row in rows:
        for key in row:
            if key not in keys:
                keys.append(key)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=keys)
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    files = reports()
    if not files:
        print(f"no reports under {RUNS}", file=sys.stderr)
        return 1
    rows = []
    for path in files:
        rows.extend(
            parameter_rows(json.loads(path.read_text()), path.parent.name)
        )
    mark_topology(rows)
    rows.sort(
        key=lambda row: (
            row["spectrum_id"] or "",
            row["rank"] or 0,
            row["parameter"] or "",
        )
    )
    summary = summarize(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    write_csv(OUT / "per_parameter.csv", rows)
    (OUT / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    (OUT / "README.md").write_text(render(summary), encoding="utf-8")
    if args.write:
        (OUT / "manifest.json").write_text(json.dumps({
            "campaign": "top5-identifiability-states-raw-aicc",
            "split_id": "confirmation-150",
            "root_seed": 42,
            "start_budget": 128,
            "bootstrap_samples": 20,
            "profile_points": 11,
            "refit": True,
            "notes": summary["notes"],
            "summary": summary,
        }, indent=2) + "\n")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
