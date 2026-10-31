"""Bank for the EIS-under-gas-evolution set (Zenodo `21890823`).

Source: `data/real/gas-evolution-eis/Dataset_Seidenberg_et_al_Impedance_
Gas_Evolution.zip` — `Raw Data/V{1,2}/CSV Data/*_PEIS_*.mpt.csv`, four
EC-Lab ASCII PEIS exports (39 points, 200 kHz to ~0.1 Hz) of the two
cells (C01, C04) before and after the gas-evolution protocol of the
companion article. The EC-Lab CSV conversion breaks the third header
into `#NAME?`; it holds `-Im(Z)` (validated against |Z|), so the bank
negates it. The OCV/MB/CP exports of the same sequence are not EIS.
"""

from __future__ import annotations

import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "gas-evolution-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.21890823 (physically motivated impedance "
    "expressions for EIS under gas evolution; experimental data)"
)

ARCHIVE = "Dataset_Seidenberg_et_al_Impedance_Gas_Evolution.zip"
HEADER = "freq/Hz"


def _label(stem: str) -> str:
    """`2026-01-21_BC_SVT_02_PEIS_C01` -> `c01-pre` (06 -> post)."""
    cell = re.search(r"C(\d\d)", stem)
    stage = "post" if "_06_PEIS_" in stem else "pre"
    return f"{('c' + cell.group(1)) if cell else stem}-{stage}"


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Four PEIS spectra (cells C01/C04 before and after the gas-"
            "evolution protocol); the broken `#NAME?` column holds "
            "`-Im(Z)` and is negated. MB/CP/OCV exports are not EIS."
        ),
    )
    count = 0
    with zipfile.ZipFile(DATA / SLUG / ARCHIVE) as bundle:
        names = sorted(
            name
            for name in bundle.namelist()
            if "_PEIS_" in name and name.endswith(".mpt.csv")
        )
        for name in names:
            text = bundle.read(name).decode(errors="replace")
            frequencies: list[float] = []
            impedance: list[complex] = []
            started = False
            for line in text.splitlines():
                if not started:
                    started = line.startswith(HEADER)
                    continue
                fields = line.split(";")
                if len(fields) < 3:
                    continue
                try:
                    frequency = float(fields[0])
                    z_re = float(fields[1])
                    minus_z_im = float(fields[2])
                except ValueError:
                    continue
                if frequency <= 0:
                    continue
                frequencies.append(frequency)
                impedance.append(complex(z_re, -minus_z_im))
            if not frequencies:
                continue
            stem = Path(name).name.replace(".mpt.csv", "")
            writer.add(stem, _label(stem), frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no PEIS parsed; is data/real/gas-evolution-eis present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
