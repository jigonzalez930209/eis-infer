"""Bank for the cobalt corrosion/electrolysis set (Figshare `31524520`).

Source: `data/real/cobalt-corrosion/ao6c01299_si_001.zip` → two nested
archives, `3.EIS without Voltage applied.zip` (eight inner zips,
0.3-5 M NaCl) and `4.EIS with 0.5 V applied.zip` (five inner zips,
1-5 M NaCl, `multiEIS` runs). Each inner zip holds a VersaStudio export:
the raw `.xlsx` carries all channels plus the `Frequency (Hz), Zre
(ohms), Zim (ohms)` block (columns L-N in the single runs, columns D/G/H
in the multiEIS runs); the `.par` is the VersaStudio setup file (no
data). Z'' is the signed imaginary part as measured. Runs on the Autoeis
venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters cobalt-corrosion
"""

from __future__ import annotations

import io
import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "cobalt-corrosion"
SOURCE = (
    "Figshare 10.1021/acsomega.6c01299.s001 (cobalt corrosion/"
    "electrolysis in NaCl; VersaSTAT4 potentiostatic EIS)"
)

OUTER = {
    "Supporting Information/3.EIS without Voltage applied.zip": "0V",
    "Supporting Information/4.EIS with 0.5 V applied.zip": "0.5V",
}
CONCENTRATION = re.compile(r"(\d+(?:\.\d+)?)M?NaCl")  # 0.3NaCl / multiEIS-1MNaCl


def _parse_versastudio(payload: bytes):
    """Reads the `Frequency/Zre/Zim` block of one VersaStudio xlsx export.

    Two layouts exist in the source: the single-run exports carry a clean
    three-column block at the right of the sheet, the `multiEIS` exports
    a single block at the left. Both are found by locating the
    `Frequency (Hz) / Zre (ohms) / Zim (ohms)` header cells (rightmost
    occurrence, so the multi-run sheets pick the clean block).
    """
    import openpyxl

    sheet = openpyxl.load_workbook(io.BytesIO(payload), read_only=True).active
    columns: tuple[int, int, int] | None = None
    frequencies: list[float] = []
    impedance: list[complex] = []
    for row in sheet.iter_rows(values_only=True):
        cells = [str(cell).strip() if cell is not None else "" for cell in row]
        if columns is None:
            if all(
                name in cells for name in ("Frequency (Hz)", "Zre (ohms)", "Zim (ohms)")
            ):
                columns = (
                    len(cells) - 1 - cells[::-1].index("Frequency (Hz)"),
                    len(cells) - 1 - cells[::-1].index("Zre (ohms)"),
                    len(cells) - 1 - cells[::-1].index("Zim (ohms)"),
                )
            continue
        index_freq, index_re, index_im = columns
        if len(row) <= index_im or row[index_freq] is None or row[index_im] is None:
            continue
        try:
            frequency = float(row[index_freq])
            z_re = float(row[index_re])
            z_im = float(row[index_im])
        except (TypeError, ValueError):
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, z_im))
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "ao6c01299_si_001.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per inner raw-data export (71-82 points; "
            "125.9 kHz down to 1 mHz, or 10 mHz in the shorter runs). "
            "Labels carry the molality and the applied voltage (0 V or "
            "0.5 V overpotential); the multiEIS runs are periodic "
            "acquisitions of the same condition. Z'' as measured. Built "
            "with the Autoeis venv (openpyxl)."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as outer:
        for outer_name, voltage in OUTER.items():
            with zipfile.ZipFile(io.BytesIO(outer.read(outer_name))) as middle:
                inner_names = sorted(
                    name for name in middle.namelist() if name.endswith(".zip")
                )
                for inner_name in inner_names:
                    stem = Path(inner_name).stem
                    match = CONCENTRATION.search(stem)
                    if not match:
                        raise RuntimeError(f"unparsed concentration in {stem!r}")
                    label = f"{float(match.group(1)):g}M-{voltage}"
                    with zipfile.ZipFile(io.BytesIO(middle.read(inner_name))) as inner:
                        payloads = [
                            name
                            for name in inner.namelist()
                            if name.endswith(".xlsx") and "Potentiostatic EIS" in name
                        ]
                        if len(payloads) != 1:
                            raise RuntimeError(
                                f"{stem}: expected one raw EIS xlsx, got {payloads}"
                            )
                        frequencies, impedance = _parse_versastudio(
                            inner.read(payloads[0])
                        )
                    if not frequencies:
                        continue
                    writer.add(stem, label, frequencies, impedance)
                    count += 1
    if count == 0:
        raise RuntimeError("no spectra parsed; is data/real/cobalt-corrosion present?")
    return writer.write()
