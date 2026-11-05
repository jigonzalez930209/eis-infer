"""Bank for the MetSuperCap supercapacitor EIS records (Zenodo, INRIM and WE).

Source: `data/real/metsupercap-edlc/<record>/<file>.txt`, the potentiostatic
EIS exports of the MetSuperCap open database (EDLC cells of 1 F to 400 F at
several temperatures and ageing stages; CC BY 4.0). The file list is frozen in
`paper/protocols/test-3/sources/metsupercap_files.json`. Each file is a
tab-separated table `f/ Hz, R/ ohm, X/ ohm, std(R), std(X)`.

The column after `R` is not published with one sign convention: every INRIM
file stores -Im(Z) (whatever its header says: `X`, `-X` or `-Im(Z)`), and the
WE files store Im(Z). The adapter applies the convention of the file's lab and
checks it against physics: an EDLC is capacitive at its lowest frequency, so
Im(Z) must be negative there. A mismatch fails the build. Tables are tab- or
comma-separated; tab-separated files may use a decimal comma; a units row is
skipped.
Sealed test 3 source; not a development bank.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

from .common import DATA, ROOT, BankWriter

SLUG = "metsupercap-edlc"
SOURCE = "Zenodo MetSuperCap open database (INRIM and WE EDLC supercapacitors; potentiostatic EIS)"
LISTING = ROOT / "paper" / "protocols" / "test-3" / "sources" / "metsupercap_files.json"


def parse(text: str, sign: int) -> tuple[list[float], list[complex]]:
    """Frequencies and impedance, with Im(Z) = sign * third column."""
    lines = [line for line in text.lstrip("\ufeff").splitlines() if line.strip()]
    tabbed = "\t" in lines[0]

    def cells_of(line: str) -> list[str]:
        # Tab-separated files may use a decimal comma and a trailing comma
        # after each cell ("0,01561,\t-0,01136,"); comma-separated files use
        # a decimal point.
        if tabbed:
            return [cell.strip().rstrip(",").replace(",", ".") for cell in line.split("\t")]
        return [cell.strip() for cell in line.split(",")]

    header = [cell for cell in cells_of(lines[0]) if cell]
    assert header[0] in ("f/ Hz", "f/Hz", "freq"), header
    rows = []
    for line in lines[1:]:
        cells = cells_of(line)
        if len(cells) < 3 or not all(re.fullmatch(r"[-+]?[0-9.]+(?:[eE][-+]?[0-9]+)?", cell) for cell in cells[:3]):
            assert not re.match(r"^[-+]?[0-9]", cells[0]) or cells[0] == "", f"unparsed data row {line!r}"
            continue  # units row or an empty trailing row
        rows.append((float(cells[0]), float(cells[1]), float(cells[2])))
    lowest = min(rows, key=lambda row: row[0])
    assert sign * lowest[2] < 0, f"lowest-frequency point not capacitive with Im(Z) = {sign:+d} * column"
    frequencies = [row[0] for row in rows]
    impedance = [complex(row[1], sign * row[2]) for row in rows]
    return frequencies, impedance


def build(out: Path) -> Path:
    listing = json.loads(LISTING.read_text(encoding="utf-8"))["files"]
    writer = BankWriter(SLUG, SOURCE, out, notes="Im(Z) = -column for INRIM files and +column for WE files, checked against a capacitive lowest-frequency point (truth.csv source column records it); impedance in Ohm.")
    for item in listing:
        path = DATA / SLUG / str(item["record"]) / item["key"]
        lab = item["title"].split("_")[0]
        sign = {"INRIM": -1, "WE": 1}[lab]
        frequencies, impedance = parse(path.read_text(encoding="utf-8"), sign)
        assert len(frequencies) >= 10, (path, len(frequencies))
        identifier = f"{item['record']}-{Path(item['key']).stem}"
        writer.add(identifier, item["title"], frequencies, impedance,
                   source=f"{SLUG}:im_sign={sign:+d}")
    return writer.write()
