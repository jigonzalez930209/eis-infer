#!/usr/bin/env python3
"""Imports the sources of sealed test 5 into banks (`paper/protocols/test-5/PROTOCOL.md` §3).

    python3 scripts/test5/import_sources.py d1 --archive <Zenodo 22178264 archive>

Each bank gets `spectra/<id>.csv` (`frequency_hz,z_re,z_im`, as measured, no
re-gridding), `truth.csv` (the constructed topology) and `manifest.json` (the
source hash and the nominal component values). The importer reads files only:
it runs no engine and fits nothing. The source archive is read in place and
never extracted.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("d1")
    p.add_argument("--archive", type=Path, required=True)
    p.set_defaults(func=d1)
    args = parser.parse_args()
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
