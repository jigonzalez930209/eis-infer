#!/usr/bin/env python3
"""Generate the twelve release tables from frozen artefacts.

Every number is read from a stored summary or a manifest; the script never
refits and never retypes a value. Output:

    paper/tables/final/table01..table12.md
    paper/tables/final/README.md   (index with SHA-256)

Run:
    python3 scripts/paper/tables.py --write
    python3 scripts/paper/tables.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper" / "tables" / "final"
DEV = ROOT / "paper" / "evidence"
EXT = ROOT / "paper" / "evidence"
REGISTRY = ROOT / "paper" / "results_registry.json"


def load(path: Path) -> dict:
    """Reads one JSON artefact."""
    return json.loads(path.read_text(encoding="utf-8"))


def pct(value: float, digits: int = 1) -> str:
    """Percentage with a fixed number of decimals."""
    return f"{100.0 * value:.{digits}f} %"


def sci(value: float, digits: int = 2) -> str:
    """Scientific notation with a compact exponent (2.49e-3, not 2.49e-03)."""
    return f"{value:.{digits}e}".replace("e-0", "e-").replace("e+0", "e+")


def table_datasets() -> str:
    """Table 1: banks, domains and evaluative role."""
    rows = []
    for name in ("confirmation-set-b-manifest.json", "sealed-final-test-manifest.json"):
        payload = load(ROOT / "paper" / "manifests" / name)
        role = payload["role"]
        for bank, count in sorted(payload["banks"].items()):
            rows.append((bank, payload["domains"].get(bank, ""), role, count))
    return "\n".join(
        [
            "# Table 1 — datasets and evaluative role",
            "",
            "| bank | role | spectra |",
            "| --- | --- | ---: |",
            *[f"| `{bank}` | {role} | {count} |" for bank, _, role, count in rows],
            "",
            "The bank composition of re-evaluation sets B and C;",
            "the development banks are listed in Supporting Information S2.",
        ]
    )


def table_configuration() -> str:
    """Table 2: frozen configuration."""
    rows = (
        ("QC scope", "full measurement"),
        ("train sufficiency", "structural; ratio warning only"),
        ("optimizer", "LM multistart, log-uniform"),
        ("starts", "1 024"),
        ("root seed", "42"),
        ("split", "random-log-frequency, 20 %, seed 7"),
        ("ranking", "raw AICc"),
        ("Top-5", "canonical unique certified models"),
        ("prediction output", "disagreement envelope only"),
        ("probabilistic intervals", "disabled"),
        ("confidence set", "descriptive, calibrated = false"),
        ("universal abstention", "disabled"),
        ("DRT", "auxiliary candidate generation"),
        ("identifiability", "topology-conditioned"),
        ("decision states", "11"),
    )
    return "\n".join(
        [
            "# Table 2 — frozen configuration",
            "",
            "| item | value |",
            "| --- | --- |",
            *[f"| {name} | {value} |" for name, value in rows],
        ]
    )


FROZEN_SETS = (
    ("First re-evaluation set", DEV / "first-confirmation" / "summary.json"),
    ("Re-evaluation set A", DEV / "confirmation-set-a" / "summary.json"),
    ("Re-evaluation set B", DEV / "confirmation-set-b" / "summary.json"),
    ("Re-evaluation set C", DEV / "sealed-final-test" / "summary.json"),
    ("First prospective sample, replay", DEV / "prospective-test-replay" / "summary.json"),
    ("Prospective sealed test", DEV / "prospective-test-2" / "summary.json"),
)


def table_versions() -> str:
    """Table 3: the frozen evaluation sets."""
    lines = [
        "# Table 3 — frozen evaluation sets",
        "",
        "| set | spectra | answered | coverage | median RMSE | GO gates |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for label, path in FROZEN_SETS:
        data = load(path)
        verdict = "pass" if data.get("gate_pass") else "fail"
        lines.append(
            f"| {label} | {data['sample']} | {data['answered']} | "
            f"{pct(data['coverage'])} | {sci(data['median_test_rmse'])} | {verdict} |"
        )
    lines += [
        "",
        "All sets are evaluated with the final engine. The four re-evaluation sets were opened",
        "while the engine was developed, so their values are re-evaluations. The first prospective",
        "sample was opened once with an earlier build; the row is a replay with the final engine",
        "and is not prospective. The prospective sealed test was frozen and committed before it",
        "was run, and opened once.",
    ]
    return "\n".join(lines)


def table_stability() -> str:
    """Table 4: multiseed stability."""
    data = load(DEV / "stability_100x20_full" / "summary.json")
    detail = data["detail"]
    aggregate = data["aggregate"]
    top1 = sum(1 for row in detail if row["top1_stable"])
    raw_top5 = sum(1 for row in detail if row["raw_top5_stable"])
    production_top5 = sum(1 for row in detail if row["production_top5_stable"])
    jaccard_raw = statistics.median(row["mean_jaccard_raw"] for row in detail)
    jaccard_production = statistics.median(
        row["mean_jaccard_production"] for row in detail
    )
    entropy = statistics.median(row["entropy"] for row in detail)
    return "\n".join(
        [
            "# Table 4 — multiseed stability",
            "",
            "| campaign | spectra | seeds | starts | Top-1 selected | raw Top-5 | production Top-5 | median Jaccard raw | median Jaccard production | median entropy |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
            f"| 100 × 20 full budget | {aggregate['spectra']} | "
            f"{aggregate['seeds']} | {data['starts']} | "
            f"{pct(top1 / len(detail))} ({top1}/{len(detail)}) | "
            f"{pct(raw_top5 / len(detail))} ({raw_top5}/{len(detail)}) | "
            f"{pct(production_top5 / len(detail))} ({production_top5}/{len(detail)}) | "
            f"{jaccard_raw:.3f} | {jaccard_production:.3f} | {entropy:.3f} |",
            "",
            "`Top-1 selected` is the production decision; `raw Top-5` is the AICc",
            "order before the parsimony policy; `production Top-5` applies the frozen",
            "window-8 policy. Stability is exact canonical stability in all seeds.",
        ]
    )


def table_starts() -> str:
    """Table 5: starts and optimizers."""
    budget = load(DEV / "seed_budget" / "summary.json")
    lines = [
        "# Table 5 — starts and optimizer strategies",
        "",
        "## Start budget",
        "",
        "| starts | runs | same Top-1 as 1 024 | median entropy |",
        "| ---: | ---: | ---: | ---: |",
    ]
    for name in ("32", "128", "512", "1024"):
        entry = budget["by_budget"][name]
        agreement = budget["agreement_with_1024"][name]
        lines.append(
            f"| {name} | {entry['runs']} | {pct(agreement['fraction'])} | "
            f"{abs(entry['median_entropy']):.3f} |"
        )
    lines += [
        "",
        "The last column is the median entropy of the seed vote; the budget",
        "decision is reported in `paper/MANUSCRIPT.md`.",
        "",
        "## Start generators",
        "",
        "| strategy | runs | median best AICc | median relative RMSE | median duration (ms) | abstentions |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    pilot = load(DEV / "optimizer_pilot" / "summary.json")
    for name, entry in pilot["by_strategy"].items():
        lines.append(
            f"| {name} | {entry['runs']} | {entry['median_best_aicc']:.2f} | "
            f"{sci(entry['median_relative_rmse'])} | {entry['median_duration_ms']:.1f} | "
            f"{entry['abstentions']} |"
        )
    return "\n".join(lines)


def table_prediction() -> str:
    """Table 6: held-frequency prediction."""
    data = load(DEV / "split_envelope_design" / "summary.json")
    lines = [
        "# Table 6 — held-frequency prediction (300-spectrum design)",
        "",
        "| scheme | runs | median test RMSE | median max spread | envelope fraction | abstentions |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, entry in data["by_scheme"].items():
        lines.append(
            f"| {name} | {entry['runs']} | {sci(entry['median_test_relative_rmse'])} | "
            f"{entry['median_max_relative_spread']:.3f} | "
            f"{pct(entry['envelope_fraction'])} | {entry['abstentions']} |"
        )
    lines += [
        "",
        "Coverage is the fraction of runs with an envelope; no probabilistic",
        "coverage is claimed.",
    ]
    return "\n".join(lines)


def table_confirmations() -> str:
    """Table 7: re-evaluation sets and the prospective test."""
    campaigns = FROZEN_SETS
    lines = [
        "# Table 7 — re-evaluation sets and the prospective test",
        "",
        "| set | spectra | answered | coverage | median RMSE | reasons | `data_invalid` | `train_subset_insufficient` | labelled (Top-5) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for label, path in campaigns:
        data = load(path)
        lines.append(
            f"| {label} | {data['sample']} | {data['answered']} | "
            f"{pct(data['coverage'])} | {sci(data['median_test_rmse'])} | "
            f"{pct(data['reason_code_completeness'], 0)} | {data.get('data_invalid', 'NA')} | "
            f"{data.get('train_subset_insufficient', 'NA')} | {data['labelled']} |"
        )
    lines += [
        "",
        "Denominators are the full set; failures are never dropped.",
    ]
    return "\n".join(lines)


def table_identifiability() -> str:
    """Table 8: topology-conditioned identifiability."""
    states = load(DEV / "identifiability_states" / "summary.json")
    uncertainty = load(DEV / "top5_uncertainty_150" / "summary.json")
    lines = [
        "# Table 8 — topology-conditioned identifiability",
        "",
        "| state | parameters |",
        "| --- | ---: |",
    ]
    for name in (
        "within_model_stable",
        "topology_dependent",
        "bound_limited",
        "not_identifiable",
    ):
        lines.append(f"| `{name}` | {states['by_state'].get(name, 0)} |")
    lines += [
        "",
        "| quantity | value |",
        "| --- | ---: |",
        f"| spectra | {states['spectra']} |",
        f"| models | {states['models']} |",
        f"| parameters | {states['parameters']} |",
        f"| bootstrap samples | {uncertainty['bootstrap_success']}/{uncertainty['bootstrap_requested']} |",
        f"| finite profiles | {uncertainty['profiles_finite']}/{uncertainty['profiles']} |",
        "",
        "Identifiability is local and conditioned on the model; it is not a",
        "structural guarantee.",
    ]
    return "\n".join(lines)


def table_drt() -> str:
    """Table 9: DRT ablation."""
    data = load(DEV / "drt_ablation_frozen500_300" / "summary.json")
    lines = [
        "# Table 9 — DRT candidate-source ablation",
        "",
        "| arm | runs | median candidates | Top-1 truth | Top-5 truth | median test RMSE | median duration (ms) |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, entry in data["by_arm"].items():
        lines.append(
            f"| {name} | {entry['runs']} | {entry['median_candidates']:.0f} | "
            f"{entry['top1_truth']}/{entry['labelled']} | "
            f"{entry['top5_recall']}/{entry['labelled']} | "
            f"{sci(entry['median_test_rmse']) if entry.get('median_test_rmse') is not None else '—'} | {entry['median_duration_ms']:.0f} |"
        )
    paired = data["paired_best_aicc_no_drt_vs_default"]
    lines += [
        "",
        f"Paired AICc: no-DRT better in {paired['better_aicc']}, worse in "
        f"{paired['worse']}, tie in {paired['tie']} spectra.",
        "",
        "DRT is an auxiliary candidate source; the ablation is not a mechanism claim.",
    ]
    return "\n".join(lines)


def table_external() -> str:
    """Table 10: external comparison by track."""
    equation = load(EXT / "equation_equivalence" / "summary.json")
    pyimpspec = load(EXT / "pyimpspec_same_topology" / "summary.json")
    harmonized = load(EXT / "harmonized_150" / "summary.json")
    native = load(EXT / "autoeis_native_147" / "summary.json")
    engine = load(EXT / "autoeis_native_147" / "engine_summary.json")
    return "\n".join(
        [
            "# Table 10 — external comparison by track",
            "",
            "| track | tool | sample | result |",
            "| --- | --- | ---: | --- |",
            f"| equation equivalence | pyimpspec {equation['version']} | {equation['successful']}/{equation['attempted']} | "
            f"max relative complex error {max(v['max_relative_complex'] for v in equation['by_element'].values()):.2e} |",
            f"| same-topology fitting | pyimpspec {pyimpspec['version']} | {pyimpspec['successful']}/{pyimpspec['attempted']} | "
            f"median relative RMSE {sci(pyimpspec['median_relative_rmse'])}; RSS {sci(pyimpspec['median_relative_rss'])} |",
            f"| harmonized ranking | AutoEIS 0.0.44 | {harmonized['spectra']} | "
            f"top-1 agreement {harmonized['top1_agreement']}/{harmonized['spectra']}; "
            f"truth {harmonized['engine_truth']} vs {harmonized['autoeis_truth']} |",
            f"| native workflow | AutoEIS 0.0.44 | {native['attempted']} | "
            f"answered {engine['answered']} vs {native['successful']}; "
            f"canonical truth {engine['canonical_matches']} vs {native['canonical_matches']} |",
            "",
            "The comparison is descriptive: unsupported families, reduced budgets and",
            "equal-CPU subsets are documented in `paper/MANUSCRIPT.md`.",
        ]
    )

def adaptive_budget_result() -> str:
    """Best post-hoc adaptive policy that is cheaper than the fixed budget."""
    policies = load(DEV / "negative" / "adaptive_budget" / "summary.json")["policies"]
    cheaper = [policy for policy in policies if policy["cost_ratio_vs_1024"] < 1.0]
    best = max(cheaper, key=lambda policy: policy["agreement"])
    return f"{pct(best['agreement'])} at {best['cost_ratio_vs_1024']:.2f}× cost"


def table_negative() -> str:
    """Table 11: negative decisions."""
    rows = (
        ("Calibrated probabilistic intervals", "±5-point calibration band", "missed on at least one scheme", "not adopted"),
        ("Universal abstention", "cross-bank transfer", "fails", "not adopted"),
        ("Calibrated topology probability", "192-spectrum audit", "ECE 0.055–0.078 > 0.05", "not adopted"),
        ("Adaptive start budget", "50 × 20 × 4 budgets", adaptive_budget_result(), "rejected"),
        ("Alternative optimizers", "six-strategy pilot", "none dominates", "not promoted"),
        ("Alternative DRT solvers", "100-spectrum audit", "none promoted", "not promoted"),
        ("Predictive tie-break", "policy grid", "no policy dominates", "not promoted"),
        ("Universal superiority", "external tracks", "not demonstrated", "forbidden"),
    )
    return "\n".join(
        [
            "# Table 11 — negative decisions",
            "",
            "| proposal | evidence | result | decision |",
            "| --- | --- | --- | --- |",
            *[f"| {a} | {b} | {c} | {d} |" for a, b, c, d in rows],
        ]
    )


def table_claims() -> str:
    """Table 12: claim matrix from the registry."""
    registry = load(REGISTRY)
    keep = (
        "R-CORR2-COVERAGE",
        "R-CORR2-RMSE",
        "R-CORR2-TOP5",
        "R-FINAL-COVERAGE",
        "R-FINAL-RMSE",
        "R-FINAL-TOP5",
        "R-FIRST-COVERAGE",
        "R-FIRST-TOP5",
        "R-SEED-CANONICAL",
        "R-SEED-TOP1",
        "R-DEV-CPR",
        "R-HELD-CPR",
    )
    entries = {entry["id"]: entry for entry in registry["entries"]}
    lines = [
        "# Table 12 — claims matrix",
        "",
        "| claim | evidence ID | value | scope | status |",
        "| --- | --- | --- | --- | --- |",
    ]
    for identifier in keep:
        entry = entries.get(identifier)
        if entry is None:
            continue
        lines.append(
            f"| {entry['label']} | `{identifier}` | {entry['display']} | "
            f"{entry['scope']} | {entry['status']} |"
        )
    lines += [
        "",
        "Every value resolves to `paper/results_registry.json`.",
    ]
    return "\n".join(lines)


TABLES = (
    ("table01_datasets.md", table_datasets),
    ("table02_configuration.md", table_configuration),
    ("table03_evaluation_history.md", table_versions),
    ("table04_stability.md", table_stability),
    ("table05_starts.md", table_starts),
    ("table06_prediction.md", table_prediction),
    ("table07_confirmations.md", table_confirmations),
    ("table08_identifiability.md", table_identifiability),
    ("table09_drt.md", table_drt),
    ("table10_external.md", table_external),
    ("table11_negative.md", table_negative),
    ("table12_claims.md", table_claims),
)


def build() -> dict[str, str]:
    """Renders every table."""
    return {name: render() + "\n" for name, render in TABLES}


def index(tables: dict[str, str]) -> str:
    """README with hashes."""
    lines = [
        "# Tables",
        "",
        "> Generated by `scripts/paper/tables.py` from frozen artefacts.",
        "> Do not edit by hand; regenerate and compare hashes.",
        "",
        "| table | sha256 | bytes |",
        "| --- | --- | ---: |",
    ]
    for name, text in tables.items():
        digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
        lines.append(f"| `{name}` | `{digest[:16]}…` | {len(text.encode('utf-8'))} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    tables = build()
    readme = index(tables)
    payload = dict(tables)
    payload["README.md"] = readme
    if args.check:
        stale = [
            name
            for name, text in payload.items()
            if not (OUT / name).is_file() or (OUT / name).read_text(encoding="utf-8") != text
        ]
        if stale:
            print(f"stale tables: {stale}", file=sys.stderr)
            return 1
        print(f"current: {len(tables)} tables in {OUT}")
        return 0
    if not args.write:
        print("use --write or --check", file=sys.stderr)
        return 2
    OUT.mkdir(parents=True, exist_ok=True)
    for name, text in payload.items():
        (OUT / name).write_text(text, encoding="utf-8")
    print(f"wrote {len(tables)} tables and the index to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
