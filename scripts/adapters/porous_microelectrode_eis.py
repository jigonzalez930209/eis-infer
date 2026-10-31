"""Bank for the porous microelectrode PEIS (Zenodo `18184436`).

Source: `data/real/porous-microelectrode-eis/EIS.zip` — nine EC-Lab
ASCII `.mpt` exports (`EIS_1 (1..9).mpt`) of a rapid-prototyped
3D well-shaped porous microelectrode. EC-Lab ASCII uses tab-separated
columns with decimal commas; the table starts at the `freq/Hz` header
and carries `Re(Z)/Ohm` and `-Im(Z)/Ohm` (capacitive positive, so the
bank negates it). The companion archives (pore characterization,
cell recordings) are not EIS and are not fetched.
"""

from __future__ import annotations

import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "porous-microelectrode-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.18184436 (3D porous microelectrode; EC-Lab "
    "PEIS characterization)"
)

ARCHIVE = "EIS.zip"


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One PEIS spectrum per EC-Lab ASCII export (nine repeat "
            "measurements of the microelectrode). Decimal commas are "
            "normalized; stored `-Im(Z)` is negated so Z'' < 0."
        ),
    )
    count = 0
    with zipfile.ZipFile(DATA / SLUG / ARCHIVE) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".mpt"))
        for name in names:
            text = bundle.read(name).decode(errors="replace")
            frequencies: list[float] = []
            impedance: list[complex] = []
            started = False
            for line in text.splitlines():
                fields = line.split("\t")
                if not started:
                    started = any(field.startswith("freq/Hz") for field in fields)
                    continue
                if len(fields) < 3:
                    continue
                try:
                    frequency = float(fields[0].replace(",", "."))
                    z_re = float(fields[1].replace(",", "."))
                    minus_z_im = float(fields[2].replace(",", "."))
                except ValueError:
                    continue
                frequencies.append(frequency)
                impedance.append(complex(z_re, -minus_z_im))
            if not frequencies:
                continue
            stem = Path(name).stem
            writer.add(stem, _slug(stem), frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no PEIS parsed; is data/real/porous-microelectrode-eis present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
