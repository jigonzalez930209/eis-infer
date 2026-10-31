"""Bank for the implantable neural electrode EIS (Zenodo `11624656`).

Source: `data/real/neural-electrode-eis/EIS_data.zip` — 1 147 EIS
exports of in-vitro and in-vivo recordings of implantable neural
electrodes (Adtech/PlatFoil devices; CSF and other media; 2- and
3-electrode configurations; different temperatures and trials). Two
layouts: the PalmSens header (`Freq / Hz, Neg. Phase / Degree, Idc / uA,
Z / Ohm, Z' / Ohm, Neg. Z'', Cs / F`) and the VersaStudio `Fixed at 39
freqs` variant (`freq / Hz, neg. Phase, ..., Z''`); both store the
capacitive-positive imaginary column at position 5, so the bank negates
it into `Z'' < 0`. One spectrum per CSV carrying an EIS header (the
`@1kHz` single-frequency log stays out); id = zip path without the
extension, label = `<medium>-<config>-<temperature>`. Exact duplicate
exports are deduped.
"""

from __future__ import annotations

import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "neural-electrode-eis"
SOURCE = (
    "Zenodo 10.5281/zenodo.11624656 (in-vivo and in-vitro EIS of "
    "implantable neural electrodes)"
)

ARCHIVE = "EIS_data.zip"


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _parse_export(text: str) -> tuple[list[float], list[complex]]:
    """Parses one PalmSens or VersaStudio export (capacitive `Z''`)."""
    lines = text.splitlines()
    start = 0
    if lines and lines[0].startswith("Fixed at"):
        start = next(
            (i for i, line in enumerate(lines) if line.startswith("freq / Hz")),
            len(lines),
        )
    elif not (lines and lines[0].startswith("Freq / Hz")):
        return [], []
    frequencies: list[float] = []
    impedance: list[complex] = []
    for line in lines[start + 1:]:
        fields = line.split(",")
        if len(fields) < 6:
            continue
        try:
            frequency = float(fields[0])
            z_re = float(fields[4])
            minus_z_im = float(fields[5])
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per EIS export (in-vivo and in-vitro "
            "recordings of neural electrodes, CSF and other media, "
            "2-/3-electrode configurations). Both layouts store the "
            "capacitive-positive imaginary column at position 5 and it "
            "is negated so Z'' < 0; exact duplicate exports are deduped."
        ),
    )
    count = 0
    seen: set[tuple] = set()
    with zipfile.ZipFile(DATA / SLUG / ARCHIVE) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".csv"))
        for name in names:
            frequencies, impedance = _parse_export(
                bundle.read(name).decode(errors="replace")
            )
            if not frequencies:
                continue
            fingerprint = tuple(
                (frequency, z.real, z.imag)
                for frequency, z in zip(frequencies, impedance)
            )
            if fingerprint in seen:
                continue
            seen.add(fingerprint)
            relative = name.split("/", 1)[1] if "/" in name else name
            parts = relative.split("/")
            label = "-".join(_slug(part) for part in parts[-4:-1])
            writer.add(relative[: -len(".csv")], label, frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/neural-electrode-eis present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
