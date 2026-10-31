"""Bank for the Buchicchio all-SoC companion (`data/real/buchicchio-allsoc/`).

Source: Mendeley `10.17632/ch3sydbbrg.2` (companion of the Buchicchio
multi-sine dataset; 13 Li-ion cells, EIS at all SoC). Each
`EIS_BATT_<n>_ALL_SOC.csv` holds one column per SoC level (10 columns)
and one row per frequency (14 rows), with MATLAB-style complex numbers
(`...-0.0047i`). The file carries no frequency column: the adapter uses
the 14-frequency grid of the companion dataset (`frequencies.csv` of
`data/real/buchicchio`, 0.05 Hz-1 kHz, ascending) and treats the rows in
file order (the first row carries the largest |Z|, consistent with the
lowest frequency). Column order is taken as ascending SoC 10..100 % (the
file has no explicit map); the manifest records the assumption.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "buchicchio-allsoc"
SOURCE = (
    "Mendeley 10.17632/ch3sydbbrg.2 (Buchicchio companion: 13 cells, EIS "
    "at all SoC; same instrument grid as mbv3bx847g)"
)
COMPANION = (
    "buchicchio/Dataset on broadband Electrochemical Impedance "
    "Spectroscopy of Lithium-Ion Batteries for Different Values of the "
    "State of Charge/frequencies.csv"
)


def _complex(text: str) -> complex:
    """Parses MATLAB-style `a+bi` numbers.

    One cell of the source carries a stray leading `w`
    (`w0.0817...-0.0045...i`, an export artefact); leading letters are
    stripped so that cell parses too.
    """
    body = text.strip()
    while body and body[0].isalpha():
        body = body[1:]
    return complex(body.replace("i", "j"))


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG / "ch3sydbbrg-2"
    with (DATA / COMPANION).open() as handle:
        frequencies = sorted(
            float(row["FREQUENCY_VALUE"]) for row in csv.DictReader(handle)
        )
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Rows are the 14-frequency grid of the companion multi-sine "
            "dataset (ascending); columns are the SoC levels in file "
            "order, labelled soc010..soc100 (ascending SoC is the "
            "working assumption: the file carries no map). Complex values "
            "use MATLAB's `i`."
        ),
    )
    count = 0
    for path in sorted(root.glob("EIS_BATT_*_ALL_SOC.csv")):
        cell = path.stem.replace("EIS_BATT_", "").replace("_ALL_SOC", "")
        rows = [
            [value for value in line.strip().split(",") if value]
            for line in path.read_text().splitlines()
            if line.strip()
        ]
        if len(rows) != len(frequencies):
            raise RuntimeError(
                f"{path.name}: {len(rows)} rows vs {len(frequencies)} frequencies"
            )
        columns = len(rows[0])
        for column in range(columns):
            soc = 10 * (column + 1)
            impedance = [_complex(row[column]) for row in rows]
            writer.add(
                f"cell{cell}-soc{soc:03d}",
                f"cell{cell}-soc{soc:03d}",
                frequencies,
                impedance,
            )
            count += 1
    if count == 0:
        raise RuntimeError("no all-SoC CSVs found; is data/real/buchicchio-allsoc present?")
    return writer.write()
