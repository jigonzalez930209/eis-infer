"""Bank for the carbon microelectrode EIS spectrum (Zenodo `16741479`).

Source: `data/real/carbon-microelectrode-eis/EISFullDataPublicFinal.xlsx`,
sheet `Figure 2D` — one full EIS spectrum of a carbon microelectrode
(`Log10(Frequency (Hz)), Log10(Impedance (Ohm)), Phase Angle, Real
Impedance, Imaginary Impedance`, 62 points from 1 Hz to ~1.26 MHz).
The `Imaginary Impedance` column stores `-Z''` (the phase angle is
negative/capacitive), so the bank negates it. The other sheets of the
workbook are single-frequency impedance tracking during fast-scan
(Figure 2A/5/6), CV/FSCV transients and magnitude-only summaries; no
other full spectrum is published.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters carbon-microelectrode-eis
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "carbon-microelectrode-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.16741479 (carbon microelectrode impedance; "
    "full EIS spectrum plus single-frequency tracking)"
)

WORKBOOK = "EISFullDataPublicFinal.xlsx"
SHEET = "Figure 2D"


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    workbook = openpyxl.load_workbook(DATA / SLUG / WORKBOOK, read_only=True, data_only=True)
    sheet = workbook[SHEET]
    frequencies: list[float] = []
    impedance: list[complex] = []
    for row in sheet.iter_rows(values_only=True):
        values = list(row)
        if len(values) < 6:
            continue
        try:
            log_frequency = float(values[0])
            z_re = float(values[4])
            minus_z_im = float(values[5])
        except (TypeError, ValueError):
            continue
        frequencies.append(10.0**log_frequency)
        impedance.append(complex(z_re, -minus_z_im))
    workbook.close()
    if not frequencies:
        raise RuntimeError("no EIS parsed; is data/real/carbon-microelectrode-eis present?")
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Single full EIS spectrum (Figure 2D, 1 Hz to ~1.26 MHz) of "
            "the carbon microelectrode; frequencies are reconstructed "
            "as 10**log10(f). Stored `-Z''` (capacitive positive) is "
            "negated. The single-frequency tracking tables are not "
            "spectra and stay out of the bank."
        ),
    )
    writer.add("figure-2d", "carbon-microelectrode", frequencies, impedance)
    return writer.write()
