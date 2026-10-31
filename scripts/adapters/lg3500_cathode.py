"""Bank for the LG-3500 cathode EIS set (`data/real/lg3500-cathode-eis/`).

Source: Zenodo `10.5281/zenodo.15536917` (INR18650-LG-3500-MJ1 cathode,
74 raw EIS CSVs). Header: `,f,abs,phase,Zreal,-Zimag` — 69 log-spaced
frequencies from 0.01 Hz (the `-Zimag` column is the plotted quantity,
so the bank stores `z_im = -(-Zimag)`).

File names encode the experiment:
`08e_nmc_discharge_25t_000_0025_SOC-20eis.csv` =
cell `08e`, NMC cathode, discharge, 25 degC, step 25, at 20 % SoC.
The label keeps that stem (minus the trailing `eis`); each file is one
half-cell spectrum, which is the heterogeneity this source adds
(electrode-level, not full-cell).
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "lg3500-cathode-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.15536917 (INR18650-LG-3500-MJ1 cathode, raw "
    "EIS per condition)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per CSV (69 frequencies, 0.01 Hz upwards). The "
            "source column `-Zimag` is the plotted quantity: the bank "
            "stores z_im = -(-Zimag). Labels keep the experiment stem "
            "(cell, chemistry, operation, temperature, SOC)."
        ),
    )
    count = 0
    for path in sorted(root.glob("*.csv")):
        with path.open() as handle:
            rows = list(csv.DictReader(handle))
        frequencies = [float(row["f"]) for row in rows]
        impedance = [
            complex(float(row["Zreal"]), -float(row["-Zimag"])) for row in rows
        ]
        label = path.stem.removesuffix("eis").rstrip("_-")
        writer.add(path.stem, label, frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no cathode CSVs found; is data/real/lg3500-cathode-eis present?")
    return writer.write()
