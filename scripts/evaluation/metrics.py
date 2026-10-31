"""Aggregate the normalised outcomes into explicit numerators and denominators.

Every rate returned here carries its own counts. The module never divides a
number by a denominator chosen after looking at the result.
"""

from __future__ import annotations

import math
import random
from collections import Counter, defaultdict

Z95 = 1.959963984540054


def wilson(successes: int, trials: int) -> tuple[float, float]:
    """95 % Wilson interval, as fractions. Empty sample gives (0, 0)."""
    if trials <= 0:
        return (0.0, 0.0)
    proportion = successes / trials
    z2 = Z95 * Z95
    denominator = 1.0 + z2 / trials
    centre = (proportion + z2 / (2.0 * trials)) / denominator
    margin = Z95 * math.sqrt(
        proportion * (1.0 - proportion) / trials + z2 / (4.0 * trials * trials)
    ) / denominator
    return (max(0.0, centre - margin), min(1.0, centre + margin))


def rate(successes: int, trials: int) -> dict:
    """A rate with its Wilson interval and explicit counts."""
    low, high = wilson(successes, trials)
    return {
        "numerator": successes,
        "denominator": trials,
        "rate": (successes / trials) if trials else None,
        "ci95_low": low,
        "ci95_high": high,
    }


def _count(rows: list[dict], predicate) -> int:
    return sum(1 for row in rows if predicate(row))


def _truthy(value) -> bool:
    return value is True


def _falsey(value) -> bool:
    return value is False


def empty_counts() -> dict:
    """Zeroed counters with every denominator the roadmap names."""
    return {
        "total": 0,
        "answered": 0,
        "qualified": 0,
        "rejected": 0,
        "candidate_exists": 0,
        "no_candidate": 0,
        "selection_certified": 0,
        "non_identifiable_answered": 0,
        "parsimony_moved_answered": 0,
        "label_eligible": 0,
        "label_eligible_answered": 0,
        "exact_match": 0,
        "canonical_match": 0,
        "class_match": 0,
        "reference_available": 0,
        "reference_available_answered": 0,
        "reference_certified": 0,
        "reference_certified_answered": 0,
        "response_equivalent": 0,
        "identity": 0,
        "dominance_claim": 0,
        "positive_certified": 0,
        "historical_functional": 0,
        "historical_clause_answered": 0,
        "historical_clause_total": 0,
        "certified_dominance": 0,
        "uncertified_comparison": 0,
        "inconclusive_reference": 0,
        "inconclusive_selected": 0,
        "neither": 0,
        "no_reference_answered": 0,
        "stalled_answered": 0,
        "iteration_cap_answered": 0,
        "bound_active_answered": 0,
        "warnings_answered": 0,
        "outcome_classes": Counter(),
        "termination_reasons": Counter(),
    }


def accumulate(counts: dict, row: dict) -> None:
    """Folds one outcome row into a counter block.

    The counts that describe a decision are conditioned on ``answered``;
    the historical clause is also counted over every report, because the old
    published rate used every report as its denominator. The two are
    reported separately.
    """
    counts["total"] += 1
    if row["candidate_exists"]:
        counts["candidate_exists"] += 1
    else:
        counts["no_candidate"] += 1

    answered = bool(row["answered"])
    if not answered:
        counts["rejected"] += 1
    else:
        counts["answered"] += 1
        if row["decision_status"] == "Qualified":
            counts["qualified"] += 1
        if row["selection_fit_certified"]:
            counts["selection_certified"] += 1
        if row["parameter_identifiable"] is False:
            counts["non_identifiable_answered"] += 1
        if row["parsimony_moved"]:
            counts["parsimony_moved_answered"] += 1
        if row["stalled"]:
            counts["stalled_answered"] += 1
        if row["iteration_cap_reached"]:
            counts["iteration_cap_answered"] += 1
        if row["bound_active_count"] and row["bound_active_count"] > 0:
            counts["bound_active_answered"] += 1
        if row["warnings"]:
            counts["warnings_answered"] += 1
        counts["termination_reasons"][row["termination_reason"]] += 1

    if answered and row["label_eligible"]:
        counts["label_eligible"] += 1
        counts["label_eligible_answered"] += 1
        if row["exact_match"] is True:
            counts["exact_match"] += 1
        if row["canonical_match"] is True:
            counts["canonical_match"] += 1
        if row["class_match"] is True:
            counts["class_match"] += 1

    if row["reference_available"]:
        counts["reference_available"] += 1
        if row["reference_fit_certified"]:
            counts["reference_certified"] += 1
        if row["historical_clause"] is True:
            counts["historical_clause_total"] += 1
            if answered:
                counts["historical_clause_answered"] += 1
        if not answered:
            return
        counts["reference_available_answered"] += 1
        if row["reference_fit_certified"]:
            counts["reference_certified_answered"] += 1
        if row["identity"] is True:
            counts["identity"] += 1
        equivalent = row["response_equivalent"] is True
        dominance = row["dominance_claim"] is True
        certified_dominance = row["certified_reference_dominance"] is True
        if equivalent:
            counts["response_equivalent"] += 1
        if dominance:
            counts["dominance_claim"] += 1
        if certified_dominance:
            counts["certified_dominance"] += 1
        # The three positive clauses are exclusive at the outcome-class
        # level; a row contributes once even when the stored flags overlap.
        if equivalent or certified_dominance:
            counts["positive_certified"] += 1
        if equivalent or dominance:
            counts["historical_functional"] += 1
        if row["uncertified_reference_comparison"] is True:
            counts["uncertified_comparison"] += 1
        if row["outcome_class"] == "inconclusive_reference_uncertified":
            counts["inconclusive_reference"] += 1
        if row["outcome_class"] == "inconclusive_selected_uncertified":
            counts["inconclusive_selected"] += 1
        if row["outcome_class"] == "neither":
            counts["neither"] += 1
        counts["outcome_classes"][row["outcome_class"]] += 1
    elif answered:
        counts["no_reference_answered"] += 1


def summarize(counts: dict) -> dict:
    """Turns counters into the rates of the C1/C3 tables."""
    return {
        "counts": {
            key: (dict(value) if isinstance(value, Counter) else value)
            for key, value in counts.items()
        },
        "coverage": rate(counts["answered"], counts["total"]),
        "qualified_rate": rate(counts["qualified"], counts["answered"]),
        "exact_label_agreement": rate(
            counts["exact_match"], counts["label_eligible_answered"]
        ),
        "conditional_canonical_agreement": rate(
            counts["canonical_match"], counts["label_eligible_answered"]
        ),
        "conditional_class_agreement": rate(
            counts["class_match"], counts["label_eligible_answered"]
        ),
        "conditional_response_equivalence": rate(
            counts["response_equivalent"], counts["reference_available_answered"]
        ),
        "positive_certified_response": rate(
            counts["positive_certified"], counts["reference_available_answered"]
        ),
        "historical_functional_rate": rate(
            counts["historical_functional"], counts["reference_available_answered"]
        ),
        "historical_clause_rate": rate(
            counts["historical_clause_answered"], counts["reference_available_answered"]
        ),
        # The historical published rate divided by every report, so an
        # abstention can sit in the numerator. Kept only for the sensitivity
        # analysis; the primary rates use the answered denominator.
        "historical_clause_rate_all_reports": rate(
            counts["historical_clause_total"], counts["total"]
        ),
        "certified_reference_dominance": rate(
            counts["certified_dominance"], counts["reference_available_answered"]
        ),
        "certified_dominance_among_certified": rate(
            counts["certified_dominance"], counts["reference_certified_answered"]
        ),
        "unresolved_comparison_rate": rate(
            counts["uncertified_comparison"], counts["reference_available_answered"]
        ),
        "non_identifiable_rate_answered": rate(
            counts["non_identifiable_answered"], counts["answered"]
        ),
        "parsimony_moved_rate_answered": rate(
            counts["parsimony_moved_answered"], counts["answered"]
        ),
        "selection_certified_rate_answered": rate(
            counts["selection_certified"], counts["answered"]
        ),
        "stalled_rate_answered": rate(counts["stalled_answered"], counts["answered"]),
        "iteration_cap_rate_answered": rate(
            counts["iteration_cap_answered"], counts["answered"]
        ),
        "bound_active_rate_answered": rate(
            counts["bound_active_answered"], counts["answered"]
        ),
    }


def group(rows: list[dict]) -> dict[str, dict]:
    """Counters grouped by bank and by split."""
    by_bank: dict[str, dict] = defaultdict(empty_counts)
    by_split: dict[str, dict] = defaultdict(empty_counts)
    pooled = empty_counts()
    for row in rows:
        accumulate(by_bank[row["bank"]], row)
        accumulate(by_split[row["split"]], row)
        accumulate(pooled, row)
    return {
        "banks": {name: summarize(value) for name, value in sorted(by_bank.items())},
        "splits": {name: summarize(value) for name, value in sorted(by_split.items())},
        "pooled": summarize(pooled),
    }


def macro_mean(banks: dict[str, dict], metric: str) -> float | None:
    """Unweighted mean of a bank-level rate, or None if no bank has one."""
    values = [
        entry[metric]["rate"]
        for entry in banks.values()
        if entry.get(metric) and entry[metric]["rate"] is not None
    ]
    return sum(values) / len(values) if values else None


def bootstrap_median(values: list[float], *, seed: int, replicates: int = 4000) -> dict:
    """Median and percentile interval of a sample median."""
    if not values:
        return {"median": None, "ci95_low": None, "ci95_high": None, "n": 0}
    ordered = sorted(values)
    point = _median(ordered)
    generator = random.Random(seed)
    draws = []
    for _ in range(replicates):
        sample = [values[generator.randrange(len(values))] for _ in range(len(values))]
        draws.append(_median(sample))
    draws.sort()
    return {
        "median": point,
        "ci95_low": _percentile(draws, 0.025),
        "ci95_high": _percentile(draws, 0.975),
        "n": len(values),
    }


def _median(ordered: list[float]) -> float:
    size = len(ordered)
    if size % 2:
        return ordered[size // 2]
    return 0.5 * (ordered[size // 2 - 1] + ordered[size // 2])


def _percentile(ordered: list[float], fraction: float) -> float:
    if not ordered:
        return float("nan")
    index = (len(ordered) - 1) * fraction
    low = math.floor(index)
    high = math.ceil(index)
    if low == high:
        return ordered[low]
    return ordered[low] * (high - index) + ordered[high] * (index - low)


def paired_mean_bootstrap(
    left: list[float], right: list[float], *, seed: int, replicates: int = 4000
) -> dict:
    """Bootstrap of the paired mean difference ``mean(left - right)``.

    For a binary outcome the mean difference is the difference of rates; the
    median is zero whenever fewer than half of the spectra differ and is not
    a useful effect size.
    """
    if len(left) != len(right) or not left:
        raise ValueError("paired_mean_bootstrap needs two non-empty paired samples")
    differences = [a - b for a, b in zip(left, right)]
    point = sum(differences) / len(differences)
    generator = random.Random(seed)
    means = []
    for _ in range(replicates):
        sample = [differences[generator.randrange(len(differences))] for _ in differences]
        means.append(sum(sample) / len(sample))
    means.sort()
    return {
        "mean_difference": point,
        "ci95_low": _percentile(means, 0.025),
        "ci95_high": _percentile(means, 0.975),
        "n": len(differences),
    }


def paired_bootstrap(
    left: list[float], right: list[float], *, seed: int, replicates: int = 4000
) -> dict:
    """Bootstrap of the paired difference ``median(left - right)``."""
    if len(left) != len(right) or not left:
        raise ValueError("paired_bootstrap needs two non-empty paired samples")
    differences = [a - b for a, b in zip(left, right)]
    generator = random.Random(seed)
    medians = []
    for _ in range(replicates):
        sample = [differences[generator.randrange(len(differences))] for _ in differences]
        medians.append(_median(sorted(sample)))
    medians.sort()
    return {
        "median_difference": _median(sorted(differences)),
        "ci95_low": _percentile(medians, 0.025),
        "ci95_high": _percentile(medians, 0.975),
        "n": len(differences),
    }
