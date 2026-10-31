"""Bank for the kanamycin aptasensor impedance figure (Zenodo `15128334`).

Source: `data/real/kana-aptasensor/Figure 4(b) Change of (b) impedance
spectroscopy before, after aptamer immobilization and after blocking.xlsx`
— the only workbook of the deposit with impedance sweeps (the other
figures are capacitance transients, `dC/dt` calibrations and specificity
bars; the `.rar` assets stay parked). Sheet layout: frequency column A
(100, 200, ... Hz) pairs with the `R (Ω)` / `X (Ω)` columns of the row
above (the export offsets the axis by one row); the three conditions sit
at columns E/F, H/I and K/L. `X` is stored signed (capacitive negative,
e.g. -2526 Ω at 100 Hz), so the bank keeps it as `Z''`.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters kana-aptasensor
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "kana-aptasensor"
SOURCE = (
    "Zenodo 10.5281/zenodo.15128334 (kanamycin aptasensor; impedance "
    "spectroscopy before/after immobilization and blocking)"
)

WORKBOOK = (
    "Figure 4(b) Change of (b) impedance spectroscopy before, after "
    "aptamer immobilization and after blocking.xlsx"
)
# (R column, X column, label); the row above carries the pair values
PAIRS = ((5, 6, "before-aptamer"), (8, 9, "after-aptamer"), (11, 12, "after-blocking"))


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    path = DATA / SLUG / WORKBOOK
    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    rows = [list(row) for row in workbook.active.iter_rows(values_only=True)]
    workbook.close()

    data: dict[str, tuple[list[float], list[complex]]] = {
        label: ([], []) for _, _, label in PAIRS
    }
    for r in range(len(rows) - 1):
        try:
            frequency = float(rows[r + 1][0])
        except (TypeError, ValueError, IndexError):
            continue
        for r_column, x_column, label in PAIRS:
            try:
                z_re = float(rows[r][r_column])
                z_im = float(rows[r][x_column])
            except (TypeError, ValueError, IndexError):
                continue
            data[label][0].append(frequency)
            data[label][1].append(complex(z_re, z_im))

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Three spectra (before aptamer, after aptamer, after "
            "blocking); frequency column pairs with the R/X row above "
            "(one-row offset in the export). X is stored signed "
            "(capacitive negative) and kept as Z''."
        ),
    )
    for _, _, label in PAIRS:
        frequencies, impedance = data[label]
        if frequencies:
            writer.add(label, label, frequencies, impedance)
    if not any(data[label][0] for _, _, label in PAIRS):
        raise RuntimeError("no EIS parsed; is data/real/kana-aptasensor present?")
    return writer.write()
