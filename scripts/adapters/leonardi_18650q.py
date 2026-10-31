"""Bank for the Leonardi INR18650-30Q dataset (`data/real/leonardi-18650q/`).

Source: Mendeley `10.17632/g7ncmhrcrz.2` (eight INR18650-30Q cells aged
to 80 % capacity). XLSX layout (openpyxl; run under the Autoeis venv):

- `ExperimentalDATA/EISexpCellNN.xlsx` (one sheet `CH1`, one block per
  cell): long format `Aging cycle, SOH(%), SOC(%), R_int(%), Frequency(Hz),
  Zmod(Ohm), Zphz(deg), Zreal(Ohm), Zimg(Ohm), OCV(V)` — each
  `(aging cycle, SOC)` group is one spectrum;
- `OutputDATA/Circuit_parameter_CellNN.xlsx`: the published fit per
  `(SOC, aging_cycle)`: `L, R, R_ct1, Q1, alpha1, R_ct2, Q2, alpha2, Zw`
  plus fit statistics and degradation modes `LAM%, LLI, CL` — emitted as
  the `params.csv` companion.

    ~/.cache/eis-autoeis-venv/bin/python -m scripts.adapters leonardi-18650q
"""

from __future__ import annotations

import csv
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "leonardi-18650q"
ROOT = "Lithium-ion cells EIS dataset with fitting and deg"
SOURCE = (
    "Mendeley 10.17632/g7ncmhrcrz.2 (Leonardi et al., INR18650-30Q, 8 "
    "cells, EIS + 9-parameter fits + LAM/LLI/CL degradation modes)"
)


def _sheets(path: Path) -> list[list[tuple]]:
    """All rows of every sheet of one workbook."""
    import openpyxl

    workbook = openpyxl.load_workbook(path, read_only=True, data_only=True)
    return [
        list(sheet.iter_rows(values_only=True)) for sheet in workbook.worksheets
    ]


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SLUG / ROOT
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per (aging cycle, SOC) group of the long-format "
            "EISexpCellNN.xlsx; Z from Zreal/Zimg, frequency from the "
            "Frequency column (per-point). The OutputDATA fits land in "
            "params.csv (id, cell, aging_cycle, SOC, L, R, R_ct1, Q1, "
            "alpha1, R_ct2, Q2, alpha2, Zw, R2, RMSE, LAM %, LLI, CL) "
            "covers the (SOC, aging cycle) pairs published in OutputDATA "
            "(488 of the 500 spectra; the rest have no fit); expressions "
            "stay empty (the circuit topology is the study's)."
        ),
    )
    count = 0
    for path in sorted((root / "ExperimentalDATA").glob("EISexpCell*.xlsx")):
        cell = path.stem.replace("EISexpCell", "Cell")
        for rows in _sheets(path):
            header = [str(value) if value is not None else "" for value in rows[0]]
            column = {name.strip(): index for index, name in enumerate(header)}
            groups: dict[tuple, list[tuple]] = {}
            for row in rows[1:]:
                if row[column["Frequency(Hz)"]] is None:
                    continue
                key = (int(row[column["Aging cycle"]]), int(row[column["SOC(%)"]]))
                groups.setdefault(key, []).append(row)
            for (cycle, soc), points in sorted(groups.items()):
                frequencies = [float(point[column["Frequency(Hz)"]]) for point in points]
                impedance = [
                    complex(float(point[column["Zreal(Ohm)"]]), float(point[column["Zimg(Ohm)"]]))
                    for point in points
                ]
                writer.add(
                    f"{cell}-c{cycle:03d}-soc{soc:03d}",
                    f"{cell}-soc{soc:03d}",
                    frequencies,
                    impedance,
                )
                count += 1
    if count == 0:
        raise RuntimeError("no EIS groups parsed; is data/real/leonardi-18650q present?")

    params_lines: list[str] = []
    for path in sorted((root / "OutputDATA").glob("Circuit_parameter_Cell*.xlsx")):
        cell = path.stem.replace("Circuit_parameter_", "")
        for rows in _sheets(path):
            header = [str(value) if value is not None else "" for value in rows[0]]
            names = [" ".join(name.split()) for name in header]
            if not params_lines:
                params_lines.append(
                    "id,cell,aging_cycle,SOC,"
                    + ",".join(name for name in names if name not in ("SOC", "aging_cycle"))
                )
            for row in rows[1:]:
                if row[0] is None:
                    continue
                soc = int(row[names.index("SOC")])
                cycle = int(row[names.index("aging_cycle")])
                values = []
                for index, name in enumerate(names):
                    if name in ("SOC", "aging_cycle"):
                        continue
                    values.append(str(row[index]))
                params_lines.append(
                    f"{cell}-c{cycle:03d}-soc{soc:03d},{cell},{cycle},{soc},"
                    + ",".join(values)
                )
    writer.notes += f" Spectra: {count}; params rows: {max(0, len(params_lines) - 1)}."
    directory = writer.write()
    (directory / "params.csv").write_text(
        "\n".join(params_lines) + ("\n" if params_lines else "")
    )
    return directory