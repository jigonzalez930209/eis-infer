"""Bank for the multi-stage aging EIS set (`data/real/multistage-aging/`).

Source: Mendeley `10.17632/mn9fb7xdx6.3` ("A multi-stage lithium-ion
battery aging dataset using various commercial cells", 334 MB). Inside
`DIB_Data/DIB_Data.zip`, `DIB_Data/.csvfiles/EIS_Test/*.xls` holds 362
old-format Excel files, one EIS sweep each (61 points), three columns:
`frequency_hz, Z', Z''` (Z'' as measured). File names encode the
condition — `Cell02_95SOH_15degC_05SOC_9505.xls` = cell 2 at 95 % SOH,
15 degC and 5 % SOC — which becomes the label.

Runs under the Autoeis venv (xlrd was added there for `.xls`):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters multistage-aging
"""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "multistage-aging"
SOURCE = (
    "Mendeley 10.17632/mn9fb7xdx6.3 (multi-stage aging of various "
    "commercial cells; EIS per SOH/temperature/SOC)"
)
NAME = re.compile(r"Cell(\d+)_(\d+)SOH_(\d+)degC_(\d+)SOC")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import xlrd

    archive = DATA / SLUG / "DIB_Data" / "DIB_Data.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per EIS_Test .xls (61 points, three columns: "
            "frequency, Z', Z''). Label = cell/SOH/temperature/SOC "
            "parsed from the file name. Only the EIS_Test directory is "
            "adapted; the capacity-check CSVs of the same archive are "
            "cycling data, not spectra."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        names = sorted(
            name
            for name in bundle.namelist()
            if "/EIS_Test/" in name and name.endswith(".xls")
        )
        for name in names:
            stem = Path(name).stem
            sheet = xlrd.open_workbook(file_contents=bundle.read(name)).sheet_by_index(0)
            frequencies, impedance = [], []
            for row in range(sheet.nrows):
                try:
                    frequency = float(sheet.cell_value(row, 0))
                    z_re = float(sheet.cell_value(row, 1))
                    z_im = float(sheet.cell_value(row, 2))
                except (ValueError, IndexError):
                    continue
                frequencies.append(frequency)
                impedance.append(complex(z_re, z_im))
            if not frequencies:
                continue
            match = NAME.match(stem)
            label = (
                f"cell{match.group(1)}-{match.group(2)}soh-{match.group(3)}degc-"
                f"{match.group(4)}soc"
                if match
                else stem
            )
            writer.add(stem, label, frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no EIS_Test workbooks parsed; is data/real/multistage-aging present?")
    return writer.write()
