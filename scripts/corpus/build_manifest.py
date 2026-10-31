#!/usr/bin/env python3
"""Build the sector manifests for the complete EIS corpus.

The raw corpus is too large for the paper repository.  This script inventories
the working tree, groups the 48 evaluated banks by sector, records file sizes
and SHA-256 checksums, and writes the metadata needed for a Zenodo deposit.
The raw files are not copied into the repository.

Usage:
    python3 scripts/corpus/build_manifest.py --source /path/to/eis-infer-rs-v0.2
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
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
# Raw source directories that are shared by several logical banks.
SOURCE_ALIASES = {
    "batterydev-all": ["data/real/batterydev"],
    "batterydev-unlabeled": ["data/real/batterydev"],
    "batterydev500": ["data/real/batterydev"],
}
SKIP_DIRS = {"fits", "uncertainty", "runs", "smoke", "plots", "figures", "__pycache__"}
SKIP_SUFFIXES = {".png", ".pdf", ".svg", ".jpg", ".jpeg"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def include_files(source: Path, bank: str) -> list[Path]:
    files: list[Path] = []
    candidates = []
    raw_dir = source / "data" / "real" / bank
    if raw_dir.is_dir():
        candidates.extend(sorted(raw_dir.rglob("*")))
    for relative in SOURCE_ALIASES.get(bank, []):
        directory = source / relative
        if directory.is_dir():
            candidates.extend(sorted(directory.rglob("*")))
    for relative in (f"benchmarks/{bank}",):
        directory = source / relative
        if directory.is_dir():
            candidates.extend(sorted(directory.rglob("*")))
    for path in candidates:
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in SKIP_SUFFIXES:
            continue
        # Keep the normalized engine inputs and the bank metadata; skip the
        # large per-run report trees.
        relative_parts = path.parts
        if "pipeline" in relative_parts or "pipeline-holdout" in relative_parts:
            if "spectra" not in relative_parts and path.name not in {
                "manifest.json", "truth.csv", "params.csv", "labels.csv",
                "spectra.csv", "pipeline_results.json", "results.json",
            }:
                continue
        files.append(path)
    return sorted(set(files))


def bank_entry(source: Path, bank: str, n_spectra: int, sector: str) -> dict:
    files = include_files(source, bank)
    total = 0
    checksum_lines = []
    for path in files:
        size = path.stat().st_size
        total += size
        checksum_lines.append(f"{sha256(path)}  {path.relative_to(source).as_posix()}")
    checksum_path = ROOT / "corpus" / "checksums" / f"{bank}.sha256"
    checksum_path.write_text("\n".join(checksum_lines) + "\n")
    source_manifest = source / "benchmarks" / bank / "manifest.json"
    source_text = ""
    if source_manifest.is_file():
        try:
            source_text = json.loads(source_manifest.read_text()).get("source", "")
        except json.JSONDecodeError:
            pass
    return {
        "bank": bank,
        "sector": sector,
        "spectra": n_spectra,
        "files": len(files),
        "bytes": total,
        "source_dirs": sorted({str(path.relative_to(source).parent) for path in files}),
        "source": source_text,
        "license": "see source record; compilation metadata CC BY 4.0",
        "checksums": f"corpus/checksums/{bank}.sha256",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(os.environ.get("EIS_SOURCE_ROOT", "/home/alukard/github/eis-infer-rs-v0.2")))
    parser.add_argument("--output", type=Path, default=ROOT / "corpus")
    args = parser.parse_args()
    source = args.source
    corpus_summary = json.loads((source / "benchmarks/production/corpus_summary.json").read_text())
    counts = {bank: data["n"] for bank, data in corpus_summary["banks"].items()}
    sector_of = {bank: sector for sector, banks in SECTORS.items() for bank in banks}
    missing = sorted(set(counts) - set(sector_of))
    if missing:
        raise SystemExit(f"unassigned banks: {missing}")
    banks = []
    for bank in sorted(counts):
        banks.append(bank_entry(source, bank, counts[bank], sector_of[bank]))
    sectors = {}
    for sector in SECTORS:
        entries = [entry for entry in banks if entry["sector"] == sector]
        sectors[sector] = {
            "sector": sector,
            "banks": [entry["bank"] for entry in entries],
            "spectra": sum(entry["spectra"] for entry in entries),
            "files": sum(entry["files"] for entry in entries),
            "bytes": sum(entry["bytes"] for entry in entries),
        }
        (args.output / "sectors" / f"{sector}.json").write_text(
            json.dumps({"sector": sector, "banks": entries}, indent=2) + "\n"
        )
        meta = {
            "title": f"EIS corpus — {sector.replace('-', ' ')} sector",
            "upload_type": "dataset",
            "publication_date": str(date.today()),
            "description": (
                f"Electrochemical impedance spectroscopy corpus, {sector} sector. "
                f"{sectors[sector]['spectra']} spectra across "
                f"{len(entries)} banks, with source manifests, labels and checksums. "
                "The compilation metadata are CC BY 4.0; source data retain their "
                "original licences (see LICENSE-NOTES.md)."
            ),
            "creators": [{"name": "González, José Iván", "affiliation": "Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires"}],
            "keywords": ["electrochemical impedance spectroscopy", "EIS", "equivalent circuit", sector],
            "license": "cc-by-4.0",
            "related_identifiers": [
                {"identifier": "https://github.com/jigonzalez930209/eis-infer-paper", "relation": "isSupplementTo", "resource_type": "software"},
            ],
            "notes": "Source identifiers and original licences are in each bank manifest; the deposit is a normalized evaluation corpus, not a re-licensing of the original archives.",
            "files": [f"{sector}.tar.zst", f"{sector}.sha256"],
        }
        (args.output / "zenodo" / f"{sector}.json").write_text(json.dumps(meta, indent=2) + "\n")
    manifest = {
        "generated_at": str(date.today()),
        "source_root": str(source),
        "format": "normalized evaluation corpus; original archives are not redistributed",
        "banks": banks,
        "sectors": sectors,
        "totals": {
            "banks": len(banks),
            "sectors": len(sectors),
            "spectra": sum(entry["spectra"] for entry in banks),
            "files": sum(entry["files"] for entry in banks),
            "bytes": sum(entry["bytes"] for entry in banks),
        },
    }
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    lines = [
        "# EIS corpus — sector manifest",
        "",
        "The raw corpus is published as separate sector datasets. The repository",
        "keeps the manifests, source identifiers, checksums and Zenodo metadata;",
        "the raw files are not committed because they exceed the GitHub repository",
        "budget.",
        "",
        "| sector | banks | spectra | files | size |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for sector, entry in sectors.items():
        lines.append(
            f"| `{sector}` | {len(entry['banks'])} | {entry['spectra']} | "
            f"{entry['files']} | {entry['bytes'] / 1024**3:.1f} GB |"
        )
    lines += [
        "",
        "## Build the sector archives",
        "",
        "```bash",
        "python3 scripts/corpus/build_archives.py --sector all",
        "sha256sum -c datasets/CHECKSUMS.txt   # the paper's exact subset",
        "```",
        "",
        "The archives are written to `corpus-release/` (outside the repository)",
        "and the Zenodo metadata are in `corpus/zenodo/`.",
        "",
        "## Reproducibility",
        "",
        "Each bank has a `manifest.json` with the source identifier and the",
        "upstream file hashes, and a `corpus/checksums/<bank>.sha256` with the",
        "checksums of the normalized files in this corpus. Source data retain",
        "their original licences; see `corpus/LICENSE-NOTES.md`.",
        "",
    ]
    (args.output / "README.md").write_text("\n".join(lines))
    print(json.dumps({"banks": len(banks), "sectors": len(sectors), "files": manifest["totals"]["files"], "bytes": manifest["totals"]["bytes"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
