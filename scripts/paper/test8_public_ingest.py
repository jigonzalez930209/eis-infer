#!/usr/bin/env python3
"""Test 8P: convert the three registered sources to the engine's CSV and write truth.csv.

Written after download from the file formats and the documentation only
(``paper/protocols/test-8-public/PROTOCOL.md`` §4); no spectrum is plotted or
fitted. Sources are verified against the MD5 published by Zenodo.

* P1 (Gamry ``.DTA``): files with a ``ZCURVE`` table whose NOTES name the
  dummy cell and not the Samsung cell; columns Freq, Zreal, Zimag.
  Truth: ``R0-p(R1,C1)`` (UDC4 EIS section).
* P2 (``.mat`` of the impedance analyser): ``data_CHA`` is |Z| (ohm),
  ``data_CHB`` the phase (degrees), ``freq`` (Hz); network files named by
  topology (``RCp``, ``RCs``, ``RLp``, ``RLs``, ``LCp``, ``LCs``, ``RLCp``,
  ``RLCs``); single components, ``CIRCUIT*`` (topology not stated), smoothed
  copies (``*_smooth``, not measurements) and VNA files excluded; points above
  1 MHz dropped. Deviation 1 (``DEVIATIONS.md``): the sweep is linear (137.5 kHz
  steps, against the LOG of ``config.txt``), so at most 8 points remain below
  1 MHz; every P2 spectrum is converted but excluded from the bank.
* P3 (processed CSV, Z'' convention): measured columns only.

    uv run --no-project --with scipy python scripts/paper/test8_public_ingest.py \
        --downloads ~/eis-dev-work/test8p/downloads --out datasets/banks/test8-public
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import math
import re
import zipfile
from pathlib import Path

MD5 = {"P1": "9beff7ba6d48d554183d0f7a76049f8f", "P2": "05f372aa5a13ab48a069bf5c0c765116",
       "P3": "03d9ea5cd36ac40955a7baa618c55a95"}
DOI = {"P1": "10.5281/zenodo.24483084", "P2": "10.5281/zenodo.23259842", "P3": "10.5281/zenodo.22973936"}
P2_TOPOLOGY = {"RCp": ("A", "p(R0,C1)"), "RCs": ("A", "R0-C1"), "RLp": ("B", "p(R0,L1)"), "RLs": ("B", "R0-L1"),
               "LCp": ("B", "p(L0,C1)"), "LCs": ("B", "L0-C1"), "RLCp": ("B", "p(R0,L1,C2)"),
               "RLCs": ("B", "R0-L1-C2")}
P2_FMAX = 1e6
P3_FILES = {"datasetA_spectrum_and_fit.csv": ("A", "R0-p(R1,C1)"),
            "datasetB_spectrum_and_fit.csv": ("A", "R0-p(R1,C1)-p(R2,C2)"),
            "ferri_ferrocyanide_10mM_spectrum.csv": ("D", "R0-p(C1,R1-W1)"),
            "ferri_ferrocyanide_15mM_spectrum.csv": ("D", "R0-p(C1,R1-W1)"),
            "ferri_ferrocyanide_20mM_spectrum.csv": ("D", "R0-p(C1,R1-W1)")}


def slug(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def p1(archive: zipfile.ZipFile, excluded: list):
    for name in sorted(n for n in archive.namelist() if n.upper().endswith(".DTA")):
        lines = archive.read(name).decode("latin-1").splitlines()
        stem = Path(name).stem
        notes = []
        for i, line in enumerate(lines):
            if line.startswith("NOTES"):
                count = int(line.split("\t")[2])
                notes = lines[i + 1:i + 1 + count]
                break
        text = " ".join(notes).lower()
        start = next((i for i, line in enumerate(lines) if line.startswith("ZCURVE")), None)
        if start is None:
            excluded.append(("P1", name, "no ZCURVE table (not an impedance spectrum)"))
            continue
        if "samsung" in text or "dummy" not in text:
            excluded.append(("P1", name, f"notes do not name the dummy cell: {' '.join(notes)[:80]}"))
            continue
        header = lines[start + 1].split("\t")
        col = {k: header.index(k) for k in ("Freq", "Zreal", "Zimag")}
        points = []
        for line in lines[start + 3:]:
            parts = line.split("\t")
            if len(parts) < len(header) or not parts[1].strip():
                break
            points.append(tuple(float(parts[col[k]].replace(",", ".")) for k in ("Freq", "Zreal", "Zimag")))
        yield f"p1-{slug(stem)}", "A", "R0-p(R1,C1)", points


def p2(archive: zipfile.ZipFile, excluded: list):  # yields nothing: deviation 1
    import scipy.io

    yield from ()

    for name in sorted(archive.namelist()):
        stem = Path(name).stem
        if not name.endswith(".mat"):
            if not name.endswith("/"):
                excluded.append(("P2", name, "not an impedance-analyser .mat file"))
            continue
        match = re.fullmatch(r"(RLCp|RLCs|RCp|RCs|RLp|RLs|LCp|LCs)(\d+)", stem)
        if not match:
            reason = "smoothed copy" if stem.endswith("_smooth") else "single component or topology not stated"
            excluded.append(("P2", name, reason))
            continue
        group, expression = P2_TOPOLOGY[match.group(1)]
        data = scipy.io.loadmat(io.BytesIO(archive.read(name)))
        freq, mod, phase = data["freq"][0], data["data_CHA"][0], data["data_CHB"][0]
        points = [(f, m * math.cos(math.radians(p)), m * math.sin(math.radians(p)))
                  for f, m, p in zip(freq, mod, phase) if f <= P2_FMAX]
        excluded.append(("P2", name, f"deviation 1: linear sweep, {len(points)} points at or below 1 MHz "
                                     f"(group {group}, {expression})"))


def p3(archive: zipfile.ZipFile, excluded: list):
    for name in sorted(archive.namelist()):
        base = Path(name).name
        if base not in P3_FILES:
            continue
        group, expression = P3_FILES[base]
        rows = csv.DictReader(io.StringIO(archive.read(name).decode("utf-8")))
        points = [(float(r["frequency_Hz"]), float(r["Z_real_ohm"]), float(r["Z_imag_ohm"])) for r in rows]
        yield f"p3-{slug(base.replace('_spectrum_and_fit.csv', '').replace('_spectrum.csv', ''))}", group, expression, points


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--downloads", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()

    (args.out / "spectra").mkdir(parents=True, exist_ok=True)
    truth, excluded, sources = [], [], {}
    for source, reader in (("P1", p1), ("P2", p2), ("P3", p3)):
        path = args.downloads / f"{source}.zip"
        md5 = hashlib.md5(path.read_bytes()).hexdigest()
        if md5 != MD5[source]:
            raise SystemExit(f"{source}: MD5 {md5} differs from the registered {MD5[source]}")
        sources[source] = {"doi": DOI[source], "md5": md5}
        with zipfile.ZipFile(path) as archive:
            for identifier, group, expression, points in reader(archive, excluded):
                points = sorted(points, key=lambda p: -p[0])
                with (args.out / "spectra" / f"{identifier}.csv").open("w", newline="") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(["frequency_hz", "z_re", "z_im"])
                    writer.writerows([repr(f), repr(re_), repr(im)] for f, re_, im in points)
                truth.append({"id": identifier, "source": source, "group": group, "expression": expression,
                              "points": len(points)})
    with (args.out / "truth.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "source", "group", "expression", "points"])
        writer.writeheader()
        writer.writerows(truth)
    with (args.out / "excluded.csv").open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["source", "file", "reason"])
        writer.writerows(excluded)
    lines = [f"{hashlib.sha256((args.out / 'spectra' / f'{t['id']}.csv').read_bytes()).hexdigest()}  spectra/{t['id']}.csv"
             for t in truth]
    (args.out / "spectra.sha256").write_text("\n".join(lines) + "\n")
    counts = {}
    for t in truth:
        counts.setdefault(f"{t['source']}/{t['group']}", 0)
        counts[f"{t['source']}/{t['group']}"] += 1
    (args.out / "manifest.json").write_text(json.dumps({"protocol": "paper/protocols/test-8-public/PROTOCOL.md",
                                                       "sources": sources, "spectra": len(truth),
                                                       "by_source_group": counts, "excluded": len(excluded)},
                                                      indent=1) + "\n")
    print(json.dumps(counts), len(excluded), "excluded")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
