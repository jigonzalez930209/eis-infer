#!/usr/bin/env python3
"""Imports the laboratory dummy cells of sealed test 6 into a bank (protocol §3).

    python3 scripts/test6/import_teq4z.py

Reads every `.teq4Z` export in `datasets/20260505/`: a header of quoted
key-value lines, a line with the row count, five index rows, then one row per
frequency `index,frequency_hz,|Z|_ohm,phase_deg`. Rows with zero frequency are
padding and are dropped; nothing is re-gridded or smoothed. Writes
`datasets/banks/dummy-lab-20260505/` with `spectra/<id>.csv`
(`frequency_hz,z_re,z_im`, Z = Z' + jZ''), `truth.csv` (the constructed
topology of each file, protocol §3) and `manifest.json` (source hashes). It
runs no engine and fits nothing.
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "datasets" / "20260505"
BANK = ROOT / "datasets" / "banks" / "dummy-lab-20260505"

# File stem -> (population, constructed topology); protocol §3. `None` means
# the network is not known and the spectrum enters no gate.
NETWORKS = {
    "r1-c1": ("L1", "R0-C1"),
    "r1-c2": ("L1", "R0-C1"),
    "r1-c3": ("L1", "R0-C1"),
    "r1-c4": ("L1", "R0-C1"),
    "p(r1,c1)": ("L2", "p(R1,C1)"),
    "p(r1,c2)": ("L2", "p(R1,C1)"),
    "p(r1,c3)": ("L2", "p(R1,C1)"),
    "p(r1,c4)": ("L2", "p(R1,C1)"),
    "r3-p(r5,c4)-p(r2,c3)": ("L3", "R0-p(R1,C1)-p(R2,C2)"),
    "p(r3.3k,c0.1uF)-p(3.3k,c1uF)-r330": ("L3", "R0-p(R1,C1)-p(R2,C2)"),
    "r1-p(c4,l1)": ("L4", "R0-p(C1,L1)"),
    "r1-p(c4,l4)": ("L4", "R0-p(C1,L1)"),
    "r1-p(c4,l4) 1kHz - 500KHz": ("L4", "R0-p(C1,L1)"),
    "r1-p(c4,l4) 5kHz - 100KHz 100pts": ("L4", "R0-p(C1,L1)"),
    "r1-p(L3,C4)-p(c3,r5)": ("L5", "R0-p(C1,L1)-p(R2,C2)"),
    "r1-p(L3,C4)-p(c3,r5)500KHz": ("L5", "R0-p(C1,L1)-p(R2,C2)"),
    "r1-p(L3,C4)-p(c3,r5)250KHza5000": ("L5", "R0-p(C1,L1)-p(R2,C2)"),
    "r23-22+-10": ("L6", None),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def spectrum_id(stem: str) -> str:
    return re.sub(r"[^A-Za-z0-9.+-]+", "_", stem).strip("_")


def read_teq4z(path: Path) -> list[tuple[float, float, float]]:
    rows = []
    for line in path.read_text(encoding="latin-1").splitlines():
        if line.startswith('"') or not line.strip():
            continue
        fields = line.split(",")
        if len(fields) != 4:
            continue
        frequency, modulus, phase = (float(value) for value in fields[1:])
        if frequency <= 0:
            continue
        angle = math.radians(phase)
        rows.append((frequency, modulus * math.cos(angle), modulus * math.sin(angle)))
    if len(rows) < 10:
        raise SystemExit(f"{path.name}: only {len(rows)} data rows")
    return rows


def main() -> int:
    files = sorted(SOURCE.glob("*.teq4Z"))
    if {path.stem for path in files} != set(NETWORKS):
        raise SystemExit(f"files and protocol differ: {sorted({p.stem for p in files} ^ set(NETWORKS))}")
    (BANK / "spectra").mkdir(parents=True, exist_ok=True)
    truth, sources = [], []
    for path in files:
        population, topology = NETWORKS[path.stem]
        key = spectrum_id(path.stem)
        with (BANK / "spectra" / f"{key}.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            for row in read_teq4z(path):
                writer.writerow([repr(value) for value in row])
        truth.append({"id": key, "population": population, "expression": topology or "", "source": path.name})
        sources.append({"file": path.name, "sha256": sha256(path)})
    with (BANK / "truth.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "population", "expression", "source"])
        writer.writeheader()
        writer.writerows(truth)
    (BANK / "manifest.json").write_text(json.dumps({
        "bank": BANK.name, "spectra": len(truth), "source_sha256": sources,
        "note": "Laboratory dummy cells measured 5 May 2026; nominal values not recorded (protocol §3).",
    }, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(truth)} spectra to {BANK}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
