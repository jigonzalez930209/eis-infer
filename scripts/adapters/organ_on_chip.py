"""Bank for the organ-on-chip barrier toolkit (Zenodo `17085953`).

Source: `data/real/organ-on-chip/EIS Analysis.zip` — ZView ASCII `.z`
files (Scribner/ZPlot) of tissue-barrier chips (`CRU006-Device1-01-`…).
The table after the `End Comments` marker has columns
`Freq(Hz) Ampl Bias Time(Sec) Z'(a) Z''(b) Aux Err Range`; the adapter
reads `Freq`, `Z'` and `Z''` (36 points per file). Files are grouped by
device (`CRU006-Device1`) as the label; the trailing index is the time
point of the barrier maturation series.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "organ-on-chip"
SOURCE = (
    "Zenodo 10.5281/zenodo.17085953 (organ-on-chip tissue-barrier CPE "
    "toolkit; ZView ASCII EIS)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "EIS Analysis.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per ZView file (36 points); label = device "
            "(CRU006-Device1), id = file stem (the trailing index is the "
            "time point of the maturation series). Z'' as measured."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".z"))
        for name in names:
            stem = Path(name).stem
            rows = []
            for line in bundle.read(name).decode(errors="replace").splitlines():
                fields = line.split("\t")
                if len(fields) < 6:
                    continue
                try:
                    frequency = float(fields[0])
                    z_re = float(fields[4])
                    z_im = float(fields[5])
                except ValueError:
                    continue
                rows.append((frequency, z_re, z_im))
            if not rows:
                continue
            label = "-".join(stem.split("-")[:2])
            writer.add(
                stem,
                label,
                [row[0] for row in rows],
                [complex(row[1], row[2]) for row in rows],
            )
            count += 1
    if count == 0:
        raise RuntimeError("no .z spectra parsed; is data/real/organ-on-chip present?")
    return writer.write()
