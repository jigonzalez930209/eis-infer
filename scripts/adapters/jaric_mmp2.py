"""Bank for the MMP-2 graphene-IDE aptasensor EIS (Zenodo `13857064`).

Source: `data/real/jaric-mmp2/*.zip` — the deposit packs the Eurosensors
2023 / Talanta 2024 exports of the MX-IDA1-Au rGO aptasensor
(functionalization, FBG/HER2/MMP9 selectivity, MMP-2 sensitivity, GO
reduction fitness). Only the workbooks that store an explicit frequency
column are bankable: the data come as side-by-side triplets, either
`(Zre, -Z'', freq)` or `(freq, Zre, -Z'')` (34-49 points, 100 kHz to
0.1-0.25 Hz); 84 blocks across nine workbooks, 69 spectra after exact
dedupe. The rest of the deposit keeps `(Zre, -Z'')` pairs with no
frequency stored anywhere and is left out — no axis is ever invented.
`Z''` is negated from the stored `-Z''`.
"""

from __future__ import annotations

import io
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "jaric-mmp2"
SOURCE = (
    "Zenodo 10.5281/zenodo.13857064 (MMP-2 aptasensor on graphene IDE; "
    "Eurosensors 2023 / Talanta 2024 exports)"
)

# file-name token -> label (only the axis-bearing workbooks)
LABELS = {
    "FBG-selectivity": "fbg-selectivity",
    "HER2-selectivity": "her2-selectivity",
    "MMP9-specificity": "mmp9-specificity",
    "MMP2-sensitivity": "mmp2-sensitivity",
    "MMP2-RS-sens": "mmp2-rs-sensitivity",
    "EIS-fit_electrode5_reduction": "reduction-fit-e5",
}
MIN_POINTS = 15
MIN_SPAN = 1000.0  # 100 kHz -> 0.2 Hz spans ~5e5


def _label(stem: str) -> str:
    for token, label in LABELS.items():
        if token in stem:
            return label
    return stem.lower().replace(" ", "-")


def _freq_columns(rows: list[list]) -> list[int]:
    """Column indexes that hold a descending frequency sweep."""
    if not rows:
        return []
    width = max(len(row) for row in rows)
    hits: list[int] = []
    for j in range(width):
        values = [row[j] for row in rows if j < len(row) and isinstance(row[j], (int, float))]
        if len(values) < MIN_POINTS:
            continue
        if all(b < a for a, b in zip(values, values[1:])) and values[0] / max(values[-1], 1e-9) >= MIN_SPAN:
            hits.append(j)
    return hits


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import openpyxl

    root = DATA / SLUG
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Only workbooks storing an explicit frequency column are "
            "banked: side-by-side triplets, either `(Zre, -Z'', freq)` "
            "or `(freq, Zre, -Z'')`, 34-49 points (100 kHz to "
            "0.1-0.25 Hz). Workbooks with (Zre, -Z'') pairs and no "
            "stored axis are skipped (no invented axes); exact duplicate "
            "triplets across sheets are deduped. Stored `-Z''` is "
            "negated so Z'' < 0."
        ),
    )
    count = 0
    seen: set[tuple] = set()
    for archive in sorted(root.glob("*.zip")):
        with zipfile.ZipFile(archive) as bundle:
            names = sorted(name for name in bundle.namelist() if name.endswith(".xlsx"))
            for name in names:
                stem = Path(name).stem
                workbook = openpyxl.load_workbook(
                    io.BytesIO(bundle.read(name)), read_only=True, data_only=True
                )
                label = _label(stem)
                for sheet in workbook.worksheets:
                    rows = [list(row) for row in sheet.iter_rows(values_only=True)]
                    columns = _freq_columns(rows)
                    # the frequency leads the triplet in some workbooks
                    # (`(freq, Zre, -Z'')`) and trails it in others.
                    freq_first = bool(columns) and min(columns) == 0
                    for j in columns:
                        if not freq_first and j < 2:
                            continue
                        re_column = j + 1 if freq_first else j - 2
                        im_column = j + 2 if freq_first else j - 1
                        frequencies: list[float] = []
                        impedance: list[complex] = []
                        for row in rows:
                            if max(j, re_column, im_column) >= len(row):
                                continue
                            frequency = row[j]
                            z_re = row[re_column]
                            minus_z_im = row[im_column]
                            if not all(isinstance(value, (int, float)) for value in (frequency, z_re, minus_z_im)):
                                continue
                            frequencies.append(float(frequency))
                            impedance.append(complex(float(z_re), -float(minus_z_im)))
                        if not frequencies:
                            continue
                        fingerprint = tuple(
                            (frequency, z.real, z.imag)
                            for frequency, z in zip(frequencies, impedance)
                        )
                        if fingerprint in seen:
                            continue
                        seen.add(fingerprint)
                        writer.add(f"{stem}:{sheet.title}:c{j}", label, frequencies, impedance)
                        count += 1
                workbook.close()
    if count == 0:
        raise RuntimeError("no EIS workbooks parsed; is data/real/jaric-mmp2 present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
