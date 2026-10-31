"""Bank for the ammonia gas-sensor EIS set (Zenodo `20341379`).

Source: `data/real/ammonia-gas-sensor/AS48_ASR-sel.zip` — 83 CSV
exports of the Fe3O4@MoS2/MoO3/rGO nanocomposite ammonia sensor at
room temperature (`EIS AS48-rGO-Fe-MoS2 KBI2 100C <gas>_<bias> DC-*.csv`).
Header `No.,FREQUENCY(Hz),Rp,X` with 201 points (1 Hz to 200 kHz);
`Rp` is the real part and `X` the imaginary part as measured (the
column is kept as stored, mostly capacitive-negative). Label =
`<gas>-<bias>` (e.g. `nh3-1v`, `n2-1v`, `syntair-1v`).

Runs under the system interpreter (csv/zip only):

    python3 -m scripts.adapters ammonia-gas-sensor
"""

from __future__ import annotations

import csv
import io
import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "ammonia-gas-sensor"
SOURCE = (
    "Zenodo 10.5281/zenodo.20341379 (Fe3O4@MoS2/MoO3/rGO nanocomposite "
    "ammonia gas sensor; EIS at 100 C under N2/NH3/synthetic air)"
)

ARCHIVE = "AS48_ASR-sel.zip"


def _label(stem: str) -> str:
    """`EIS AS48-rGO-Fe-MoS2 KBI2 100C NH3_1V DC-m25` -> `nh3-1v`."""
    match = re.search(r"(N2|NH3|SyntAir)_([0-9.]+V)", stem, re.IGNORECASE)
    if match:
        return f"{match.group(1).lower()}-{match.group(2).lower()}"
    return re.sub(r"[^a-z0-9]+", "-", stem.lower()).strip("-")


def _parse_export(text: str) -> tuple[list[float], list[complex]]:
    """Parses one `No.,FREQUENCY(Hz),Rp,X` table."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    for fields in csv.reader(io.StringIO(text)):
        if len(fields) < 4:
            continue
        try:
            frequency = float(fields[1])
            z_re = float(fields[2])
            z_im = float(fields[3])
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, z_im))
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per EIS export (83 CSV; N2 / NH3 / synthetic "
            "air at 100 C, different DC bias and runs). `Rp` and `X` are "
            "kept as stored (X mostly capacitive-negative)."
        ),
    )
    count = 0
    with zipfile.ZipFile(DATA / SLUG / ARCHIVE) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".csv"))
        for name in names:
            stem = Path(name).stem
            frequencies, impedance = _parse_export(
                bundle.read(name).decode(errors="replace")
            )
            if not frequencies:
                continue
            writer.add(stem, _label(stem), frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no EIS CSV parsed; is data/real/ammonia-gas-sensor present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
