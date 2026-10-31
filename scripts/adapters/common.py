"""Shared bank-writing machinery for the dataset adapters.

See `docs/ADAPTERS.md` §1 for the contract. Determinism rules: adapters
sort their inputs, this writer preserves insertion order, floats are
formatted with `repr` (shortest round-trip) and the manifest carries the
SHA-256 of both CSVs. Nothing here touches `data/real/`.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "real"


def upstream_manifest(slug: str) -> dict:
    """The downloader manifest of `data/real/<slug>` (empty when missing)."""
    path = DATA / slug / "manifest.json"
    return json.loads(path.read_text()) if path.exists() else {}


def source_hashes(slug: str) -> list[dict]:
    """Per-file provenance recorded by the downloader for `slug`."""
    manifest = upstream_manifest(slug)
    keys = ("name", "size", "sha256", "md5")
    return [
        {key: item[key] for key in keys if key in item}
        for item in manifest.get("files", [])
    ]


class BankWriter:
    """Accumulates spectra and emits the three files of a bank."""

    def __init__(
        self,
        slug: str,
        source: str,
        out: Path,
        notes: str = "",
        source_slug: str | None = None,
    ) -> None:
        """`source_slug` names the `data/real/<dir>` provenance when the
        downloaded source directory differs from the bank slug."""
        self.slug = slug
        self.source = source
        self.out = out
        self.notes = notes
        self.source_slug = source_slug or slug
        self.spectra: list[tuple] = []
        self.truth: list[tuple] = []
        self._ids: set[str] = set()
        self._labels: dict[str, str] = {}

    def add(
        self,
        spectrum_id: str,
        label: str,
        frequencies: list[float],
        impedance: list[complex],
        expression: str = "",
        source: str = "",
    ) -> None:
        """Adds one spectrum (`frequencies` and `impedance` same length)."""
        if spectrum_id in self._ids:
            raise ValueError(f"duplicate spectrum id {spectrum_id!r}")
        if len(frequencies) != len(impedance) or not frequencies:
            raise ValueError(
                f"{spectrum_id}: {len(frequencies)} frequencies vs "
                f"{len(impedance)} impedance points"
            )
        self._ids.add(spectrum_id)
        self._labels[label] = expression
        for frequency, z in zip(frequencies, impedance):
            self.spectra.append(
                (spectrum_id, label, float(frequency), z.real, z.imag)
            )
        self.truth.append(
            (spectrum_id, label, expression, len(frequencies), source or self.slug)
        )

    def write(self) -> Path:
        """Writes the bank and returns its directory."""
        spectra = self._render_spectra()
        truth = self._render_truth()
        self.out.mkdir(parents=True, exist_ok=True)
        (self.out / "spectra.csv").write_text(spectra)
        (self.out / "truth.csv").write_text(truth)
        manifest = {
            "version": 1,
            "slug": self.slug,
            "spectra": len(self.truth),
            "points": len(self.spectra),
            "source": self.source,
            "source_sha256": source_hashes(self.source_slug),
            "labels": self._labels,
            "notes": self.notes,
            "spectra_sha256": hashlib.sha256(spectra.encode()).hexdigest(),
            "truth_sha256": hashlib.sha256(truth.encode()).hexdigest(),
        }
        (self.out / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
        return self.out

    def _render_spectra(self) -> str:
        """`id,label,frequency_hz,z_re,z_im` with repr floats."""
        buffer = io.StringIO()
        writer = csv.writer(buffer, lineterminator="\n")
        writer.writerow(["id", "label", "frequency_hz", "z_re", "z_im"])
        for spectrum_id, label, frequency, z_re, z_im in self.spectra:
            writer.writerow([spectrum_id, label, repr(frequency), repr(z_re), repr(z_im)])
        return buffer.getvalue()

    def _render_truth(self) -> str:
        """`id,label,expression,points,source` one row per spectrum."""
        buffer = io.StringIO()
        writer = csv.writer(buffer, lineterminator="\n")
        writer.writerow(["id", "label", "expression", "points", "source"])
        writer.writerows(self.truth)
        return buffer.getvalue()
