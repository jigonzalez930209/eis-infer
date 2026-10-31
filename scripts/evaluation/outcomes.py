"""Derive the normalised outcome variables from one stored report.

The engine's decision is never changed here. The module only reclassifies
what the report already contains: whether the fit is certified, whether the
reference comparison is conclusive, and whether the answer is counted as an
answer or as an abstention.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field

from . import reports


@dataclass
class Outcome:
    """One spectrum's evaluation row (the C1 schema)."""

    bank: str
    split: str
    domain: str
    role: str
    spectrum_id: str
    report_path: str
    # Decision state.
    decision_status: str
    answered: bool
    candidate_exists: bool
    selected_model: str | None
    raw_aicc_winner: str | None
    parsimony_moved: bool
    # Reference state.
    reference_available: bool
    reference_kind: str
    reference_expression: str | None
    reference_fit_certified: bool
    reference_stalled: bool | None
    reference_iterations: int | None
    selection_fit_certified: bool
    # Agreement.
    label_eligible: bool
    exact_match: bool | None
    canonical_match: bool | None
    class_match: bool | None
    response_equivalent: bool | None
    identity: bool | None
    dominance_claim: bool | None
    historical_clause: bool | None
    certified_reference_dominance: bool | None
    uncertified_reference_comparison: bool | None
    outcome_class: str
    parameter_identifiable: bool | None
    # Fit diagnostics (sidecar fields available from stored reports).
    termination_reason: str
    stalled: bool | None
    iteration_cap_reached: bool | None
    gradient_norm: float | None
    step_norm: float | None
    objective_change_last_k: float | None
    bound_active_count: int | None
    normal_matrix_condition_indicator: float | None
    selected_relative_rmse: float | None
    reference_relative_rmse: float | None
    delta_aicc: float | None
    reference_delta_aicc: float | None
    warnings: list[str] = field(default_factory=list)

    def as_dict(self) -> dict:
        """Flat CSV/JSON representation."""
        return {
            "bank": self.bank,
            "split": self.split,
            "domain": self.domain,
            "role": self.role,
            "spectrum_id": self.spectrum_id,
            "report_path": self.report_path,
            "decision_status": self.decision_status,
            "answered": self.answered,
            "candidate_exists": self.candidate_exists,
            "selected_model": self.selected_model or "",
            "raw_aicc_winner": self.raw_aicc_winner or "",
            "parsimony_moved": self.parsimony_moved,
            "reference_available": self.reference_available,
            "reference_kind": self.reference_kind,
            "reference_expression": self.reference_expression or "",
            "reference_fit_certified": self.reference_fit_certified,
            "reference_stalled": _nullable(self.reference_stalled),
            "reference_iterations": _nullable(self.reference_iterations),
            "selection_fit_certified": self.selection_fit_certified,
            "label_eligible": self.label_eligible,
            "exact_match": _nullable(self.exact_match),
            "canonical_match": _nullable(self.canonical_match),
            "class_match": _nullable(self.class_match),
            "response_equivalent": _nullable(self.response_equivalent),
            "identity": _nullable(self.identity),
            "dominance_claim": _nullable(self.dominance_claim),
            "historical_clause": _nullable(self.historical_clause),
            "certified_reference_dominance": _nullable(self.certified_reference_dominance),
            "uncertified_reference_comparison": _nullable(self.uncertified_reference_comparison),
            "outcome_class": self.outcome_class,
            "parameter_identifiable": _nullable(self.parameter_identifiable),
            "termination_reason": self.termination_reason,
            "stalled": _nullable(self.stalled),
            "iteration_cap_reached": _nullable(self.iteration_cap_reached),
            "gradient_norm": _nullable(self.gradient_norm),
            "step_norm": _nullable(self.step_norm),
            "objective_change_last_k": _nullable(self.objective_change_last_k),
            "bound_active_count": _nullable(self.bound_active_count),
            "normal_matrix_condition_indicator": _nullable(
                self.normal_matrix_condition_indicator
            ),
            "selected_relative_rmse": _nullable(self.selected_relative_rmse),
            "reference_relative_rmse": _nullable(self.reference_relative_rmse),
            "delta_aicc": _nullable(self.delta_aicc),
            "reference_delta_aicc": _nullable(self.reference_delta_aicc),
            "warnings": " | ".join(self.warnings),
        }


def _nullable(value):
    if value is None:
        return ""
    return value


def _finite(value) -> bool:
    return isinstance(value, (int, float)) and math.isfinite(float(value))


def fit_of(
    report: dict, circuit: str | None, *, converged: bool | None = None
) -> dict | None:
    """The fit record of a circuit, matched by canonical topology."""
    return reports.find_fit(report, circuit, converged=converged)


def _fit_certified(fit: dict | None, fallback_converged: bool) -> tuple[bool, bool | None]:
    """A fit is certified when it converged and did not stall.

    The stored hypothesis row carries ``converged``; the fit record also
    carries ``stalled``. A fit marked converged but stalled is not certified.
    """
    if fit is None:
        return (bool(fallback_converged), None)
    converged = bool(fit.get("converged"))
    stalled = fit.get("stalled")
    certified = converged and not bool(stalled)
    return (certified, bool(stalled) if stalled is not None else None)


def _termination_reason(fit: dict | None, certified: bool) -> str:
    if fit is None:
        return "unknown"
    if certified:
        return "converged"
    if bool(fit.get("stalled")):
        return "stalled"
    iterations = fit.get("iterations")
    if isinstance(iterations, int) and iterations >= 100:
        return "iteration_cap"
    if not fit.get("converged"):
        return "not_converged"
    return "uncertified"


def _bound_active(fit: dict | None) -> int | None:
    if not fit:
        return None
    values = fit.get("parameters") or []
    if not isinstance(values, list):
        return None
    return sum(1 for parameter in values if parameter.get("at_bound"))


def _report_path(report_dir) -> str:
    try:
        return str(report_dir.relative_to(reports.ROOT))
    except ValueError:
        return str(report_dir)


def _selected_row(report: dict) -> dict | None:
    return reports.selected_hypothesis(report)


def _reference_row(report: dict) -> dict | None:
    return reports.reference_hypothesis(report)


def classify_reference(
    *,
    reference: dict | None,
    selected: dict | None,
    reference_certified: bool,
    selection_certified: bool,
    answered: bool,
) -> tuple[bool, bool, bool | None, bool | None, bool | None, str]:
    """Exclusive reference relation for one spectrum.

    Returns ``(exact_identity, equivalent, dominance, uncertified_claim,
    class_match, outcome_class)``. ``class_match`` is computed by the caller
    because it needs the label-eligible flag.

    ``exact_identity`` is a string match between the selected circuit and
    the reference circuit (the engine's ``is_selection`` flag). A canonical
    match (commutative permutations, a stripped series resistance) is
    reported as response equivalence, not as exact identity.
    """
    if reference is None:
        return (False, False, None, None, None, "no_reference")
    selected_circuit = selected.get("circuit") if selected else ""
    reference_circuit = reference.get("circuit") or ""
    exact = bool(reference.get("is_selection")) or (
        bool(selected_circuit) and selected_circuit.strip() == reference_circuit.strip()
    )
    canonical_identity = (
        bool(selected_circuit)
        and reports.canonical(selected_circuit) == reports.canonical(reference_circuit)
    )
    equivalent = exact or canonical_identity or bool(reference.get("indistinguishable"))
    dominance = bool(reference.get("dominates_reference")) and not equivalent
    uncertified_claim = None
    if not reference_certified and (dominance or bool(reference.get("indistinguishable"))):
        uncertified_claim = True
    elif not reference_certified:
        uncertified_claim = False
    else:
        uncertified_claim = False

    if not answered:
        # The candidate-level relation is still recorded, but no answered
        # metric will use this row.
        if exact:
            outcome = "abstained_identity"
        elif equivalent:
            outcome = "abstained_equivalent"
        elif dominance:
            outcome = "abstained_dominance"
        else:
            outcome = "abstained_neither"
        return (exact, equivalent, None, uncertified_claim, None, outcome)

    if exact:
        outcome = "identity"
    elif equivalent:
        outcome = "response_equivalent"
    elif dominance and reference_certified and selection_certified:
        outcome = "certified_dominance"
    elif dominance and not reference_certified:
        outcome = "inconclusive_reference_uncertified"
    elif dominance and not selection_certified:
        outcome = "inconclusive_selected_uncertified"
    else:
        outcome = "neither"
    dominance_certified = dominance and reference_certified and selection_certified
    return (exact, equivalent, dominance_certified, uncertified_claim, None, outcome)


def outcome_for(bank: reports.Bank, report_dir, report: dict) -> Outcome:
    """Builds the schema row of one stored report."""
    identifier = reports.spectrum_id(report, report_dir)
    truth = bank.truth.get(identifier)
    selected = _selected_row(report)
    reference = _reference_row(report)
    decision = report.get("decision") or {}
    status = str(decision.get("status") or "Rejected")
    answered = (
        status in {"Valid", "Qualified"}
        and not bool(decision.get("abstain"))
        and selected is not None
    )
    winner = reports.best_aicc_candidate(report)

    manifest = report.get("manifest") or {}
    reference_expression = manifest.get("reference") or None
    if not reference_expression and truth is not None:
        reference_expression = truth.expression or None

    # A published label is an expression in truth.csv. Literature references
    # for banks without a published circuit are not label agreement.
    label_eligible = bool(truth is not None and truth.expression)
    reference_kind = "none"
    if reference is not None or reference_expression:
        reference_kind = "published-label" if label_eligible else "literature-reference"

    # The reference fit is stored only as a hypothesis row: it lives outside
    # the ranking and is not repeated in `fits`. Its convergence flag is the
    # authority. The selection fit is in `fits`, where the stall bit exists.
    selected_fit = fit_of(
        report,
        selected.get("circuit"),
        converged=bool(selected.get("converged")) if selected else None,
    ) if selected else None

    reference_certified = bool(reference is not None and reference.get("converged"))
    reference_fit = None
    reference_stalled = None
    if reference_certified:
        # A reference row has finite fit metrics; a row without them is not
        # certifiable even if it says converged.
        reference_certified = (
            reports.finite(reference.get("relative_rmse"))
            and reports.finite(reference.get("delta_aicc"))
            and isinstance(reference.get("parameters"), int)
            and reference.get("parameters") > 0
        )
    selection_certified, selection_stalled = _fit_certified(
        selected_fit, bool(selected.get("converged")) if selected else False
    )
    if selected is None:
        selection_certified = False

    reference_iterations = None

    exact_identity, equivalent, dominance, uncertified_claim, _, outcome_class = classify_reference(
        reference=reference,
        selected=selected,
        reference_certified=reference_certified,
        selection_certified=selection_certified,
        answered=answered,
    )

    exact_match = None
    canonical_match = None
    class_match = None
    if label_eligible and selected is not None:
        label_expression = truth.expression if truth else ""
        selected_circuit = (selected.get("circuit") or "").strip()
        exact_match = selected_circuit == label_expression.strip()
        canonical_match = reports.canonical(selected_circuit) == reports.canonical(
            label_expression
        )
        selected_class = reports.class_key(selected.get("class"))
        if reference is not None and reference.get("class"):
            reference_class = reports.class_key(reference.get("class"))
            class_match = bool(selected_class) and selected_class == reference_class
        else:
            # Without a reference fit there is no engine class token for the
            # label. A canonical match necessarily implies a class match,
            # so the coarser metric falls back to the canonical result.
            class_match = canonical_match

    parameter_identifiable = None
    if selected is not None:
        parameter_identifiable = bool(selected.get("identifiable"))

    selected_rmse = selected.get("relative_rmse") if selected else None
    reference_rmse = reference.get("relative_rmse") if reference else None
    delta_aicc = selected.get("delta_aicc") if selected else None
    reference_delta = reference.get("delta_aicc") if reference else None

    termination = _termination_reason(selected_fit, selection_certified)
    stalled = selection_stalled
    iterations = selected_fit.get("iterations") if selected_fit else None
    iteration_cap = None
    if isinstance(iterations, int):
        iteration_cap = iterations >= 100

    warnings = list(report.get("warnings") or [])
    if selected_fit:
        warnings.extend(selected_fit.get("warnings") or [])

    return Outcome(
        bank=bank.name,
        split=bank.split,
        domain=bank.domain,
        role=bank.role,
        spectrum_id=identifier,
        report_path=_report_path(report_dir),
        decision_status=status,
        answered=answered,
        candidate_exists=bool(report.get("ranked")),
        selected_model=(selected.get("circuit") if selected else None),
        raw_aicc_winner=(winner.get("circuit") if winner else None),
        parsimony_moved=reports.parsimony_promoted(report),
        reference_available=reference is not None,
        reference_kind=reference_kind,
        reference_expression=reference_expression,
        reference_fit_certified=reference_certified,
        reference_stalled=reference_stalled,
        reference_iterations=reference_iterations,
        selection_fit_certified=selection_certified,
        label_eligible=label_eligible,
        exact_match=exact_match,
        canonical_match=canonical_match,
        class_match=class_match,
        response_equivalent=equivalent if reference is not None else None,
        identity=exact_identity if reference is not None else None,
        dominance_claim=(
            bool(reference.get("dominates_reference")) if reference is not None else None
        ),
        historical_clause=(
            bool(
                reference.get("is_selection")
                or reference.get("indistinguishable")
                or reference.get("dominates_reference")
            )
            if reference is not None
            else None
        ),
        certified_reference_dominance=dominance,
        uncertified_reference_comparison=uncertified_claim,
        outcome_class=outcome_class,
        parameter_identifiable=parameter_identifiable,
        termination_reason=termination,
        stalled=stalled,
        iteration_cap_reached=iteration_cap,
        gradient_norm=None,
        step_norm=None,
        objective_change_last_k=None,
        bound_active_count=_bound_active(selected_fit),
        normal_matrix_condition_indicator=(
            selected_fit.get("condition_estimate") if selected_fit else None
        ),
        selected_relative_rmse=selected_rmse if _finite(selected_rmse) else None,
        reference_relative_rmse=reference_rmse if _finite(reference_rmse) else None,
        delta_aicc=delta_aicc if _finite(delta_aicc) else None,
        reference_delta_aicc=reference_delta if _finite(reference_delta) else None,
        warnings=warnings,
    )
