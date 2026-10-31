"""Bank for the OECT interleukin-6 aptasensor impedance (Zenodo `10053241`).

Source: `data/real/oect-il6/Data.zip` ->
`Figure 3/Figure 3_Impedance_data.xlsx` — two side-by-side blocks
(`AuNp/PEDOT:PSS` and `Aptamer/AuNp/PEDOT:PSS`) with header
`Freq/Hz, Re(Z)/Ohm, -Im(Z)/Ohm, |Z|/Ohm, Phase/deg` and 72 points
(97 kHz to 0.1 Hz). `-Im(Z)` is stored positive (capacitive) and the
bank negates it into `Z'' < 0`. The figure is the interface
characterization of the OECT aptasensor; the transistor/CV figures in
the same zip are not EIS.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters oect-il6
"""

from __future__ import annotations

import io
import re
import zipfile

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "oect-il6"
SOURCE = (
    "Zenodo 10.5281/zenodo.10053241 (OECT aptasensor for interleukin-6; "
    "electrode interface impedance)"
)

MEMBER = "Figure 3/Figure 3_Impedance_data.xlsx"


def _label(title: str) -> str:
    """`Aptamer/AuNp/PEDOT:PSS` -> `aptamer-aunp-pedot-pss`."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    with zipfile.ZipFile(DATA / SLUG / "Data.zip") as bundle:
        raw = bundle.read(MEMBER)
    workbook = openpyxl.load_workbook(io.BytesIO(raw), read_only=True, data_only=True)
    rows = [list(row) for row in workbook.active.iter_rows(values_only=True)]
    workbook.close()

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Two interface spectra of the OECT aptasensor (AuNP and "
            "aptamer-modified AuNP PEDOT:PSS). Stored `-Im(Z)` "
            "(capacitive positive) is negated so Z'' < 0."
        ),
    )
    count = 0
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            if cell != "Freq/Hz":
                continue
            title = ""
            for k in range(max(i - 1, 0), i + 1):
                for c in range(j, min(j + 5, len(rows[k]))):
                    candidate = rows[k][c]
                    if isinstance(candidate, str) and candidate.strip() and candidate != "Freq/Hz":
                        title = candidate.strip()
                        break
                if title:
                    break
            if not title:
                continue
            label = _label(title)
            frequencies: list[float] = []
            impedance: list[complex] = []
            for data_row in rows[i + 1:]:
                if j + 2 >= len(data_row):
                    continue
                try:
                    frequency = float(data_row[j])
                    z_re = float(data_row[j + 1])
                    minus_z_im = float(data_row[j + 2])
                except (TypeError, ValueError):
                    continue
                frequencies.append(frequency)
                impedance.append(complex(z_re, -minus_z_im))
            if frequencies:
                writer.add(label, label, frequencies, impedance)
                count += 1
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/oect-il6 present?")
    return writer.write()
