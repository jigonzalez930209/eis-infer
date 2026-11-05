"""Bank for the 64 Ah pouch-cell EIS set (Zenodo `17746533`).

Source: `data/real/pouch-wind-64ah/EIS.zip` (J. Wind et al., NMC/graphite
pouch cell; CC BY 4.0): one Zahner export per temperature
(`EIS/EIS_<T>oC_info*.txt`), a header followed by the table
`number, frequency (Hz), impedance, phase/rad, phase/deg, impedance',
impedance'', time, significance`. `impedance''` is the imaginary part with
its physical sign; the adapter checks it against the phase column at every
point. Sealed test 3 source; not a development bank.
"""

from __future__ import annotations

import io
import math
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "pouch-wind-64ah"
SOURCE = "Zenodo 10.5281/zenodo.17746533 (Wind et al., 64 Ah NMC/graphite pouch cell, EIS at 0-45 degC)"


def parse(text: str) -> tuple[list[float], list[complex]]:
    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith("number\tfrequency"))
    frequencies, impedance = [], []
    for line in lines[start + 1:]:
        fields = line.split("\t")
        if len(fields) < 7 or not fields[0].strip():
            continue
        f = float(fields[1])
        phase = float(fields[3])
        z = complex(float(fields[5]), float(fields[6]))
        assert math.copysign(1, z.imag) == math.copysign(1, phase) or abs(z.imag) < 1e-12, (f, z, phase)
        frequencies.append(f)
        impedance.append(z)
    return frequencies, impedance


def build(out: Path) -> Path:
    writer = BankWriter(SLUG, SOURCE, out, notes="One spectrum per temperature export; impedance in Ohm.")
    with zipfile.ZipFile(DATA / SLUG / "EIS.zip") as archive:
        names = sorted(n for n in archive.namelist() if n.endswith(".txt"))
        assert names, "no EIS export in the archive"
        for name in names:
            text = io.TextIOWrapper(archive.open(name), encoding="utf-8", errors="strict").read()
            frequencies, impedance = parse(text)
            assert len(frequencies) >= 10, (name, len(frequencies))
            stem = Path(name).stem.replace("EIS_", "").replace("_info", "")
            writer.add(stem, "pouch", frequencies, impedance)
    return writer.write()
