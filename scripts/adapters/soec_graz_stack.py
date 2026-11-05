"""Bank for the Graz SOEC stack impedance set (Mendeley `n78tkm784n`).

Source: `data/real/soec-graz-stack/Impedance_data.csv` (Königshofer, Nusev,
Boskoski, Juricic, Subotic; CC BY 4.0): one cell of a ten-layer solid oxide
electrolysis stack under 100 operating conditions listed in
`Operating_conditions.csv`. The table holds 100 column triples
`F_i [Hz], Zr_i [Ohm.cm2], Zi_i [Ohm.cm2]`, padded with empty cells. `Zi` is
the imaginary part with its physical sign (positive at the inductive high-
frequency end, negative over the electrode arcs); the adapter checks that every
spectrum has a capacitive part. Impedance stays area-specific (Ohm cm2).
Sealed test 3 source; not a development bank.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "soec-graz-stack"
SOURCE = (
    "Mendeley 10.17632/n78tkm784n.1 (Graz ten-layer SOEC stack, one cell, "
    "100 operating conditions; area-specific impedance)"
)


def build(out: Path) -> Path:
    table = DATA / SLUG / "Impedance_data.csv"
    conditions_path = DATA / SLUG / "Operating_conditions.csv"
    with table.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))
    header, body = rows[0], rows[1:]
    with conditions_path.open(encoding="utf-8-sig", newline="") as handle:
        conditions = {row[0]: row for row in csv.reader(handle, delimiter=";")}
    writer = BankWriter(SLUG, SOURCE, out, notes=(
        "One spectrum per operating condition (Operating_conditions.csv: steam/air "
        "flows, H2O/H2 fractions, air-outlet temperature, current density). "
        "Impedance in Ohm cm2."))
    for index in range(100):
        column = 1 + 3 * index
        number = str(index + 1)
        assert header[column].startswith(f"F_{number} "), header[column]
        assert header[column + 2].startswith(f"Zi_{number} "), header[column + 2]
        frequencies, impedance = [], []
        for row in body:
            cells = row[column:column + 3]
            if not any(cell.strip() for cell in cells):
                continue
            f, zr, zi = (float(cell) for cell in cells)
            frequencies.append(f)
            impedance.append(complex(zr, zi))
        assert len(frequencies) >= 10, (number, len(frequencies))
        assert min(z.imag for z in impedance) < 0, f"condition {number}: no capacitive point"
        condition = conditions[number]
        writer.add(f"condition-{index + 1:03d}", f"j{condition[6]}mAcm2", frequencies, impedance)
    return writer.write()
