#!/usr/bin/env python3
"""Imports the laboratory dummy cells of sealed test 7 (protocol §3 and §5).

Called by `scripts/test7/lab.py check` and `freeze`; it can also be run alone:

    python3 scripts/test7/import_lab.py --source datasets/<YYYYMMDD> --bank <folder>

Reads every export listed in `metadata.csv`: a `.teq4Z` file has a header of
quoted key-value lines, then one row per frequency `index,frequency_hz,|Z|_ohm,phase_deg`
(the format of test 6); rows with zero frequency are padding and are dropped.
Nothing is re-gridded or smoothed and nothing is fitted. Network sweeps go to
`<bank>/spectra/<id>.csv` with `truth.csv`; chain measurements (`short`, `open`,
`Rprec`, `comp`, `repeat`) go to `<bank>/chain/<id>.csv`. Both use `frequency_hz,z_re,z_im`.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
from pathlib import Path

# Network identifier -> constructed topology (protocol §3, as amended at the
# light seal of 2026-11-22 from the laboratory's `values.txt`).
NETWORKS = {
    "N1": "R0-C1",
    "N2": "p(R1,C1)",
    "N3": "R0-p(R1,C1)",
    "N4": "R0-p(R1,C1)-p(R2,C2)",
    "N5": "p(R1,C1)",
    "N6": "R0-p(R1,C1)",
    "N7": "R0-p(R1,C1)-p(R2,C2)",
    "N8": "R0-p(R1,C1)",
    "N9": "R0-p(R1,C1)-p(R2,C2)",
    "N1_1": "p(R1,C1)",
    "N1_2": "R0-C1",
}
# `comp`: one component alone; `repeat`: a second sweep of a network right
# after `<file>` without reconnecting, named `<file stem>_repeat.<ext>`.
CHAIN = ("short", "open", "Rprec", "comp", "repeat")
GATED = ("N1", "N2", "N3", "N4", "N5")

META_FIELDS = (
    "file", "network", "replicate", "components", "date", "time", "potentiostat_make",
    "potentiostat_model", "potentiostat_serial", "software", "software_version", "amplitude_mV_rms",
    "dc_V", "f_start_hz", "f_end_hz", "points_per_decade", "integration", "current_range", "terminals",
    "lead_connection", "cable", "mounting", "faraday_cage", "temperature_C", "notes",
)
# Every field but these must be filled in; chain measurements have no components.
META_OPTIONAL = {"notes"}
COMPONENT_FIELDS = (
    "label", "kind", "part_type", "nominal", "nominal_unit", "tolerance_percent", "measured",
    "measured_unit", "dissipation_D", "meter", "meter_frequency_hz", "notes",
)
COMPONENT_OPTIONAL = {"notes", "dissipation_D"}
# A field the laboratory did not record (light seal).
NOT_RECORDED = "not recorded"
EXAMPLE = re.compile(r"\bexample\b|\bejemplo\b", re.IGNORECASE)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def spectrum_id(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9.+-]+", "_", Path(name).stem).strip("_")


def read_csv(path: Path, fields: tuple[str, ...]) -> list[dict]:
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = [name for name in fields if name not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit(f"{path.name}: missing columns {missing}")
        return [{key: (value or "").strip() for key, value in row.items()} for row in reader]


def number(text: str) -> float:
    return float(text.replace(",", "."))


def validate(source: Path) -> tuple[list[dict], list[dict]]:
    """The metadata rows and the components, or SystemExit with every problem found."""
    problems = []
    meta = read_csv(source / "metadata.csv", META_FIELDS)
    parts = read_csv(source / "components.csv", COMPONENT_FIELDS)
    labels = {part["label"] for part in parts}
    for row in meta + parts:
        if any(EXAMPLE.search(value) for value in row.values()):
            problems.append(f"example row still present: {row.get('file') or row.get('label')}")
    for part in parts:
        for name in COMPONENT_FIELDS:
            if name not in COMPONENT_OPTIONAL and not part[name]:
                problems.append(f"components.csv {part['label'] or '?'}: empty {name}")
        if part["kind"] not in ("R", "C", "L"):
            problems.append(f"components.csv {part['label']}: kind must be R, C or L")
        for name in ("nominal", "tolerance_percent", "measured"):
            if name == "tolerance_percent" and part[name] == NOT_RECORDED:
                continue
            try:
                number(part[name])
            except ValueError:
                problems.append(f"components.csv {part['label']}: {name} is not a number")
    files = set()
    for row in meta:
        name = row["file"]
        if name in files:
            problems.append(f"metadata.csv: {name} listed twice")
        files.add(name)
        if not (source / name).is_file():
            problems.append(f"metadata.csv: {name} is not in {source}")
        network = row["network"]
        if network not in NETWORKS and network not in CHAIN:
            problems.append(f"metadata.csv {name}: network {network!r} is not a network, short, open, Rprec, comp or repeat")
        for field in META_FIELDS:
            if field in META_OPTIONAL or (field == "components" and network in ("short", "open")):
                continue
            if not row[field]:
                problems.append(f"metadata.csv {name}: empty {field}")
        if network == "comp" and len(list(filter(None, row["components"].split(";")))) != 1:
            problems.append(f"metadata.csv {name}: a comp sweep names exactly one component")
        if network == "repeat":
            stem, suffix = Path(name).stem, Path(name).suffix
            paired = stem.removesuffix("_repeat") + suffix
            if not stem.endswith("_repeat"):
                problems.append(f"metadata.csv {name}: a repeat sweep is named <file stem>_repeat{suffix}")
            elif paired not in {other["file"] for other in meta}:
                problems.append(f"metadata.csv {name}: the repeated sweep {paired} is not listed")
        if network in NETWORKS or network in ("Rprec", "comp", "repeat"):
            for assignment in filter(None, row["components"].split(";")):
                position, _, label = assignment.partition("=")
                if label.strip() not in labels:
                    problems.append(f"metadata.csv {name}: component {label!r} not in components.csv")
    # Exports may sit in one sub-folder per sweep sequence (the instrument's
    # layout); its sequence and plot-state files are not exports.
    exports = {path.relative_to(source).as_posix() for path in source.rglob("*.teq4Z")}
    unlisted = sorted(exports - files)
    if unlisted:
        problems.append(f"files not listed in metadata.csv: {unlisted}")
    gated = [row for row in meta if row["network"] in GATED]
    if not gated:
        problems.append("no gated network spectrum (N1-N5)")
    if problems:
        raise SystemExit("metadata problems:\n  " + "\n  ".join(problems))
    return meta, parts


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
        raise SystemExit(f"{path.name}: only {len(rows)} data rows (is it a .teq4Z export?)")
    return rows


def write_spectrum(path: Path, rows: list[tuple[float, float, float]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["frequency_hz", "z_re", "z_im"])
        for row in rows:
            writer.writerow([repr(value) for value in row])


def import_bank(source: Path, bank: Path) -> dict:
    """Writes the bank and returns its manifest; refuses a non-empty bank folder."""
    meta, parts = validate(source)
    if bank.exists() and any(bank.iterdir()):
        raise SystemExit(f"{bank} is not empty")
    truth, chain = [], []
    for row in meta:
        key = spectrum_id(row["file"])
        rows = read_teq4z(source / row["file"])
        if row["network"] in NETWORKS:
            write_spectrum(bank / "spectra" / f"{key}.csv", rows)
            truth.append({"id": key, "population": row["network"], "expression": NETWORKS[row["network"]],
                          "replicate": row["replicate"], "components": row["components"], "source": row["file"]})
        else:
            write_spectrum(bank / "chain" / f"{key}.csv", rows)
            chain.append({"id": key, "kind": row["network"], "components": row["components"], "source": row["file"]})
    for name, records in (("truth.csv", truth), ("chain.csv", chain)):
        if records:
            with (bank / name).open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(records[0]))
                writer.writeheader()
                writer.writerows(records)
    (bank / "components.json").write_text(json.dumps(parts, indent=2) + "\n", encoding="utf-8")
    manifest = {
        "bank": bank.name, "source_folder": str(source), "spectra": len(truth), "chain_measurements": len(chain),
        "source_sha256": [{"file": path.relative_to(source).as_posix(), "sha256": sha256(path)}
                          for path in sorted(source.rglob("*")) if path.is_file()],
    }
    (bank / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--bank", type=Path, required=True)
    args = parser.parse_args()
    manifest = import_bank(args.source, args.bank)
    print(f"wrote {manifest['spectra']} network spectra and {manifest['chain_measurements']} chain measurements to {args.bank}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
