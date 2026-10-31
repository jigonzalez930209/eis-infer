"""Bank for the ITO-P3HT biointerface EIS (Zenodo `3837333`).

Source: `data/real/tullii-p3ht/EIS_ITO-P3HT {flat,pillars}.txt` — two
semicolon exports of an organic bioelectronic interface (P3HT on flat
vs nanostructured ITO; Tullii et al., ACS Appl. Mater. Interfaces 2019,
a cell-sensing platform). Header:
`ω (rad/s);Rs (Ω);(-ωZ'')^2 ((1/F)^2);(1/Cp^2);Frequency (Hz);Z' (Ω);
-Z'' (Ω);Z (Ω);-Phase (°);Potential (DC) (V);Current (DC) (A)`.
The stored `-Z''` is positive for the capacitive arc, so the bank
negates it into `Z'' < 0`.
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "tullii-p3ht"
SOURCE = (
    "Zenodo 10.5281/zenodo.3837333 (P3HT on flat/pillar ITO; organic "
    "biointerface EIS)"
)

# source file stem -> label
LABELS = {
    "EIS_ITO-P3HT flat": "flat",
    "EIS_ITO-P3HT pillars": "pillars",
}


def _parse_export(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one semicolon export (`Frequency (Hz);Z';-Z''` columns)."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    for line in path.read_text(errors="replace").splitlines():
        fields = line.split(";")
        if len(fields) < 7:
            continue
        try:
            frequency = float(fields[4])
            z_re = float(fields[5])
            minus_z_im = float(fields[6])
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
            "One spectrum per electrode type (flat vs pillar ITO-P3HT "
            "biointerface); the stored `-Z''` (capacitive positive) is "
            "negated so the bank keeps Z'' < 0."
        ),
    )
    count = 0
    for path in sorted((DATA / SLUG).glob("*.txt")):
        label = LABELS.get(path.stem)
        if label is None:
            continue
        frequencies, impedance = _parse_export(path)
        if not frequencies:
            continue
        writer.add(path.stem, label, frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no EIS txt parsed; is data/real/tullii-p3ht present?")
    return writer.write()
