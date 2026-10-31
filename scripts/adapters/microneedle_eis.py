"""Bank for the microneedle impedance spectrum (Zenodo `13381456`).

Source: `data/real/microneedle-eis/figS4-needle-impedance.txt` — the
measured microneedle impedance spectrum of a wearable graphene
field-effect-transistor sensor (64 points, 200 kHz to ~0.1 Hz,
tab-separated `freq/Hz, Re(Z)/Ohm, -Im(Z)/Ohm, |Z|/Ohm, Phase(Z)/deg`).
`-Im(Z)` is stored capacitive positive and the bank negates it. The
companion `figS4-needle-impedance-fit.txt` is the fitted curve, not a
measurement, and stays out.
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "microneedle-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.13381456 (wearable microneedle graphene FET "
    "sensor; microneedle impedance spectrum)"
)

EXPORT = "figS4-needle-impedance.txt"


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    for line in (DATA / SLUG / EXPORT).read_text(errors="replace").splitlines():
        fields = line.split("\t")
        if len(fields) < 3:
            continue
        try:
            frequency = float(fields[0])
            z_re = float(fields[1])
            minus_z_im = float(fields[2])
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    if not frequencies:
        raise RuntimeError("no EIS parsed; is data/real/microneedle-eis present?")
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Single measured microneedle impedance spectrum (the fitted "
            "curve in the companion file stays out); stored `-Im(Z)` is "
            "negated so Z'' < 0."
        ),
    )
    writer.add("figs4-needle-impedance", "microneedle", frequencies, impedance)
    return writer.write()
