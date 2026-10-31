"""Bank for the bronze conservation-coating set (Mendeley `tkdg8wvw4h.1`).

Source: `data/real/bronze-conservation/.../Input spectra/Input spectra.csv`
— a wide table, one row per field spectrum (`<panel>_time<0|36>m_<rep>`),
36 `log_Z_f<freq>` columns and 36 `Phase_Angle_f<freq>` columns on the
instrument grid (1e-2..1e5 Hz, 0.2 decades/step). The adapter rebuilds the
complex impedance with the capacitive-positive phase convention
(`Z = |Z| * (cos phi - j sin phi)`): the columns describe coated bronze
with an inductive-free barrier response, and the review reports the
`-Z''` Bode/Nyquist as barrier levels, so a stored `Z''` of the opposite
sign would be non-physical for every spectrum. Labels are the two
exposure states of the 3-year urban-exposure campaign (`time0m` =
initial, `time36m` = after 36 months).
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "bronze-conservation"
SOURCE = (
    "Mendeley 10.17632/tkdg8wvw4h.1 (bronze conservation coatings, "
    "3 years urban exposure; |Z|+phase table)"
)

TIME_LABELS = {"time0m": "initial", "time36m": "aged-36m"}


def complex_from_log_phase(
    logs: list[float], phases_deg: list[float]
) -> list[complex]:
    """Rebuilds complex Z from log10|Z| and the capacitive-positive phase.

    `Z = |Z|·(cos φ − j·sin φ)` with `|Z| = 10**log10|Z|`: the barrier
    spectra of the source are capacitive, so the stored phase is positive
    for capacitive behaviour (the opposite reading would make every
    spectrum inductive).
    """
    return [
        complex(
            10.0**log_z * math.cos(math.radians(phase)),
            -10.0**log_z * math.sin(math.radians(phase)),
        )
        for log_z, phase in zip(logs, phases_deg)
    ]


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    path = (
        DATA
        / SLUG
        / "Data-Driven Classification of Barrier Levels of Co"
        / "Input spectra"
        / "Input spectra.csv"
    )
    with path.open() as handle:
        rows = list(csv.reader(handle))
    header = rows[0][1:]
    log_names = [name for name in header if name.startswith("log_Z_f")]
    phase_names = [name for name in header if name.startswith("Phase_Angle_f")]
    if len(log_names) != len(phase_names) or not log_names:
        raise RuntimeError("unexpected Input spectra.csv layout")
    frequencies = [float(name.split("_f", 1)[1]) for name in log_names]

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per field measurement (36 points, 1e-2..1e5 Hz, "
            "0.2 decades/step, from the column names). Complex Z rebuilt "
            "from log10|Z| and the capacitive-positive phase: "
            "Z = |Z|(cos phi - j sin phi). Labels: initial vs aged-36m "
            "(3-year urban exposure). Companion Orange workflows/results "
            "in the source tree are not consumed."
        ),
    )
    count = 0
    for row in rows[1:]:
        if len(row) != 1 + len(log_names) + len(phase_names):
            raise RuntimeError(f"unexpected row width for {row[0]!r}")
        sample = row[0]
        tokens = sample.split("_")
        label = TIME_LABELS.get(tokens[1]) if len(tokens) >= 2 else None
        if label is None:
            raise RuntimeError(f"unknown exposure token in {sample!r}")
        logs = [float(value) for value in row[1 : 1 + len(log_names)]]
        phases = [float(value) for value in row[1 + len(log_names) :]]
        writer.add(sample, label, frequencies, complex_from_log_phase(logs, phases))
        count += 1
    if count == 0:
        raise RuntimeError("no spectra parsed; is data/real/bronze-conservation present?")
    return writer.write()
