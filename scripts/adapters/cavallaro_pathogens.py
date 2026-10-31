"""Bank for the Listeria/E. coli electrochemical sensor set (Zenodo `10719208`).

Source: `data/real/cavallaro-pathogens/*.xlsx` — four VersaStudio
workbooks (one per analyte: E. coli mixture, Listeria LMCA2, A8 and
mixture). Each workbook carries three `Raw Data Export_rep N` sheets;
a sheet holds up to nine side-by-side blocks (`Baseline`, `Dose 1..9`)
with header `freq / Hz, Z / Ohm, Z' / Ohm, Z'' / Ohm, neg. Phase / °,
Cs / F, ...` and 85 points per block (40 kHz to 1 Hz). `Z''` is stored
capacitive positive (`neg. Phase = atan2(Z''col, Z')`), so the bank
negates it. Id and label are `<file>-rep<k>-<block>`; empty blocks
(e.g. `Dose 7..9` in some replicates) are skipped.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters cavallaro-pathogens
"""

from __future__ import annotations

import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "cavallaro-pathogens"
SOURCE = (
    "Zenodo 10.5281/zenodo.10719208 (Listeria / E. coli electrochemical "
    "sensor calibration; VersaStudio exports)"
)


def _file_key(stem: str) -> str:
    """`E coli_Calibration data_mixture` -> `e-coli-mixture`."""
    cleaned = stem.replace("Calibration data_", "")
    return re.sub(r"[^a-z0-9]+", "-", cleaned.lower()).strip("-")


def _block_label(title: str) -> str:
    """`Dose 3` -> `dose-3`."""
    return re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")


def _parse_sheet(rows: list[tuple], key: str, rep: str, writer: BankWriter) -> int:
    """Adds every block of one sheet; returns the block count."""
    found = 0
    for i, row in enumerate(rows):
        for j, cell in enumerate(row):
            if not isinstance(cell, str) or "freq" not in cell.lower() or "/ Hz" not in cell:
                continue
            title = ""
            for k in range(i - 1, max(i - 4, -1), -1):
                above = rows[k][j] if j < len(rows[k]) else None
                if isinstance(above, str) and above.strip():
                    title = above.strip()
                    break
            block = _block_label(title) or f"block-{j}"
            frequencies: list[float] = []
            impedance: list[complex] = []
            for data_row in rows[i + 1:]:
                value = data_row[j] if j < len(data_row) else None
                if value is None:
                    continue
                if not isinstance(value, (int, float)):
                    break
                z_re = data_row[j + 2] if j + 2 < len(data_row) else None
                z_im = data_row[j + 3] if j + 3 < len(data_row) else None
                if not isinstance(z_re, (int, float)) or not isinstance(z_im, (int, float)):
                    continue
                frequencies.append(float(value))
                impedance.append(complex(float(z_re), -float(z_im)))
            if frequencies:
                identifier = f"{key}-{rep}-{block}"
                writer.add(identifier, identifier, frequencies, impedance)
                found += 1
    return found


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per condition block (`Baseline`, `Dose 1..9`) "
            "of every replicate sheet, per analyte workbook. Stored "
            "`Z''` (capacitive positive) is negated so Z'' < 0."
        ),
    )
    count = 0
    for path in sorted(root.glob("*.xlsx")):
        key = _file_key(path.stem)
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for sheet_name in workbook.sheetnames:
            if not sheet_name.startswith("Raw Data Export"):
                continue
            rep = "rep" + sheet_name.rsplit(" ", 1)[-1]
            rows = [list(row) for row in workbook[sheet_name].iter_rows(values_only=True)]
            count += _parse_sheet(rows, key, rep, writer)
        workbook.close()
    if count == 0:
        raise RuntimeError("no EIS blocks parsed; is data/real/cavallaro-pathogens present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
