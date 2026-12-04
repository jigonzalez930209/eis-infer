#!/usr/bin/env python3
"""Numeric reference system for the manuscript and supplement.

Markers are written as ``[@key]`` or ``[@key1; @key2]``.  The numbering is
fixed by ``paper/references.json`` so the Markdown source, the PDF and the
supplement always agree.  The script also renders the bibliography used by
``make_pdf.py``.

Usage:
    python3 scripts/paper/references.py --check
    python3 scripts/paper/references.py --bibliography
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REFERENCES = ROOT / "paper" / "references.json"
MARKER = re.compile(r"\[@([^\]]+)\]")


def load(path: Path = REFERENCES) -> dict:
    """Load the reference catalogue and assign fixed numbers."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    entries = payload["entries"]
    numbers = {entry["key"]: index + 1 for index, entry in enumerate(entries)}
    return {"entries": entries, "numbers": numbers}


def _lookup(catalogue: dict, raw: str) -> int:
    key = raw.strip().lstrip("@").strip()
    number = catalogue["numbers"].get(key)
    if number is None:
        raise KeyError(f"unknown reference key: {key}")
    return number


def render(text: str, catalogue: dict | None = None) -> str:
    """Replace citation markers with fixed numeric citations."""
    catalogue = catalogue or load()

    def replacement(match: re.Match) -> str:
        numbers = [_lookup(catalogue, part) for part in match.group(1).split(";")]
        unique = sorted(set(numbers))
        return "[" + ",".join(str(number) for number in unique) + "]"

    return MARKER.sub(replacement, text)


def local(text: str, catalogue: dict | None = None) -> dict:
    """The catalogue restricted to the keys cited in ``text``, numbered by first citation.

    JES numbers the references of the manuscript and of the supplementary
    material separately, each list holding only what that document cites.
    """
    catalogue = catalogue or load()
    by_key = {entry["key"]: entry for entry in catalogue["entries"]}
    order: list[str] = []
    for match in MARKER.finditer(text):
        for part in match.group(1).split(";"):
            key = part.strip().lstrip("@").strip()
            if key not in by_key:
                raise KeyError(f"unknown reference key: {key}")
            if key not in order:
                order.append(key)
    entries = [by_key[key] for key in order]
    return {"entries": entries, "numbers": {key: index + 1 for index, key in enumerate(order)}}


def unresolved(text: str, catalogue: dict | None = None) -> list[str]:
    """Return markers whose keys are not in the catalogue."""
    catalogue = catalogue or load()
    missing = []
    for match in MARKER.finditer(text):
        for part in match.group(1).split(";"):
            key = part.strip().lstrip("@").strip()
            if key not in catalogue["numbers"]:
                missing.append(key)
    return missing


# CAS (Chemical Abstracts Service) abbreviations of the cited journals.
CAS = {
    "Nature Reviews Methods Primers": "Nat. Rev. Methods Primers",
    "Solid State Ionics": "Solid State Ionics",
    "Journal of Open Source Software": "J. Open Source Softw.",
    "Journal of The Electrochemical Society": "J. Electrochem. Soc.",
    "Journal of the American Statistical Association": "J. Am. Stat. Assoc.",
    "Data in Brief": "Data Brief",
    "Cell Reports Physical Science": "Cell Rep. Phys. Sci.",
    "ACS Omega": "ACS Omega",
    "Electrochimica Acta": "Electrochim. Acta",
    "Current Opinion in Electrochemistry": "Curr. Opin. Electrochem.",
    "Journal of the Society for Industrial and Applied Mathematics": "J. Soc. Ind. Appl. Math.",
    "IEEE Transactions on Automatic Control": "IEEE Trans. Autom. Control",
    "Biometrika": "Biometrika",
    "Philosophical Transactions of the Royal Society of London, Series A": "Philos. Trans. R. Soc. London, Ser. A",
    "Bioinformatics": "Bioinformatics",
    "Journal of Electroanalytical Chemistry": "J. Electroanal. Chem.",
    "IEEE Transactions on Information Theory": "IEEE Trans. Inf. Theory",
    "The Annals of Statistics": "Ann. Stat.",
    "Surface Technology": "Surf. Technol.",
}
# Book publishers ("publisher, city" in the venue field).
PUBLISHERS = ("Wiley", "Springer")


def _format(entry: dict, number: int) -> str:
    """One reference in ECS style: the year in parentheses at the end.

    A journal article gives the CAS abbreviation, the volume and the first
    page, without its title. A book gives its title, edition and publisher.
    A dataset, a software record or a technical note gives its title, its
    repository and its DOI or address, because it has no other locator.
    """
    authors, venue, year = entry["authors"], entry.get("venue", ""), entry["year"]
    if venue in CAS:
        parts = [authors, f"*{CAS[venue]}*"]
        if entry.get("volume"):
            parts.append(f"**{entry['volume']}**")
        if entry.get("pages"):
            parts.append(entry["pages"].split("-")[0])
        return f"{number}. " + ", ".join(parts) + f" ({year})."
    if venue.startswith(PUBLISHERS):
        parts = [authors, f"*{entry['title']}*"]
        if entry.get("edition"):
            parts.append(f"{entry['edition']} ed.")
        parts.append(venue)
        return f"{number}. " + ", ".join(parts) + f" ({year})."
    line = f"{number}. {authors}, “{entry['title']},” {venue} ({year})"
    if entry.get("doi"):
        line += f", doi:{entry['doi']}"
    elif entry.get("url"):
        line += f", {entry['url']}"
    if entry.get("dataset_doi"):
        line += f"; dataset doi:{entry['dataset_doi']}"
    return line + "."


def bibliography(catalogue: dict | None = None) -> str:
    """Render the numbered bibliography as Markdown."""
    catalogue = catalogue or load()
    lines = ["## References", ""]
    for index, entry in enumerate(catalogue["entries"], 1):
        lines.append(_format(entry, index))
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--bibliography", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--input", type=Path)
    args = parser.parse_args()
    catalogue = load()
    if args.bibliography:
        print(bibliography(catalogue))
        return 0
    if args.write:
        rendered = bibliography(catalogue)
        for relative in ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md"):
            path = ROOT / relative
            text = path.read_text(encoding="utf-8")
            if "[[REFERENCES]]" in text:
                path.write_text(text.replace("[[REFERENCES]]", rendered))
        print("wrote the bibliography into the manuscript and supplement")
        return 0
    if args.check:
        paths = [ROOT / "paper" / "MANUSCRIPT.md", ROOT / "paper" / "SUPPLEMENT.md"]
        if args.input:
            paths = [args.input]
        failures = []
        for path in paths:
            if not path.is_file():
                continue
            missing = unresolved(path.read_text(encoding="utf-8"), catalogue)
            if missing:
                failures.append(f"{path}: {sorted(set(missing))}")
        if failures:
            for failure in failures:
                print(f"unresolved reference: {failure}", file=sys.stderr)
            return 1
        print(f"references resolve: {len(catalogue['entries'])} entries")
        return 0
    parser.print_help()
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
