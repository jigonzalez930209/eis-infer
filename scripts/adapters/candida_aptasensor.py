"""Bank for the Candida albicans impedimetric aptasensor (Figshare `30986587`).

Source: `data/real/candida-aptasensor/dataset.zip` — a VersaStudio
export per sample under `dataset/2E/` (495) and `dataset/3E/` (450),
UTF-16 with header `freq / Hz, neg. Phase / °, Idc / uA, Z / Ohm,
Z' / Ohm, Z'' / Ohm, Cs / F`. The stored `Z''` matches
`neg. Phase = atan2(Z''col, Z')` of a capacitive interface, i.e. it is
`-Z''_math`; the bank negates it so `Z'' < 0`. Spectra id
`<setup>/<stem>` (e.g. `2E/EN40-1`), label `<setup>-<base>` with the
trailing replicate number dropped (`EN40FB20-7` -> `2E-EN40FB20`).
"""

from __future__ import annotations

import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "candida-aptasensor"
SOURCE = (
    "Figshare 10.6084/m9.figshare.30986587 (impedimetric aptasensor for "
    "Candida albicans; VersaStudio EIS exports)"
)


def _parse_export(raw: bytes) -> tuple[list[float], list[complex]]:
    """Parses one UTF-16 VersaStudio export (`-Z''` stored positive)."""
    frequencies: list[float] = []
    impedance: list[complex] = []
    started = False
    for line in raw.decode("utf-16").splitlines():
        if not started:
            if line.startswith("freq / Hz"):
                started = True
            continue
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
            "One spectrum per VersaStudio export (945 CSV across the 2E "
            "and 3E electrode setups; 15 replicates per sample). The "
            "stored `Z''` (capacitive positive) is negated so the bank "
            "keeps Z'' < 0; id = `<setup>/<stem>`, label = "
            "`<setup>-<base>` with the replicate suffix dropped."
        ),
    )
    count = 0
    with zipfile.ZipFile(DATA / SLUG / "dataset.zip") as bundle:
        names = sorted(name for name in bundle.namelist() if name.endswith(".csv"))
        for name in names:
            parts = name.split("/")
            setup = parts[-2]
            stem = Path(parts[-1]).stem
            base = stem.rsplit("-", 1)
            base = base[0] if len(base) == 2 and base[1].isdigit() else stem
            frequencies, impedance = _parse_export(bundle.read(name))
            if not frequencies:
                continue
            writer.add(f"{setup}/{stem}", f"{setup}-{base}", frequencies, impedance)
            count += 1
    if count == 0:
        raise RuntimeError("no EIS CSV parsed; is data/real/candida-aptasensor present?")
    writer.notes += f" Exports: {count}."
    return writer.write()
