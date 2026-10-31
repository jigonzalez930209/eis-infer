"""Bank for the thermo-electrochemical cell impedance (Zenodo `7467855`).

Source: `data/real/thermo-electrochemical-cell/Figure_4_Impedance_at_40K.xlsx`
— sheet `Hoja1` with two side-by-side tables: `Experimental`
(`Z' (Ω) | -Z´´(Ω) | Frequency (Hz)`) and `Fitting` (same columns).
Only the experimental spectrum is banked (the fitted curve is a model,
not a measurement): 40 points, 100 kHz to ~0.1 Hz. The stored `-Z´´`
is capacitive positive and the bank negates it.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters thermo-electrochemical-cell
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "thermo-electrochemical-cell"
SOURCE = (
    "Zenodo 10.5281/zenodo.7467855 (impedance spectroscopy of a "
    "thermo-electrochemical cell; experimental + fit)"
)

WORKBOOK = "Figure_4_Impedance_at_40K.xlsx"


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    workbook = openpyxl.load_workbook(DATA / SLUG / WORKBOOK, read_only=True, data_only=True)
    sheet = workbook["Hoja1"]
    frequencies: list[float] = []
    impedance: list[complex] = []
    for row in sheet.iter_rows(values_only=True):
        values = list(row)
        if len(values) < 4:
            continue
        try:
            z_re = float(values[1])
            minus_z_im = float(values[2])
            frequency = float(values[3])
        except (TypeError, ValueError):
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    workbook.close()
    if not frequencies:
        raise RuntimeError("no EIS parsed; is data/real/thermo-electrochemical-cell present?")
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Single experimental spectrum of the thermo-electrochemical "
            "cell at a 40 K temperature difference (the fitted curve is "
            "not banked); stored `-Z''` is negated so Z'' < 0."
        ),
    )
    writer.add("figure-4-40k", "thermo-cell-40k", frequencies, impedance)
    return writer.write()
