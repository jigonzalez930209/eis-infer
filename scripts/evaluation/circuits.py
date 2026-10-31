"""Evaluate the engine's circuit DSL with a parameter vector.

The implementation mirrors `crates/eis-core` for the element set the
candidate library uses. It exists so the evaluation layer can compare two
stored fits, compute a response difference or predict a held-out frequency
without importing the Rust engine or NumPy.
"""

from __future__ import annotations

import cmath
import math
import re

from .reports import is_parallel_group, split_top


def _element(token: str, parameters: list[float], omega: float, cursor: list[int]) -> complex:
    kind = re.match(r"[A-Za-z]+", token.strip()).group(0)
    j = 1j
    if kind == "R":
        value = complex(parameters[cursor[0]], 0.0)
        cursor[0] += 1
        return value
    if kind == "C":
        value = 1.0 / (j * omega * parameters[cursor[0]])
        cursor[0] += 1
        return value
    if kind == "L":
        value = j * omega * parameters[cursor[0]]
        cursor[0] += 1
        return value
    if kind == "CPE":
        q = parameters[cursor[0]]
        n = parameters[cursor[0] + 1]
        cursor[0] += 2
        if q == 0 or omega == 0:
            raise ZeroDivisionError("CPE impedance is singular at Q=0 or f=0")
        return 1.0 / (q * (j * omega) ** n)
    if kind == "W":
        value = (1.0 - 1.0j) * parameters[cursor[0]] / math.sqrt(omega)
        cursor[0] += 1
        return value
    if kind in ("Wo", "Ws"):
        resistance = parameters[cursor[0]]
        tau = parameters[cursor[0] + 1]
        cursor[0] += 2
        x = cmath.sqrt(j * omega * tau)
        value = resistance / (x * cmath.tanh(x))
        if kind == "Ws":
            value = resistance * cmath.tanh(x) / x
        return value
    if kind == "G":
        resistance = parameters[cursor[0]]
        tau = parameters[cursor[0] + 1]
        cursor[0] += 2
        return resistance / cmath.sqrt(1.0 + j * omega * tau)
    raise ValueError(f"unsupported element '{token}'")


def impedance(expression: str, parameters: list[float], frequency_hz: float) -> complex:
    """Complex impedance of one circuit at one frequency.

    Parameters are in depth-first order, the same order the engine uses.
    The expression grammar is the engine's: `-` is series, `p(a,b)` is
    parallel.
    """
    cursor = [0]
    omega = 2.0 * math.pi * frequency_hz

    def evaluate(node: str) -> complex:
        node = node.strip()
        if not node:
            return 0j
        if is_parallel_group(node):
            children = [evaluate(part) for part in split_top(node[2:-1], ",")]
            admittance = sum((1.0 / child for child in children if child != 0), 0j)
            return 1.0 / admittance if admittance != 0 else complex(math.inf, math.inf)
        parts = split_top(node, "-")
        if len(parts) > 1:
            return sum((evaluate(part) for part in parts), 0j)
        return _element(node, parameters, omega, cursor)

    return evaluate(expression)


def curve(expression: str, parameters: list[float], frequencies: list[float]) -> list[complex]:
    """Complex impedance at every frequency."""
    return [impedance(expression, parameters, frequency) for frequency in frequencies]


def relative_rms_error(
    expression: str,
    parameters: list[float],
    frequencies: list[float],
    measured: list[complex],
) -> float:
    """Modulus-relative RMS error, the same convention as the engine."""
    if not frequencies:
        return float("nan")
    total = 0.0
    for frequency, observed in zip(frequencies, measured):
        predicted = impedance(expression, parameters, frequency)
        total += abs(observed - predicted) ** 2 / max(abs(observed) ** 2, 1e-300)
    return math.sqrt(total / len(frequencies))


def response_difference(
    expression_a: str,
    parameters_a: list[float],
    expression_b: str,
    parameters_b: list[float],
    frequencies: list[float],
    measured: list[complex],
) -> dict:
    """Pointwise and RMS difference between two model responses.

    Returns the maximum modulus difference, the maximum difference relative
    to the measured modulus, and the RMS of the relative difference. The
    historical engine rule compared `max |Z1-Z2|` with the selection's own
    RMS, which mixes a maximum with a root-mean-square; both are reported
    here so the alternative can be evaluated from the same rows.
    """
    absolute = []
    relative = []
    for frequency, observed in zip(frequencies, measured):
        a = impedance(expression_a, parameters_a, frequency)
        b = impedance(expression_b, parameters_b, frequency)
        difference = abs(a - b)
        absolute.append(difference)
        relative.append(difference / max(abs(observed), 1e-300))
    return {
        "max_absolute": max(absolute) if absolute else float("nan"),
        "max_relative": max(relative) if relative else float("nan"),
        "rms_relative": math.sqrt(sum(value * value for value in relative) / len(relative))
        if relative
        else float("nan"),
        "n": len(relative),
    }
