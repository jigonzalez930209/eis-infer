"""Bank for the Galeotti LiPo dataset (`data/real/galeotti-lipo/`).

Source: Mendeley `10.17632/stcppt2r68.1` (LiPo LP-503562-IS-3, five
cells). Layout under `LiPo Battery ... ECM Data/`:

- `LiPO_<n>/EIS_Charge_discharge/` (name varies): the cycling/charge
  CSVs plus `EIS_<cycle>/` directories, one per aging cycle, each with
  `SOC.csv` (11 SoC values, in file order) and `<k>_EIS.csv`
  (`<k>_EIS.csv` = tab-separated `frequency_hz, Z', Z''`, Z'' as
  measured: positive small inductive tail at high frequency, negative
  capacitive arc at low frequency);
- `LiPO_<n>_fit/model_fit_cycle_<cycle>.csv`: the published ECM fit
  (`SOC,RO,R1,Q1,a1,R2,Q2,a2,Q,L`), emitted as the `params.csv`
  companion keyed like the spectra.

A bank spectrum is one `(cell, aging cycle, SoC)` sweep.
"""

from __future__ import annotations

import csv
import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "galeotti-lipo"
ROOT = "LiPo Battery LP-503562-IS-3 EIS, Capacity, ECM Data"
SOURCE = (
    "Mendeley 10.17632/stcppt2r68.1 (Galeotti et al., LiPo LP-503562-IS-3, "
    "5 cells x aging cycles x 11 SoC; EIS + ECM fits)"
)
CYCLE = re.compile(r"(\d+)")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG / ROOT
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per (cell, aging cycle, SoC); SoC read from "
            "SOC.csv in the same directory (file order). Frequencies are "
            "the first column of the tab-separated <k>_EIS.csv; Z'' as "
            "measured. The published ECM fits land in params.csv "
            "(cell,cycle,SOC,RO,R1,Q1,a1,R2,Q2,a2,Q,L); expressions stay "
            "empty because the fit's circuit topology is the study's, not "
            "a per-spectrum label."
        ),
    )
    params_rows: list[str] = [
        "id,cell,cycle,soc,RO,R1,Q1,a1,R2,Q2,a2,Q,L"
    ]
    count = 0
    for cell_dir in sorted(path for path in root.iterdir() if path.is_dir()):
        cell = cell_dir.name  # LiPO_1 .. LiPO_5
        eis_dirs = [
            child
            for child in cell_dir.rglob("EIS_*")
            if child.is_dir() and CYCLE.search(child.name) and (child / "SOC.csv").exists()
        ]
        for eis_dir in sorted(eis_dirs, key=lambda path: int(CYCLE.search(path.name).group(1))):
            cycle = int(CYCLE.search(eis_dir.name).group(1))
            soc_values = [
                float(line)
                for line in (eis_dir / "SOC.csv").read_text().split()
                if line.strip()
            ]
            for name in sorted(eis_dir.glob("*_EIS.csv")):
                index = int(CYCLE.search(name.stem).group(1))
                soc = soc_values[index] if index < len(soc_values) else 0.0
                rows = [
                    line.split()
                    for line in name.read_text().splitlines()
                    if line.strip()
                ]
                frequencies = [float(row[0]) for row in rows]
                impedance = [complex(float(row[1]), float(row[2])) for row in rows]
                spectrum_id = f"{cell}-c{cycle:03d}-s{round(soc * 100):03d}"
                writer.add(
                    spectrum_id,
                    f"{cell}-soc{round(soc * 100):03d}",
                    frequencies,
                    impedance,
                )
                count += 1
        fit_dir = root / f"{cell}_fit"
        for fit in sorted(fit_dir.glob("model_fit_cycle_*.csv")):
            cycle = int(CYCLE.search(fit.stem.rsplit("_", 1)[1]).group(1))
            with fit.open() as handle:
                for row in csv.DictReader(handle):
                    soc = float(row["SOC"])
                    spectrum_id = f"{cell}-c{cycle:03d}-s{round(soc * 100):03d}"
                    params_rows.append(
                        f"{spectrum_id},{cell},{cycle},{soc},{row['RO']},{row['R1']},"
                        f"{row['Q1']},{row['a1']},{row['R2']},{row['Q2']},{row['a2']},"
                        f"{row['Q']},{row['L']}"
                    )
    if count == 0:
        raise RuntimeError("no EIS files parsed; is data/real/galeotti-lipo present?")
    writer.notes += f" Spectra: {count}; params rows: {len(params_rows) - 1}."
    directory = writer.write()
    (directory / "params.csv").write_text("\n".join(params_rows) + "\n")
    return directory
