"""Bank for the SiOx-CVD + PDMS coating set (Zenodo `18494794`).

Source: `data/real/siox-pdms/raw experimental data.zip` → `raw
experimental data/Electrochemistry/EIS (used for circuit fitting)/
<coating>/*.DTA` — 13 Zahner (IFC1000) potentiostatic EIS exports of the
coatings on additively manufactured AlSi10Mg (reference, PDMS,
SiOx-CVD and SiOx-CVD+PDMS) in 0.1 M NaCl. The `.DTA` files are Zahner
"EXPLAIN" tables: the `ZCURVE` section after the metadata header has
`Pt, Time, Freq, Zreal, Zimag, ...` tabs; Z'' is already signed
(capacitive-negative). The sibling `.DTA` files are chronoamperometry /
LSV and the `.vms`/`.dpt`/`.db` files belong to the XPS and PM-IRRAS
sets, so only the fitting directory enters the bank.
"""

from __future__ import annotations

import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "siox-pdms"
SOURCE = (
    "Zenodo 10.5281/zenodo.18494794 (SiOx-CVD + PDMS coatings on "
    "AlSi10Mg; Zahner potentiostatic EIS, 0.1 M NaCl)"
)

# coating folder -> label
LABELS = {
    "Reference": "reference",
    "PDMS": "pdms",
    "SiOx-CVD": "siox-cvd",
    "SiOx-CVD+PDMS": "siox-cvd+pdms",
}


def _parse_zahner(text: str) -> tuple[list[float], list[complex]]:
    """Parses the `ZCURVE` table of one Zahner EXPLAIN export."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    in_curve = False
    for line in text.splitlines():
        line = line.rstrip("\r")
        if line.startswith("ZCURVE"):
            in_curve = True
            continue
        if not in_curve:
            continue
        fields = line.split("\t")
        if fields and fields[0] == "":
            fields = fields[1:]
        if not fields or fields[0] in ("Pt", "#", ""):
            continue
        try:
            point = int(fields[0])
        except ValueError:
            break  # next section (e.g. the closing metadata block)
        frequency = float(fields[2])
        z_re = float(fields[3])
        z_im = float(fields[4])
        assert point == len(frequencies)  # programming invariant: rows in order
        frequencies.append(frequency)
        impedance.append(complex(z_re, z_im))
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "raw experimental data.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per Zahner EIS export in the 'EIS (used for "
            "circuit fitting)' directory (61 points, 100 kHz-0.1 Hz). "
            "Columns Freq/Zreal/Zimag of the ZCURVE table; Z'' as stored "
            "(capacitive-negative). Chronoamperometry/LSV DTA and the "
            "XPS/PM-IRRAS companions are not EIS and stay out."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        prefix = "raw experimental data/Electrochemistry/EIS (used for circuit fitting)/"
        names = sorted(
            name for name in bundle.namelist() if name.startswith(prefix) and name.endswith(".DTA")
        )
        for name in names:
            parts = name[len(prefix) :].split("/")
            if len(parts) != 2:
                continue
            coating = parts[0]
            if coating not in LABELS:
                continue
            frequencies, impedance = _parse_zahner(
                bundle.read(name).decode(errors="replace")
            )
            if not frequencies:
                continue
            writer.add(Path(name).stem, LABELS[coating], frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no .DTA spectra parsed; is data/real/siox-pdms present?")
    return writer.write()
