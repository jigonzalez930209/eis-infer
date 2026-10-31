"""Bank for the 54-cell 21700 NMC811 dataset (`data/real/zenodo-21700-eis/`).

Source: Zenodo `10.5281/zenodo.15422339` ("EIS data of 54 21700 cells",
CC-BY): one CSV per cell (`ID01.csv`..`ID54.csv`) with columns
`Frequency_Hz, Real_Ohm, Imag_Ohm` (44 points, 10 kHz down to 0.05 Hz,
measured in galvanostatic mode at 30 % SoC). `Imag_Ohm` is the signed
imaginary part as measured (small positive inductive tail at high
frequency, negative capacitive arc at low frequency). The material
difference of interest is cell-to-cell: 54 physical cells of one batch,
so each cell is its own label.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "zenodo-21700-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.15422339 (54 x 21700 NMC811 cells, EIS at "
    "30 % SoC, Keysight Scienlab, CC-BY)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per cell (44 points, 10 kHz-0.05 Hz). "
            "Imag_Ohm is the signed imaginary part as measured. Each "
            "cell is its own label: the value of the set is the "
            "cell-to-cell spread of one batch."
        ),
    )
    count = 0
    for path in sorted(root.glob("ID*.csv")):
        with path.open() as handle:
            rows = list(csv.DictReader(handle))
        frequencies = [float(row["Frequency_Hz"]) for row in rows]
        impedance = [
            complex(float(row["Real_Ohm"]), float(row["Imag_Ohm"])) for row in rows
        ]
        writer.add(path.stem, path.stem, frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no ID*.csv found; is data/real/zenodo-21700-eis present?")
    return writer.write()
