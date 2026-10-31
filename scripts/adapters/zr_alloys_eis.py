"""Bank for the Zr-alloy passive-film set (Zenodo `14981665`).

Source: `data/real/zr-alloys-14981665/zenodo_APSUC_2024.zip` →
`zenodo_APSUC_2024/OCP_EIS_RAW_FILES/TiMo_<n>.irf` and
`TiMoZr_<n>.irf` (three replicates each). Every `.irf` is an Autolab
Nova container: a zip around a SQLite database whose
`VerifiedAppliedFrequency_*`, `ImpedanceReal_*` and `ImpedanceImaginary_*`
tables share one `Time` key per point (74 points, 100 kHz down to 5 mHz).
The `.irf` stores the magnitude/phase convention of Nova (`WE.-Phase`
positive for capacitive; confirmed against the published
`Fig.3/Fig.3a/*.xls` |Z|/phase export and the R||C low-frequency
residue), so the stored imaginary part is `-Z''` and the adapter negates
it into the bank convention. The processed `.xls` variants are the same
measurements as published spreadsheets and stay out of the bank;
`zr-alloys-20115354` has only electrochemical-noise PSDs (|Z| without
phase) and is not bankable.
"""

from __future__ import annotations

import io
import sqlite3
import tempfile
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "zr-alloys-14981665"
SOURCE = (
    "Zenodo 10.5281/zenodo.14981665 (TiMo / TiMoZr passive films, "
    "OCP-EIS protocol; Autolab Nova .irf)"
)

TABLES = ("VerifiedAppliedFrequency_", "ImpedanceReal_", "ImpedanceImaginary_")


def _series(connection: sqlite3.Connection, prefix: str) -> list[tuple[float, float]]:
    """Returns `(time, value)` rows of the single non-S2 table `prefix*`."""
    names = [
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name LIKE ?",
            (prefix + "%",),
        )
        if "S2" not in row[0]
    ]
    if len(names) != 1:
        raise RuntimeError(f"expected one {prefix}* table, got {names}")
    return connection.execute(
        f'SELECT Time, ValueAsDouble FROM "{names[0]}" ORDER BY Time'
    ).fetchall()


def _parse_irf(payload: bytes) -> tuple[list[float], list[complex]]:
    """Parses one Nova `.irf` (zip with a SQLite database)."""
    with zipfile.ZipFile(io.BytesIO(payload)) as bundle:
        names = [name for name in bundle.namelist() if name.endswith(".db")]
        if len(names) != 1:
            raise RuntimeError(f"expected one .db in .irf, got {names}")
        database = bundle.read(names[0])
    with tempfile.NamedTemporaryFile(suffix=".db") as handle:
        handle.write(database)
        handle.flush()
        connection = sqlite3.connect(handle.name)
        freq = _series(connection, TABLES[0])
        real = _series(connection, TABLES[1])
        imag = _series(connection, TABLES[2])
    if not ([t for t, _ in freq] == [t for t, _ in real] == [t for t, _ in imag]):
        raise RuntimeError("frequency/real/imaginary tables do not share times")
    frequencies = [value for _, value in freq]
    impedance = [complex(re, -im) for (_, re), (_, im) in zip(real, imag)]
    return frequencies, impedance


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    archive = DATA / SLUG / "zenodo_APSUC_2024.zip"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per .irf replicate (74 points, 100 kHz-5 mHz, "
            "10 points/decade). Joined from the Nova SQLite tables by "
            "their shared Time key; the stored imaginary part is "
            "negated from the Nova -Z'' convention. The Fig.3a .xls "
            "variants hold the same published measurements."
        ),
    )
    count = 0
    with zipfile.ZipFile(archive) as bundle:
        names = sorted(
            name
            for name in bundle.namelist()
            if name.startswith("zenodo_APSUC_2024/OCP_EIS_RAW_FILES/")
            and name.endswith(".irf")
        )
        for name in names:
            stem = Path(name).stem
            alloy = stem.split("_")[0]
            frequencies, impedance = _parse_irf(bundle.read(name))
            if not frequencies:
                continue
            writer.add(stem, alloy, frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no .irf spectra parsed; is data/real/zr-alloys-14981665 present?")
    return writer.write()
