"""Endpoints of sealed test 3 (`paper/protocols/test-3/PROTOCOL.md` §6).

One implementation serves the development runs and the sealed analysis, so the
numbers the revision is developed on and the numbers it is judged on come from
the same code. Truth match uses `scripts/evaluation/reports.canonical`, the
canonical topology of every truth metric of the paper and of the earlier
confirmation sets.
"""

from __future__ import annotations

import json
import math
import statistics
import sys
from dataclasses import dataclass
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from evaluation import reports  # noqa: E402

RESOLVED = frozenset({"stable_selection", "ambiguous_selection", "no_consensus"})
KK_CONSISTENT = frozenset({"none", "proportional", "floor", "correlated"})
Z95 = 1.959963984540054


@dataclass(frozen=True)
class Run:
    """The fields of one engine run that the endpoints read."""

    key: str
    answered: bool
    state: str
    selected: str | None
    top5: tuple[str, ...]
    noise_free: bool
    test_relative_rmse: float | None
    drift_corrected: bool = False

    @property
    def resolved(self) -> bool:
        return self.state in RESOLVED

    @property
    def data_invalid(self) -> bool:
        return self.state == "data_invalid"

    @property
    def flagged_nonstationary(self) -> bool:
        """Flagged by the validity checks: invalid, or analysed corrected for
        a drift during the sweep (which withholds any selection state)."""
        return self.data_invalid or self.drift_corrected


def read_run(key: str, final_report: Path) -> Run:
    """Reads a run from its `final_report.json` and the sibling `report.json`."""
    payload = json.loads(final_report.read_text(encoding="utf-8"))
    v2 = json.loads(final_report.with_name("report.json").read_text(encoding="utf-8"))
    decision = payload["decision"]
    ranking = [entry for entry in payload.get("ranked") or [] if entry.get("discarded") is None]
    split = payload.get("split") or {}
    return Run(
        key=key,
        answered=not bool(decision["abstain"]),
        state=v2["model_set_decision"]["state"],
        selected=decision.get("selected_circuit"),
        top5=tuple(entry["circuit"] for entry in ranking[:5]),
        # The baseline engine has no such field: it never flags a spectrum.
        noise_free=bool(payload["lin_kk"].get("noise_free", False)),
        test_relative_rmse=split.get("test_relative_rmse"),
        drift_corrected=payload["lin_kk"].get("corrected_drift") is not None,
    )


def truth_match(run: Run, truth: str) -> bool:
    return bool(run.selected) and reports.canonical(run.selected) == reports.canonical(truth)


# ---------------------------------------------------------------- statistics

def wilson(successes: int, total: int) -> tuple[float, float]:
    assert 0 <= successes <= total and total > 0, (successes, total)
    p = successes / total
    centre = (p + Z95 ** 2 / (2 * total)) / (1 + Z95 ** 2 / total)
    half = Z95 * math.sqrt(p * (1 - p) / total + Z95 ** 2 / (4 * total ** 2)) / (1 + Z95 ** 2 / total)
    return max(0.0, centre - half), min(1.0, centre + half)


def newcombe_paired(pairs: list[tuple[bool, bool]]) -> tuple[float, float, float]:
    """Difference p(first) - p(second) of paired binary outcomes and its 95 %
    interval by Newcombe's hybrid score method 10 (Stat. Med. 1998, 17:2635)."""
    n = len(pairs)
    assert n > 0
    a = sum(1 for x, y in pairs if x and y)
    b = sum(1 for x, y in pairs if x and not y)
    c = sum(1 for x, y in pairs if not x and y)
    d = n - a - b - c
    p1, p2 = (a + b) / n, (a + c) / n
    l1, u1 = wilson(a + b, n)
    l2, u2 = wilson(a + c, n)
    denominator = math.sqrt((a + b) * (c + d) * (a + c) * (b + d))
    if denominator == 0:
        phi = 0.0
    else:
        numerator = a * d - b * c
        # Continuity-corrected phi of method 10.
        phi = (max(numerator - n / 2, 0.0) if numerator > 0 else numerator) / denominator
    delta = math.sqrt(max((p1 - l1) ** 2 - 2 * phi * (p1 - l1) * (u2 - p2) + (u2 - p2) ** 2, 0.0))
    epsilon = math.sqrt(max((u1 - p1) ** 2 - 2 * phi * (u1 - p1) * (p2 - l2) + (p2 - l2) ** 2, 0.0))
    difference = p1 - p2
    return difference, difference - delta, difference + epsilon


def mcnemar_one_sided(pairs: list[tuple[bool, bool]]) -> tuple[int, int, float]:
    """Exact one-sided McNemar test that the first outcome succeeds more often:
    P(X >= b | b + c discordant pairs, p = 1/2)."""
    b = sum(1 for x, y in pairs if x and not y)
    c = sum(1 for x, y in pairs if not x and y)
    n = b + c
    if n == 0:
        return b, c, 1.0
    p = sum(math.comb(n, k) for k in range(b, n + 1)) / 2 ** n
    return b, c, p


# ----------------------------------------------------------------- endpoints

def synthetic_endpoints(truth: dict[str, dict], candidate: dict[str, Run], baseline: dict[str, Run] | None) -> dict:
    """E1, E3, E4, E5 and E8 on the labelled synthetic spectra.

    `truth[key]` holds `class`, `stratum` and `expression` (synthetic.py).
    `baseline` is None in a single-engine development run; E1 then reports the
    candidate's rate only.
    """
    assert set(candidate) == set(truth), "every synthetic spectrum must have a candidate run"
    in_kk = [key for key, row in truth.items() if row["class"] == "in_library" and row["stratum"] in KK_CONSISTENT]
    out_kk = [key for key, row in truth.items() if row["class"] == "out_of_library" and row["stratum"] in KK_CONSISTENT]
    drift = [key for key, row in truth.items() if row["stratum"] == "drift"]
    kk_all = in_kk + out_kk
    exact = [key for key, row in truth.items() if row["stratum"] == "none"]
    noisy = [key for key, row in truth.items() if row["stratum"] != "none"]

    result: dict = {}
    hits = [truth_match(candidate[key], truth[key]["expression"]) for key in in_kk]
    e1 = {"population": len(in_kk), "candidate_top1_truth": sum(hits)}
    if baseline is not None:
        pairs = [(truth_match(candidate[k], truth[k]["expression"]), truth_match(baseline[k], truth[k]["expression"]))
                 for k in in_kk]
        difference, low, high = newcombe_paired(pairs)
        e1.update({"baseline_top1_truth": sum(y for _, y in pairs), "difference": difference,
                   "ci95": [low, high], "gate": low > -0.05})
    result["E1"] = e1

    resolved = [key for key in in_kk if candidate[key].resolved]
    correct = sum(truth_match(candidate[key], truth[key]["expression"]) for key in resolved)
    e3 = {"resolved": len(resolved), "correct": correct}
    if resolved:
        e3["wilson95"] = list(wilson(correct, len(resolved)))
    e3["gate"] = len(resolved) >= 20 and e3.get("wilson95", [0])[0] >= 0.80
    result["E3"] = e3

    false_certain = sum(candidate[key].resolved for key in out_kk)
    result["E4"] = {"population": len(out_kk), "resolved": false_certain,
                    "rate": false_certain / len(out_kk), "gate": false_certain / len(out_kk) <= 0.10}

    detected = sum(candidate[key].flagged_nonstationary for key in drift)
    false_invalid = sum(candidate[key].flagged_nonstationary for key in kk_all)
    result["E5"] = {"drift": len(drift), "detected": detected, "sensitivity": detected / len(drift),
                    "kk_consistent": len(kk_all), "false_data_invalid": false_invalid,
                    "false_rate": false_invalid / len(kk_all),
                    "gate": detected / len(drift) >= 0.70 and false_invalid / len(kk_all) <= 0.05}

    flagged = sum(candidate[key].noise_free for key in exact)
    false_flag = sum(candidate[key].noise_free for key in noisy)
    result["E8"] = {"exact": len(exact), "flagged": flagged, "sensitivity": flagged / len(exact),
                    "noisy": len(noisy), "false_flag": false_flag, "false_rate": false_flag / len(noisy),
                    "gate": flagged / len(exact) >= 0.90 and false_flag / len(noisy) <= 0.05}
    return result


def coverage_endpoint(candidate: dict[str, Run], baseline: dict[str, Run] | None,
                      superiority: bool = False) -> dict:
    """E6 / E7 on a measured part (M or U).

    By default the coverage gate is absolute (answered >= 0.90), as frozen for tests 3
    and 4. With `superiority`, it is instead "answers more than the baseline, exact
    one-sided McNemar p < 0.05": the test-4 E7 amendment of 2026-11-07
    (`paper/protocols/test-4/DEVIATIONS.md`). The frozen gate is then still reported,
    as `gate_as_frozen`.
    """
    keys = sorted(candidate)
    answered = sum(candidate[key].answered for key in keys)
    errors = [candidate[key].test_relative_rmse for key in keys
              if candidate[key].answered and candidate[key].test_relative_rmse is not None]
    median = statistics.median(errors) if errors else None
    out = {"population": len(keys), "answered": answered, "coverage": answered / len(keys),
           "median_test_relative_rmse": median}
    error_gate = median is not None and median <= 8.9e-3
    absolute = answered / len(keys) >= 0.90
    gate = absolute and error_gate
    if baseline is not None:
        assert set(baseline) == set(candidate)
        base_answered = sum(baseline[key].answered for key in keys)
        out["baseline_answered"] = base_answered
        non_inferior = answered / len(keys) >= base_answered / len(keys) - 0.03
        gate = gate and non_inferior
        if superiority:
            b, c, p = mcnemar_one_sided([(candidate[key].answered, baseline[key].answered) for key in keys])
            out["answered_discordant"] = [b, c]
            out["answered_p_one_sided"] = p
            out["gate_as_frozen"] = gate
            gate = answered > base_answered and p < 0.05 and non_inferior and error_gate
    elif superiority:
        raise ValueError("the superiority coverage gate needs the baseline")
    out["gate"] = gate
    return out


def stability_endpoint(candidate: dict[str, list[Run]], baseline: dict[str, list[Run]]) -> dict:
    """E2: canonical Top-1 identical in every seed, candidate versus baseline."""
    assert set(candidate) == set(baseline)

    def stable(runs: list[Run]) -> bool:
        return len({reports.canonical(run.selected or "") for run in runs}) == 1

    pairs = [(stable(candidate[key]), stable(baseline[key])) for key in sorted(candidate)]
    b, c, p = mcnemar_one_sided(pairs)
    return {"population": len(pairs), "candidate_stable": sum(x for x, _ in pairs),
            "baseline_stable": sum(y for _, y in pairs), "discordant": [b, c], "p_one_sided": p,
            "gate": sum(x for x, _ in pairs) > sum(y for _, y in pairs) and p < 0.05}
