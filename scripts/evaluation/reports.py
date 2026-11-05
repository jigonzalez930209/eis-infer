"""Read the stored per-spectrum reports and the published bank labels.

The engine wrote one ``final_report.json`` per spectrum. This module turns
that tree into plain records. It never calls the engine and never mutates a
report; ``refit`` is always false here.
"""

from __future__ import annotations

import csv
import json
import math
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
BENCHMARKS = ROOT / "benchmarks"
# Element tokens of the engine (`eis_core::ElementKind`): diffusion elements
# and parameter counts of the elements with more than one parameter.
DIFFUSION = {"W", "Wo", "Ws", "G", "Wog", "Wsg", "Gf", "Gs", "Wsph"}
PARAMETERS = {"CPE": 2, "Wo": 2, "Ws": 2, "G": 2, "Wsph": 2, "Wog": 3, "Wsg": 3, "Gf": 3, "Gs": 3}

# Evaluative role of every bank that has stored reports. The split is the
# roadmap's taxonomy (K2), not a property inferred from the engine.
BANK_ROLE: dict[str, dict] = {
    "batterydev500": {
        "split": "development",
        "domain": "batteries",
        "role": "development-in-library",
    },
    "corrosion-bayesian-sets": {
        "split": "development",
        "domain": "corrosion",
        "role": "development-in-library",
    },
    "frozen500": {
        "split": "development",
        "domain": "synthetic",
        "role": "synthetic-truth",
    },
    "galeotti-lipo": {
        "split": "development",
        "domain": "batteries",
        "role": "development-in-library",
    },
    "leonardi-18650q": {
        "split": "development",
        "domain": "batteries",
        "role": "development-in-library",
    },
    "nrel-capacity-eis": {
        "split": "development",
        "domain": "batteries",
        "role": "development-in-library",
    },
    # Measured bioimpedance spectra (Zenodo 15795175) with a literature
    # reference circuit: development, not a label test and not synthetic.
    "single-dispersion": {
        "split": "development",
        "domain": "materials-devices",
        "role": "development-in-library",
    },
    "batterydev-all": {
        "split": "internal_held_out",
        "domain": "batteries",
        "role": "internal-held-out-family",
    },
    "mustafa-lfp": {
        "split": "external_unlabeled",
        "domain": "batteries",
        "role": "external-unlabeled",
    },
    "buchicchio": {
        "split": "external_unlabeled",
        "domain": "batteries",
        "role": "external-unlabeled",
    },
    "bronze-conservation": {
        "split": "external_unlabeled",
        "domain": "conservation",
        "role": "external-unlabeled",
    },
    "realhyfc-pem": {
        "split": "external_unlabeled",
        "domain": "fuel-cells",
        "role": "external-unlabeled",
    },
    "siox-pdms": {
        "split": "external_unlabeled",
        "domain": "sensors",
        "role": "external-unlabeled",
    },
    "cobalt-corrosion": {
        "split": "external_unlabeled",
        "domain": "corrosion",
        "role": "external-unlabeled",
    },
    "wisconsin-panasonic": {
        "split": "external_unlabeled",
        "domain": "batteries",
        "role": "external-unlabeled",
    },
}


def split_top(text: str, separator: str) -> list[str]:
    """Split at top-level separators, ignoring parentheses."""
    parts: list[str] = []
    depth = 0
    current = ""
    for character in text:
        if character == "(":
            depth += 1
        elif character == ")":
            depth -= 1
        if character == separator and depth == 0:
            parts.append(current)
            current = ""
        else:
            current += character
    parts.append(current)
    return parts


def is_parallel_group(node: str) -> bool:
    """True when the node is a whole ``p(...)`` group."""
    node = node.strip()
    if not (node.startswith("p(") and node.endswith(")")):
        return False
    depth = 0
    for index, character in enumerate(node[1:], start=1):
        if character == "(":
            depth += 1
        elif character == ")":
            depth -= 1
            if depth == 0 and index != len(node) - 1:
                return False
    return depth == 0


def canonical(expression: str) -> str:
    """Canonical topology text: commutative children sorted, indices dropped.

    This is the same convention as ``scripts/frozen_pipeline.py``. It is
    duplicated here so the evaluation layer runs on the standard library.
    """

    def render(node: str) -> str:
        node = node.strip()
        if is_parallel_group(node):
            children = sorted(render(part) for part in split_top(node[2:-1], ","))
            return "p(" + ",".join(children) + ")"
        parts = split_top(node, "-")
        if len(parts) > 1:
            return "-".join(sorted(render(part) for part in parts))
        return re.sub(r"\d+$", "", node)

    try:
        value = render(expression)
    except Exception:  # noqa: BLE001 - a malformed label is not a topology
        return expression.strip()
    if value.startswith("R-"):
        value = value[2:]
    return value


def structural_class(expression: str) -> str:
    """Coarse structural class from a circuit expression.

    Only used when a report carries a reference circuit but no class token
    (the stored hypothesis row normally carries the engine's class). The
    rule follows the engine's own coarse family: relaxation arcs, diffusion
    elements and inductive terms. The result depends on the element set and
    on the number of parallel groups only, so it is invariant under the order
    of series blocks and canonically equal circuits share one class.
    """
    if not expression:
        return ""
    tokens = re.findall(r"[A-Za-z]+", expression)
    prefix = "L-" if "L" in tokens else ""
    family = "D" if any(token in DIFFUSION for token in tokens) else "R"
    arcs = len(re.findall(r"p\(", expression))
    return f"{prefix}{family}-{arcs}"


@dataclass
class TruthRow:
    """One row of a bank's ``truth.csv``."""

    id: str
    label: str = ""
    expression: str = ""
    source: str = ""
    parameters: list[float] = field(default_factory=list)


def read_truth(path: Path) -> dict[str, TruthRow]:
    """Reads ``truth.csv`` keyed by spectrum id. Missing file means no labels."""
    rows: dict[str, TruthRow] = {}
    if not path.exists():
        return rows
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            identifier = (row.get("id") or "").strip()
            if not identifier:
                continue
            try:
                parameters = json.loads(row.get("parameters") or "[]")
            except json.JSONDecodeError:
                parameters = []
            rows[identifier] = TruthRow(
                id=identifier,
                label=(row.get("label") or "").strip(),
                expression=(row.get("expression") or "").strip(),
                source=(row.get("source") or "").strip(),
                parameters=parameters if isinstance(parameters, list) else [],
            )
    return rows


@dataclass
class Bank:
    """A benchmark folder with stored production reports."""

    name: str
    directory: Path
    report_dirs: list[Path]
    truth: dict[str, TruthRow]
    split: str
    domain: str
    role: str

    @property
    def reports(self) -> int:
        """Number of stored report directories."""
        return len(self.report_dirs)


def discover_banks() -> list[Bank]:
    """Finds every benchmark with stored ``final_report.json`` files."""
    banks: list[Bank] = []
    for directory in sorted(BENCHMARKS.iterdir()):
        if not directory.is_dir():
            continue
        report_dirs: list[Path] = []
        for pipeline in sorted(directory.glob("pipeline*")):
            candidate = pipeline / "results"
            if candidate.is_dir():
                report_dirs.extend(
                    sorted(path.parent for path in candidate.glob("*/final_report.json"))
                )
        if not report_dirs:
            continue
        role = BANK_ROLE.get(
            directory.name,
            {"split": "unclassified", "domain": "unknown", "role": "unclassified"},
        )
        banks.append(
            Bank(
                name=directory.name,
                directory=directory,
                report_dirs=report_dirs,
                truth=read_truth(directory / "truth.csv"),
                split=role["split"],
                domain=role["domain"],
                role=role["role"],
            )
        )
    return banks


def spectrum_id(report: dict, report_dir: Path) -> str:
    """Spectrum id: the input stem, falling back to the report directory name."""
    file_name = ((report.get("input") or {}).get("file_name") or "").strip()
    if file_name:
        return Path(file_name).stem
    return report_dir.name


def parameter_count(expression: str) -> int:
    """Number of fitted parameters of a circuit expression.

    ``CPE``, ``Wo``, ``Ws`` and ``G`` carry two parameters; the remaining
    elements carry one. ``p`` is the parallel operator and is not an element.
    """
    total = 0
    for token in re.findall(r"[A-Za-z]+", expression):
        if token == "p":
            continue
        total += PARAMETERS.get(token, 1)
    return total


def find_fit(
    report: dict, circuit: str | None, *, converged: bool | None = None
) -> dict | None:
    """The stored fit of a circuit, matched exactly first.

    Exact spelling wins because :func:`canonical` drops an additive series
    resistance: ``R0-p(R1,CPE1)`` and ``p(R1,CPE1)`` share a canonical
    topology but do not have the same parameter vector. When no exact fit
    exists, canonical matches with the same parameter count are used; the
    remaining canonical matches are the last resort for older reports.

    When ``converged`` is given, the fit whose convergence flag agrees with
    the hypothesis row is preferred inside each tier.
    """
    if not circuit:
        return None
    fits = report.get("fits") or []

    def preferred(matches: list[dict]) -> dict | None:
        if not matches:
            return None
        if converged is not None:
            for fit in matches:
                if bool(fit.get("converged")) == bool(converged):
                    return fit
        return matches[0]

    exact = [fit for fit in fits if (fit.get("circuit") or "").strip() == circuit.strip()]
    if exact:
        return preferred(exact)
    target = canonical(circuit)
    expected = parameter_count(circuit)
    canonical_matches = [
        fit
        for fit in fits
        if canonical(fit.get("circuit") or "") == target
    ]
    same_count = [
        fit
        for fit in canonical_matches
        if len(fit.get("parameters") or []) == expected
    ]
    return preferred(same_count) or preferred(canonical_matches)


def class_key(value: str | None) -> str:
    """Structural class ignoring an additive series resistance/inductance.

    A leading ``R`` (or ``L-R``) outside the parallel groups is the series
    resistance the engine always emits; removing it makes the class token
    comparable with labels that omit it. The rest of the token is kept.
    """
    if not value:
        return ""
    text = value.strip()
    # Class tokens look like `s(R-p(R,C)-...)` or `s(L-R-p(...))`.
    for prefix in ("s(L-R-", "s(R-", "s(L-"):
        if text.startswith(prefix):
            return "s(" + text[len(prefix) :]
    return text


def parsimony_promoted(report: dict) -> bool:
    """Whether the parsimony tie-break moved the answer away from the AICc leader.

    True when a non-discarded candidate has a lower AICc, more parameters,
    and the selection lies within the shipped 8.0 AICc window of it.
    """
    decision = report.get("decision") or {}
    if decision.get("abstain"):
        return False
    selected_name = decision.get("selected")
    if not selected_name:
        return False
    ranked = report.get("ranked") or []
    selected = next((row for row in ranked if row.get("name") == selected_name), None)
    if selected is None or selected.get("discarded"):
        return False
    selected_stats = selected.get("statistics") or {}
    selected_aicc = selected_stats.get("aicc")
    selected_parameters = selected_stats.get("parameters")
    if selected_aicc is None or selected_parameters is None:
        return False
    for other in ranked:
        if other.get("discarded") or other.get("name") == selected_name:
            continue
        stats = other.get("statistics") or {}
        other_aicc = stats.get("aicc")
        other_parameters = stats.get("parameters")
        if other_aicc is None or other_parameters is None:
            continue
        if (
            other_aicc < selected_aicc
            and other_parameters > selected_parameters
            and selected_aicc <= other_aicc + 8.0
        ):
            return True
    return False


def best_aicc_candidate(report: dict) -> dict | None:
    """The candidate with the lowest finite AICc among non-discarded rows."""
    best = None
    for row in report.get("ranked") or []:
        if row.get("discarded"):
            continue
        aicc = (row.get("statistics") or {}).get("aicc")
        if not isinstance(aicc, (int, float)):
            continue
        if best is None or aicc < (best.get("statistics") or {}).get("aicc", float("inf")):
            best = row
    return best


def hypothesis_rows(report: dict) -> list[dict]:
    """Hypothesis table of a report (empty for malformed reports)."""
    decision = report.get("decision") or {}
    return list(decision.get("hypotheses") or [])


def selected_hypothesis(report: dict) -> dict | None:
    """The selected hypothesis row, or None on an abstention."""
    decision = report.get("decision") or {}
    if decision.get("abstain") or not decision.get("selected"):
        return None
    for row in hypothesis_rows(report):
        if row.get("is_selection"):
            return row
    name = decision.get("selected")
    for row in hypothesis_rows(report):
        if row.get("name") == name:
            return row
    return None


def reference_hypothesis(report: dict) -> dict | None:
    """The reference hypothesis row, or None when no reference was supplied."""
    for row in hypothesis_rows(report):
        if row.get("is_reference"):
            return row
    return None


def raw_aicc_winner(report: dict) -> dict | None:
    """First non-discarded ranked candidate (AICc order)."""
    for row in report.get("ranked") or []:
        if not row.get("discarded"):
            return row
    return None


def finite(value) -> bool:
    """True when a numeric value is finite."""
    return isinstance(value, (int, float)) and math.isfinite(float(value))
