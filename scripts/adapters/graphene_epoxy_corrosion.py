"""Bank for the graphene/waterborne-epoxy coating EIS (Zenodo `4985780`).

Source: `data/real/graphene-epoxy-corrosion/EIS-*.xlsx` — three
workbooks (`blank`, 0.25 wt% and 0.5 wt% graphene) with one sheet per
immersion time (`2h` ... `96h`). Each sheet carries a header row
(`Z' | -Z'' | Frequency | |Z|`) followed by 44-70 points (100 kHz to
~0.1 Hz; the frequency column is stored as text in part of the
sheets, and the columns are located by header). The stored `-Z''` is
capacitive positive and the bank negates it. Id and label are
`<coating>-<time>`; the polarization/absorption workbooks are not EIS.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters graphene-epoxy-corrosion
"""

from __future__ import annotations

import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "graphene-epoxy-corrosion"
SOURCE = (
    "Zenodo 10.5281/zenodo.4985780 (corrosion resistance of graphene/"
    "waterborne epoxy coatings; EIS per immersion time)"
)


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _coating(stem: str) -> str:
    """`EIS-0.5_wt%_GrEp` -> `0-5wt-grep`; `EIS-blank_waterborne_ep` -> `blank`."""
    text = stem.replace("EIS-", "").replace("_waterborne_ep", "")
    return _slug(text)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per coating and immersion time (three "
            "coatings x six times). Columns located by header (`Z'`, "
            "`-Z''`, `Frequency`); the text frequency column is parsed "
            "as float. Stored `-Z''` is negated so Z'' < 0."
        ),
    )
    count = 0
    for path in sorted((DATA / SLUG).glob("EIS-*.xlsx")):
        coating = _coating(path.stem)
        workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for sheet in workbook.worksheets:
            rows = [list(row) for row in sheet.iter_rows(values_only=True)]
            header = None
            for row in rows[:4]:
                if any(isinstance(cell, str) and cell.strip() == "Frequency" for cell in row):
                    header = row
                    break
            if header is None:
                continue
            try:
                frequency_column = next(
                    j for j, cell in enumerate(header)
                    if isinstance(cell, str) and cell.strip() == "Frequency"
                )
                re_column = next(
                    j for j, cell in enumerate(header)
                    if isinstance(cell, str) and cell.strip() == "Z'"
                )
                im_column = next(
                    j for j, cell in enumerate(header)
                    if isinstance(cell, str) and cell.strip() == "-Z''"
                )
            except StopIteration:
                continue  # sheet without the three EIS columns
            frequencies: list[float] = []
            impedance: list[complex] = []
            for row in rows[rows.index(header) + 1:]:
                if frequency_column >= len(row):
                    continue
                try:
                    frequency = float(row[frequency_column])
                    z_re = float(row[re_column])
                    minus_z_im = float(row[im_column])
                except (TypeError, ValueError):
                    continue
                frequencies.append(frequency)
                impedance.append(complex(z_re, -minus_z_im))
            if frequencies:
                identifier = f"{coating}-{_slug(sheet.title)}"
                writer.add(identifier, identifier, frequencies, impedance)
                count += 1
        workbook.close()
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/graphene-epoxy-corrosion present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
