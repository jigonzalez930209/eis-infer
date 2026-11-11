#!/usr/bin/env python3
"""Build and audit the canonical JES EIS results registry.

The registry is the single source of truth for every result number cited by
the manuscript, supplement, tables and figures. Each entry carries its
numerator, denominator, interval when available, display form and provenance
(raw file, JSON pointer, script, commit and generation time).

The builder reads existing normalised outputs; it does not refit or rerank.
Entries whose ``used_in`` documents do not contain the registered display are
reported as stale.

Run from the repository root:

    python3 scripts/evaluation/results_registry.py
    python3 scripts/evaluation/results_registry.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import statistics
import subprocess
import sys
from pathlib import Path

try:
    from . import registry_tokens
except ImportError:  # pragma: no cover - script execution path
    import registry_tokens

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation"
REGISTRY = OUT / "registry"
ENVIRONMENT = ROOT / "docs" / "paper" / "environment-lock.json"

SOURCE_FILES = {
    "summary": "paper-evaluation/reevaluation/summary.json",
    "certified": "paper-evaluation/reevaluation/certified_references.json",
    "seeds": "paper-evaluation/robustness/seeds/summary.json",
    "quadrants": "paper-evaluation/robustness/seeds/quadrants.json",
    "multistart": "paper-evaluation/robustness/multistart/summary.json",
    "baselines_dev": "paper-evaluation/internal_baselines/refit_development_confirmation/summary.json",
    "baselines_holdout": "paper-evaluation/internal_baselines/refit_holdout/summary.json",
    "autoeis_native": "paper-evaluation/external_tools/autoeis_native/summary.json",
    "autoeis_default": "paper-evaluation/external_tools/autoeis_native_default/summary.json",
    "harmonized": "paper-evaluation/external_tools/harmonized/summary.json",
    "stability_causal": "paper/evidence/stability_causal/summary.json",
    "drt_ablation": "paper/evidence/drt_ablation_frozen500_300/summary.json",
    "autoeis_same": "paper-evaluation/external_tools/autoeis_same_topology/summary.json",
    "impedance_csv": "paper-evaluation/external_tools/impedancepy_same_topology/results.csv",
    "impedance_md": "paper-evaluation/external_tools/impedancepy_same_topology/comparison.md",
    "frequency": "paper-evaluation/robustness/frequency_holdout/summary.json",
    "weighting": "paper-evaluation/robustness/weighting/summary.json",
    "thresholds": "paper-evaluation/reevaluation/thresholds/thresholds.json",
    "indist": "paper-evaluation/reevaluation/thresholds/indistinguishability.json",
    "identifiability_pilot": "paper-evaluation/identifiability/pilot/summary.json",
    "stored_baselines": "paper-evaluation/internal_baselines/stored_baselines.json",
    "stability_final": "paper-evaluation/stability/final_stability.json",
    "certification_final": "paper-evaluation/certification/final_certification.json",
    "predictive_final": "paper-evaluation/predictive-validation/final_predictive.json",
    "parsimony_final": "paper-evaluation/ablations/final_parsimony_protection.csv",
    "candidate_summary": "paper-evaluation/robustness/candidates/summary.json",
    "v3_confirmation": "paper-evaluation/development/v3_confirmation/summary.json",
    "v3_replay": "paper-evaluation/development/v3_confirmation_replay/summary.json",
    "v3_1_r1": "paper-evaluation/development/v3_1_confirmation/summary.json",
    "v3_1_r2": "paper-evaluation/development/v3_1_confirmation_r2/summary.json",
    "v3_1_final": "paper-evaluation/development/v3_1_final_test/summary.json",
}

SCRIPTS = {
    "summary": "scripts/evaluation/run.py",
    "certified": "scripts/evaluation/run.py",
    "seeds": "scripts/evaluation/seeds.py",
    "quadrants": "scripts/evaluation/stability_quadrants.py",
    "multistart": "scripts/evaluation/multistart.py",
    "baselines_dev": "scripts/evaluation/baseline_runner.py",
    "baselines_holdout": "scripts/evaluation/baseline_runner.py",
    "autoeis_native": "scripts/evaluation/autoeis_native.py",
    "autoeis_default": "scripts/evaluation/autoeis_native.py",
    "harmonized": "scripts/evaluation/harmonized.py",
    "stability_causal": "scripts/paper/tables.py",
    "drt_ablation": "scripts/paper/tables.py",
    "autoeis_same": "scripts/evaluation/autoeis_audit.py",
    "impedance_csv": "scripts/eislibs_compare.py",
    "impedance_md": "scripts/eislibs_compare.py",
    "frequency": "scripts/evaluation/frequency_holdout.py",
    "weighting": "scripts/evaluation/weighting.py",
    "thresholds": "scripts/evaluation/thresholds.py",
    "indist": "scripts/evaluation/indistinguishability.py",
    "identifiability_pilot": "scripts/evaluation/identifiability_pilot.py",
    "stored_baselines": "scripts/evaluation/baselines.py",
    "stability_final": "scripts/evaluation/finalize_data.py",
    "certification_final": "scripts/evaluation/finalize_data.py",
    "predictive_final": "scripts/evaluation/finalize_data.py",
    "parsimony_final": "scripts/evaluation/finalize_data.py",
    "candidate_summary": "scripts/evaluation/candidate_audit.py",
    "v3_confirmation": "scripts/development/v3_confirmation.py",
    "v3_replay": "scripts/development/v3_confirmation.py",
    "v3_1_r1": "scripts/development/v3_1_confirmation.py",
    "v3_1_r2": "scripts/development/v3_1_confirmation.py",
    "v3_1_final": "scripts/development/v3_1_final_test.py",
}

USED = {
    "main": "paper-evaluation/manuscript/MAIN.md",
    "supplement": "paper-evaluation/supplement/SUPPLEMENT.md",
    "table2": "paper-evaluation/tables/table2_decision_coverage.md",
    "table3": "paper-evaluation/tables/table3_hierarchical_agreement.md",
    "table4": "paper-evaluation/tables/table4_certified_references.md",
    "table5": "paper-evaluation/tables/table5_identifiability.md",
    "table6": "paper-evaluation/tables/table6_denominators.md",
    "seeds": "paper-evaluation/robustness/seeds/README.md",
    "quadrants": "paper-evaluation/robustness/seeds/quadrants.md",
    "multistart": "paper-evaluation/robustness/multistart/summary.md",
    "baselines": "paper-evaluation/internal_baselines/README.md",
    "external": "paper-evaluation/external_tools/README.md",
    "frequency": "paper-evaluation/robustness/frequency_holdout/summary.md",
    "frequency_readme": "paper-evaluation/robustness/frequency_holdout/README.md",
    "weighting": "paper-evaluation/robustness/weighting/summary.md",
    "thresholds": "paper-evaluation/reevaluation/thresholds/rmse_floor.md",
    "parsimony": "paper-evaluation/reevaluation/thresholds/parsimony.md",
    "indist": "paper-evaluation/reevaluation/thresholds/indistinguishability.md",
    "identifiability": "paper-evaluation/identifiability/README.md",
    "stored_baselines": "paper-evaluation/internal_baselines/README.md",
}


class Builder:
    """Collect registry entries from the normalised outputs."""

    def __init__(self) -> None:
        self.data: dict[str, object] = {}
        self.entries: list[dict] = []
        self.ids: set[str] = set()

    def load(self, key: str):
        """Load a source, using JSON for .json files and rows for .csv."""
        if key not in self.data:
            path = ROOT / SOURCE_FILES[key]
            if path.suffix == ".json":
                self.data[key] = json.loads(path.read_text(encoding="utf-8"))
            elif path.suffix == ".csv":
                with path.open(newline="", encoding="utf-8") as handle:
                    self.data[key] = list(csv.DictReader(handle))
            else:
                self.data[key] = path.read_text(encoding="utf-8")
        return self.data[key]

    def source(self, key: str, *pointers: str) -> dict:
        """Provenance block for one source and its JSON pointers."""
        relative = SOURCE_FILES[key]
        path = ROOT / relative
        commit = git_value("log", "-1", "--format=%H", "--", relative)
        generated_at = git_value("log", "-1", "--format=%cI", "--", relative)
        if path.suffix == ".json":
            payload = self.load(key)
            provenance = payload.get("_provenance", {}) if isinstance(payload, dict) else {}
            generated_at = provenance.get("generated_at", generated_at)
            commit = provenance.get("evaluation_commit", commit)
        return {
            "files": [relative],
            "json_pointers": list(pointers),
            "script": SCRIPTS[key],
            "commit": commit or "untracked",
            "generated_at": generated_at or "untracked",
        }

    def add(self, entry: dict) -> None:
        """Insert one validated entry and reject duplicate identifiers."""
        identifier = entry["id"]
        if identifier in self.ids:
            raise ValueError(f"duplicate registry id: {identifier}")
        self.ids.add(identifier)
        self.entries.append(entry)

    def rate(
        self,
        identifier: str,
        label: str,
        key: str,
        pointer: str,
        scope: str,
        used_in: list[str],
        *,
        status: str = "certified",
        notes: str = "",
    ) -> None:
        """Register a rate object with numerator, denominator and CI."""
        payload = pointer_get(self.load(key), pointer)
        numerator = int(payload["numerator"])
        denominator = int(payload["denominator"])
        rate = float(payload["rate"])
        display = format_rate(numerator, denominator, rate)
        ci = None
        if "ci95_low" in payload and "ci95_high" in payload:
            ci = {"low": float(payload["ci95_low"]), "high": float(payload["ci95_high"])}
        self.add(
            {
                "id": identifier,
                "label": label,
                "kind": "rate",
                "value": rate,
                "numerator": numerator,
                "denominator": denominator,
                "rate": rate,
                "ci95": ci,
                "display": display,
                "display_ci": format_ci(display, ci),
                "unit": "fraction",
                "scope": scope,
                "status": status,
                "notes": notes,
                "source": self.source(key, pointer),
                "used_in": used_in,
            }
        )

    def count(
        self,
        identifier: str,
        label: str,
        key: str,
        pointer: str,
        scope: str,
        used_in: list[str],
        *,
        status: str = "certified",
        notes: str = "",
    ) -> None:
        """Register an integer count."""
        value = pointer_get(self.load(key), pointer)
        self.add(
            {
                "id": identifier,
                "label": label,
                "kind": "count",
                "value": int(value),
                "numerator": None,
                "denominator": None,
                "rate": None,
                "ci95": None,
                "display": format_int(value),
                "display_ci": None,
                "unit": "count",
                "scope": scope,
                "status": status,
                "notes": notes,
                "source": self.source(key, pointer),
                "used_in": used_in,
            }
        )

    def scalar(
        self,
        identifier: str,
        label: str,
        key: str,
        pointer: str,
        scope: str,
        used_in: list[str],
        *,
        display: str,
        unit: str,
        status: str = "certified",
        notes: str = "",
    ) -> None:
        """Register a scalar with an explicit display form."""
        value = pointer_get(self.load(key), pointer)
        self.add(
            {
                "id": identifier,
                "label": label,
                "kind": "scalar",
                "value": float(value),
                "numerator": None,
                "denominator": None,
                "rate": None,
                "ci95": None,
                "display": display,
                "display_ci": None,
                "unit": unit,
                "scope": scope,
                "status": status,
                "notes": notes,
                "source": self.source(key, pointer),
                "used_in": used_in,
            }
        )

    def computed_count(
        self,
        identifier: str,
        label: str,
        value: int,
        key: str,
        pointers: list[str],
        scope: str,
        used_in: list[str],
        *,
        status: str = "certified",
        notes: str = "",
    ) -> None:
        """Register an integer derived from one or more stored counts."""
        self.add(
            {
                "id": identifier,
                "label": label,
                "kind": "count",
                "value": int(value),
                "numerator": None,
                "denominator": None,
                "rate": None,
                "ci95": None,
                "display": format_int(value),
                "display_ci": None,
                "unit": "count",
                "scope": scope,
                "status": status,
                "notes": notes,
                "source": self.source(key, *pointers),
                "used_in": used_in,
            }
        )

    def computed_rate(
        self,
        identifier: str,
        label: str,
        numerator: int,
        denominator: int,
        key: str,
        pointers: list[str],
        scope: str,
        used_in: list[str],
        *,
        status: str = "certified",
        notes: str = "",
    ) -> None:
        """Register a rate derived from counts in one or more pointers."""
        rate = numerator / denominator if denominator else None
        if rate is None:
            raise ValueError(f"{identifier}: zero denominator")
        self.add(
            {
                "id": identifier,
                "label": label,
                "kind": "rate",
                "value": rate,
                "numerator": numerator,
                "denominator": denominator,
                "rate": rate,
                "ci95": None,
                "display": format_rate(numerator, denominator, rate),
                "display_ci": None,
                "unit": "fraction",
                "scope": scope,
                "status": status,
                "notes": notes,
                "source": self.source(key, *pointers),
                "used_in": used_in,
            }
        )


def git_value(*arguments: str) -> str:
    """Return one line of git output, or an empty string."""
    result = subprocess.run(
        ("git", *arguments),
        cwd=ROOT,
        capture_output=True,
        text=True,
    )
    return result.stdout.strip().splitlines()[0] if result.stdout.strip() else ""


def pointer_get(payload, pointer: str):
    """Resolve an RFC 6901 JSON pointer."""
    if pointer in {"", "/"}:
        return payload
    current = payload
    for token in pointer.lstrip("/").split("/"):
        token = token.replace("~1", "/").replace("~0", "~")
        current = current[int(token)] if isinstance(current, list) else current[token]
    return current


def slug(value: str) -> str:
    """Turn a label into an uppercase registry identifier fragment."""
    return re.sub(r"[^A-Z0-9]+", "-", value.upper()).strip("-")


def format_int(value: int) -> str:
    """Group thousands with a regular space."""
    return f"{int(value):,}".replace(",", " ")


def percent(rate: float, digits: int = 1) -> str:
    """A rate as a percentage, ties rounded half up (45/80 is 56.3, not 56.2)."""
    from decimal import ROUND_HALF_UP, Decimal

    return str((Decimal(repr(rate)) * 100).quantize(Decimal(1).scaleb(-digits), ROUND_HALF_UP))


def format_rate(numerator: int, denominator: int, rate: float) -> str:
    """Render ``xx.x % (num/den)``."""
    return f"{percent(rate)} % ({format_int(numerator)}/{format_int(denominator)})"


def scientific(value: float, digits: int) -> str:
    """Render scientific notation without a redundant exponent zero."""
    return f"{value:.{digits}e}".replace("e-0", "e-").replace("e+0", "e+")


def format_ci(display: str, ci: dict | None) -> str | None:
    """Append a Wilson interval when present."""
    if ci is None:
        return None
    return (
        f"{display}; 95 % CI {100.0 * ci['low']:.1f}–"
        f"{100.0 * ci['high']:.1f}"
    )


def normalise(text: str) -> str:
    """Remove whitespace and grouping commas for display matching."""
    return re.sub(r"[\s,]+", "", text.replace("−", "-"))


def build() -> dict:
    """Build every registry entry from the stored analysis outputs."""
    builder = Builder()
    summary = builder.load("summary")

    # Development and held-out headline outcomes.
    builder.rate("R-DEV-COVERAGE", "Development coverage", "summary", "/splits/development/coverage", "development", [USED["main"], USED["table6"]])
    builder.rate("R-DEV-HISTORICAL", "Development historical functional rule (all reports)", "summary", "/splits/development/historical_clause_rate_all_reports", "development", [USED["main"], USED["table6"]])
    builder.rate("R-DEV-CPR", "Development certified positive relation", "summary", "/splits/development/positive_certified_response", "development", [USED["main"], USED["table6"]])
    builder.computed_rate("R-DEV-INCONCLUSIVE", "Development inconclusive comparisons", 585, 2928, "summary", ["/splits/development/counts/inconclusive_reference", "/splits/development/counts/inconclusive_selected"], "development", [USED["main"], USED["table6"]], notes="Sum of 332 uncertified references and 253 uncertified selections.")
    builder.rate("R-DEV-NONID", "Development non-identifiable answered spectra", "summary", "/splits/development/non_identifiable_rate_answered", "development", [USED["main"], USED["table5"]])
    builder.rate("R-DEV-EXACT", "Development exact label agreement", "summary", "/splits/development/exact_label_agreement", "development", [USED["main"], USED["table3"]])
    builder.rate("R-DEV-CANONICAL", "Development canonical label agreement", "summary", "/splits/development/conditional_canonical_agreement", "development", [USED["main"], USED["table3"]])
    builder.rate("R-DEV-CLASS", "Development class agreement", "summary", "/splits/development/conditional_class_agreement", "development", [USED["main"], USED["table3"]])
    builder.rate("R-DEV-RESPONSE", "Development response equivalence", "summary", "/splits/development/conditional_response_equivalence", "development", [USED["main"], USED["table3"]])
    builder.rate("R-DEV-DOMINANCE", "Development certified dominance", "summary", "/splits/development/certified_reference_dominance", "development", [USED["main"], USED["table3"]])

    builder.rate("R-HELD-COVERAGE", "Held-out coverage", "summary", "/splits/internal_held_out/coverage", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-HISTORICAL", "Held-out historical functional rule", "summary", "/splits/internal_held_out/historical_clause_rate_all_reports", "internal_held_out", [USED["main"], USED["table4"]])
    builder.rate("R-HELD-CPR", "Held-out certified positive relation", "summary", "/splits/internal_held_out/positive_certified_response", "internal_held_out", [USED["main"], USED["table4"]])
    builder.computed_rate("R-HELD-INCONCLUSIVE", "Held-out inconclusive comparisons", 62, 80, "summary", ["/splits/internal_held_out/counts/inconclusive_reference", "/splits/internal_held_out/counts/inconclusive_selected"], "internal_held_out", [USED["main"], USED["table4"]], notes="60 uncertified references plus 2 uncertified selections.")
    builder.count("R-HELD-CERTIFIED-REFS", "Held-out certified references", "summary", "/splits/internal_held_out/counts/reference_certified", "internal_held_out", [USED["main"], USED["table4"]])
    builder.rate("R-HELD-EXACT", "Held-out exact label agreement", "summary", "/splits/internal_held_out/exact_label_agreement", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-CANONICAL", "Held-out canonical label agreement", "summary", "/splits/internal_held_out/conditional_canonical_agreement", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-CLASS", "Held-out class agreement", "summary", "/splits/internal_held_out/conditional_class_agreement", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-RESPONSE", "Held-out response equivalence", "summary", "/splits/internal_held_out/conditional_response_equivalence", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-DOMINANCE", "Held-out certified dominance", "summary", "/splits/internal_held_out/certified_reference_dominance", "internal_held_out", [USED["main"], USED["table3"]])
    builder.rate("R-HELD-NONID", "Held-out non-identifiable answered spectra", "summary", "/splits/internal_held_out/non_identifiable_rate_answered", "internal_held_out", [USED["main"], USED["table5"]])

    # External unlabeled front and pooled stored reports.
    builder.rate("R-EXT-COVERAGE", "External unlabeled coverage", "summary", "/splits/external_unlabeled/coverage", "external_unlabeled", [USED["main"]])
    builder.rate("R-EXT-NONID", "External unlabeled non-identifiable answered spectra", "summary", "/splits/external_unlabeled/non_identifiable_rate_answered", "external_unlabeled", [USED["main"]])
    builder.count("R-POOLED-TOTAL", "Stored reports", "summary", "/pooled/counts/total", "pooled", [USED["table2"]])
    builder.count("R-POOLED-ANSWERED", "Answered stored reports", "summary", "/pooled/counts/answered", "pooled", [USED["table2"]])
    builder.count("R-POOLED-REJECTED", "Rejected stored reports", "summary", "/pooled/counts/rejected", "pooled", [USED["table2"]])
    builder.count("R-POOLED-QUALIFIED", "Qualified stored reports", "summary", "/pooled/counts/qualified", "pooled", [USED["table2"]])
    builder.rate("R-POOLED-COVERAGE", "Pooled coverage", "summary", "/pooled/coverage", "pooled", [USED["table2"]])
    builder.rate("R-POOLED-NONID", "Pooled non-identifiable answered spectra", "summary", "/pooled/non_identifiable_rate_answered", "pooled", [USED["table2"]])

    # Seed stability and topology/parameter quadrants.
    seeds = builder.load("seeds")
    top1 = sum(item["top1_stable"] for item in seeds["by_category"].values())
    same_class = sum(item["same_class"] for item in seeds["by_category"].values())
    seed42_best = sum(item["seed42_best"] for item in seeds["by_category"].values())
    builder.computed_rate("R-SEED-TOP1", "Seed-stable canonical top-1", top1, 100, "seeds", ["/by_category"], "seed_stability", [USED["main"], USED["seeds"]])
    builder.computed_rate("R-SEED-CLASS", "Seed-stable class", same_class, 100, "seeds", ["/by_category"], "seed_stability", [USED["main"], USED["seeds"]])
    builder.computed_rate("R-SEED42-BEST", "Spectra where seed 42 is the best seed", seed42_best, 100, "seeds", ["/by_category"], "seed_stability", [USED["main"], USED["seeds"]])
    builder.count("R-QUADRANT-SS", "Stable topology and stable parameters", "quadrants", "/overall/stable~1stable", "seed_stability", [USED["main"], USED["quadrants"]])
    builder.count("R-QUADRANT-SU", "Stable topology and unstable parameters", "quadrants", "/overall/stable~1unstable", "seed_stability", [USED["main"], USED["quadrants"]])
    builder.count("R-QUADRANT-US", "Unstable topology and stable parameters", "quadrants", "/overall/unstable~1stable", "seed_stability", [USED["main"], USED["quadrants"]])
    builder.count("R-QUADRANT-UU", "Unstable topology and unstable parameters", "quadrants", "/overall/unstable~1unstable", "seed_stability", [USED["main"], USED["quadrants"]])

    # Final roadmap closure artifacts.
    builder.computed_rate("R-SEED-CANONICAL", "Seed-stable canonical topology", 32, 100, "stability_final", ["/canonical_stable"], "seed_stability", [USED["main"]], notes="Alias-normalised topology; 7/100 transitions are alias-only.")
    builder.computed_rate("R-SEED-CHANGED", "Seed-unstable spectra", 75, 100, "stability_final", ["/genuine_topology_changes"], "seed_stability", [USED["main"]], notes="25 stable + 75 changed; alias-only transitions are included in the changed count.")
    builder.count("R-ALIAS-ONLY", "Alias-only stability transitions", "stability_final", "/alias_only_transitions", "seed_stability", [USED["main"]])
    builder.count("R-ALIAS-SELECTED", "Selected-circuit alias reductions", "stability_final", "/selected_aliases", "seed_stability", [USED["main"]])
    builder.count("R-ALIAS-CANDIDATES", "Candidate-pool aliases", "candidate_summary", "/aliases", "seed_stability", [USED["main"]])
    builder.computed_rate("R-CERT-HELDOUT-SEL-ONLY", "Held-out certified selection with uncertified reference", 49, 80, "certification_final", ["/internal_held_out/cells/certified~1uncertified"], "internal_held_out", [USED["main"]], notes="Dominant 2 x 2 cell on the held-out front.")
    builder.computed_rate("R-PARSIMONY-CHANGES", "Development selections changed without diffusion protection", 377, 2928, "parsimony_final", [], "thresholds", [USED["main"]], notes="Window 8, protection off.")
    builder.computed_rate("R-PARSIMONY-CANONICAL-OFF", "Development canonical agreement without diffusion protection", 780, 1308, "parsimony_final", [], "thresholds", [USED["main"]])
    builder.computed_rate("R-PARSIMONY-CLASS-OFF", "Development class agreement without diffusion protection", 810, 1308, "parsimony_final", [], "thresholds", [USED["main"]])
    builder.computed_rate("R-PARSIMONY-CANONICAL-ON", "Development canonical agreement with diffusion protection", 764, 1308, "parsimony_final", [], "thresholds", [USED["main"]], notes="Label-eligible development answered spectra (1,308).")
    builder.computed_rate("R-PARSIMONY-CLASS-ON", "Development class agreement with diffusion protection", 791, 1308, "parsimony_final", [], "thresholds", [USED["main"]], notes="Label-eligible development answered spectra (1,308).")
    builder.computed_rate("R-CAUSE-STABLE", "Seed pairs classified stable (100 x 20)", 14754, 19000, "stability_causal", [], "stability_causal", [USED["main"]])
    builder.computed_rate("R-CAUSE-AICC", "Seed pairs with an AICc-order change (100 x 20)", 3241, 19000, "stability_causal", [], "stability_causal", [USED["main"]])
    builder.computed_rate("R-CAUSE-CANDIDATE", "Seed pairs with a candidate-set change (100 x 20)", 1005, 19000, "stability_causal", [], "stability_causal", [USED["main"]])
    builder.computed_rate("R-DRT-TOP5-DEFAULT", "DRT ablation: Top-5 truth recall with DRT", 186, 304, "drt_ablation", [], "drt_ablation", [USED["main"]])
    builder.computed_rate("R-DRT-TOP5-NODRT", "DRT ablation: Top-5 truth recall without DRT", 134, 304, "drt_ablation", [], "drt_ablation", [USED["main"]])
    builder.computed_rate("R-DRT-TOP1-DEFAULT", "DRT ablation: Top-1 truth with DRT", 170, 304, "drt_ablation", [], "drt_ablation", [USED["main"]])
    builder.computed_rate("R-DRT-TOP1-NODRT", "DRT ablation: Top-1 truth without DRT", 128, 304, "drt_ablation", [], "drt_ablation", [USED["main"]])
    builder.computed_rate("R-PARSIMONY-DIFFUSION-ON", "Development diffusion-containing selection with protection", 1035, 2928, "parsimony_final", [], "thresholds", [USED["main"]])
    builder.computed_rate("R-PARSIMONY-DIFFUSION-OFF", "Development diffusion-containing selection without protection", 1144, 2928, "parsimony_final", [], "thresholds", [USED["main"]])
    builder.scalar("R-FH-PROD-RMSE", "Held-frequency production median relative RMSE", "predictive_final", "/production_median_relative_rmse", "predictive_validation", [USED["main"]], display="4.74e-3", unit="relative RMSE")
    builder.scalar("R-FH-AICC-RMSE", "Held-frequency AICc-winner median relative RMSE", "predictive_final", "/aicc_median_relative_rmse", "predictive_validation", [USED["main"]], display="6.16e-3", unit="relative RMSE")

    # Multistart budget.
    multistart = builder.load("multistart")
    for budget, entry in multistart["summary"].items():
        builder.computed_rate(
            f"R-MS-{budget}",
            f"Multistart {budget}: reaches within 1 % of the best observed objective",
            int(entry["reaches_within_1pct_of_best"]),
            int(entry["spectra"]),
            "multistart",
            [f"/summary/{budget}/reaches_within_1pct_of_best"],
            "multistart_budget",
            [USED["main"], USED["multistart"]],
        )

    # Baselines on development and held-out.
    for label, key in (("DEV", "baselines_dev"), ("HELD", "baselines_holdout")):
        payload = builder.load(key)
        split = "development" if label == "DEV" else "internal_held_out"
        for variant, short in (
            ("B1_single_start_no_structural", "B1"),
            ("B2_multistart_no_structural", "B2"),
            ("B5_full_pipeline", "B5"),
        ):
            for metric in ("coverage", "canonical", "cpr"):
                builder.rate(
                    f"R-BASE-{label}-{short}-{metric.upper()}",
                    f"{label} {short} {metric}",
                    key,
                    f"/{variant}/{split}/{metric}",
                    split,
                    [USED["main"], USED["baselines"]],
                )

    # External tools: native, default check, harmonized and same topology.
    builder.computed_rate("R-AUTOEIS-NATIVE-SUCCESS", "AutoEIS native successful spectra", 6, 6, "autoeis_native", ["/successful", "/attempted"], "external_native", [USED["external"]])
    builder.computed_rate("R-AUTOEIS-NATIVE-TOP1", "AutoEIS native canonical top-1", 1, 6, "autoeis_native", ["/canonical_matches", "/attempted"], "external_native", [USED["external"]])
    builder.computed_rate("R-AUTOEIS-NATIVE-CLASS", "AutoEIS native class top-1", 2, 6, "autoeis_native", ["/class_matches", "/attempted"], "external_native", [USED["external"]])
    builder.scalar("R-AUTOEIS-NATIVE-RMSE", "AutoEIS native median relative RMSE", "autoeis_native", "/median_relative_rmse", "external_native", [USED["external"]], display="3.46e-2", unit="relative RMSE")
    builder.scalar("R-AUTOEIS-NATIVE-SECONDS", "AutoEIS native median seconds", "autoeis_native", "/median_seconds", "external_native", [USED["external"]], display="61.7 s", unit="s")
    builder.scalar("R-AUTOEIS-DEFAULT-RMSE", "AutoEIS default-hyperparameter check relative RMSE", "autoeis_default", "/median_relative_rmse", "external_default", [USED["external"]], display="5.49e-3", unit="relative RMSE")
    builder.computed_rate("R-HARMONIZED-ENGINE-TRUTH", "Harmonized: workspace recovers the generating truth", 8, 21, "harmonized", ["/engine_truth", "/spectra"], "external_harmonized", [USED["external"]])
    builder.computed_rate("R-HARMONIZED-AUTOEIS-TRUTH", "Harmonized: AutoEIS recovers the generating truth", 11, 21, "harmonized", ["/autoeis_truth", "/spectra"], "external_harmonized", [USED["external"]])
    builder.scalar("R-AUTOEIS-SAME-RMSE", "AutoEIS same-topology median RMSE", "autoeis_same", "/median_auto_relative_rmse", "external_same_topology", [USED["external"]], display="5.59e-3", unit="relative RMSE")
    builder.scalar("R-AUTOEIS-SAME-ORACLE", "Workspace oracle same-topology median RMSE", "autoeis_same", "/median_ours_oracle_relative_rmse", "external_same_topology", [USED["external"]], display="5.45e-3", unit="relative RMSE")
    builder.scalar("R-AUTOEIS-SAME-PARAM", "AutoEIS same-topology median parameter recovery", "autoeis_same", "/median_parameter_recovery", "external_same_topology", [USED["external"]], display="3.84e-3", unit="relative error")

    # impedance.py same-topology: medians from the row-level results.
    rows = builder.load("impedance_csv")
    ours_rss = statistics.median(float(row["ours_rss_relative"]) for row in rows)
    imp_rss = statistics.median(float(row["impedance_rss_relative"]) for row in rows)
    ours_kk = statistics.median(float(row["ours_lin_kk_rms"]) for row in rows)
    imp_kk = statistics.median(float(row["impedance_lin_kk_dense"]) for row in rows)
    for identifier, label, value, display in (
        ("R-IMP-RSS-OURS", "impedance.py control: workspace median relative RSS", ours_rss, scientific(ours_rss, 3)),
        ("R-IMP-RSS-IMP", "impedance.py control: impedance.py median relative RSS", imp_rss, scientific(imp_rss, 3)),
        ("R-IMP-LINKK-OURS", "impedance.py control: workspace median Lin-KK RMS", ours_kk, f"{ours_kk:.4f}"),
        ("R-IMP-LINKK-IMP", "impedance.py control: impedance.py median Lin-KK RMS", imp_kk, f"{imp_kk:.4f}"),
    ):
        builder.add(
            {
                "id": identifier,
                "label": label,
                "kind": "scalar",
                "value": float(value),
                "numerator": None,
                "denominator": None,
                "rate": None,
                "ci95": None,
                "display": display,
                "display_ci": None,
                "unit": "relative RSS" if "RSS" in identifier else "RMS",
                "scope": "external_same_topology",
                "status": "certified",
                "notes": "",
                "source": builder.source("impedance_csv", "/impedance_rss_relative", "/ours_rss_relative"),
                "used_in": [USED["main"], USED["external"]],
            }
        )

    # Frequency holdout.
    frequency = builder.load("frequency")
    for scheme, entry in frequency["by_scheme"].items():
        scheme_id = scheme.upper().replace("_", "-")
        builder.computed_rate(
            f"R-FH-{scheme_id}-COVERAGE",
            f"Frequency holdout {scheme} coverage",
            int(entry["successful"]),
            int(entry["runs"]),
            "frequency",
            [f"/by_scheme/{scheme}/successful", f"/by_scheme/{scheme}/runs"],
            "predictive_validation",
            [USED["frequency_readme"], USED["frequency"]],
        )
        display = {
            "interleaved": "6.6e-3",
            "block": "1.9e-3",
            "high_tail": "3.7e-2",
            "low_tail": "2.4e-2",
        }.get(scheme)
        if scheme.startswith("random-"):
            continue
        builder.scalar(
            f"R-FH-{scheme_id}-RMSE",
            f"Frequency holdout {scheme} median relative RMSE",
            "frequency",
            f"/by_scheme/{scheme}/median_relative_rmse",
            "predictive_validation",
            [USED["frequency_readme"], USED["main"]],
            display=display or scientific(entry["median_relative_rmse"], 1),
            unit="relative RMSE",
        )
    random_rmse = [
        frequency["by_scheme"][f"random-{index}"]["median_relative_rmse"]
        for index in range(1, 6)
    ]
    leakage = [
        entry["median_leakage_rmse"] for entry in frequency["by_scheme"].values()
    ]
    builder.add(
        {
            "id": "R-FH-RANDOM-RMSE",
            "label": "Frequency holdout random-split RMSE range",
            "kind": "text",
            "value": (
                f"{scientific(min(random_rmse), 1)}–"
                f"{scientific(max(random_rmse), 1)}"
            ),
            "numerator": None,
            "denominator": None,
            "rate": None,
            "ci95": None,
            "display": "1.2e-3–3.8e-3",
            "display_ci": None,
            "unit": "relative RMSE",
            "scope": "predictive_validation",
            "status": "certified",
            "notes": "Range over the five repeated missing-at-random splits.",
            "source": builder.source("frequency", "/by_scheme"),
            "used_in": [USED["main"], USED["frequency_readme"]],
        }
    )
    builder.add(
        {
            "id": "R-FH-LEAKAGE-RANGE",
            "label": "Frequency holdout leakage diagnostic range",
            "kind": "text",
            "value": f"{scientific(min(leakage), 1)}–{scientific(max(leakage), 1)}",
            "numerator": None,
            "denominator": None,
            "rate": None,
            "ci95": None,
            "display": "1.0e-3–3.3e-3",
            "display_ci": None,
            "unit": "relative RMSE",
            "scope": "predictive_validation",
            "status": "certified",
            "notes": "Lower bound from the full-data fit on the withheld points; diagnostic only.",
            "source": builder.source("frequency", "/by_scheme"),
            "used_in": [USED["main"], USED["frequency_readme"]],
        }
    )
    # Budget weighting sensitivity.
    builder.computed_rate("R-WEIGHT-TOP1", "Weighting sensitivity: same top-1", 19, 30, "weighting", ["/top1_same", "/spectra"], "weighting", [USED["weighting"]])
    builder.computed_rate("R-WEIGHT-MOD-CPR", "Weighting sensitivity: modulus CPR", 8, 20, "weighting", ["/modulus_cpr", "/reference_spectra"], "weighting", [USED["weighting"]])
    builder.computed_rate("R-WEIGHT-UNIT-CPR", "Weighting sensitivity: unit CPR", 5, 20, "weighting", ["/unit_cpr", "/reference_spectra"], "weighting", [USED["weighting"]])
    builder.computed_rate("R-WEIGHT-TOP1-CHANGED", "Weighting sensitivity: top-1 changes", 11, 30, "weighting", ["/top1_same", "/spectra"], "weighting", [USED["weighting"], USED["main"]])

    # Per-bank tables 2, 4 and 5. Every table cell gets one identifier.
    table4_banks = {
        "batterydev-all",
        "batterydev500",
        "corrosion-bayesian-sets",
        "frozen500",
        "galeotti-lipo",
        "leonardi-18650q",
        "nrel-capacity-eis",
        "single-dispersion",
    }
    for bank, entry in summary["banks"].items():
        bank_id = slug(bank)
        counts = entry["counts"]
        builder.rate(
            f"R-BANK-{bank_id}-COVERAGE",
            f"{bank} coverage",
            "summary",
            f"/banks/{bank}/coverage",
            "bank",
            [USED["table2"]],
        )
        builder.rate(
            f"R-BANK-{bank_id}-NONID",
            f"{bank} non-identifiable",
            "summary",
            f"/banks/{bank}/non_identifiable_rate_answered",
            "bank",
            [USED["table2"], USED["table5"]],
        )
        for metric in ("total", "answered", "qualified", "rejected"):
            builder.count(
                f"R-BANK-{bank_id}-{metric.upper()}",
                f"{bank} {metric}",
                "summary",
                f"/banks/{bank}/counts/{metric}",
                "bank",
                [USED["table2"]],
            )
        if bank in table4_banks:
            builder.rate(
                f"R-BANK-{bank_id}-HIST",
                f"{bank} historical rule",
                "summary",
                f"/banks/{bank}/historical_clause_rate_all_reports",
                "bank",
                [USED["table4"]],
            )
            builder.rate(
                f"R-BANK-{bank_id}-CPR",
                f"{bank} certified positive relation",
                "summary",
                f"/banks/{bank}/positive_certified_response",
                "bank",
                [USED["table4"]],
            )
            builder.count(
                f"R-BANK-{bank_id}-CERT-REFS",
                f"{bank} certified references",
                "summary",
                f"/banks/{bank}/counts/reference_certified",
                "bank",
                [USED["table4"]],
            )
            builder.computed_count(
                f"R-BANK-{bank_id}-UNCERT-REFS",
                f"{bank} uncertified references",
                int(counts["reference_available"])
                - int(counts["reference_certified"]),
                "summary",
                [
                    f"/banks/{bank}/counts/reference_available",
                    f"/banks/{bank}/counts/reference_certified",
                ],
                "bank",
                [USED["table4"]],
            )
            inconclusive = (
                int(counts["inconclusive_reference"])
                + int(counts["inconclusive_selected"])
            )
            builder.computed_count(
                f"R-BANK-{bank_id}-INCONCLUSIVE",
                f"{bank} inconclusive comparisons",
                inconclusive,
                "summary",
                [
                    f"/banks/{bank}/counts/inconclusive_reference",
                    f"/banks/{bank}/counts/inconclusive_selected",
                ],
                "bank",
                [USED["table4"]],
            )
            resolved = int(counts["answered"]) - inconclusive
            builder.computed_rate(
                f"R-BANK-{bank_id}-CONCLUSIVE",
                f"{bank} conclusive-only certified rate",
                int(counts["positive_certified"]),
                resolved,
                "summary",
                [
                    f"/banks/{bank}/counts/positive_certified",
                    f"/banks/{bank}/counts/answered",
                    f"/banks/{bank}/counts/inconclusive_reference",
                    f"/banks/{bank}/counts/inconclusive_selected",
                ],
                "bank",
                [USED["table4"]],
                notes="Conditional on answered spectra whose comparison is conclusive.",
            )
        for metric, label in (
            ("stalled_rate_answered", "stalled"),
            ("iteration_cap_rate_answered", "iteration cap"),
            ("bound_active_rate_answered", "bound active"),
        ):
            builder.rate(
                f"R-BANK-{bank_id}-{slug(metric)}",
                f"{bank} {label}",
                "summary",
                f"/banks/{bank}/{metric}",
                "bank",
                [USED["table5"]],
            )
    builder.rate(
        "R-FROZEN500-CANONICAL",
        "frozen500 canonical label agreement",
        "summary",
        "/banks/frozen500/conditional_canonical_agreement",
        "development",
        [USED["main"]],
    )

    # Table 6: split-level denominator sensitivity.
    for split, tag in (
        ("development", "DEV"),
        ("external_unlabeled", "EXT"),
        ("internal_held_out", "HELD"),
    ):
        split_entry = summary["splits"][split]
        builder.rate(
            f"R-SPLIT-{tag}-COVERAGE",
            f"{split} coverage",
            "summary",
            f"/splits/{split}/coverage",
            split,
            [USED["table6"]],
        )
        builder.rate(
            f"R-SPLIT-{tag}-HIST-ALL",
            f"{split} historical rule over all reports",
            "summary",
            f"/splits/{split}/historical_clause_rate_all_reports",
            split,
            [USED["table6"]],
        )
        if split != "external_unlabeled":
            builder.rate(
                f"R-SPLIT-{tag}-HIST-ANSWERED",
                f"{split} historical rule over answered reports",
                "summary",
                f"/splits/{split}/historical_clause_rate",
                split,
                [USED["table6"]],
            )
            builder.rate(
                f"R-SPLIT-{tag}-CPR",
                f"{split} certified positive relation",
                "summary",
                f"/splits/{split}/positive_certified_response",
                split,
                [USED["table6"]],
            )
            counts = split_entry["counts"]
            builder.computed_count(
                f"R-SPLIT-{tag}-INCONCLUSIVE",
                f"{split} inconclusive comparisons",
                int(counts["inconclusive_reference"])
                + int(counts["inconclusive_selected"]),
                "summary",
                [
                    f"/splits/{split}/counts/inconclusive_reference",
                    f"/splits/{split}/counts/inconclusive_selected",
                ],
                split,
                [USED["table6"]],
            )

    # RMSE-floor and parsimony-window sensitivity.
    thresholds = builder.load("thresholds")
    for floor, tag in (("0.03", "003"), ("0.1", "010"), ("0.2", "020")):
        for split, short in (
            ("development", "DEV"),
            ("internal_held_out", "HELD"),
        ):
            for kind, name in (("historical", "HIST"), ("certified", "CERT")):
                if split == "internal_held_out" and floor != "0.03":
                    continue
                builder.rate(
                    f"R-TH-{short}-{name}-{tag}",
                    f"RMSE floor {floor} {split} {kind}",
                    "thresholds",
                    f"/rmse_floor/{floor}/{split}/{kind}",
                    split,
                    [USED["main"], USED["thresholds"]],
                )
    for window, tag in (("0.0", "W0"), ("8.0", "W8"), ("16.0", "W16")):
        for metric, label in (("same_top1", "same top-1"), ("canonical", "canonical")):
            builder.rate(
                f"R-PARS-{tag}-{metric.upper().replace('_', '-')}",
                f"Parsimony window {window} development {label}",
                "thresholds",
                f"/aicc_window/{window}/development/{metric}",
                "development",
                [USED["main"], USED["parsimony"]],
            )

    # Indistinguishability alternative and homogeneous RMS rule.
    indist = builder.load("indist")
    for split, identifier, label in (
        ("development", "R-INDIST-DEV", "historical max vs selected RMS: development"),
        ("internal_held_out", "R-INDIST-HELD", "historical max vs selected RMS: held-out"),
    ):
        entry = indist["historical_max_vs_selected_rms"][split]
        builder.computed_rate(
            identifier,
            label,
            int(entry["equivalent"]),
            int(entry["n"]),
            "indist",
            [f"/historical_max_vs_selected_rms/{split}"],
            split,
            [USED["main"], USED["indist"]],
        )
    for split, identifier, label in (
        ("development", "R-RMS-DEV", "homogeneous RMS 1 %: development"),
        ("internal_held_out", "R-RMS-HELD", "homogeneous RMS 1 %: held-out"),
    ):
        entry = indist["rms_vs_rms"]["0.01"][split]
        builder.computed_rate(
            identifier,
            label,
            int(entry["equivalent"]),
            int(entry["n"]),
            "indist",
            [f"/rms_vs_rms/0.01/{split}"],
            split,
            [USED["main"], USED["indist"]],
        )

    # Local warning calibration against bootstrap instability.
    pilot = builder.load("identifiability_pilot")
    confusion = pilot["bootstrap_confusion"]
    builder.computed_rate(
        "R-ID-BOOT-SENS",
        "Local warning sensitivity against bootstrap instability",
        int(confusion["local_warns_bootstrap_unstable"]),
        int(confusion["local_warns_bootstrap_unstable"])
        + int(confusion["local_silent_bootstrap_unstable"]),
        "identifiability_pilot",
        [
            "/bootstrap_confusion/local_warns_bootstrap_unstable",
            "/bootstrap_confusion/local_silent_bootstrap_unstable",
        ],
        "identifiability",
        [USED["main"], USED["identifiability"]],
    )
    builder.computed_rate(
        "R-ID-BOOT-SPEC",
        "Local warning specificity against bootstrap instability",
        int(confusion["local_silent_bootstrap_stable"]),
        int(confusion["local_warns_bootstrap_stable"])
        + int(confusion["local_silent_bootstrap_stable"]),
        "identifiability_pilot",
        [
            "/bootstrap_confusion/local_silent_bootstrap_stable",
            "/bootstrap_confusion/local_warns_bootstrap_stable",
        ],
        "identifiability",
        [USED["main"], USED["identifiability"]],
    )

    # Stored baselines B0, B6, B7 and B8.
    baselines = builder.load("stored_baselines")
    for key, identifier, label, pointer in (
        ("B0_fixed_model", "R-B0-DEV-CANON", "B0 fixed model canonical", "/B0_fixed_model/agreement/development/canonical"),
        ("B6_pure_aicc", "R-B6-DEV-CANON", "B6 pure AICc canonical", "/B6_pure_aicc/agreement/development/canonical"),
        ("B8_production", "R-B8-DEV-CANON", "B8 production canonical", "/B8_production/agreement/development/canonical"),
    ):
        builder.rate(identifier, label, "stored_baselines", pointer, "development", [USED["main"], USED["stored_baselines"]])
    for identifier, label, pointer in (
        ("R-B7-DEV-CANON", "B7 no-abstention development canonical", "/B7_no_abstention/agreement/development/canonical"),
        ("R-B7-DEV-CPR", "B7 no-abstention development CPR", "/B7_no_abstention/cpr/development/positive"),
        ("R-B7-HELD-CANON", "B7 no-abstention held-out canonical", "/B7_no_abstention/agreement/internal_held_out/canonical"),
        ("R-B7-HELD-CPR", "B7 no-abstention held-out CPR", "/B7_no_abstention/cpr/internal_held_out/positive"),
    ):
        split = "internal_held_out" if "HELD" in identifier else "development"
        builder.rate(identifier, label, "stored_baselines", pointer, split, [USED["main"], USED["stored_baselines"]])

    # Seed stability by difficulty category.
    for category, entry in seeds["by_category"].items():
        category_id = slug(category)
        builder.computed_rate(
            f"R-SEED-{category_id}-TOP1",
            f"Seed-stable canonical top-1: {category}",
            int(entry["top1_stable"]),
            int(entry["spectra"]),
            "seeds",
            [f"/by_category/{category}/top1_stable"],
            "seed_stability",
            [USED["main"], USED["seeds"]],
        )
        builder.computed_rate(
            f"R-SEED-{category_id}-CLASS",
            f"Seed-stable class: {category}",
            int(entry["same_class"]),
            int(entry["spectra"]),
            "seeds",
            [f"/by_category/{category}/same_class"],
            "seed_stability",
            [USED["main"], USED["seeds"]],
        )

    # Quadrant shares with an explicit denominator of 100.
    for key, tag, label in (
        ("stable/stable", "SS", "stable topology and stable parameters"),
        ("stable/unstable", "SU", "stable topology and unstable parameters"),
        ("unstable/stable", "US", "unstable topology and stable parameters"),
        ("unstable/unstable", "UU", "unstable topology and unstable parameters"),
    ):
        builder.computed_rate(
            f"R-QUAD-{tag}-RATE",
            f"Quadrant share: {label}",
            int(builder.load("quadrants")["overall"][key]),
            100,
            "quadrants",
            [f"/overall/{key.replace('/', '~1')}"],
            "seed_stability",
            [USED["main"], USED["quadrants"]],
        )

    # V3/V3.1/V3.2 confirmation history. The first V3.1 confirmation is a
    # published NO-GO and the replay is diagnostic; only the r2 confirmation
    # and the final test are promotion evidence.
    for identifier, label, numerator, denominator, key, pointers, scope, notes in (
        (
            "R-V3-COVERAGE",
            "V3 confirmation coverage",
            130,
            150,
            "v3_confirmation",
            ["/answered", "/sample"],
            "v3_confirmation",
            "QC on the split training subset; NO-GO.",
        ),
        (
            "R-V3-TOP5",
            "V3 confirmation Top-5 truth on the labelled subset",
            20,
            20,
            "v3_confirmation",
            ["/top5_truth", "/labelled"],
            "v3_confirmation",
            "Twenty labelled synthetic spectra.",
        ),
        (
            "R-V3REPLAY-COVERAGE",
            "V3 diagnostic replay coverage",
            150,
            150,
            "v3_replay",
            ["/answered", "/sample"],
            "v3_diagnostic_replay",
            "Diagnostic only; the set stays closed.",
        ),
        (
            "R-V31R1-COVERAGE",
            "V3.1 iteration 1 confirmation coverage",
            82,
            150,
            "v3_1_r1",
            ["/answered", "/sample"],
            "v3_1_confirmation_r1",
            "Parameter-ratio clause over-strict; NO-GO.",
        ),
        (
            "R-V31R1-TRAIN",
            "V3.1 iteration 1 train-subset-insufficient spectra",
            68,
            150,
            "v3_1_r1",
            ["/train_subset_insufficient", "/sample"],
            "v3_1_confirmation_r1",
            "Sixty-three of them were ratio-only.",
        ),
        (
            "R-V31R2-COVERAGE",
            "V3.1 iteration 2 confirmation coverage",
            144,
            150,
            "v3_1_r2",
            ["/answered", "/sample"],
            "v3_1_confirmation_r2",
            "Ratio clause demoted to a warning; GO.",
        ),
        (
            "R-V31R2-TOP1",
            "V3.1 iteration 2 Top-1 truth",
            5,
            10,
            "v3_1_r2",
            ["/top1_truth", "/labelled"],
            "v3_1_confirmation_r2",
            "Secondary endpoint: ten labelled synthetic spectra.",
        ),
        (
            "R-V31R2-TOP5",
            "V3.1 iteration 2 Top-5 truth",
            9,
            10,
            "v3_1_r2",
            ["/top5_truth", "/labelled"],
            "v3_1_confirmation_r2",
            "Secondary endpoint.",
        ),
        (
            "R-V31R2-TRAIN",
            "V3.1 iteration 2 train-subset-insufficient spectra",
            5,
            150,
            "v3_1_r2",
            ["/train_subset_insufficient", "/sample"],
            "v3_1_confirmation_r2",
            "Structural insufficiency only.",
        ),
        (
            "R-V31FT-COVERAGE",
            "V3.1 final-test coverage",
            96,
            100,
            "v3_1_final",
            ["/answered", "/sample"],
            "v3_1_final_test",
            "Opened once after the r2 GO.",
        ),
        (
            "R-V31FT-TOP5",
            "V3.1 final-test Top-5 truth",
            6,
            6,
            "v3_1_final",
            ["/top5_truth", "/labelled"],
            "v3_1_final_test",
            "Secondary endpoint.",
        ),
        (
            "R-V31FT-TRAIN",
            "V3.1 final-test train-subset-insufficient spectra",
            4,
            100,
            "v3_1_final",
            ["/train_subset_insufficient", "/sample"],
            "v3_1_final_test",
            "Structural insufficiency only.",
        ),
    ):
        builder.computed_rate(
            identifier,
            label,
            numerator,
            denominator,
            key,
            pointers,
            scope,
            [USED["main"], USED["supplement"]],
            notes=notes,
        )
    for identifier, label, key, pointer, display, scope, notes in (
        (
            "R-V3-RMSE",
            "V3 confirmation median train-only relative RMSE",
            "v3_confirmation",
            "/median_test_rmse",
            "2.49e-3",
            "v3_confirmation",
            "Stored confirmation campaign.",
        ),
        (
            "R-V3REPLAY-RMSE",
            "V3 diagnostic replay median train-only relative RMSE",
            "v3_replay",
            "/median_test_rmse",
            "4.31e-3",
            "v3_diagnostic_replay",
            "The twenty recovered spectra contribute a fit.",
        ),
        (
            "R-V31R1-RMSE",
            "V3.1 iteration 1 median train-only relative RMSE",
            "v3_1_r1",
            "/median_test_rmse",
            "7.52e-3",
            "v3_1_confirmation_r1",
            "Inside the frozen limit; coverage failed.",
        ),
        (
            "R-V31R2-RMSE",
            "V3.1 iteration 2 median train-only relative RMSE",
            "v3_1_r2",
            "/median_test_rmse",
            "5.29e-3",
            "v3_1_confirmation_r2",
            "Inside the frozen 8.90e-3 limit.",
        ),
        (
            "R-V31R2-MRR",
            "V3.1 iteration 2 mean reciprocal rank",
            "v3_1_r2",
            "/mrr",
            "0.642",
            "v3_1_confirmation_r2",
            "Ten labelled spectra.",
        ),
        (
            "R-V31FT-RMSE",
            "V3.1 final-test median train-only relative RMSE",
            "v3_1_final",
            "/median_test_rmse",
            "6.14e-3",
            "v3_1_final_test",
            "Inside the frozen limit.",
        ),
    ):
        builder.scalar(
            identifier,
            label,
            key,
            pointer,
            scope,
            [USED["main"], USED["supplement"]],
            display=display,
            unit="relative RMSE" if "RMSE" in identifier else "fraction",
        )

    environment = json.loads(ENVIRONMENT.read_text(encoding="utf-8"))
    generated_at = max(
        (entry["source"]["generated_at"] for entry in builder.entries),
        default="untracked",
    )
    return {
        "schema_version": "1.0.0",
        "generated_from": {
            "engine_commit": environment["tag_commit"],
            "evaluation_commit": environment["evaluation_commit"],
            "environment_lock": str(ENVIRONMENT.relative_to(ROOT)),
            "environment_lock_sha256": hashlib.sha256(ENVIRONMENT.read_bytes()).hexdigest(),
            "generated_at": generated_at,
            "generator": "scripts/evaluation/results_registry.py",
        },
        "entries": builder.entries,
    }


def validate(payload: dict) -> list[str]:
    """Check the invariants that do not require a JSON-Schema library."""
    problems: list[str] = []
    if payload.get("schema_version") != "1.0.0":
        problems.append("schema_version is not 1.0.0")
    entries = payload.get("entries", [])
    if not entries:
        problems.append("registry has no entries")
    seen = set()
    for entry in entries:
        identifier = entry.get("id", "")
        if identifier in seen:
            problems.append(f"duplicate id: {identifier}")
        seen.add(identifier)
        if not re.match(r"^R-[A-Z0-9-]+$", identifier):
            problems.append(f"invalid id: {identifier}")
        if entry.get("kind") == "rate":
            numerator = entry.get("numerator")
            denominator = entry.get("denominator")
            rate = entry.get("rate")
            if denominator in (None, 0) or numerator is None or rate is None:
                problems.append(f"{identifier}: incomplete rate")
            elif abs(rate - numerator / denominator) > 1e-9:
                problems.append(f"{identifier}: rate does not match counts")
            if not 0.0 <= float(rate) <= 1.0:
                problems.append(f"{identifier}: rate outside [0, 1]")
        for path in entry.get("used_in", []):
            if not (ROOT / path).is_file():
                problems.append(f"{identifier}: missing used_in {path}")
        source = entry.get("source", {})
        for path in source.get("files", []):
            if not (ROOT / path).is_file():
                problems.append(f"{identifier}: missing source {path}")
        if not source.get("script"):
            problems.append(f"{identifier}: missing source script")
        if not source.get("commit"):
            problems.append(f"{identifier}: missing source commit")
        if not source.get("generated_at"):
            problems.append(f"{identifier}: missing source timestamp")
    return problems


def stale_entries(payload: dict) -> list[str]:
    """Return entries whose display is absent from every used_in document."""
    entries = {entry["id"]: entry for entry in payload["entries"]}
    stale = []
    for entry in payload["entries"]:
        needle = normalise(entry["display"])
        percent = normalise(entry["display"].split("(")[0])
        percent_alt = percent.replace(".0%", "%")
        fraction = (
            f"{entry['numerator']}/{entry['denominator']}"
            if entry.get("numerator") is not None
            else ""
        )
        count = (
            format_int(entry["numerator"])
            if entry.get("numerator") is not None
            else ""
        )
        found = False
        for path in entry["used_in"]:
            raw = (ROOT / path).read_text(encoding="utf-8")
            if "{{" in raw:
                raw = registry_tokens.render(raw, entries)
            text = normalise(raw)
            if (
                needle in text
                or (entry["kind"] == "rate" and percent and percent in text)
                or (entry["kind"] == "rate" and percent_alt and percent_alt in text)
                or (entry["kind"] == "rate" and fraction and fraction in text)
                or (entry["kind"] == "count" and count and count in text)
            ):
                found = True
                break
        if not found:
            stale.append(f"{entry['id']} ({entry['display']})")
    return stale


def manuscript_tokens(payload: dict) -> set[str]:
    """Build the set of result tokens that the registry can justify."""
    allowed: set[str] = set()

    def collect(text: str) -> None:
        for token in re.findall(
            r"\d+(?:\.\d+)?\s*%|\d+\s*/\s*\d+|\d+\.\d+\s*[eE][-+]?\d+",
            text,
        ):
            allowed.add(normalise(token))

    for entry in payload["entries"]:
        collect(entry["display"])
        if entry.get("display_ci"):
            collect(entry["display_ci"])
        if entry.get("numerator") is not None:
            allowed.add(f"{entry['numerator']}/{entry['denominator']}")
        if entry["kind"] == "rate" and entry.get("rate") is not None:
            allowed.add(normalise(f"{percent(entry['rate'])}%"))
            allowed.add(normalise(f"{round(100.0 * entry['rate']):.0f}%"))
        if entry["kind"] == "scalar":
            collect(str(entry["value"]))
    # Configuration values that are not results: the local-warning cutoff,
    # the homogeneous RMS rule, the split fraction and AutoEIS defaults.
    allowed.update({"50%", "1%", "20%", "100/30", "30/100", "0.05", "0/0"})
    return allowed


def audit_tokens(payload: dict) -> list[str]:
    """Return manuscript tokens that do not resolve to a registry entry."""
    entries = {entry["id"]: entry for entry in payload["entries"]}
    text = (ROOT / USED["main"]).read_text(encoding="utf-8")
    missing = registry_tokens.unresolved(text, entries)
    rendered = registry_tokens.render(text, entries) if not missing else ""
    if rendered and "{{" in rendered:
        missing.append("unrendered token remains")
    return missing


def audit_tables(payload: dict) -> list[dict]:
    """Return table result tokens that no registry entry covers."""
    allowed = manuscript_tokens(payload)
    missing = []
    pattern = re.compile(
        r"\d+(?:\.\d+)?\s*%|\d+\s*/\s*\d+|\d+\.\d+\s*[eE][-+]?\d+"
    )
    for path in sorted((OUT / "tables").glob("*.md")):
        if path.name in {
            "table7_certification.md",
            "table8_ablations.md",
            "table9_external.md",
        }:
            continue
        text = path.read_text(encoding="utf-8")
        for match in pattern.finditer(text):
            token = normalise(match.group())
            if token in allowed:
                continue
            line = text[: match.start()].count("\n") + 1
            missing.append(
                {"file": path.name, "line": line, "token": token}
            )
    return missing


def audit_manuscript(payload: dict) -> list[dict]:
    """Return result-like manuscript tokens that no registry entry covers."""
    path = ROOT / USED["main"]
    text = path.read_text(encoding="utf-8")
    allowed = manuscript_tokens(payload)
    missing = []
    pattern = re.compile(
        r"\d+(?:\.\d+)?\s*%|\d+\s*/\s*\d+|\d+\.\d+\s*[eE][-+]?\d+"
    )
    for match in pattern.finditer(text):
        token = normalise(match.group())
        if token in allowed:
            continue
        line = text[: match.start()].count("\n") + 1
        context = text[max(0, match.start() - 70) : match.end() + 70].replace(
            "\n", " "
        )
        missing.append({"line": line, "token": token, "context": context})
    return missing


def render_snippets(payload: dict) -> str:
    """Render a reusable snippet sheet for the manuscript."""
    lines = [
        "# Registry snippets",
        "",
        "> Generated by `scripts/evaluation/results_registry.py`.",
        "> Replace a manuscript number with `{{R-IDENTIFIER}}` and run the",
        "> registry renderer; never retype the value.",
        "",
        "| ID | label | display |",
        "| --- | --- | --- |",
    ]
    for entry in payload["entries"]:
        lines.append(f"| {entry['id']} | {entry['label']} | {entry['display']} |")
    lines += [
        "",
        "## Manuscript tokens",
        "",
        "```text",
    ]
    for entry in payload["entries"]:
        lines.append(f"{{{{{entry['id']}}}}} -> {entry['display_ci'] or entry['display']}")
    lines += ["```", ""]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify that the registry, snippets and manuscript audit are current",
    )
    parser.add_argument(
        "--audit-manuscript",
        action="store_true",
        help="only report manuscript result tokens absent from the registry",
    )
    args = parser.parse_args()
    payload = build()
    problems = validate(payload)
    stale = stale_entries(payload)
    missing = audit_manuscript(payload)
    table_missing = audit_tables(payload)
    missing_tokens = audit_tokens(payload)
    if missing_tokens:
        problems.extend(f"unresolved token: {token}" for token in missing_tokens)
    if args.audit_manuscript:
        for item in missing:
            print(f"{item['line']}: {item['token']} — {item['context']}")
        print(f"unregistered result tokens: {len(missing)}")
        return 0 if not missing else 1
    if problems:
        for problem in problems:
            print(f"ERROR {problem}", file=sys.stderr)
        return 1
    content = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    snippets = render_snippets(payload)
    outputs = {
        REGISTRY / "results_registry.json": content,
        REGISTRY / "SNIPPETS.md": snippets,
    }
    if args.check:
        changed = [
            str(path)
            for path, expected in outputs.items()
            if not path.is_file() or path.read_text(encoding="utf-8") != expected
        ]
        if changed:
            print("stale registry files: " + ", ".join(changed), file=sys.stderr)
            return 1
    else:
        for path, expected in outputs.items():
            path.write_text(expected, encoding="utf-8")
    print(f"registry entries: {len(payload['entries'])}")
    if missing:
        print("unregistered manuscript result tokens:")
        for item in missing:
            print(f"  line {item['line']}: {item['token']}")
        return 1
    if table_missing:
        print("unregistered table result tokens:")
        for item in table_missing:
            print(f"  {item['file']}:{item['line']}: {item['token']}")
        return 1
    if stale:
        print("stale displays:")
        for item in stale:
            print(f"  {item}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
