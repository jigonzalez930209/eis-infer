"""Bank for the corrosion-bayesian canonical ECM sets (Zenodo `13351508`).

Source: `data/real/corrosion-bayesian/generated/<Regime>/*.csv` —
1 000 generated spectra per canonical corrosion ECM (2 % noise),
extracted from the `*.rar` archives (RAR5; libarchive reads them, no
system unrar is installed; the one-off extraction command lives in
`docs/ADAPTERS.md`).

The file name encodes the exact circuit and parameters, e.g.
`R1-[R2,P3]-[1000.0, 1007615.6, 9724705.2, 0.6822].csv`:

- `[a,b]` = parallel, `-` = series (ZView convention); `R` = resistor,
  `P` = CPE. The three canonical circuits map to the DSL as
  `R0-p(R1,CPE1)` (Uniform), `p(CPE1,CPE2-R0)-R1` (Passivating) and
  `R0-p(CPE1,R1-p(CPE2,R2-CPE3))` (Coating).
- The `P` value is stored in the impedance form `Z = Q·(jω)^-n`, so the
  bank's CPE admittance parameter is `q = 1/Q` (verified against the
  CSV: the exact parameters reproduce the spectra at the 2 % noise
  floor, 0.022 / 0.028 / 0.035 for Uniform / Coating / Passivating).
- The file parameter order already matches the DSL depth-first order.

The bank carries the exact expression per spectrum (`truth.csv`) and a
`params.csv` companion (`id,expression,parameters` with the DSL-order
values as a JSON list). The three characteristic `.npy` spectra of the
source stay in the `corrosion-bayesian` bank.
"""

from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from .common import DATA, BankWriter

SLUG = "corrosion-bayesian-sets"
# Downloaded source directory (the .rar archives and the extracted tree).
SOURCE_DIR = "corrosion-bayesian"
SOURCE = (
    "Zenodo 10.5281/zenodo.13351508 (three canonical corrosion ECMs, "
    "1 000 generated spectra each, 2 % noise)"
)

# file-name circuit -> (DSL expression, per-parameter transform of the
# name's value list: True = the CPE admittance is 1/Q)
CIRCUITS = {
    "R1-[R2,P3]": ("R0-p(R1,CPE1)", [False, False, True, False]),
    "[P1,P2-R3]-R4": ("p(CPE1,CPE2-R0)-R1", [True, False, True, False, False, False]),
    "R1-[P2,R3-[P4,R5-P6]]": (
        "R0-p(CPE1,R1-p(CPE2,R2-CPE3))",
        [False, True, False, False, True, False, False, True, False],
    ),
}
NAME = re.compile(r"^(?P<circuit>.+?)-\[(?P<params>[^\]]+)\]\.csv$")


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    root = DATA / SOURCE_DIR / "generated"
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "One spectrum per generated CSV (three canonical corrosion "
            "ECMs, 1 000 each, 2 % noise). truth.csv carries the exact "
            "expression; params.csv the DSL-order values (CPE admittance "
            "= 1/Q of the file name). See the adapter docstring for the "
            "circuit/parameter mapping."
        ),
    )
    companion: list[tuple[str, str, str, str]] = []
    count = 0
    for regime_dir in sorted(root.iterdir()):
        if not regime_dir.is_dir():
            continue
        label = regime_dir.name.lower()
        index = 0
        for path in sorted(regime_dir.glob("*.csv")):
            match = NAME.match(path.name)
            if match is None:
                continue
            circuit = match.group("circuit")
            entry = CIRCUITS.get(circuit)
            if entry is None:
                raise RuntimeError(f"unknown circuit in file name: {path.name}")
            expression, transform = entry
            values = [float(value) for value in match.group("params").split(",")]
            if len(values) != len(transform):
                raise RuntimeError(f"parameter count mismatch: {path.name}")
            parameters = [
                1.0 / value if invert else value
                for value, invert in zip(values, transform)
            ]
            rows = list(csv.DictReader(path.open()))
            frequencies = [float(row["freq"]) for row in rows]
            impedance = [
                complex(float(row["Zreal"]), float(row["Zimag"])) for row in rows
            ]
            if not frequencies:
                continue
            identifier = f"{label}-{index:04d}"
            writer.add(identifier, label, frequencies, impedance, expression=expression)
            companion.append(
                (identifier, expression, json.dumps(parameters), path.name)
            )
            index += 1
            count += 1
    if count == 0:
        raise RuntimeError("no spectra parsed; is data/real/corrosion-bayesian/generated present?")
    directory = writer.write()
    with (directory / "params.csv").open("w", newline="") as handle:
        rows_writer = csv.writer(handle)
        rows_writer.writerow(["id", "expression", "parameters", "file"])
        rows_writer.writerows(companion)
    return directory
