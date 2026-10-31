"""Bank for the Mustafa LFP SoC dataset (`data/real/mustafa-lfp/`).

Source: Mendeley `10.17632/cb887gkmxw.2` ("SoC Estimation on Li-ion
Batteries - A New EIS-based Dataset for data-driven applications"),
11 cells (B01-B11, IFR14500 LFP), EIS at 10-90 % SoC with a Hioki
tester. Each EIS CSV carries a tester preamble, then:

    Frequency(Hz),R(ohm),X(ohm),V(V),T(deg C),Range(Ohm)

with 28 log-spaced frequencies per sweep. `R` is Z' and `X` is the
imaginary part as measured (capacitive arcs are negative). Capacity
measurement CSVs share the directories but carry a different header and
are skipped. `label` groups by `cell<Bxx>-soc<n>`; `id` keeps the test
number and file stem. Truth expressions stay empty (no circuit labels).
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "mustafa-lfp"
HEADER = "Frequency(Hz),R(ohm),X(ohm)"
SOURCE = (
    "Mendeley 10.17632/cb887gkmxw.2 (Mustafa et al., LFP IFR14500, 11 "
    "cells x 10-90 % SoC, Hioki EIS)"
)
SOC = re.compile(r"SoC_(\d+)")


def soc_from(path: Path) -> int:
    """SoC percentage encoded in the file name (0 when absent)."""
    match = SOC.search(path.stem)
    return int(match.group(1)) if match else 0


def _parse(path: Path) -> tuple[list[float], list[complex]] | None:
    """EIS rows of one tester CSV, or None when it is not an EIS file."""
    text = path.read_text(errors="replace")
    lines = text.splitlines()
    for index, line in enumerate(lines[:40]):
        if line.startswith(HEADER):
            rows = list(csv.reader(lines[index + 1 :]))
            frequencies, impedance = [], []
            for row in rows:
                if len(row) < 3 or not row[0].strip():
                    continue
                try:
                    frequencies.append(float(row[0]))
                    impedance.append(complex(float(row[1]), float(row[2])))
                except ValueError:
                    continue
            if frequencies:
                return frequencies, impedance
            return None
    return None


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per EIS CSV (28 frequencies, 0.01-1000 Hz); "
            "label = cell + SoC parsed from the file name. Capacity "
            "measurement CSVs in the same tree are skipped (different "
            "header). No circuit labels in the source."
        ),
    )
    count = 0
    for path in sorted(root.rglob("*.csv")):
        parsed = _parse(path)
        if parsed is None:
            continue
        frequencies, impedance = parsed
        parts = path.relative_to(root).parts
        cell = next((p for p in parts if re.fullmatch(r"B\d+", p)), parts[0])
        writer.add(
            f"{cell}-{path.stem}",
            f"{cell}-soc{soc_from(path):03d}",
            frequencies,
            impedance,
        )
        count += 1
    if count == 0:
        raise RuntimeError("no EIS CSVs found; is data/real/mustafa-lfp present?")
    return writer.write()
