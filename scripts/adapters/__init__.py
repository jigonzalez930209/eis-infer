"""Dataset adapters: `data/real/<slug>/` -> standard bank.

The contract, the per-source plan and the priority order live in
`docs/ADAPTERS.md`. A bank is a directory with:

- `spectra.csv`: `id,label,frequency_hz,z_re,z_im` (one row per point);
- `truth.csv`: `id,label,expression,points,source` (`expression` empty
  when the source has no trusted circuit — the pipeline baseline skips
  empty expressions);
- `manifest.json`: provenance, counts, label map and the SHA-256 of both
  CSVs, plus the upstream downloader hashes.

Adapters never modify `data/real/` and are deterministic (sorted inputs,
`repr` float formatting, no randomness).

Usage:

    python3 -m scripts.adapters --list
    python3 -m scripts.adapters buchicchio [--out benchmarks/buchicchio]
"""

from pathlib import Path

from .common import BankWriter, DATA, ROOT, source_hashes

__all__ = ["BankWriter", "DATA", "ROOT", "source_hashes"]
