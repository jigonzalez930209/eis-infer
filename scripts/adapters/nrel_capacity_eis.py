"""Bank for the NREL capacity-from-EIS study (`data/real/nrel-capacity-eis/`).

Source: GitHub `NatLabRockies/battery_capacity_from_eis` (Gasper et al.,
"Predicting battery capacity from impedance at varying temperature and
state-of-charge using machine learning"). The wide CSV
`python/DensoData_EIS.csv` holds one EIS measurement per row (402 rows):
identity columns (`seriesIdx`, `testGroup`, `cellname`, `name`, `TdegC`,
`soc`, `isInterpEIS`, `TdegC_EIS`, `soc_EIS`) plus 69 frequency columns
named `Zreal_<f>Hz`, `Zimag_<f>Hz`, `Zmag_<f>Hz`, `Zphz_<f>Hz` (3.2e4
down to 0.005 Hz).

The published fit table (`python/DensoData_EIS_parameters.csv`,
`L0,R0,R1,C1,R2,C2,Wo2_0,Wo2_1,C3`) carries **no ids**: its row order
comes from an `os.listdir` of the raw folder at export time (the folder
now holds 1 180 files, the table 402 rows), and re-aligning it by
least squares is ambiguous (only 3/402 rows self-match their spectrum).
The companion table is therefore **not** attached to the bank; the
circuit the researchers decided is documented in
`python/LinKK and ECM Fits.ipynb` (`circuit_def =
'L0-R0-p(R1,C1)-p(R2,C2)-Wo2-C3'`) and used as the validation truth.
The Zhang-2020 and Faraji-Niri studies of the same repository live in
`.mat` files and are not adapted here yet (noted in the manifest).
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "nrel-capacity-eis"
ROOT = "battery_capacity_from_eis-main"
SOURCE = (
    "GitHub NatLabRockies/battery_capacity_from_eis (NREL/DENSO: EIS at "
    "varying T and SoC; 402 Denso measurements with published fits)"
)
FREQUENCY = re.compile(r"^Zreal_(.+)Hz$")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    python_dir = DATA / SLUG / ROOT / "python"
    eis_path = python_dir / "DensoData_EIS.csv"
    rows = list(csv.DictReader(eis_path.open()))
    header = list(rows[0].keys())
    frequencies = [
        float(FREQUENCY.match(name).group(1)) for name in header if FREQUENCY.match(name)
    ]

    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per DensoData_EIS.csv row (69 frequencies, 3.2e4 "
            "down to 0.005 Hz); z_re/z_im from Zreal_*/Zimag_* columns. "
            "TdegC_EIS/soc_EIS recorded by row; isInterpEIS rows are "
            "flagged by the source's own interpolation column (kept: the "
            "spectra themselves are the measurements). The published fit "
            "table is not attached: it has no ids and its row order is "
            "unreproducible (see the adapter docstring); the documented "
            "circuit `L0-R0-p(R1,C1)-p(R2,C2)-Wo2-C3` lives in the "
            "notebook and is the validation truth. Zhang-2020 and "
            "Faraji-Niri (.mat) not adapted yet."
        ),
    )
    for index, row in enumerate(rows):
        impedance = [
            complex(float(row[f"Zreal_{fmt}Hz"]), float(row[f"Zimag_{fmt}Hz"]))
            for fmt in (
                name[len("Zreal_") : -len("Hz")]
                for name in header
                if FREQUENCY.match(name)
            )
        ]
        writer.add(
            f"denso-{index:04d}",
            row["cellname"] or row["testGroup"],
            frequencies,
            impedance,
            source=f"nrel-capacity-eis:denso:{row['testGroup']}",
        )
    directory = writer.write()

    params_path = python_dir / "DensoData_EIS_parameters.csv"
    params = list(csv.DictReader(params_path.open()))
    lines = ["id," + ",".join(params[0].keys())]
    for index, values in enumerate(params):
        lines.append(f"denso-{index:04d}," + ",".join(values[key] for key in values))
    (directory / "params.csv").write_text("\n".join(lines) + "\n")
    return directory
