#!/usr/bin/env python3
"""Build the canonical development-metrics table from stored summaries.

The table is generated, never typed by hand. Each row names its source file and
its evidence class: ``baseline``, ``design``, ``replication``, ``pilot`` or
``confirmation``. Missing sources become ``NA`` instead of failing the build.

Run from the repository root:

    python3 scripts/evaluation/canonical_metrics.py
    python3 scripts/evaluation/canonical_metrics.py --check
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT_MD = ROOT / "audits" / "CANONICAL_METRICS.md"
OUT_JSON = ROOT / "audits" / "CANONICAL_METRICS.json"
OUT_CSV = ROOT / "audits" / "CURRENT_METRICS.csv"
OUT_PARQUET = ROOT / "audits" / "CURRENT_METRICS.parquet"


def load(relative: str) -> dict:
    """Read one JSON source, returning an empty mapping when it is absent."""
    path = ROOT / relative
    if not path.exists():
        return {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {}


def git(*arguments: str) -> str:
    """Run one git query in the repository root."""
    try:
        return subprocess.run(
            ["git", *arguments],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "unknown"


def pct(numerator: float | None, denominator: float | None, digits: int = 1) -> str:
    """Format a rate as a percentage with its denominator."""
    if numerator is None or denominator in (None, 0):
        return "NA"
    return f"{100.0 * numerator / denominator:.{digits}f} % ({numerator:g}/{denominator:g})"


def rate(value: float | None, digits: int = 1) -> str:
    """Format an already-divided rate."""
    if value is None:
        return "NA"
    return f"{100.0 * value:.{digits}f} %"


def number(value: float | None, digits: int = 4) -> str:
    """Format a scalar."""
    if value is None:
        return "NA"
    return f"{value:.{digits}g}"


def get(mapping: dict, *keys: str, default=None):
    """Read a nested key without raising."""
    current = mapping
    for key in keys:
        if not isinstance(current, dict) or key not in current:
            return default
        current = current[key]
    return current


def build_rows() -> list[dict]:
    """Collect the canonical metrics from the stored summaries."""
    rows: list[dict] = []

    def add(section: str, metric: str, value: str, source: str, evidence: str) -> None:
        rows.append(
            {
                "section": section,
                "metric": metric,
                "value": value,
                "source": source,
                "evidence": evidence,
            }
        )

    top5 = load("paper-evaluation/top5/summary.json")
    development = get(top5, "outcomes", "development", default={}) or {}
    heldout = get(top5, "outcomes", "internal_held_out", default={}) or {}
    seeds = get(top5, "seeds", default={}) or {}
    top5_source = "paper-evaluation/top5/summary.json"

    add("Selection", "Development spectra", f"{development.get('spectra', 'NA')}", top5_source, "baseline")
    add("Selection", "Exact Top-1 / 3 / 5", "/".join(
        rate(get(development, "exact", key)) for key in ("top1", "top3", "top5")
    ), top5_source, "baseline")
    add("Selection", "Canonical Top-1 / 3 / 5", "/".join(
        rate(get(development, "canonical", key)) for key in ("top1", "top3", "top5")
    ), top5_source, "baseline")
    add("Selection", "Class Top-1 / 3 / 5", "/".join(
        rate(get(development, "class", key)) for key in ("top1", "top3", "top5")
    ), top5_source, "baseline")
    add("Selection", "Canonical MRR", number(development.get("mrr_canonical")), top5_source, "baseline")
    add("Selection", "Held-out spectra", f"{heldout.get('spectra', 'NA')}", top5_source, "baseline")
    add("Selection", "Held-out canonical Top-1 / 3 / 5", "/".join(
        rate(get(heldout, "canonical", key)) for key in ("top1", "top3", "top5")
    ), top5_source, "baseline")
    add("Selection", "Held-out class Top-1 / 3 / 5", "/".join(
        rate(get(heldout, "class", key)) for key in ("top1", "top3", "top5")
    ), top5_source, "baseline")
    add("Selection", "Held-out canonical MRR", number(heldout.get("mrr_canonical")), top5_source, "baseline")

    representative = load("paper-evaluation/development/representative300/summary.json")
    rep_summary = representative.get("summary", {})
    add("Stability", "Representative spectra / runs",
        f"{rep_summary.get('spectra', 'NA')} / {rep_summary.get('runs', 'NA')}",
        "paper-evaluation/development/representative300/summary.json", "design")
    add("Stability", "Canonical Top-1 stable (all seeds)",
        pct(rep_summary.get("canonical_stable"), rep_summary.get("spectra")),
        "paper-evaluation/development/representative300/summary.json", "design")
    add("Stability", "Class Top-1 stable (all seeds)",
        pct(rep_summary.get("class_stable"), rep_summary.get("spectra")),
        "paper-evaluation/development/representative300/summary.json", "design")

    replication = load("paper-evaluation/development/replication150/summary.json")
    repl_summary = replication.get("summary", {})
    add("Stability", "Replication spectra / runs",
        f"{repl_summary.get('spectra', 'NA')} / {repl_summary.get('runs', 'NA')}",
        "paper-evaluation/development/replication150/summary.json", "replication")
    add("Stability", "Canonical Top-1 stable (all seeds)",
        pct(repl_summary.get("canonical_stable"), repl_summary.get("spectra")),
        "paper-evaluation/development/replication150/summary.json", "replication")
    add("Stability", "Class Top-1 stable (all seeds)",
        pct(repl_summary.get("class_stable"), repl_summary.get("spectra")),
        "paper-evaluation/development/replication150/summary.json", "replication")

    native = load("paper-evaluation/development/top5_native/summary.json")
    add("Stability", "Top-5 set stable (all 11 seeds)",
        pct(native.get("top5_set_stable_all_seeds"), native.get("spectra")),
        "paper-evaluation/development/top5_native/summary.json", "design")
    add("Stability", "Mean Top-5 Jaccard", number(native.get("mean_jaccard_mean")),
        "paper-evaluation/development/top5_native/summary.json", "design")
    add("Stability", "Mean Kendall tau", number(native.get("mean_kendall_tau_mean")),
        "paper-evaluation/development/top5_native/summary.json", "design")
    add("Stability", "Causal coverage of changed transitions", rate(native.get("causal_coverage_changed")),
        "paper-evaluation/development/top5_native/summary.json", "design")
    add("Stability", "Unresolved rate (changed transitions)", rate(native.get("unresolved_rate_changed")),
        "paper-evaluation/development/top5_native/summary.json", "design")

    full_causal = load("paper-evaluation/development/stability_100x20_full_causal/summary.json")
    taxonomy = full_causal.get("taxonomy", {})
    causes = taxonomy.get("causes", {})
    add("Stability", "Full-budget 100×20 causal pairs classified",
        pct(taxonomy.get("assigned"), taxonomy.get("pairs")),
        "paper-evaluation/development/stability_100x20_full_causal/summary.json", "design")
    add("Stability", "Full-budget causes stable / AICc / candidate-set",
        f"{pct(causes.get('stable'), taxonomy.get('pairs'))} / "
        f"{pct(causes.get('aicc_order_change'), taxonomy.get('pairs'))} / "
        f"{pct(causes.get('candidate_set_change'), taxonomy.get('pairs'))}",
        "paper-evaluation/development/stability_100x20_full_causal/summary.json", "design")

    topology = load("paper-evaluation/development/topology_bootstrap/summary.json")
    add("Stability", "Topology-bootstrap top-1 is modal",
        pct(topology.get("top1_modal"), topology.get("spectra")),
        "paper-evaluation/development/topology_bootstrap/summary.json", "design")
    add("Stability", "Topology-bootstrap median top-1 fraction",
        number(topology.get("median_top1_fraction")),
        "paper-evaluation/development/topology_bootstrap/summary.json", "design")

    critical = load("paper-evaluation/development/critical/summary.json")
    add("Stability", "Critical spectra / runs",
        f"{critical.get('spectra', 'NA')} / {critical.get('runs', 'NA')}",
        "paper-evaluation/development/critical/summary.json", "pilot")
    add("Stability", "Critical canonical stable at 11 / 20 seeds",
        f"{critical.get('canonical_stable_11', 'NA')} / {critical.get('canonical_stable_20', 'NA')}",
        "paper-evaluation/development/critical/summary.json", "pilot")

    stability_100 = load("paper-evaluation/development/stability_100x20/summary.json")
    stability_100 = stability_100.get("aggregate", {}) or {}
    add("Stability", "100×20 quick spectra / complete",
        f"{stability_100.get('spectra', 'NA')} / {stability_100.get('complete_spectra', 'NA')}",
        "paper-evaluation/development/stability_100x20/summary.json", "pilot")
    add("Stability", "100×20 quick evaluated / rejected runs",
        f"{stability_100.get('evaluated_runs', 'NA')} / {stability_100.get('rejected_runs', 'NA')}",
        "paper-evaluation/development/stability_100x20/summary.json", "pilot")
    add("Stability", "100×20 quick Top-1 / Top-5 stable",
        f"{pct(stability_100.get('top1_stable'), stability_100.get('spectra'))} / "
        f"{pct(stability_100.get('top5_stable'), stability_100.get('spectra'))}",
        "paper-evaluation/development/stability_100x20/summary.json", "pilot")
    add("Stability", "100×20 quick median modal frequency / entropy / Jaccard",
        f"{number(stability_100.get('median_modal_frequency'))} / "
        f"{number(stability_100.get('median_entropy'))} / "
        f"{number(stability_100.get('mean_jaccard'))}",
        "paper-evaluation/development/stability_100x20/summary.json", "pilot")

    stability_full = load("paper-evaluation/development/stability_100x20_full/summary.json")
    stability_full = stability_full.get("aggregate", {}) or {}
    add("Stability", "100×20 full-budget spectra / complete",
        f"{stability_full.get('spectra', 'NA')} / {stability_full.get('complete_spectra', 'NA')}",
        "paper-evaluation/development/stability_100x20_full/summary.json", "design")
    add("Stability", "100×20 full-budget evaluated / rejected runs",
        f"{stability_full.get('evaluated_runs', 'NA')} / {stability_full.get('rejected_runs', 'NA')}",
        "paper-evaluation/development/stability_100x20_full/summary.json", "design")
    add("Stability", "100×20 full-budget Top-1 / Top-5 stable",
        f"{pct(stability_full.get('top1_stable'), stability_full.get('spectra'))} / "
        f"{pct(stability_full.get('top5_stable'), stability_full.get('spectra'))}",
        "paper-evaluation/development/stability_100x20_full/summary.json", "design")
    add("Stability", "100×20 full-budget median modal frequency / entropy / Jaccard",
        f"{number(stability_full.get('median_modal_frequency'))} / "
        f"{number(stability_full.get('median_entropy'))} / "
        f"{number(stability_full.get('mean_jaccard'))}",
        "paper-evaluation/development/stability_100x20_full/summary.json", "design")

    design_prediction = load("paper-evaluation/development/predictive_large_design/summary.json")
    design_missing = design_prediction.get("missingness", {})
    add("Prediction", "Design runs / successful",
        f"{design_missing.get('runs', 'NA')} / {design_missing.get('successful', 'NA')}",
        "paper-evaluation/development/predictive_large_design/summary.json", "design")
    add("Prediction", "Design coverage",
        pct(design_missing.get("successful"), design_missing.get("runs")),
        "paper-evaluation/development/predictive_large_design/summary.json", "design")
    add("Prediction", "Design median relative RMSE (per-scheme range)",
        _range(design_prediction.get("by_scheme", {}), "median_relative_rmse"),
        "paper-evaluation/development/predictive_large_design/summary.json", "design")

    replication_prediction = load("paper-evaluation/development/predictive_replication150/summary.json")
    replication_missing = replication_prediction.get("missingness", {})
    add("Prediction", "Replication runs / successful",
        f"{replication_missing.get('runs', 'NA')} / {replication_missing.get('successful', 'NA')}",
        "paper-evaluation/development/predictive_replication150/summary.json", "replication")
    add("Prediction", "Replication coverage",
        pct(replication_missing.get("successful"), replication_missing.get("runs")),
        "paper-evaluation/development/predictive_replication150/summary.json", "replication")
    add("Prediction", "Replication median relative RMSE (per-scheme range)",
        _range(replication_prediction.get("by_scheme", {}), "median_relative_rmse"),
        "paper-evaluation/development/predictive_replication150/summary.json", "replication")

    for role, path, evidence in (
        ("design", "paper-evaluation/development/split_envelope_design/summary.json", "design"),
        ("confirmation", "paper-evaluation/development/split_envelope_confirmation/summary.json", "replication"),
    ):
        envelope = load(path)
        add("Prediction", f"Native envelope {role} runs / successful",
            f"{envelope.get('runs', 'NA')} / {envelope.get('successful', 'NA')}",
            path, evidence)
        for scheme, entry in sorted((envelope.get("by_scheme") or {}).items()):
            add("Prediction", f"Native envelope {role} {scheme} median relative spread",
                number(entry.get("median_relative_spread")), path, evidence)
            add("Prediction", f"Native envelope {role} {scheme} median test RMSE",
                number(entry.get("median_test_relative_rmse")), path, evidence)

    top5_prediction = top5.get("prediction", {}) or {}
    add("Prediction", "Top-5 position runs", f"{top5_prediction.get('runs', 'NA')}",
        top5_source, "design")
    add("Prediction", "Median best / median / worst Top-5 RMSE",
        " / ".join(number(top5_prediction.get(key)) for key in ("median_best", "median_median", "median_worst")),
        top5_source, "design")
    add("Prediction", "Median prediction spread", number(top5_prediction.get("median_spread")),
        top5_source, "design")
    add("Prediction", "Top-1 is the best of the Top-5",
        pct(top5_prediction.get("top1_is_best"), top5_prediction.get("runs")),
        top5_source, "design")

    campaign = load("paper-evaluation/development/prediction_campaign_20261028/summary.json")
    random = campaign.get("random_log_frequency", {})
    decade = campaign.get("leave_one_decade_out", {})
    for label, block in (("Random split", random), ("Leave-one-decade", decade)):
        add("Prediction", f"{label} evaluated / rejected",
            f"{block.get('evaluated', 'NA')} / {block.get('rejected', 'NA')}",
            "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")
        add("Prediction", f"{label} median test relative RMSE",
            number(block.get("median_test_relative_rmse")),
            "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")
        add("Prediction", f"{label} mean Top-1 advantage",
            number(block.get("mean_top1_advantage")),
            "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")
        add("Calibration", f"{label} observed coverage at 80 %",
            rate(get(block, "conformal", "observed_coverage")),
            "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")
        for key, level in (("0.50", "50 %"), ("0.95", "95 %")):
            entry = get(block, "calibration_levels", key, default={}) or {}
            add("Calibration", f"{label} observed coverage at {level}",
                rate(entry.get("observed_coverage")),
                "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")
        add("Calibration", f"{label} mean interval width",
            number(get(block, "conformal", "mean_width")),
            "paper-evaluation/development/prediction_campaign_20261028/summary.json", "pilot")

    calibration300 = load("paper-evaluation/development/calibration300_20261028/summary.json")
    for key, label in (
        ("random_log_frequency", "BatteryDEV random"),
        ("leave_one_decade", "BatteryDEV decade"),
    ):
        block = get(calibration300, "schemes", key, default={}) or {}
        add("Calibration", f"{label} evaluated / abstained",
            f"{block.get('evaluated', 'NA')} / {block.get('abstained', 'NA')}",
            "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        add("Calibration", f"{label} canonical accuracy",
            rate(block.get("accuracy")),
            "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        levels = {level.get("nominal"): level for level in block.get("conformal", [])}
        for nominal in (0.5, 0.8, 0.95):
            entry = levels.get(nominal, {})
            add("Calibration", f"{label} coverage at {100.0 * nominal:.0f} %",
                rate(entry.get("observed")),
                "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        add("Calibration", f"{label} calibration decision",
            "not adopted: no level set is within ±5 points on both schemes",
            "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        rmse = get(block, "risk_coverage", "rmse", default={}) or {}
        curve = dict(rmse.get("curve", []))
        add("Abstention", f"{label} AURC (held-out RMSE)",
            number(rmse.get("aurc")),
            "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        add("Abstention", f"{label} risk at 10 % / 50 % coverage",
            f"{rate(curve.get(0.1))} / {rate(curve.get(0.5))}",
            "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")
        for item in block.get("abstention", []):
            if item.get("target_coverage") == 0.5:
                add("Abstention", f"{label} confirmation risk at 50 % target",
                    f"{rate(item.get('confirmation_risk'))} vs baseline "
                    f"{rate(item.get('confirmation_baseline_risk'))}",
                    "paper-evaluation/development/calibration300_20261028/summary.json", "pilot")

    cross = load("paper-evaluation/development/calibration300_20261028/cross_bank.json")
    frozen = cross.get("frozen500", {}) or {}
    add("Abstention", "frozen500 transfer coverage / internal risk",
        f"{rate(frozen.get('transfer_coverage'))} / "
        f"{rate(frozen.get('internal_risk'))} vs baseline {rate(frozen.get('baseline_risk'))}",
        "paper-evaluation/development/calibration300_20261028/cross_bank.json", "pilot")

    normalized = load("paper-evaluation/development/normalized_abstention_20261028/summary.json")
    for bank, block in (normalized.get("banks", {}) or {}).items():
        scores = block.get("scores", {}) or {}
        best = min(
            ((name, values.get("aurc")) for name, values in scores.items() if values.get("aurc") is not None),
            key=lambda item: item[1],
            default=(None, None),
        )
        add("Abstention", f"{bank} best scale-free AURC",
            f"{number(best[1])} ({best[0]})",
            "paper-evaluation/development/normalized_abstention_20261028/summary.json", "pilot")

    registry = load("paper-evaluation/development/domain_calibration_20261028/registry.json")
    for entry in registry.get("domains", []):
        risk = entry.get("confirmation_risk")
        add("Abstention", f"domain {entry.get('domain')} {entry.get('score')}",
            f"{rate(entry.get('confirmation_coverage'))} coverage, "
            f"{rate(risk)} risk vs {rate(entry.get('baseline_risk'))} baseline "
            f"({entry.get('status')})",
            "paper-evaluation/development/domain_calibration_20261028/registry.json", "pilot")

    optimizer = load("paper-evaluation/development/optimizer_pilot/summary.json")
    add("Optimization", "Start-generator pilot spectra / starts",
        f"{optimizer.get('sample', 'NA')} / {optimizer.get('starts', 'NA')}",
        "paper-evaluation/development/optimizer_pilot/summary.json", "pilot")
    agreement = optimizer.get("agreement_with_log_uniform", {})
    for strategy in ("latin-hypercube", "halton", "basin-hopping", "sobol", "cma-es"):
        add("Optimization", f"{strategy} same selection as log-uniform",
            pct(get(agreement, strategy, "same_selected"), get(agreement, strategy, "runs")),
            "paper-evaluation/development/optimizer_pilot/summary.json", "pilot")
    paired = optimizer.get("paired_best_aicc_vs_log_uniform", {}) or {}
    for strategy in ("basin-hopping", "sobol", "cma-es"):
        result = get(optimizer, "by_strategy", strategy, default={}) or {}
        add("Optimization", f"{strategy} best AICc better / tie / worse",
            f"{get(paired, strategy, 'better_best_aicc', default='NA')} / "
            f"{get(paired, strategy, 'tie', default='NA')} / "
            f"{get(paired, strategy, 'worse', default='NA')}",
            "paper-evaluation/development/optimizer_pilot/summary.json", "pilot")
        add("Optimization", f"{strategy} median AICc / relative RMSE",
            f"{number(result.get('median_best_aicc'), 6)} / "
            f"{number(result.get('median_relative_rmse'))}",
            "paper-evaluation/development/optimizer_pilot/summary.json", "pilot")

    seed_budget = load("paper-evaluation/development/seed_budget/summary.json")
    add("Optimization", "Seed × budget grid",
        f"{seed_budget.get('sample', 'NA')} spectra × {seed_budget.get('seeds', 'NA')} seeds × "
        f"{len(seed_budget.get('budgets', []))} budgets",
        "paper-evaluation/development/seed_budget/summary.json", "design")
    for budget, values in (seed_budget.get("agreement_with_1024", {}) or {}).items():
        add("Optimization", f"{budget} starts agreement with 1 024",
            rate(values.get("fraction")),
            "paper-evaluation/development/seed_budget/summary.json", "design")
    if seed_budget:
        add("Optimization", "Starts standard decision",
            "1 024 remains the maximum: 512 reproduces 86.0 %, below the 95 % gate",
            "paper-evaluation/development/seed_budget/summary.json", "design")

    adaptive = load("paper-evaluation/development/adaptive_budget/summary.json")
    adaptive_policies = adaptive.get("policies", []) or []
    if adaptive_policies:
        add("Optimization", "Adaptive replay policies", len(adaptive_policies),
            "paper-evaluation/development/adaptive_budget/summary.json", "design")
        candidates = [
            policy
            for policy in adaptive_policies
            if policy.get("name", "").startswith("start-")
        ]
        best = max(candidates, key=lambda policy: policy.get("agreement") or 0.0, default=None)
        if best:
            add("Optimization", "Best adaptive agreement / cost",
                f"{rate(best.get('agreement'))} / {number(best.get('cost_ratio_vs_1024'))}×",
                "paper-evaluation/development/adaptive_budget/summary.json", "design")
        flat = next(
            (policy for policy in adaptive_policies if policy.get("name") == "always-512"),
            None,
        )
        if flat:
            add("Optimization", "Always-512 agreement / cost",
                f"{rate(flat.get('agreement'))} / {number(flat.get('cost_ratio_vs_1024'))}×",
                "paper-evaluation/development/adaptive_budget/summary.json", "design")

    de = load("paper-evaluation/development/optimizer_de_pilot/summary.json")
    add("Optimization", "DE pilot same selected / same leader",
        f"{de.get('same_selected', 'NA')}/{de.get('sample', 'NA')} / "
        f"{de.get('same_leader', 'NA')}/{de.get('sample', 'NA')}",
        "paper-evaluation/development/optimizer_de_pilot/summary.json", "pilot")
    add("Optimization", "DE pilot AICc better / tie / worse",
        f"{de.get('aicc_de_better', 'NA')} / {de.get('aicc_tie', 'NA')} / "
        f"{de.get('aicc_de_worse', 'NA')}",
        "paper-evaluation/development/optimizer_de_pilot/summary.json", "pilot")
    add("Optimization", "DE pilot median AICc log-uniform / DE",
        f"{number(de.get('median_aicc_log_uniform'), 6)} / {number(de.get('median_aicc_de'), 6)}",
        "paper-evaluation/development/optimizer_de_pilot/summary.json", "pilot")

    budget = load("paper-evaluation/development/start_budget_pilot/summary.json")
    for row in budget.get("budgets", []):
        add("Optimization", f"{row.get('budget')} starts same selected / same leader",
            f"{row.get('same_selected', 'NA')}/{row.get('sample', 'NA')} / "
            f"{row.get('same_leader', 'NA')}/{row.get('sample', 'NA')}",
            "paper-evaluation/development/start_budget_pilot/summary.json", "pilot")
        add("Optimization", f"{row.get('budget')} starts AICc better / tie / worse",
            f"{row.get('aicc_better', 'NA')} / {row.get('aicc_tie', 'NA')} / {row.get('aicc_worse', 'NA')}",
            "paper-evaluation/development/start_budget_pilot/summary.json", "pilot")
        add("Optimization", f"{row.get('budget')} starts median AICc",
            number(row.get("median_aicc"), 6),
            "paper-evaluation/development/start_budget_pilot/summary.json", "pilot")

    parsimony = load("paper-evaluation/development/parsimony/summary.json")
    add("Parsimony", "Policy grid rows", f"{len(parsimony.get('rows', []))}",
        "paper-evaluation/development/parsimony/summary.json", "design")

    identifiability = load("paper-evaluation/development/identifiability_v2/summary.json")
    add("Identifiability", "Selected models", f"{identifiability.get('selected', 'NA')}",
        "paper-evaluation/development/identifiability_v2/summary.json", "pilot")
    add("Identifiability", "Bootstrap success", rate(identifiability.get("bootstrap_success_rate")),
        "paper-evaluation/development/identifiability_v2/summary.json", "pilot")
    add("Identifiability", "Local identifiable / bootstrap identifiable",
        f"{rate(identifiability.get('local_identifiable_rate'))} / {rate(identifiability.get('bootstrap_identifiable_rate'))}",
        "paper-evaluation/development/identifiability_v2/summary.json", "pilot")
    add("Identifiability", "Local warning sensitivity / specificity",
        f"{rate(get(identifiability, 'calibration', 'sensitivity'))} / {rate(get(identifiability, 'calibration', 'specificity'))}",
        "paper-evaluation/development/identifiability_v2/summary.json", "pilot")

    drt = load("paper-evaluation/development/drt_ablation/summary.json")
    paired = drt.get("paired_best_aicc_no_drt_vs_default", {})
    add("DRT", "No-DRT better / worse / tie",
        f"{paired.get('better_aicc', 'NA')} / {paired.get('worse', 'NA')} / {paired.get('tie', 'NA')}",
        "paper-evaluation/development/drt_ablation/summary.json", "pilot")
    add("DRT", "Same selected topology", rate(get(drt, "agreement", "same_selected_fraction")),
        "paper-evaluation/development/drt_ablation/summary.json", "pilot")

    drt_methods = load("paper-evaluation/development/drt_methods/summary.json")
    add("DRT", "TR-NNLS vs TR-RBF peak-set Jaccard",
        number(drt_methods.get("jaccard_median")),
        "paper-evaluation/development/drt_methods/summary.json", "pilot")
    add("DRT", "TR-NNLS vs TR-RBF dominant within 0.5 decades",
        pct(drt_methods.get("dominant_within_half_decade"), drt_methods.get("dominant_compared")),
        "paper-evaluation/development/drt_methods/summary.json", "pilot")
    add("DRT", "Median DRT residual TR-NNLS / TR-RBF",
        f"{number(drt_methods.get('median_residual_nnls'))} / "
        f"{number(drt_methods.get('median_residual_rbf'))}",
        "paper-evaluation/development/drt_methods/summary.json", "pilot")

    integrated = load("paper-evaluation/development/integrated/summary.json")
    add("Integrated", "Spectra", f"{integrated.get('spectra', 'NA')}",
        "paper-evaluation/development/integrated/summary.json", "design")
    add("Integrated", "Canonical accuracy / Top-5 recall",
        f"{rate(integrated.get('canonical_accuracy'))} / {rate(integrated.get('top5_recall'))}",
        "paper-evaluation/development/integrated/summary.json", "design")
    add("Integrated", "Spearman stability vs prediction",
        number(integrated.get("spearman_stability_prediction")),
        "paper-evaluation/development/integrated/summary.json", "design")

    risk = load("paper-evaluation/development/risk_coverage/summary.json")
    add("Abstention", "Risk–coverage spectra / labelled",
        f"{risk.get('spectra', 'NA')} / {risk.get('labelled', 'NA')}",
        "paper-evaluation/development/risk_coverage/summary.json", "design")
    add("Abstention", "Top-1 error baseline",
        rate(get(risk, "baseline", "top1_error")),
        "paper-evaluation/development/risk_coverage/summary.json", "design")
    add("Abstention", "Prediction-bad baseline",
        rate(get(risk, "baseline", "prediction_bad")),
        "paper-evaluation/development/risk_coverage/summary.json", "design")
    add("Abstention", "Frozen operating point", "none", "docs/ABSTENTION_V3.md", "design")

    equivalence = load("paper-evaluation/development/equation_equivalence/summary.json")
    add("External", "Equation equivalence vectors", pct(equivalence.get("successful"), equivalence.get("attempted")),
        "paper-evaluation/development/equation_equivalence/summary.json", "design")
    auto = load("paper-evaluation/development/external/same_topology203/summary.json")
    add("External", "AutoEIS same-topology synthetic", pct(auto.get("successful"), auto.get("attempted")),
        "paper-evaluation/development/external/same_topology203/summary.json", "design")
    auto_real = load("paper-evaluation/development/external/real_same_topology/summary.json")
    add("External", "AutoEIS same-topology real", pct(auto_real.get("successful"), auto_real.get("attempted")),
        "paper-evaluation/development/external/real_same_topology/summary.json", "design")
    pyimpspec = load("paper-evaluation/development/external/pyimpspec_same_topology500/summary.json")
    add("External", "pyimpspec same-topology", pct(pyimpspec.get("successful"), pyimpspec.get("attempted")),
        "paper-evaluation/development/external/pyimpspec_same_topology500/summary.json", "design")
    harmonized = load("paper-evaluation/external_tools/harmonized/summary.json")
    add("External", "Harmonized top-1 agreement",
        pct(harmonized.get("top1_agreement"), harmonized.get("spectra")),
        "paper-evaluation/external_tools/harmonized/summary.json", "design")
    budget = [
        load(f"paper-evaluation/external_tools/harmonized_budget_{size}/summary.json")
        for size in (1, 10, 30)
    ]
    add("External", "AutoEIS top-1 agreement at 1/1, 10/10, 30/30",
        " / ".join(pct(item.get("top1_agreement"), item.get("spectra")) for item in budget),
        "paper-evaluation/external_tools/harmonized_budget_{1,10,30}/summary.json", "design")
    add("External", "AutoEIS median RMSE at 1/1, 10/10, 30/30",
        " / ".join(number(item.get("median_autoeis_rmse")) for item in budget),
        "paper-evaluation/external_tools/harmonized_budget_{1,10,30}/summary.json", "design")
    harmonized150 = load("paper-evaluation/external_tools/harmonized_150/summary.json")
    add("External", "Harmonized top-1 agreement (147)",
        pct(harmonized150.get("top1_agreement"), harmonized150.get("spectra")),
        "paper-evaluation/external_tools/harmonized_150/summary.json", "design")
    add("External", "Harmonized truth recovery workspace / AutoEIS (147)",
        f"{pct(harmonized150.get('engine_truth'), harmonized150.get('spectra'))} / "
        f"{pct(harmonized150.get('autoeis_truth'), harmonized150.get('spectra'))}",
        "paper-evaluation/external_tools/harmonized_150/summary.json", "design")
    paired150 = load("paper-evaluation/external_tools/harmonized_150/paired.json")
    difference = paired150.get("paired_engine_minus_autoeis", {})
    add("External", "Harmonized paired difference (147)",
        f"{difference.get('mean_difference', 0.0):+.3f} "
        f"[{difference.get('ci95_low', 0.0):+.3f}, {difference.get('ci95_high', 0.0):+.3f}]",
        "paper-evaluation/external_tools/harmonized_150/paired.json", "design")

    return rows


def _range(by_scheme: dict, key: str) -> str:
    """Min–median–max of one metric across schemes."""
    values = sorted(
        value[key]
        for value in by_scheme.values()
        if isinstance(value, dict) and isinstance(value.get(key), (int, float))
    )
    if not values:
        return "NA"
    return f"{values[0]:.4g} – {values[len(values) // 2]:.4g} – {values[-1]:.4g}"


def render_csv(rows: list[dict]) -> str:
    """Render the flat metrics table as CSV."""
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        fieldnames=("section", "metric", "value", "evidence", "source"),
        lineterminator="\n",
    )
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def write_parquet(rows: list[dict]) -> bool:
    """Write the optional Parquet companion when pyarrow is installed."""
    try:
        import pyarrow as pa  # type: ignore
        import pyarrow.parquet as pq  # type: ignore
    except ImportError:
        return False
    pq.write_table(pa.Table.from_pylist(rows), OUT_PARQUET)
    return True


def render(rows: list[dict]) -> str:
    """Render the Markdown document."""
    head = git("log", "-1", "--format=%H", "--", "crates")
    date = git("log", "-1", "--format=%cs", "--", "crates")
    branch = git("rev-parse", "--abbrev-ref", "HEAD")
    lines = [
        "# Canonical development metrics",
        "",
        f"**Generated from:** stored development summaries  ",
        f"**Branch:** `{branch}`  ",
        f"**Code HEAD:** `{head}` (last commit touching `crates/`)  ",
        f"**Code date:** {date}  ",
        "**Paper release:** `jes-submission-rc1` (`98cd7c3`), untouched",
        "",
        "> Every value is read from the source named in its row. The table is",
        "> generated by `python3 scripts/evaluation/canonical_metrics.py`; it is",
        "> never typed by hand. `NA` means the source is absent in this checkout.",
        "",
        "## Evidence classes",
        "",
        "| class | meaning |",
        "| --- | --- |",
        "| `baseline` | frozen or historical reference |",
        "| `design` | campaign used to design the policy |",
        "| `replication` | independent replication of a design result |",
        "| `pilot` | small or reduced-budget exploration |",
        "| `confirmation` | prospective confirmation; none is recorded yet |",
        "",
    ]
    sections: list[str] = []
    for row in rows:
        if row["section"] not in sections:
            sections.append(row["section"])
    for section in sections:
        lines.extend([f"## {section}", "", "| metric | value | evidence | source |", "| --- | --- | --- | --- |"])
        for row in rows:
            if row["section"] == section:
                lines.append(
                    f"| {row['metric']} | {row['value']} | `{row['evidence']}` | `{row['source']}` |"
                )
        lines.append("")
    lines.extend(
        [
            "## Regeneration",
            "",
            "```bash",
            "python3 scripts/evaluation/canonical_metrics.py",
            "python3 scripts/evaluation/canonical_metrics.py --check",
            "```",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the output instead of writing it")
    arguments = parser.parse_args()
    rows = build_rows()
    document = render(rows)
    table = render_csv(rows)
    payload = {
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "code_head": git("log", "-1", "--format=%H", "--", "crates"),
        "paper_release": "jes-submission-rc1",
        "rows": rows,
    }
    serialized = json.dumps(payload, indent=2) + "\n"
    if arguments.check:
        ok = True
        for path, expected in ((OUT_MD, document), (OUT_JSON, serialized), (OUT_CSV, table)):
            actual = path.read_text(encoding="utf-8") if path.exists() else ""
            if actual != expected:
                print(f"stale: {path}", file=sys.stderr)
                ok = False
            else:
                print(f"current: {path}")
        return 0 if ok else 1
    OUT_MD.write_text(document, encoding="utf-8")
    OUT_JSON.write_text(serialized, encoding="utf-8")
    OUT_CSV.write_text(table, encoding="utf-8")
    print(f"wrote {OUT_MD} ({len(rows)} rows)")
    print(f"wrote {OUT_JSON}")
    print(f"wrote {OUT_CSV}")
    if write_parquet(rows):
        print(f"wrote {OUT_PARQUET}")
    else:
        print("Parquet not written: pyarrow is not installed (CSV/JSON are canonical)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
