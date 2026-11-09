#!/usr/bin/env python3
"""Imports the sources of sealed test 5 into banks (`paper/protocols/test-5/PROTOCOL.md` §3).

    python3 scripts/test5/import_sources.py d1 --archive <Zenodo 22178264 archive>
    python3 scripts/test5/import_sources.py d2 --sources <folder with the Lentka files>
    python3 scripts/test5/import_sources.py d3 --sources <folder with the Lentka files>

Each bank gets `spectra/<id>.csv` (`frequency_hz,z_re,z_im`, as measured, no
re-gridding), `truth.csv` (the constructed topology) and `manifest.json` (the
source hash and the nominal component values). The importer reads files only:
it runs no engine and fits nothing. The source archive is read in place and
never extracted.
"""

from __future__ import annotations

import argparse
import cmath
import csv
import hashlib
import io
import json
import math
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BANKS = ROOT / "datasets" / "banks"
SHEET = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"

D1_BANK = "dummy-randles-miranda"
D1_TOPOLOGY = "R0-p(R1,C1)"
D1_NOMINAL = {"R0": 100.0, "R1": 1000.0, "C1": 1.0e-6}
D1_DIRECTORY = "data/Main_Fig4/"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def xlsx_rows(data: bytes) -> list[list]:
    """The first sheet of an .xlsx workbook as rows of strings and floats (standard library only)."""
    book = zipfile.ZipFile(io.BytesIO(data))
    shared = []
    if "xl/sharedStrings.xml" in book.namelist():
        for item in ET.fromstring(book.read("xl/sharedStrings.xml")).iter(f"{SHEET}si"):
            shared.append("".join(text.text or "" for text in item.iter(f"{SHEET}t")))
    rows = []
    for row in ET.fromstring(book.read("xl/worksheets/sheet1.xml")).iter(f"{SHEET}row"):
        values = []
        for cell in row.iter(f"{SHEET}c"):
            value = cell.find(f"{SHEET}v")
            if value is None:
                inline = cell.find(f"{SHEET}is")
                values.append("".join(t.text or "" for t in inline.iter(f"{SHEET}t")) if inline is not None else None)
            elif cell.get("t") == "s":
                values.append(shared[int(value.text)])
            else:
                values.append(float(value.text))
        rows.append(values)
    return rows


def write_bank(slug: str, spectra: dict[str, list[tuple[float, float, float]]], topology: str,
               nominal: dict[str, dict[str, float]], source: dict, notes: str) -> None:
    folder = BANKS / slug
    (folder / "spectra").mkdir(parents=True, exist_ok=True)
    for stale in (folder / "spectra").glob("*.csv"):
        stale.unlink()
    for spectrum_id, points in spectra.items():
        with (folder / "spectra" / f"{spectrum_id}.csv").open("w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            for frequency, real, imaginary in points:
                writer.writerow([repr(frequency), repr(real), repr(imaginary)])
    with (folder / "truth.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["id", "label", "expression", "points", "source"])
        for spectrum_id, points in spectra.items():
            writer.writerow([spectrum_id, "constructed network", topology, len(points), slug])
    spectra_digest = hashlib.sha256()
    for path in sorted((folder / "spectra").glob("*.csv")):
        spectra_digest.update(path.read_bytes())
    manifest = {
        "version": 1,
        "slug": slug,
        "spectra": len(spectra),
        "points": sum(len(points) for points in spectra.values()),
        "source": source["citation"],
        "source_sha256": source["files"],
        "labels": {"constructed network": topology},
        "nominal": nominal,
        "notes": notes,
        "spectra_sha256": spectra_digest.hexdigest(),
        "truth_sha256": hashlib.sha256((folder / "truth.csv").read_bytes()).hexdigest(),
    }
    (folder / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
                                          encoding="utf-8")
    print(f"wrote {folder} ({len(spectra)} spectra)")


def d1(args: argparse.Namespace) -> int:
    data = args.archive.read_bytes()
    archive = zipfile.ZipFile(io.BytesIO(data))
    members = sorted(name for name in archive.namelist()
                     if D1_DIRECTORY in name and name.endswith(".xlsx"))
    if len(members) != 8:
        raise SystemExit(f"expected the 8 dummy-cell exports of {D1_DIRECTORY}, found {len(members)}")
    spectra, nominal = {}, {}
    for name in members:
        rows = xlsx_rows(archive.read(name))
        header, body = rows[0], rows[1:]
        f, re_, im = header.index("Frequency (Hz)"), header.index("Z' (Ω)"), header.index("-Z'' (Ω)")
        stem = Path(name).stem
        spectrum_id = "".join(ch if ch.isalnum() else "-" for ch in stem).strip("-").lower()
        spectra[spectrum_id] = [(row[f], row[re_], -row[im]) for row in body]
        nominal[spectrum_id] = dict(D1_NOMINAL)
    write_bank(
        D1_BANK, spectra, D1_TOPOLOGY, nominal,
        {"citation": "Gonzalez, Toledo and Miranda, Zenodo doi:10.5281/zenodo.22178264 v1.0.0 (CC BY 4.0), "
                     "data/Main_Fig4: dummy-cell and potentiostat validation exports",
         "files": [{"name": args.archive.name, "size": len(data), "sha256": sha256_bytes(data)}]},
        "Physical Randles dummy cell R0 = 100 ohm in series with (R1 = 1 kohm || C1 = 1 uF), nominal values "
        "from the source documentation. One spectrum per export, 60 points, 100 kHz to 0.1 Hz, as exported; "
        "z_im = -(-Z'').",
    )
    return 0


D2_BANK = "dummy-beaunier-lentka"
D2_TOPOLOGY = "p(C1,R1-p(R2,C2))"
# Stated on the page of doi:10.34808/4gns-yv68 (Cc, Rp, Rct, Cdl); the HIADAC
# pages state no component values, so their spectra carry no nominal values.
D2_NOMINAL_PULSE = {"C1": 314.6e-12, "R1": 9.935e9, "R2": 4.969e9, "C2": 2.22e-9}
D2_FILES = {
    "pulse-excitation": ("pomiar_U_I_irr_1G_pom1000s_12bit_0s1.zip", "10.34808/4gns-yv68", "CC BY 4.0"),
    "hiadac-2-wire": ("model_RC_2w.txt", "10.34808/zy3k-k339", "CC BY-NC 4.0"),
    "hiadac-3-wire": ("model_RC_3w.txt", "10.34808/6vsq-ge59", "CC BY-NC 4.0"),
}
D3_BANK = "dummy-diode-lentka"
D3_TOPOLOGY = "R0-p(R1,C1)"
D3_NOMINAL = {"R0": 1000.0, "C1": 999.1e-9}
D3_FILE = ("dioda_0V_02-26-2008.log", "10.34808/qsv8-v072", "CC BY-NC 4.0")
D3_BAND_HZ = (0.01, 1.0e5)


def gamry_like_rows(text: str) -> list[tuple[float, float, float]]:
    """Rows `No;Time;Frequency;ReZ;ImZ;...` of the Lentka exports; ImZ is stored as -Z''."""
    points = []
    for line in text.splitlines():
        cells = line.strip().split(";")
        if len(cells) >= 5 and re.fullmatch(r"\d+", cells[0]) and "/" in cells[1]:
            points.append((float(cells[2]), float(cells[3]), -float(cells[4])))
    if not points:
        raise SystemExit("no impedance rows found")
    return points


def d2(args: argparse.Namespace) -> int:
    spectra, nominal, files = {}, {}, []
    for spectrum_id, (name, doi, licence) in D2_FILES.items():
        data = (args.sources / name).read_bytes()
        files.append({"name": name, "doi": doi, "licence": licence, "size": len(data), "sha256": sha256_bytes(data)})
        if name.endswith(".zip"):
            archive = zipfile.ZipFile(io.BytesIO(data))
            members = [m for m in archive.namelist() if m.endswith(".txt")]
            if len(members) != 1:
                raise SystemExit(f"{name}: expected one text file, found {members}")
            text = archive.read(members[0]).decode("latin-1")
        else:
            text = data.decode("latin-1")
        spectra[spectrum_id] = gamry_like_rows(text)
        nominal[spectrum_id] = dict(D2_NOMINAL_PULSE) if spectrum_id == "pulse-excitation" else {}
    write_bank(
        D2_BANK, spectra, D2_TOPOLOGY, nominal,
        {"citation": "G. Lentka (and J. Hoja), Gdansk University of Technology, Bridge of Knowledge open research "
                     "data: doi:10.34808/4gns-yv68 (CC BY), doi:10.34808/zy3k-k339 and doi:10.34808/6vsq-ge59 "
                     "(CC BY-NC)", "files": files},
        "Physical Beaunier coating model p(Cc, Rp - p(Rct, Cdl)) built from discrete parts. Nominal values "
        "(Cc = 314.6 pF, Rp = 9.935 Gohm, Rct = 4.969 Gohm, Cdl = 2.22 nF) are stated only for the pulse-excitation "
        "dataset; the HIADAC pages state none. Rows as exported, no re-gridding; z_im = -ImZ (the exports store "
        "-Z'').",
    )
    return 0


def d3(args: argparse.Namespace) -> int:
    name, doi, licence = D3_FILE
    data = (args.sources / name).read_bytes()
    groups: dict[float, list[complex]] = {}
    for line in data.decode("latin-1").splitlines():
        cells = line.split()
        if len(cells) >= 11 and re.fullmatch(r"\d+", cells[0]):
            frequency, modulus, phase = float(cells[1]), float(cells[5]), float(cells[6])
            groups.setdefault(frequency, []).append(cmath.rect(modulus, math.radians(phase)))
    if not groups:
        raise SystemExit(f"{name}: no impedance rows found")
    low, high = D3_BAND_HZ
    points = []
    for frequency in sorted(groups, reverse=True):
        if low <= frequency <= high:
            mean = sum(groups[frequency]) / len(groups[frequency])
            points.append((frequency, mean.real, mean.imag))
    write_bank(
        D3_BANK, {"diode-0v": points}, D3_TOPOLOGY, {"diode-0v": dict(D3_NOMINAL)},
        {"citation": f"G. Lentka, Gdansk University of Technology, Bridge of Knowledge open research data, doi:{doi} "
                     f"({licence})",
         "files": [{"name": name, "doi": doi, "licence": licence, "size": len(data), "sha256": sha256_bytes(data)}]},
        "Physical RC model with a 1N4148 silicon diode at 0 V DC, measured between RE1 and RE2+WE: R1 = 1 kohm "
        "(0.1 %) in series with (diode || C2 = 999.1 nF), from the circuit figure of the dataset page. The diode "
        "at 0 V is taken as a resistor (its dynamic resistance, no nominal value) in parallel with its junction "
        "capacitance, which merges with C2. Z = |Zx| exp(j ph) from the |Zx| and ph columns (the ReZ column has "
        "the opposite sign); the repeated readings at each frequency are averaged as complex numbers, and the "
        "frequencies outside the documented 10 mHz - 100 kHz range (5 mHz, 1 MHz) are left out.",
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("d1")
    p.add_argument("--archive", type=Path, required=True)
    p.set_defaults(func=d1)
    for command, func in (("d2", d2), ("d3", d3)):
        p = sub.add_parser(command)
        p.add_argument("--sources", type=Path, required=True)
        p.set_defaults(func=func)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
