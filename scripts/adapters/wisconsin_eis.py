"""Bank for the Wisconsin Panasonic 18650PF EIS (`data/real/wisconsin-panasonic/`).

Source: Mendeley `10.17632/wykht8y7tg.1` (Kollmeyer et al., Panasonic
NCR18650PF, aging at -20..10 degC). The `*/EIS/*.csv` files (63) are
Varta/Arbin exports: a long metadata preamble, a `Time Stamp;...` header
row, a units row, then one row per EIS point carrying the columns
`ActFreq` (actual frequency, Hz), `Zreal1` and `Zimg1` (the point's
impedance, as measured: `Zimg1 < 0` for capacitive arcs), alongside
sweep bookkeeping (`U1`, `EisError`, `Betrag`, `Phase`).

The adapter keys rows by the `ActFreq > 0` filter, labels each spectrum
with the temperature directory and keeps the file stem as the id.
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "wisconsin-panasonic"
SOURCE = (
    "Mendeley 10.17632/wykht8y7tg.1 (Panasonic NCR18650PF, EIS "
    "characterisation per aging test at -20..10 degC)"
)


def _parse(path: Path) -> tuple[list[float], list[complex]] | None:
    """EIS points of one Varta export (header-name driven)."""
    lines = path.read_text(errors="replace").splitlines()
    for index, line in enumerate(lines):
        if not line.startswith("Time Stamp"):
            continue
        names = line.split(";")
        try:
            frequency_col = names.index("ActFreq")
            real_col = names.index("Zreal1")
            imag_col = names.index("Zimg1")
        except ValueError:
            return None
        frequencies, impedance = [], []
        for data_line in lines[index + 2 :]:
            fields = data_line.split(";")
            if len(fields) <= max(frequency_col, real_col, imag_col):
                continue
            try:
                frequency = float(fields[frequency_col])
                z_re = float(fields[real_col])
                z_im = float(fields[imag_col])
            except ValueError:
                continue
            if frequency > 0:
                frequencies.append(frequency)
                impedance.append(complex(z_re, z_im))
        return (frequencies, impedance) if frequencies else None
    return None


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per EIS export; label = temperature directory, "
            "id = file stem. Frequencies from ActFreq, Z from "
            "Zreal1/Zimg1 (as measured). The row count per file is the "
            "instrument's actual sweep (no re-gridding)."
        ),
    )
    count = 0
    for path in sorted(root.rglob("EIS/*.csv")):
        parsed = _parse(path)
        if parsed is None:
            continue
        temperature = path.relative_to(root).parts[0]
        frequencies, impedance = parsed
        writer.add(f"{temperature}-{path.stem}", temperature, frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no EIS exports parsed; is data/real/wisconsin-panasonic present?")
    return writer.write()
