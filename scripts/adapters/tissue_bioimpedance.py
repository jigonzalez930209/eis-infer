"""Bank for the in-vivo tissue bioimpedance set (Zenodo `20408128`).

Source: `data/real/tissue-bioimpedance/PreparedData.zip` — `pr_*.txt`
logs of a multi-frequency bioimpedance device (`Device State; Scan
Frequency (kHz); Magnitude (Ohm); Phase (°); Resistance (Ohm);
Reactance (Ohm); Time; <tissue>`). The zip ships every log twice
(`byExperimentalTask/` and `byOriginalSubset/`, byte-identical): the
bank dedupes by content hash. The device holds each of nine spot
frequencies (10, 30, 40 ... 100 kHz) for a burst of samples whose
readings repeat; the bank keeps the **first occurrence per frequency**
as the spectrum (frequencies stored in Hz) and leaves out the
single-frequency monitoring logs (fewer than five spot frequencies).
The Reactance column is signed (capacitive negative) and kept as
`Z''`. The companion `Tissue Analysis Scripts.zip` holds calibration
sweeps of the bare device (`black_air`, `black_saline`) — not tissue
spectra.
"""

from __future__ import annotations

import hashlib
import re
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "tissue-bioimpedance"
SOURCE = (
    "Zenodo 10.5281/zenodo.20408128 (in-vivo tissue bioimpedance; "
    "nine spot frequencies per sweep)"
)

ARCHIVE = "PreparedData.zip"
# logs of the single-frequency monitoring protocols (one point) are not
# spectra; a sweep needs at least five spot frequencies.
MIN_POINTS = 5


def _slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def _parse_log(text: str) -> tuple[list[float], list[complex], str]:
    """Parses one log; first occurrence per frequency, tissue label."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    seen: set[float] = set()
    tissue = ""
    for line in text.splitlines():
        if line.startswith("%") or not line:
            continue
        fields = line.split(";")
        if len(fields) < 6:
            continue
        try:
            frequency_khz = float(fields[1])
            resistance = float(fields[4])
            reactance = float(fields[5])
        except ValueError:
            continue
        if frequency_khz in seen:
            continue
        seen.add(frequency_khz)
        frequencies.append(frequency_khz * 1000.0)
        impedance.append(complex(resistance, reactance))
        if len(fields) > 7 and fields[7].strip():
            tissue = fields[7].strip()
    return frequencies, impedance, tissue


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per log (nine spot frequencies, first reading "
            "per frequency; device bursts repeat the same values); "
            "single-frequency monitoring logs (< 5 spot frequencies) "
            "stay out. Frequencies converted kHz -> Hz; signed reactance "
            "kept as Z''. Calibration sweeps of the bare device stay out."
        ),
    )
    count = 0
    seen: set[str] = set()
    with zipfile.ZipFile(DATA / SLUG / ARCHIVE) as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".txt"))
        for name in names:
            blob = bundle.read(name)
            digest = hashlib.sha256(blob).hexdigest()
            if digest in seen:
                continue
            seen.add(digest)
            frequencies, impedance, tissue = _parse_log(
                blob.decode(errors="replace")
            )
            if len(frequencies) < MIN_POINTS:
                continue  # single-frequency monitoring log, not a sweep
            stem = Path(name).stem
            label = _slug(tissue) or _slug(stem)
            writer.add(stem, label, frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no BIS parsed; is data/real/tissue-bioimpedance present?")
    writer.notes += f" Spectra: {count}."
    return writer.write()
