#!/usr/bin/env python3
"""Imports the ferricyanide spectra of test 9 (``paper/protocols/test-9/PROTOCOL.md`` §3).

    python3 scripts/test9/import_ferri.py [--check]

Reads every ``.teq4Z`` export under ``datasets/20261210/``: a header of quoted
key-value lines, then one row per frequency ``index,frequency_hz,|Z|_ohm,phase_deg``
(the format of tests 6 and 7; rows with zero frequency are padding and are
dropped). Nothing is re-gridded, smoothed or fitted. The DC potential is the
header field ``Vinicial:`` (mV); the concentration is read from the file name.
The ``.teq4`` files (voltammograms) are not read.

Writes ``datasets/banks/ferri-lab-test9/`` with ``spectra/<id>.csv``
(``frequency_hz,z_re,z_im``), ``truth.csv`` (one row per spectrum: electrode,
diameter, concentration, potential, group) and ``spectra.sha256``, and
``paper/protocols/test-9/source-sha256.txt``. With ``--check`` it writes
nothing and prints the table. It runs no engine.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test6"))
from import_teq4z import read_teq4z  # noqa: E402

SOURCE = ROOT / "datasets" / "20261210"
BANK = ROOT / "datasets" / "banks" / "ferri-lab-test9"
SOURCES = ROOT / "paper" / "protocols" / "test-9" / "source-sha256.txt"
# Folder -> (electrode, disc diameter in mm, group); protocol §3.
FOLDERS = {
    "GC": ("GC", 3.0, "main"),
    "11au": ("Au", 0.8, "main"),
    "gcAntesDeCambiarRE": ("GC-oldRE", 3.0, "oldRE"),
}
FIELDS = ("id", "file", "electrode", "diameter_mm", "concentration_mM", "potential_mV",
          "f_max_hz", "f_min_hz", "points", "group")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def header(path: Path) -> dict[str, str]:
    out = {}
    for line in path.read_text(encoding="latin-1").splitlines():
        if line.startswith('"'):
            parts = [part.strip('"') for part in line.split(",")]
            out[parts[0]] = parts[1] if len(parts) > 1 else ""
    return out


def records() -> list[tuple[dict, list]]:
    out = []
    for folder, (electrode, diameter, group) in FOLDERS.items():
        for path in sorted((SOURCE / folder).glob("*.teq4Z")):
            match = re.match(r"\s*(\d+)\s*mM", path.stem)
            if not match:
                raise SystemExit(f"{path}: no concentration in the file name")
            concentration = int(match.group(1))
            potential = int(float(header(path)["Vinicial:"]))
            rows = read_teq4z(path)
            frequencies = [row[0] for row in rows]
            short = "-1Hz" if min(frequencies) > 0.5 else ""
            ident = f"{electrode}-{concentration}mM-{potential}mV{short}"
            out.append(({"id": ident, "file": str(path.relative_to(ROOT)), "electrode": electrode,
                         "diameter_mm": diameter, "concentration_mM": concentration, "potential_mV": potential,
                         "f_max_hz": max(frequencies), "f_min_hz": min(frequencies), "points": len(rows),
                         "group": group}, rows))
    ids = [record["id"] for record, _ in out]
    if len(set(ids)) != len(ids):
        raise SystemExit(f"duplicate identifiers: {sorted(i for i in ids if ids.count(i) > 1)}")
    return out


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    items = records()
    for record, _ in items:
        print(" ".join(f"{record[k]}" for k in ("id", "group", "points", "f_min_hz")))
    if args.check:
        return 0
    (BANK / "spectra").mkdir(parents=True, exist_ok=True)
    with (BANK / "truth.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        for record, rows in items:
            writer.writerow(record)
            with (BANK / "spectra" / f"{record['id']}.csv").open("w", newline="", encoding="utf-8") as out:
                spectrum = csv.writer(out)
                spectrum.writerow(("frequency_hz", "z_re", "z_im"))
                spectrum.writerows((f"{f!r}", f"{re_!r}", f"{im!r}") for f, re_, im in rows)
    (BANK / "spectra.sha256").write_text(
        "".join(f"{sha256(BANK / 'spectra' / (r['id'] + '.csv'))}  spectra/{r['id']}.csv\n" for r, _ in items))
    sources = sorted(SOURCE.rglob("*"))
    SOURCES.parent.mkdir(parents=True, exist_ok=True)
    SOURCES.write_text("".join(f"{sha256(p)}  {p.relative_to(ROOT)}\n" for p in sources if p.is_file()))
    print(f"wrote {len(items)} spectra to {BANK.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
