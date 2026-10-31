#!/usr/bin/env python3
"""Build the normalized, engine-ready EIS corpus.

The raw source archives are *not* redistributed.  For every bank this script
publishes the exact normalized output consumed by the engine:

- ``spectra.csv``: ``id,label,frequency_hz,z_re,z_im`` (tidy long format);
- ``truth.csv``: circuit expression where the source publishes one;
- ``params.csv`` / ``labels.csv`` when the source provides them;
- ``manifest.json``: source reference, transformation notes and file hashes.

The result is one archive with the 48 banks grouped by sector, plus a global
manifest, a format guide, a provenance table, licence notes and validation
tools.  The archive is uploaded as a single Zenodo record.

Usage:
    python3 scripts/corpus/build_normalized_corpus.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import math
import re
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
CORPUS = ROOT / "corpus"
RELEASE = ROOT.parent / "eis-infer-corpus-release"
STAGE_ROOT = RELEASE / "normalized"
DATASET_NAME = "eis-corpus-normalized-v1"
DATASET = STAGE_ROOT / DATASET_NAME
RECORD_DIR = RELEASE / "normalized-record"
SOURCE = Path("/home/alukard/github/eis-infer-rs-v0.2")
BENCH = SOURCE / "benchmarks"

SECTORS = {
    "batteries": {
        "batterydev-all", "batterydev-unlabeled", "batterydev500", "buchicchio",
        "buchicchio-allsoc", "galeotti-lipo", "leonardi-18650q", "liion-100kcycles",
        "mustafa-lfp", "nasa-pcoe", "nrel-capacity-eis", "wisconsin-panasonic",
        "lg3500-cathode-eis", "zenodo-21700-eis", "zhu-zenodo", "multistage-aging",
    },
    "corrosion-coatings": {
        "bronze-conservation", "cobalt-corrosion", "copper-inhibitors",
        "corrosion-bayesian", "corrosion-bayesian-sets", "graphene-epoxy-corrosion",
        "siox-pdms", "zr-alloys-14981665", "gas-evolution-eis",
        "thermo-electrochemical-cell",
    },
    "fuel-cells": {"realhyfc-pem", "flexum-soec"},
    "biosensors": {
        "ammonia-gas-sensor", "candida-aptasensor", "cavallaro-pathogens",
        "jaric-mmp2", "kana-aptasensor", "microneedle-eis", "oect-il6",
        "rgo-egt-immunosensor", "textrode-mxene", "tullii-p3ht",
        "skin-contact-impedance",
    },
    "biointerfaces-tissue": {
        "organ-on-chip", "tissue-bioimpedance", "neural-electrode-eis",
    },
    "materials-devices": {
        "carbon-microelectrode-eis", "porous-microelectrode-eis",
        "impedance-mixed", "single-dispersion",
    },
    "synthetic": {"eis-gpt", "frozen500"},
}

DEFAULT_TRANSFORMATION = (
    "Adapter reads the source, maps its columns to the canonical long format, "
    "applies the recorded sign convention (Z_im negative for capacitive "
    "response), sorts frequencies within each spectrum and drops non-finite "
    "points. No smoothing, interpolation or filtering is applied unless the "
    "bank manifest says otherwise."
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def find_adapter(bank: str) -> str:
    candidates = [
        SOURCE / "scripts" / "adapters" / f"{bank.replace('-', '_')}.py",
        SOURCE / "scripts" / f"{bank.replace('-', '_')}.py",
    ]
    for path in candidates:
        if path.is_file():
            return path.relative_to(SOURCE).as_posix()
    for path in sorted((SOURCE / "scripts" / "adapters").glob("*.py")):
        text = path.read_text(errors="ignore")
        if re.search(rf'SLUG\s*=\s*["\']{re.escape(bank)}["\']', text):
            return path.relative_to(SOURCE).as_posix()
    if bank == "batterydev500":
        return "scripts/batterydev_bank.py"
    if bank == "batterydev-all":
        return "scripts/fetch-batterydev.sh"
    if bank == "frozen500":
        return "crates/eis-pipeline/examples/frozen_benchmark.rs"
    return "scripts/adapters/"


def source_refs(source: str) -> tuple[str | None, str | None]:
    doi = re.search(r"10\.\d{4,9}/[^\s)]+", source)
    url = re.search(r"https?://[^\s)]+", source)
    doi_text = doi.group(0).rstrip(".,;") if doi else None
    url_text = url.group(0).rstrip(".,;") if url else None
    if doi_text:
        return doi_text, f"https://doi.org/{doi_text}"
    return None, url_text


def validate_spectra(path: Path) -> dict:
    ids = set()
    points = 0
    non_finite = 0
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        header = reader.fieldnames
        for row in reader:
            points += 1
            ids.add(row["id"])
            try:
                values = (float(row["frequency_hz"]), float(row["z_re"]), float(row["z_im"]))
                if not all(math.isfinite(value) for value in values):
                    non_finite += 1
            except (KeyError, TypeError, ValueError):
                non_finite += 1
    return {
        "columns": header,
        "ids": len(ids),
        "points": points,
        "non_finite": non_finite,
    }


def normalize_frozen500(source_dir: Path, target: Path) -> None:
    source_spectra = source_dir / "spectra.csv"
    target_spectra = target / "spectra.csv"
    with source_spectra.open(newline="") as handle, target_spectra.open("w", newline="") as out:
        reader = csv.DictReader(handle)
        writer = csv.writer(out)
        writer.writerow(["id", "label", "frequency_hz", "z_re", "z_im"])
        for row in reader:
            writer.writerow([row["id"], row["family"], row["frequency_hz"], row["z_re"], row["z_im"]])
    source_truth = source_dir / "truth.csv"
    target_truth = target / "truth.csv"
    with source_truth.open(newline="") as handle, target_truth.open("w", newline="") as out:
        reader = csv.DictReader(handle)
        fields = ["id", "label", "expression", "points", "source", "parameters", "noise", "seed"]
        writer = csv.DictWriter(out, fieldnames=fields)
        writer.writeheader()
        for row in reader:
            writer.writerow(
                {
                    "id": row["id"],
                    "label": row["family"],
                    "expression": row["expression"],
                    "points": row["points"],
                    "source": "frozen500",
                    "parameters": row["parameters"],
                    "noise": row["noise"],
                    "seed": row["seed"],
                }
            )


def copy_bank(bank: str, sector: str) -> dict:
    source_dir = BENCH / bank
    manifest_path = source_dir / "manifest.json"
    if not source_dir.is_dir() or not manifest_path.is_file():
        raise SystemExit(f"missing benchmark bank {bank}")
    target = DATASET / "banks" / sector / bank
    target.mkdir(parents=True, exist_ok=True)
    if bank == "frozen500":
        normalize_frozen500(source_dir, target)
    else:
        shutil.copy2(source_dir / "spectra.csv", target / "spectra.csv")
        shutil.copy2(source_dir / "truth.csv", target / "truth.csv")
    for name in ("params.csv", "labels.csv"):
        if (source_dir / name).is_file():
            shutil.copy2(source_dir / name, target / name)
    manifest = json.loads(manifest_path.read_text())
    validation = validate_spectra(target / "spectra.csv")
    if validation["non_finite"]:
        raise SystemExit(f"{bank}: {validation['non_finite']} non-finite values")
    expected = manifest.get("spectra")
    if expected is not None and validation["ids"] != expected:
        raise SystemExit(f"{bank}: {validation['ids']} ids, manifest says {expected}")
    expected_points = manifest.get("points")
    if expected_points is not None and validation["points"] != expected_points:
        raise SystemExit(f"{bank}: {validation['points']} points, manifest says {expected_points}")
    source = manifest.get("source") or manifest.get("generator") or ""
    doi, url = source_refs(source)
    files = {}
    for path in sorted(target.iterdir()):
        if path.is_file() and path.name != "manifest.json":
            files[path.name] = {"bytes": path.stat().st_size, "sha256": sha256(path)}
    record = dict(manifest)
    record.update(
        {
            "bank": bank,
            "sector": sector,
            "dataset_version": "1.0.0",
            "format": "long CSV: id,label,frequency_hz,z_re,z_im",
            "uid_prefix": f"{bank}/",
            "source": source,
            "source_doi": doi,
            "source_url": url,
            "adapter": find_adapter(bank),
            "transformation": manifest.get("notes") or DEFAULT_TRANSFORMATION,
            "license": manifest.get("license")
            or "source terms apply to the spectra; normalized compilation CC BY 4.0",
            "files": files,
            "validation": validation,
        }
    )
    (target / "manifest.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n")
    return record


def write_format() -> None:
    text = """# Data format

Every bank directory contains the exact normalized data consumed by the engine.
The raw source archives are not included; the source reference and the
transformation are recorded in `manifest.json` and `PROVENANCE.md`.

## `spectra.csv`

Long/tidy CSV with one row per measured point:

| column | meaning |
| --- | --- |
| `id` | spectrum id, unique **within the bank**; use `bank/id` as the global key |
| `label` | bank-specific condition/class label (not necessarily a circuit) |
| `frequency_hz` | frequency in Hz |
| `z_re` | real part of the impedance in ohm |
| `z_im` | imaginary part of the impedance in ohm (negative for capacitive response) |

Rows for one `id` are contiguous and ordered by frequency. No smoothing,
interpolation or filtering is applied unless the bank manifest says otherwise.

## `truth.csv`

| column | meaning |
| --- | --- |
| `id` | spectrum id |
| `label` | bank label |
| `expression` | published equivalent-circuit expression in the engine DSL; empty when the source publishes none |
| `points` | number of points in the spectrum |
| `source` | bank slug |

Synthetic banks can add ground-truth columns (`parameters`, `noise`, `seed`).

## `params.csv` / `labels.csv`

Optional companions. `params.csv` carries the source/ground-truth parameters;
`labels.csv` carries source metadata that is not a circuit label.

## `manifest.json`

Bank-level provenance: source string, DOI/URL, adapter, transformation notes,
counts, label mapping, source hashes, file hashes and validation counts.

## Quick start

```python
import pandas as pd
df = pd.read_csv("banks/batteries/batterydev500/spectra.csv")
spectrum = df[df["id"] == "L-R-RCPE-000"].sort_values("frequency_hz")
```

Split a bank into per-spectrum CSVs accepted by the engine:

```bash
python tools/split_spectra.py banks/batteries/batterydev500 --out spectra
eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full
```

Validate the extracted corpus against its checksums and manifest:

```bash
python tools/validate_corpus.py
```
"""
    (DATASET / "FORMAT.md").write_text(text)


def write_license(records: list[dict]) -> None:
    lines = [
        "# Source and licence notes",
        "",
        "The **selection, arrangement, normalization, manifests and checksums** in",
        "this dataset are released under CC BY 4.0. The normalized spectra are",
        "derived from the sources below; each source retains its own licence. This",
        "dataset does not re-license the original archives. Check the source record",
        "before commercial redistribution of a bank.",
        "",
        "| sector | bank | source | DOI / URL | source terms |",
        "| --- | --- | --- | --- | --- |",
    ]
    for record in sorted(records, key=lambda item: (item["sector"], item["bank"])):
        source = (record.get("source") or "").replace("|", "\\|")
        link = record.get("source_url") or ""
        if record.get("source_doi"):
            link = f"[{record['source_doi']}]({record['source_url']})"
        lines.append(
            f"| {record['sector']} | `{record['bank']}` | {source} | {link} | source record |"
        )
    lines += [
        "",
        "The compilation metadata (manifests, provenance, checksums, README and",
        "format guide) are CC BY 4.0. The `frozen500` bank is generated by this",
        "project and is covered by the repository licence (MIT OR Apache-2.0).",
        "",
    ]
    (DATASET / "LICENSE-NOTES.md").write_text("\n".join(lines))


def write_provenance(records: list[dict]) -> None:
    lines = [
        "# Provenance and transformation",
        "",
        "This dataset contains the **normalized output** used by the engine, not the",
        "raw source archives. Every bank was read with the adapter recorded below;",
        "the adapter maps the source columns to `id,label,frequency_hz,z_re,z_im`,",
        "applies the documented sign convention, sorts frequencies within each",
        "spectrum and drops non-finite points. The exact bank-specific notes are in",
        "each `manifest.json`.",
        "",
        "| sector | bank | spectra | source | DOI / URL | adapter |",
        "| --- | --- | ---: | --- | --- | --- |",
    ]
    for record in sorted(records, key=lambda item: (item["sector"], item["bank"])):
        source = (record.get("source") or "").replace("|", "\\|")
        link = record.get("source_url") or ""
        if record.get("source_doi"):
            link = f"[{record['source_doi']}]({record['source_url']})"
        lines.append(
            f"| {record['sector']} | `{record['bank']}` | {record['spectra']:,} | "
            f"{source} | {link} | `{record['adapter']}` |"
        )
    lines += [
        "",
        "## Reproducing a bank",
        "",
        "The adapters live in the engine repository. The command shape is:",
        "",
        "```bash",
        "python3 -m scripts.adapters <bank-slug> --out benchmarks/<bank-slug>",
        "```",
        "",
        "`batterydev500` is built by `scripts/batterydev_bank.py`; `frozen500` is",
        "generated by `crates/eis-pipeline/examples/frozen_benchmark.rs`.",
        "",
        "The source identifiers and upstream file hashes are in each bank",
        "`manifest.json` (`source`, `source_sha256`). The normalized files carry",
        "their own SHA-256 values in `manifest.json` and in `CHECKSUMS.txt`.",
        "",
    ]
    (DATASET / "PROVENANCE.md").write_text("\n".join(lines))


def write_readme(records: list[dict], global_manifest: dict) -> None:
    totals = global_manifest["totals"]
    lines = [
        "# EIS corpus — normalized engine-ready spectra (v1)",
        "",
        f"**{totals['spectra']:,} spectra · {totals['banks']} banks · "
        f"{totals['sectors']} sectors · {totals['points']:,} points.**",
        "",
        "This is the **normalized dataset used directly by the engine**, not a copy",
        "of the raw source archives. Each bank contains a tidy `spectra.csv` with",
        "`id,label,frequency_hz,z_re,z_im`, a `truth.csv` with the published circuit",
        "expression where one exists, optional `params.csv`/`labels.csv` and a",
        "`manifest.json` with the source DOI/URL, adapter and transformation notes.",
        "",
        "## Structure",
        "",
        "```",
        "banks/<sector>/<bank>/spectra.csv",
        "banks/<sector>/<bank>/truth.csv",
        "banks/<sector>/<bank>/params.csv        # when available",
        "banks/<sector>/<bank>/labels.csv        # when available",
        "banks/<sector>/<bank>/manifest.json",
        "tools/split_spectra.py",
        "tools/validate_corpus.py",
        "FORMAT.md   PROVENANCE.md   LICENSE-NOTES.md   manifest.json",
        "CHECKSUMS.txt",
        "```",
        "",
        "## Quick start",
        "",
        "```python",
        "import pandas as pd",
        "df = pd.read_csv('banks/batteries/batterydev500/spectra.csv')",
        "```",
        "",
        "To run the engine on one spectrum, split the bank first:",
        "",
        "```bash",
        "python tools/split_spectra.py banks/batteries/batterydev500 --out spectra",
        "eis analyze --input spectra/L-R-RCPE-000.csv --output report --mode full",
        "```",
        "",
        "## Verify",
        "",
        "```bash",
        "sha256sum -c CHECKSUMS.txt",
        "python tools/validate_corpus.py",
        "```",
        "",
        "`FORMAT.md` defines every column and unit; `PROVENANCE.md` maps each bank",
        "to its source and adapter; `LICENSE-NOTES.md` records the licence boundary.",
        "Cite the Zenodo record shown on the record page.",
        "",
    ]
    (DATASET / "README.md").write_text("\n".join(lines))


def write_tools() -> None:
    tools = DATASET / "tools"
    tools.mkdir(parents=True, exist_ok=True)
    (tools / "split_spectra.py").write_text(
        '''#!/usr/bin/env python3
"""Split a bank ``spectra.csv`` into per-spectrum engine inputs."""

from __future__ import annotations

import argparse
import csv
import re
from collections import OrderedDict
from pathlib import Path


def safe(name: str) -> str:
    return re.sub(r"[^A-Za-z0-9_.-]+", "_", name)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bank", type=Path)
    parser.add_argument("--out", type=Path, default=Path("spectra"))
    args = parser.parse_args()
    spectra = OrderedDict()
    with (args.bank / "spectra.csv").open(newline="") as handle:
        for row in csv.DictReader(handle):
            spectra.setdefault(row["id"], []).append(
                (float(row["frequency_hz"]), float(row["z_re"]), float(row["z_im"]))
            )
    args.out.mkdir(parents=True, exist_ok=True)
    for spectrum_id, points in spectra.items():
        points.sort(key=lambda point: point[0])
        with (args.out / f"{safe(spectrum_id)}.csv").open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            writer.writerows(points)
    print(f"wrote {len(spectra)} spectra to {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''
    )
    (tools / "validate_corpus.py").write_text(
        '''#!/usr/bin/env python3
"""Validate the extracted corpus against its manifest and checksums."""

from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    manifest = json.loads((root / "manifest.json").read_text())
    failures = []
    total_ids = 0
    total_points = 0
    for bank in manifest["banks"]:
        directory = root / "banks" / bank["sector"] / bank["bank"]
        spectra = directory / "spectra.csv"
        ids = set()
        points = 0
        with spectra.open(newline="") as handle:
            for row in csv.DictReader(handle):
                points += 1
                ids.add(row["id"])
                if not all(math.isfinite(float(row[key])) for key in ("frequency_hz", "z_re", "z_im")):
                    failures.append(f"{bank['bank']}: non-finite value")
        total_ids += len(ids)
        total_points += points
        if len(ids) != bank["spectra"]:
            failures.append(f"{bank['bank']}: {len(ids)} ids, manifest says {bank['spectra']}")
        if points != bank["points"]:
            failures.append(f"{bank['bank']}: {points} points, manifest says {bank['points']}")
        for name, expected in bank["files"].items():
            actual = sha256(directory / name)
            if actual != expected["sha256"]:
                failures.append(f"{bank['bank']}/{name}: checksum mismatch")
    if total_ids != manifest["totals"]["spectra"]:
        failures.append("global spectra count mismatch")
    if total_points != manifest["totals"]["points"]:
        failures.append("global points count mismatch")
    if failures:
        for failure in failures:
            print(f"FAIL {failure}")
        return 1
    print(
        f"OK: {manifest['totals']['banks']} banks, "
        f"{total_ids:,} spectra, {total_points:,} points"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''
    )


def build_global_manifest(records: list[dict]) -> dict:
    sectors = {}
    for sector in SECTORS:
        banks = [record for record in records if record["sector"] == sector]
        sectors[sector] = {
            "banks": [record["bank"] for record in banks],
            "spectra": sum(record["spectra"] for record in banks),
            "points": sum(record["validation"]["points"] for record in banks),
        }
    return {
        "dataset": "EIS corpus — normalized engine-ready spectra",
        "version": "1.0.0",
        "generated_at": str(date.today()),
        "format": "long CSV: id,label,frequency_hz,z_re,z_im",
        "license": "compilation CC BY 4.0; source data retain their own licences",
        "totals": {
            "banks": len(records),
            "sectors": len(SECTORS),
            "spectra": sum(record["spectra"] for record in records),
            "points": sum(record["validation"]["points"] for record in records),
            "files": sum(len(record["files"]) for record in records),
        },
        "sectors": sectors,
        "banks": [
            {
                "bank": record["bank"],
                "sector": record["sector"],
                "spectra": record["spectra"],
                "points": record["validation"]["points"],
                "source": record.get("source"),
                "source_doi": record.get("source_doi"),
                "source_url": record.get("source_url"),
                "adapter": record.get("adapter"),
                "files": record["files"],
            }
            for record in sorted(records, key=lambda item: (item["sector"], item["bank"]))
        ],
    }


def write_checksums() -> None:
    lines = []
    for path in sorted(DATASET.rglob("*")):
        if path.is_file() and path.name != "CHECKSUMS.txt":
            lines.append(f"{sha256(path)}  {path.relative_to(DATASET).as_posix()}")
    (DATASET / "CHECKSUMS.txt").write_text("\n".join(lines) + "\n")


def build_archive() -> Path:
    RECORD_DIR.mkdir(parents=True, exist_ok=True)
    archive = RECORD_DIR / f"{DATASET_NAME}.tar.zst"
    if archive.exists():
        archive.unlink()
    subprocess.run(
        ["tar", "--zstd", "-cf", str(archive), "-C", str(STAGE_ROOT), DATASET_NAME],
        check=True,
    )
    return archive


def write_record(archive: Path, global_manifest: dict) -> None:
    RECORD_DIR.mkdir(parents=True, exist_ok=True)
    for name in ("README.md", "FORMAT.md", "PROVENANCE.md", "LICENSE-NOTES.md", "manifest.json"):
        shutil.copy2(DATASET / name, RECORD_DIR / name)
    files = [
        archive.name,
        "README.md",
        "FORMAT.md",
        "PROVENANCE.md",
        "LICENSE-NOTES.md",
        "manifest.json",
    ]
    lines = []
    for name in files:
        path = RECORD_DIR / name
        lines.append(f"{sha256(path)}  {name}")
    (RECORD_DIR / "CHECKSUMS.txt").write_text("\n".join(lines) + "\n")
    metadata = {
        "title": "EIS corpus — normalized engine-ready spectra (v1)",
        "upload_type": "dataset",
        "publication_date": str(date.today()),
        "description": (
            "Normalized, engine-ready electrochemical impedance spectroscopy corpus: "
            f"{global_manifest['totals']['spectra']:,} spectra in "
            f"{global_manifest['totals']['banks']} banks and "
            f"{global_manifest['totals']['sectors']} sectors. Every bank contains the exact "
            "tidy spectra used by the engine (id,label,frequency_hz,z_re,z_im), the "
            "published circuit labels where available, optional parameters/metadata, and "
            "a manifest with the source DOI/URL, adapter and transformation notes. The "
            "raw source archives are not redistributed. The record also includes a "
            "format guide, a provenance table, licence notes, validation tools and a "
            "combined CHECKSUMS.txt. The selection, arrangement, normalization, "
            "manifests and checksums are CC BY 4.0; the normalized spectra are derived "
            "from the sources and each source retains its own licence."
        ),
        "creators": [
            {
                "name": "González, José Iván",
                "affiliation": "Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires",
            }
        ],
        "keywords": [
            "electrochemical impedance spectroscopy",
            "EIS",
            "equivalent circuit",
            "normalized dataset",
            "batteries",
            "corrosion",
            "fuel cells",
            "biosensors",
            "biointerfaces",
            "materials",
        ],
        "license": "cc-by-4.0",
        "access_right": "open",
        "version": "1.0.0",
        "language": "eng",
        "related_identifiers": [
            {
                "identifier": "https://github.com/jigonzalez930209/eis-infer",
                "relation": "isSupplementTo",
                "resource_type": "software",
            }
        ],
        "notes": (
            "Normalized spectra, not raw source archives. Source references and "
            "transformation notes are in PROVENANCE.md and in each bank manifest."
        ),
        "files": files + ["CHECKSUMS.txt"],
    }
    (CORPUS / "zenodo" / "normalized.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False) + "\n"
    )
    print(
        json.dumps(
            {
                "archive": str(archive),
                "archive_bytes": archive.stat().st_size,
                "archive_sha256": sha256(archive),
                "record_dir": str(RECORD_DIR),
                "files": metadata["files"],
            },
            indent=2,
        )
    )


def main() -> int:
    if DATASET.exists():
        shutil.rmtree(DATASET)
    DATASET.mkdir(parents=True)
    records = []
    for sector, banks in SECTORS.items():
        for bank in sorted(banks):
            print(f"building {sector}/{bank}...", flush=True)
            records.append(copy_bank(bank, sector))
    write_format()
    write_license(records)
    write_provenance(records)
    global_manifest = build_global_manifest(records)
    (DATASET / "manifest.json").write_text(
        json.dumps(global_manifest, indent=2, ensure_ascii=False) + "\n"
    )
    write_readme(records, global_manifest)
    write_tools()
    write_checksums()
    archive = build_archive()
    write_record(archive, global_manifest)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
