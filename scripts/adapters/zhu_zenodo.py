"""Bank for the aging EIS corpus (`data/real/zhu-zenodo/`).

Source: Zenodo `10.5281/zenodo.3633835`, the dataset of "Identifying
degradation patterns of lithium ion batteries from impedance
spectroscopy using machine learning". `EIS data.zip` holds 88 instrument
`.txt` files whose columns are:

    time_s  step  frequency_hz  Z'  Z''  |Z|  phase_deg

Each file stacks ~250-310 consecutive frequency sweeps of 60 points;
a new sweep starts when the frequency jumps back up (the instrument
sweeps downward). The adapter keeps complete sweeps only (exactly 60
points), drops the trailing partial, and labels each spectrum with its
file stem. `expression` stays empty (unlabeled aging corpus; the bank
feeds SSL pretraining). `Capacity data.zip` is companion material and is
not adapted here.
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "zhu-zenodo"
POINTS_PER_SWEEP = 60
SOURCE = (
    "Zenodo 10.5281/zenodo.3633835 (aging EIS, 88 files x ~250-310 "
    "sweeps x 60 frequencies; unlabeled)"
)


def _sweeps(text: str) -> list[list[tuple[float, float, float]]]:
    """Splits the instrument text into complete frequency sweeps."""
    rows: list[tuple[float, float, float]] = []
    for line in text.splitlines():
        fields = line.split()
        if len(fields) < 5:
            continue
        try:
            frequency, z_re, z_im = (float(fields[2]), float(fields[3]), float(fields[4]))
        except ValueError:
            continue
        rows.append((frequency, z_re, z_im))

    sweeps, current, previous = [], [], None
    for row in rows:
        if previous is not None and row[0] > previous:  # frequency reset
            sweeps.append(current)
            current = []
        current.append(row)
        previous = row[0]
    sweeps.append(current)
    return [s for s in sweeps if len(s) == POINTS_PER_SWEEP]


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "EIS data.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per complete 60-point sweep; label = source "
            "file stem (aging state/temperature/cell as named by the "
            "authors). Partial trailing sweeps are dropped. Unlabeled: "
            "truth expressions are empty."
        ),
    )
    spectra = 0
    with zipfile.ZipFile(archive) as bundle:
        names = sorted(
            name
            for name in bundle.namelist()
            if name.endswith(".txt") and "__MACOSX" not in name
        )
        for name in names:
            text = bundle.read(name).decode(errors="replace")
            stem = Path(name).stem
            for index, sweep in enumerate(_sweeps(text)):
                frequencies = [row[0] for row in sweep]
                impedance = [complex(row[1], row[2]) for row in sweep]
                writer.add(f"{stem}-{index:04d}", stem, frequencies, impedance)
                spectra += 1
    if spectra == 0:
        raise RuntimeError("no sweeps parsed; is data/real/zhu-zenodo present?")
    return writer.write()
