"""Bank for the perovskite solar-cell impedance in the dark (Zenodo `17358727`).

Source: `data/real/perovskite-urjc/Dataset.zip`, workbook
`Dataset/Data _Figure_S1_S2.xlsx`, sheet `IS dark` (Balaguera, Ghahremani
Rad, Uhl, Guerrero, Bisquert; CC BY 4.0): six spectra of one cell in the dark
at 0 to 1200 mV. Each spectrum is a block of columns
`Pt., Frequency, Z', Z'', Frequency (Hz), E', E''` headed by the source file
name; only `Frequency, Z', Z''` are used. `Z''` is the imaginary part with its
physical sign (the cell is capacitive at the highest frequency, which the
adapter checks). The `Figures 3b-e` sheet has no frequency axis and is not
used. Reading the workbook needs `openpyxl`. Sealed test 3 source; not a
development bank.
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "perovskite-urjc"
SOURCE = "Zenodo 10.5281/zenodo.17358727 (Balaguera et al., perovskite solar cell impedance in the dark, 0-1200 mV)"
WORKBOOK = "Dataset/Data _Figure_S1_S2.xlsx"


def build(out: Path) -> Path:
    import openpyxl  # only this adapter needs it

    with zipfile.ZipFile(DATA / SLUG / "Dataset.zip") as archive:
        book = openpyxl.load_workbook(io.BytesIO(archive.read(WORKBOOK)), read_only=True, data_only=True)
    rows = list(book["IS dark"].iter_rows(values_only=True))
    titles, header, body = rows[0], rows[1], rows[2:]
    writer = BankWriter(SLUG, SOURCE, out, notes="Sheet `IS dark`; one spectrum per bias; impedance in Ohm.")
    starts = [i for i, value in enumerate(titles) if isinstance(value, str) and value.endswith(".txt")]
    assert len(starts) == 6, starts
    for start in starts:
        assert header[start + 1] == "Frequency" and header[start + 2] == "Z'" and header[start + 3] == "Z''", header[start:start + 4]
        frequencies, impedance = [], []
        for row in body:
            f, zr, zi = row[start + 1], row[start + 2], row[start + 3]
            if f is None:
                continue
            frequencies.append(float(f))
            impedance.append(complex(float(zr), float(zi)))
        highest = max(range(len(frequencies)), key=frequencies.__getitem__)
        assert impedance[highest].imag < 0, f"{titles[start]}: highest-frequency point not capacitive"
        bias = titles[start].replace("IS_1 dark ", "").replace(".txt", "").replace(" ", "")
        writer.add(f"dark-{bias}", "dark", frequencies, impedance)
    return writer.write()
