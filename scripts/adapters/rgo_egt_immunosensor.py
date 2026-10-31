"""Bank for the rGO electrolyte-gated transistor immunosensor (Zenodo `8138121`).

Source: `data/real/rgo-egt-immunosensor/EIS-functionalization-dataset.xlsx`
— three sheets (`Au`, `SAM`, `IFX+ETA`) with header
`Frequency, Z', -Z''` and 72 points (97 kHz to 0.12 Hz) on a reduced
graphene oxide electrolyte-gated transistor: bare gold, after the SAM
and after interface/antibody functionalization (TNF-alpha biosensor
calibration companion). The stored `-Z''` is positive (capacitive) and
the bank negates it into `Z'' < 0`. The other workbooks of the record
are transistor transfer curves, not EIS.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters rgo-egt-immunosensor
"""

from __future__ import annotations

import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "rgo-egt-immunosensor"
SOURCE = (
    "Zenodo 10.5281/zenodo.8138121 (reduced graphene oxide electrolyte-"
    "gated transistor immunosensor; EIS during functionalization)"
)

WORKBOOK = "EIS-functionalization-dataset.xlsx"


def _slug(title: str) -> str:
    """`IFX+ETA` -> `ifx-eta`."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    path = DATA / SLUG / WORKBOOK
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per functionalization state (Au, SAM, "
            "IFX+ETA); stored `-Z''` (capacitive positive) is negated so "
            "Z'' < 0. The transistor transfer curves are not EIS and "
            "stay out of the bank."
        ),
    )
    count = 0
    for sheet in workbook.worksheets:
        label = _slug(sheet.title)
        frequencies: list[float] = []
        impedance: list[complex] = []
        for row in sheet.iter_rows(values_only=True):
            try:
                frequency = float(row[0])
                z_re = float(row[1])
                minus_z_im = float(row[2])
            except (TypeError, ValueError, IndexError):
                continue
            frequencies.append(frequency)
            impedance.append(complex(z_re, -minus_z_im))
        if frequencies:
            writer.add(label, label, frequencies, impedance)
            count += 1
    workbook.close()
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/rgo-egt-immunosensor present?")
    return writer.write()
