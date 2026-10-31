"""Bank for the NASA PCoE battery aging corpus (`data/real/nasa-pcoe/`).

Source: NASA Ames Prognostics Data Repository, "Battery Data Set"
(`5.+Battery+Data+Set.zip`, six lots). Each lot is a nested zip of
`.mat` files (one per cell) with:

    cycle[].type            charge | discharge | impedance
    cycle[].data.Battery_impedance  complex array, 48 points

Every impedance cycle is one spectrum of 48 points. The files carry **no
frequency axis**; the READMEs state only "EIS frequency sweep from
0.1 Hz to 5 kHz". The adapter reconstructs the grid as the standard
instrument spacing: 48 points = 4.7 decades x 10 points/decade, i.e.
`0.1 * 10**(k/10)`, k = 0..47 (last point 5 011.87 Hz ≈ 5 kHz). The
manifest records the reconstruction and its evidence. A least-squares
fit check (`R0 + R1||C1 + R2||C2`) gives relative RSS ~5e-3 on this grid
vs ~3e-2 on a linear grid, consistent with the log reading.
`Rectified_Impedance` (39 points, smoothed) is ignored.

Runs under a scipy-capable interpreter (the system python has no scipy):

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters nasa-pcoe
"""

from __future__ import annotations

import hashlib
import io
import zipfile
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "nasa-pcoe"
POINTS = 48
GRID_END_HZ = 0.1 * 10 ** (4.7)  # 5 011.87 Hz
SOURCE = (
    "NASA PCoE Battery Data Set (BatteryAgingARC lots; EIS 0.1 Hz-5 kHz, "
    "48 points per sweep)"
)
OUTER = "5.+Battery+Data+Set.zip"


def frequencies() -> list[float]:
    """The reconstructed 48-point grid (10 points/decade from 0.1 Hz)."""
    return [0.1 * 10 ** (index / 10) for index in range(POINTS)]


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import numpy as np
    import scipy.io as sio

    root = DATA / SLUG / OUTER
    grid = frequencies()
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per impedance cycle (Battery_impedance, 48 "
            "points, 0.1 Hz-5 kHz). The source has no frequency axis: the "
            "grid is reconstructed as 10 points/decade (48 = 4.7 decades; "
            "README states 0.1 Hz-5 kHz) and checked against a linear "
            "grid by circuit fitting (log rel-RSS ~5e-3 vs ~3e-2). "
            "Rectified_Impedance (39 points) is ignored. Expressions are "
            "empty: the dataset labels cells and cycles, not circuits."
        ),
    )
    total = 0
    duplicates = 0
    seen: set[str] = set()
    with zipfile.ZipFile(root) as outer:
        lots = sorted(
            name for name in outer.namelist() if name.endswith(".zip")
        )
        for lot in lots:
            tag = Path(lot).stem.split("BatteryAgingARC")[-1].strip("-_")
            with zipfile.ZipFile(io.BytesIO(outer.read(lot))) as bundle:
                for name in sorted(item for item in bundle.namelist() if item.endswith(".mat")):
                    cell = Path(name).stem
                    mat = sio.loadmat(
                        io.BytesIO(bundle.read(name)),
                        squeeze_me=True,
                        struct_as_record=False,
                    )
                    cycles = np.atleast_1d(mat[cell].cycle)
                    sweeps = [
                        np.atleast_1d(cycle.data.Battery_impedance)
                        for cycle in cycles
                        if cycle.type == "impedance"
                        and len(np.atleast_1d(cycle.data.Battery_impedance)) == POINTS
                    ]
                    # The lots overlap (e.g. 25-28 appear in two zips with
                    # identical content): skip a cell whose sweeps were
                    # already emitted, identified by a content fingerprint.
                    digest = hashlib.sha1()
                    for sweep in sweeps:
                        digest.update(np.ascontiguousarray(sweep).tobytes())
                    fingerprint = digest.hexdigest()
                    if fingerprint in seen:
                        duplicates += 1
                        continue
                    seen.add(fingerprint)
                    for index, sweep in enumerate(sweeps):
                        writer.add(
                            f"{cell}-imp{index:03d}",
                            cell,
                            grid,
                            [complex(value) for value in sweep],
                            source=f"nasa-pcoe:{tag}",
                        )
                        total += 1
    if total == 0:
        raise RuntimeError("no impedance sweeps parsed; is data/real/nasa-pcoe present?")
    writer.notes += f" Duplicate cell archives across lots skipped: {duplicates}."
    return writer.write()
