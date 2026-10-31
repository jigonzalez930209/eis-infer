"""Bank for the RealHyFC PEM stack EIS (`data/real/realhyfc-pem/`).

Source: Zenodo `10.5281/zenodo.19068126` (RealHyFC; `EIS.zip` holds 30
instrument `.txt` files, one per repetition/condition). Each file has a
header (`Potential`, `Current`, `Temperature`, `area/cm^2`) and an
`Impedance samples` table:

    Number  Frequency/Hz  impedance/Ohm  Phase/deg  Significance ...

with 46 points per sweep; the complex impedance is rebuilt as
`z = |Z| · exp(j·phase)` (the phase is negative for capacitive arcs).
The folder name encodes the operating point (`25A_6-3A_ampl_101_tst` =
25 A base, 6.3 A amplitude, 101 % stoichiometry test); it becomes the
label.
"""

from __future__ import annotations

import cmath
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "realhyfc-pem"
SOURCE = (
    "Zenodo 10.5281/zenodo.19068126 (RealHyFC PEM stack: cell-level EIS "
    "per operating point)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "EIS.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per instrument file (46 points); "
            "z = |Z|*exp(j*phase) from the impedance/phase columns. "
            "Label = operating-point folder; id = folder + file stem. "
            "The spatially resolved maps and the pulse CSVs are "
            "companion material, not spectra."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".txt"))
        for name in names:
            text = bundle.read(name).decode(errors="replace")
            condition = Path(name).parent.name
            frequencies, impedance = [], []
            in_table = False
            for line in text.splitlines():
                if line.strip().startswith("Number"):
                    in_table = True
                    continue
                if not in_table:
                    continue
                fields = line.split()
                if len(fields) < 4:
                    continue
                try:
                    frequency = float(fields[1])
                    magnitude = float(fields[2])
                    phase = float(fields[3])
                except ValueError:
                    continue
                frequencies.append(frequency)
                impedance.append(cmath.rect(magnitude, phase * 3.141592653589793 / 180))
            if not frequencies:
                continue
            writer.add(f"{condition}-{Path(name).stem}", condition, frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no EIS tables parsed; is data/real/realhyfc-pem present?")
    return writer.write()
