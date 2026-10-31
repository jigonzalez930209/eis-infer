"""Bank for the FLEXUM SOEC impedance set (Figshare `32852171`).

Source: `data/real/flexum-soec/research_data.zip` — `data/experimental/
test_700C_-075Acm2/impedan-trol-*.txt` (69 sweeps) and `data/experimental/
test_700C_-1Acm2/impmultiplex-*.txt` (39 sweeps), each a whitespace-
separated `frequency_Hz Zreal_ohm Zimag_ohm` table measured periodically
during two 700 degC tests (-0.75 and -1 A/cm2; 0.9 H2O/0.1 H2 fuel,
pure O2). The `impedance_overview.txt` companion lists the per-file
conditions (T, flows, current, Rs/Rp) and is not consumed here. The
`data/computational/` set carries only `(Re, Im)` columns with no
frequency axis, so it stays out of the bank (documented in the manifest).
"""

from __future__ import annotations

import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "flexum-soec"
SOURCE = (
    "Figshare 10.11583/DTU.32852171 (FLEXUM WP2 SOEC impedance, DTU; "
    "700 degC tests at -0.75 and -1 A/cm2)"
)

TESTS = {
    "data/experimental/test_700C_-075Acm2/": "700C_-0.75Acm2",
    "data/experimental/test_700C_-1Acm2/": "700C_-1Acm2",
}


def parse_sweep(text: str) -> tuple[list[float], list[complex]]:
    """Parses one `freq Zreal Zimag` whitespace table; malformed rows skip."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    for line in text.splitlines():
        fields = line.split()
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
    archive = DATA / SLUG / "research_data.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per periodic sweep of the two 700 degC "
            "experiments (71-72 points, 96.85 kHz down to 0.117 Hz). "
            "Columns are frequency_Hz, Zreal_ohm, Zimag_ohm as measured. "
            "The computational set has no frequency column and is not "
            "banked; see data/real/flexum-soec/readme_FLEXUM.txt."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        for prefix, label in TESTS.items():
            names = sorted(
                name
                for name in bundle.namelist()
                if name.startswith(prefix)
                and name.endswith(".txt")
                and "overview" not in name
            )
            for name in names:
                frequencies, impedance = parse_sweep(
                    bundle.read(name).decode(errors="replace")
                )
                if not frequencies:
                    continue
                writer.add(Path(name).stem, label, frequencies, impedance)
                count += 1
    if count == 0:
        raise RuntimeError("no sweeps parsed; is data/real/flexum-soec present?")
    return writer.write()
