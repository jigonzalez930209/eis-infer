#!/usr/bin/env python3
"""Writes `metadata.csv` and `components.csv` of test 7 (light seal, 2026-11-22).

The laboratory recorded the component values in `values.txt` and in the folder
names, not in the protocol's templates. This script transcribes them: one row
per `.teq4Z` export (date, time and frequency range from the export header),
one component per position of each network. Every network has its own parts
(no part is assumed shared between networks), and a value written `9.xx` is in
kΩ (decisions of 2026-11-22). Fields the laboratory did not record are written
`not recorded`. No impedance value is read.

    python3 scripts/test7/write_metadata.py --source datasets/20261119
"""

from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

import import_lab

NR = "not recorded"
# Network folder prefix -> {position: (kind, value, unit)} from values.txt.
PARTS = {
    "N1": {"R0": ("R", 997, "ohm"), "C1": ("C", 1.029, "uF")},
    "N1_1": {"R1": ("R", 9.94, "kohm"), "C1": ("C", 1.017, "uF")},
    "N1_2": {"R0": ("R", 9.94, "kohm"), "C1": ("C", 1.017, "uF")},
    "N2": {"R1": ("R", 9.94, "kohm"), "C1": ("C", 97.9, "nF")},
    "N3": {"R0": ("R", 100, "ohm"), "R1": ("R", 993, "ohm"), "C1": ("C", 1.017, "uF")},
    "N4": {"R0": ("R", 101.9, "ohm"), "R1": ("R", 996, "ohm"), "C1": ("C", 97.9, "nF"),
           "R2": ("R", 9.95, "kohm"), "C2": ("C", 1.029, "uF")},
    "N5": {"R1": ("R", 9.94, "kohm"), "C1": ("C", 1.017, "uF")},
    "N6": {"R0": ("R", 101.9, "ohm"), "R1": ("R", 995, "ohm"), "C1": ("C", 97.9, "nF")},
    "N7": {"R0": ("R", 100, "ohm"), "R1": ("R", 9.94, "kohm"), "C1": ("C", 1.017, "uF"),
           "R2": ("R", 9.95, "kohm"), "C2": ("C", 97.9, "nF")},
    "N8": {"R0": ("R", 28.9, "ohm"), "R1": ("R", 3276, "ohm"), "C1": ("C", 1, "uF")},
    "N9": {"R0": ("R", 28.9, "ohm"), "R1": ("R", 3276, "ohm"), "C1": ("C", 1, "uF"),
           "R2": ("R", 3298, "ohm"), "C2": ("C", 10, "nF")},
}
# Chain folders `N0 con <value>ohms`: precision resistors; `N0 abierto`: open circuit.
CHAIN_R = re.compile(r"N0 con ([\d.]+)\s*(K?)ohms", re.IGNORECASE)


def header(path: Path) -> dict[str, str]:
    values = {}
    for line in path.read_text(encoding="latin-1").splitlines():
        if not line.startswith('"'):
            continue
        fields = [field.strip('"') for field in line.split(",")]
        values[fields[0].rstrip(":")] = fields[1] if len(fields) > 1 else ""
    return values


def network_of(folder: str) -> str:
    return folder.split()[0]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--source", type=Path, required=True)
    args = parser.parse_args()
    source = args.source
    components, meta = [], []
    for network, parts in PARTS.items():
        for position, (kind, value, unit) in parts.items():
            components.append({"label": f"{network}.{position}", "kind": kind, "part_type": NR,
                               "nominal": value, "nominal_unit": unit, "tolerance_percent": NR,
                               "measured": value, "measured_unit": unit, "dissipation_D": "",
                               "meter": NR, "meter_frequency_hz": NR, "notes": "value from values.txt"})
    for path in sorted(source.rglob("*.teq4Z")):
        relative = path.relative_to(source).as_posix()
        folder = relative.split("/")[0]
        network = network_of(folder)
        replicate = re.search(r"S(\d)\b|_(\d)\.teq4Z$", path.name)
        replicate = next(group for group in replicate.groups() if group) if replicate else "1"
        assigned = ""
        notes = ""
        if network == "N0":
            match = CHAIN_R.match(folder)
            if match:
                ohms = float(match.group(1)) * (1e3 if match.group(2) else 1.0)
                label = f"N0.R{match.group(1)}{match.group(2)}"
                if label not in {c["label"] for c in components}:
                    components.append({"label": label, "kind": "R", "part_type": "precision resistor",
                                       "nominal": ohms, "nominal_unit": "ohm", "tolerance_percent": NR,
                                       "measured": ohms, "measured_unit": "ohm", "dissipation_D": "",
                                       "meter": NR, "meter_frequency_hz": NR, "notes": "value from the folder name"})
                network, assigned = "Rprec", f"R={label}"
            else:
                network = "open"
        else:
            assigned = ";".join(f"{position}={network}.{position}" for position in PARTS[network])
            notes = f"constructed {import_lab.NETWORKS[network]}"
        info = header(path)
        month, day, year = info.get("Fecha", "").split("-") if info.get("Fecha") else ("", "", "")
        meta.append({
            "file": relative, "network": network, "replicate": replicate, "components": assigned,
            "date": f"{year}-{month}-{day}" if year else NR, "time": info.get("Hora") or NR,
            "potentiostat_make": "TEQ", "potentiostat_model": "TEQ4Z", "potentiostat_serial": NR,
            "software": "TEQ4Z export", "software_version": info.get("Version") or NR,
            "amplitude_mV_rms": NR, "dc_V": NR, "f_start_hz": info.get("Xmax") or NR,
            "f_end_hz": info.get("Xmin") or NR, "points_per_decade": NR, "integration": NR,
            "current_range": NR, "terminals": NR, "lead_connection": NR, "cable": NR, "mounting": NR,
            "faraday_cage": NR, "temperature_C": NR, "notes": notes,
        })
    for name, rows, fields in (("components.csv", components, import_lab.COMPONENT_FIELDS),
                               ("metadata.csv", meta, import_lab.META_FIELDS)):
        with (source / name).open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=list(fields))
            writer.writeheader()
            writer.writerows(rows)
    print(f"{len(meta)} exports, {len(components)} components")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
