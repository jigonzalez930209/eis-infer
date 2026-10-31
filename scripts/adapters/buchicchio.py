"""BatteryDEV-style bank for the Buchicchio ICR18650-26J multi-sine dataset.

Source: `data/real/buchicchio/` (Mendeley `10.17632/mbv3bx847g.3`,
fetched by `scripts/fetch_datasets.py`). The extract holds:

- `frequencies.csv`: `FREQUENCY_ID,FREQUENCY_VALUE` (14 frequencies,
  0.05 Hz - 1 kHz);
- `impedance.csv`: `MEASURE_ID,SOC,BATTERY_ID,FREQUENCY_ID,
  IMPEDANCE_VALUE` (a Python complex string), 3 360 rows = 24 measures
  (4 cells x 6 repetitions) x 10 SoC x 14 frequencies.

A bank spectrum is one `(cell, SoC, repetition)` sweep of 14 points;
`label` groups by `cell<id>-soc<soC>`. The dataset's own ECM fit (inside
the zip) is not wired into `params.csv` yet; `expression` is empty.
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "buchicchio"
EXTRACT = (
    "Dataset on broadband Electrochemical Impedance Spectroscopy of "
    "Lithium-Ion Batteries for Different Values of the State of Charge"
)
SOURCE = (
    "Mendeley 10.17632/mbv3bx847g.3 (Buchicchio et al., ICR18650-26J "
    "multi-sine EIS, 4 cells x 10 SoC x 6 reps)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG / EXTRACT
    frequency_of = {}
    with (root / "frequencies.csv").open() as handle:
        for row in csv.DictReader(handle):
            frequency_of[row["FREQUENCY_ID"]] = float(row["FREQUENCY_VALUE"])

    spectra: dict[tuple[str, int], dict[str, complex]] = {}
    with (root / "impedance.csv").open() as handle:
        for row in csv.DictReader(handle):
            key = (row["MEASURE_ID"], int(row["SOC"]))
            spectra.setdefault(key, {})[row["FREQUENCY_ID"]] = complex(
                row["IMPEDANCE_VALUE"]
            )

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per (cell, SoC, repetition); labels group by "
            "cell and SoC. Impedance values are the complex strings of "
            "impedance.csv; the frequency map is frequencies.csv. The "
            "dataset's published ECM fit is a single study-wide model, "
            "so truth expressions stay empty."
        ),
    )
    for (measure_id, soc), points in sorted(
        spectra.items(), key=lambda item: (item[0][0], item[0][1])
    ):
        battery = measure_id.split("_")[0]
        ids = sorted(points, key=int)
        frequencies = [frequency_of[fid] for fid in ids]
        impedance = [points[fid] for fid in ids]
        writer.add(
            f"{measure_id}-soc{soc:03d}",
            f"cell{battery}-soc{soc:03d}",
            frequencies,
            impedance,
        )
    return writer.write()
