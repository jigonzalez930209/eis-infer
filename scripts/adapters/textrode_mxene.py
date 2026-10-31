"""Bank for the MXene-based Ecoflex dry-electrode EIS (Zenodo `17691812`).

Source: `data/real/textrode-mxene/*.txt` (semicolon, decimal comma,
UTF-8 BOM; header `Index;Frequency (Hz);Z' (Ω);-Z'' (Ω);Z (Ω);
-Phase (°);Time (s)`) plus the one variant published only as xlsx
(`... Ran -1 - 0,5cm side to side-1 exl.xlsx`). Seven spectra: four of
the reference square Kendall textile electrode (plain, surface, 2-side,
second run) and three MXene-Ecoflex textrodes (Mag/Ran, surface vs
side-to-side). The stored `-Z''` is positive (capacitive) and the bank
negates it into `Z'' < 0`.

Runs under the Autoeis venv (openpyxl):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters textrode-mxene
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "textrode-mxene"
SOURCE = (
    "Zenodo 10.5281/zenodo.17691812 (MXene-based Ecoflex dry electrodes; "
    "textrode EIS with reference textile electrode)"
)

# source file stem -> label
LABELS = {
    "Reference sqare Kendall": "reference-kendall",
    "Reference sqare Kendall -1": "reference-kendall-2",
    "Reference sqare Kendall - EIS surface-1": "reference-kendall-surface",
    "Reference sqare Kendall - EIS 2-side-1": "reference-kendall-2-side",
    "0,09-0,3-0,15 Mag -1 - surface-1": "mag-1-surface",
    "0,09-0,3-0,15 Mag -1 - 0,5cm side to side-1": "mag-1-side-to-side",
    "0,09-0,3-0,15 Ran -1 - 0,5cm side to side-1 exl": "ran-1-side-to-side",
}


def _parse_txt(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one textrode txt (decimal commas, `-Z''` positive)."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    for line in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        fields = line.split(";")
        if len(fields) < 4:
            continue
        try:
            frequency = float(fields[1].replace(",", "."))
            z_re = float(fields[2].replace(",", "."))
            minus_z_im = float(fields[3].replace(",", "."))
        except ValueError:
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    return frequencies, impedance


def _parse_xlsx(path: Path) -> tuple[list[float], list[complex]]:
    """Parses one textrode xlsx export (same columns as the txt).

    Loaded non-streaming: this export ships a wrong worksheet dimension
    (A1), so the read-only iterator returns no data rows.
    """
    import openpyxl

    workbook = openpyxl.load_workbook(path, read_only=False, data_only=True)
    frequencies: list[float] = []
    impedance: list[complex] = []
    for row in workbook.active.iter_rows(values_only=True):
        try:
            frequency = float(row[1])
            z_re = float(row[2])
            minus_z_im = float(row[3])
        except (TypeError, ValueError, IndexError):
            continue
        frequencies.append(frequency)
        impedance.append(complex(z_re, -minus_z_im))
    workbook.close()
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Seven spectra: reference textile electrode (Kendall square) "
            "and MXene-Ecoflex textrodes. The xlsx twins of the txt files "
            "are skipped; the Ran side-to-side variant exists only as "
            "xlsx. Stored `-Z''` (capacitive positive) is negated."
        ),
    )
    count = 0
    for path in sorted(root.iterdir()):
        if path.suffix == ".txt":
            label = LABELS.get(path.stem)
            if label is None or path.stem == "README":
                continue
            frequencies, impedance = _parse_txt(path)
            source = path.stem
        elif path.suffix == ".xlsx":
            base = path.stem.replace(" exl", "")
            label = LABELS.get(path.stem)
            if label is None or (root / f"{base}.txt").exists():
                continue  # txt twin wins
            frequencies, impedance = _parse_xlsx(path)
            source = path.stem
        else:
            continue
        if not frequencies:
            continue
        writer.add(source, label, frequencies, impedance)
        count += 1
    if count == 0:
        raise RuntimeError("no EIS parsed; is data/real/textrode-mxene present?")
    return writer.write()
