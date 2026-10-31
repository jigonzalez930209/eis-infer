"""Bank for the MXene textrode skin-contact EIS (Zenodo `17691766`).

Source: `data/real/skin-contact-impedance/*.txt` and the one xlsx
without a txt twin (`3-electrode Mxene ecoflex on em...`). Companion of
`textrode-mxene` (same group): skin-contact impedance of MXene-Ecoflex
dry electrodes for sEMG, plus treated (`TA`) and reference variants.
Two txt layouts: `Frequency (Hz);Z (Ω);Z' (Ω);-Z'' (Ω);-Phase (°);
Time (s)` and the `Index;...` variant with decimal commas (`MX 7,5%
15mm`). The stored `-Z''` is positive (capacitive) and the bank negates
it; some high-frequency points keep a negative `Z'` from lead
inductance — recorded as measured.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters skin-contact-impedance
"""

from __future__ import annotations

import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "skin-contact-impedance"
SOURCE = (
    "Zenodo 10.5281/zenodo.17691766 (skin contact impedance of MXene-"
    "based Ecoflex dry electrodes for sEMG)"
)


def _slug(stem: str) -> str:
    """`TA -MX W-MX ECO sapndex black-0.1mm - 1` -> `ta-mx-w-mx-eco-sapndex-black-0-1mm-1`."""
    text = stem.replace("%", "pct").replace(",", "-")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _parse_txt(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one semicolon txt (with or without the `Index` column)."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    offset = 0
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        fields = line.split(";")
        if not fields:
            continue
        if fields[0].strip().lower().startswith("index"):
            offset = 1
            continue
        if len(fields) < offset + 3:
            continue
        try:
            frequency = float(fields[offset].replace(",", "."))
            z_re = float(fields[offset + 1].replace(",", "."))
            minus_z_im = float(fields[offset + 2].replace(",", "."))
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    return frequencies, impedance


def _parse_xlsx(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one skin-contact xlsx export (same columns as the txt)."""
    import openpyxl

    workbook = openpyxl.load_workbook(path, read_only=False, data_only=True)
    frequencies: list[float] = []
    impedance: list[complex] = []
    for row in workbook.active.iter_rows(values_only=True):
        values = list(row)
        try:
            frequency = float(values[0])
            z_re = float(values[1])
            minus_z_im = float(values[2])
        except (TypeError, ValueError, IndexError):
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    workbook.close()
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Skin-contact EIS of MXene-Ecoflex dry sEMG electrodes "
            "(reference, treated `TA`, 5%/7% and black variants), one "
            "spectrum per export; xlsx twins of the txt files are "
            "skipped. Stored `-Z''` (capacitive positive) is negated; "
            "negative high-frequency `Z'` from lead inductance is kept "
            "as measured."
        ),
    )
    count = 0
    for path in sorted(root.iterdir()):
        if path.suffix == ".txt":
            if path.stem.lower() == "readme":
                continue
            frequencies, impedance = _parse_txt(path)
        elif path.suffix == ".xlsx":
            if (root / f"{path.stem}.txt").exists():
                continue  # txt twin wins
            frequencies, impedance = _parse_xlsx(path)
        else:
            continue
        if not frequencies:
            continue
        writer.add(_slug(path.stem), _slug(path.stem), frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/skin-contact-impedance present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
