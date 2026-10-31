"""Bank for the AutoECM unlabeled corpus (`data/real/batterydev/`).

`unlabeled_data.csv` (18 568 rows, `,freq,Z`) is the unlabeled half of
the BatteryDEV/QuantumScape files: same generator as the labelled set
but **no circuit labels**. Its `freq` list is in **rad/s** (first value
0.06283 = 2*pi*0.01, largest 6.283e6 = 2*pi*1e6); the adapter converts
to Hz (`f = w / 2*pi`) per the bank contract. The conversion here is
the physically correct reading and the manifest records it.

One spectrum per row, 48 points, no labels: `expression` stays empty.
The bank is 60 MB and git-ignored (regenerated in seconds).
"""

from __future__ import annotations

import ast
import csv
import math
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "batterydev-unlabeled"
SOURCE = (
    "BatteryDEV/AutoECM unlabeled_data.csv (18 568 real spectra, no "
    "labels; the generator's semi-supervised complement)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "row i of data/real/batterydev/unlabeled_data.csv -> "
            "spectrum-XXXXX. freq is stored in rad/s and converted to Hz "
            "(f = w/2*pi). "
            "Unlabeled: expressions are empty."
        ),
    )
    path = DATA / "batterydev" / "unlabeled_data.csv"
    with path.open() as handle:
        for index, row in enumerate(csv.DictReader(handle)):
            omega = ast.literal_eval(row["freq"])
            impedance = ast.literal_eval(row["Z"])
            frequencies = [value / (2 * math.pi) for value in omega]
            writer.add(
                f"spectrum-{index:05d}",
                "unlabeled",
                frequencies,
                [complex(value) for value in impedance],
            )
    return writer.write()
