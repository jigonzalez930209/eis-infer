"""Bank for the copper corrosion-inhibitor set (Mendeley `mj6jd2cp75.4`).

Source: `data/real/copper-inhibitors/.../Electrochemical Impedance
Spectroscopy Data/*.txt` — four CHI604D A.C. impedance exports (blank,
gum arabic 5 %, sodium alginate 5 % and the blend) measured in 1 M acid
with the inhibitor (the companion directory holds the potentiodynamic
curves, which are not EIS and stay out of the bank). The table after the
`Freq/Hz, Z'/ohm, Z"/ohm, ...` header has comma-separated rows; `Z"`
is the signed imaginary part as measured (small inductive high-frequency
tail, negative capacitive arc at low frequency). The paper's ECM is a
Randles-CPE; it is recorded here as context only, so `expression` stays
empty (no per-spectrum fit is published).
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "copper-inhibitors"
SOURCE = (
    "Mendeley 10.17632/mj6jd2cp75.4 (copper in 1 M acid with gum-arabic/"
    "alginate inhibitors; CHI604D A.C. impedance)"
)

# source file stem (trimmed) -> label
LABELS = {
    "Blank": "blank",
    "Blend": "blend",
    "GA 5": "ga-5pct",
    "SA 5": "sa-5pct",
}


def _parse_chi(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one CHI604D export (header + `freq, Z', Z''` rows)."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    started = False
    for line in path.read_text(errors="replace").splitlines():
        if line.strip().startswith("Freq/Hz"):
            started = True
            continue
        if not started:
            continue
        fields = [field.strip() for field in line.split(",")]
        if len(fields) < 3:
            continue
        try:
            frequency = float(fields[0])
            z_re = float(fields[1])
            z_im = float(fields[2])
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, z_im))
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = (
        DATA
        / SLUG
        / "An Eco-Friendly Green Polymer Blend for Corrosion Inhibition on Copper"
        / "Electrochemical Impedance Spectroscopy Data"
    )
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per CHI604D A.C. impedance export (blank, GA, "
            "SA, blend); Z'' is the signed imaginary part as measured. "
            "The potentiodynamic curves in the companion folder are not "
            "EIS. Published model: Randles-CPE (not fitted per spectrum "
            "here, so `expression` is empty)."
        ),
    )
    count = 0
    for path in sorted(root.glob("*.txt")):
        stem = path.stem.strip()
        if stem not in LABELS:
            continue
        frequencies, impedance = _parse_chi(path)
        if not frequencies:
            continue
        writer.add(stem, LABELS[stem], frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no EIS txt parsed; is data/real/copper-inhibitors present?")
    return writer.write()
