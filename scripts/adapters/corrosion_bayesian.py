"""Bank for the Bayesian corrosion dataset (`data/real/corrosion-bayesian/`).

Source: Zenodo `10.5281/zenodo.13351508` (Assessment of Commonly Used
Equivalent Circuit Models for Corrosion Analysis, npj Materials
Degradation 2024, arXiv `2407.20297`). The record carries three
`{Uniform,Passivating,Coating}_charac_EIS.npy` characteristic spectra
(`(1,65) complex128`) plus the 1 000-spectrum-per-regime sets inside
`.rar` archives (RAR5, no extractor on this machine).

Frequency grid: the paper states 10^-3..10^5 Hz with "linearly sampled"
frequencies, but the arrays are smooth over three decades and
65 = 8 decades x 8 points/decade + 1, so the adapter uses
`numpy.logspace(-3, 5, 65)` and records both facts in the manifest.
`expression` stays empty: the paper defines regime-specific candidate
models, not one ground-truth circuit per spectrum.
"""

from __future__ import annotations

from pathlib import Path

from .common import DATA, BankWriter

SLUG = "corrosion-bayesian"
REGIMES = ("Uniform", "Passivating", "Coating")
SOURCE = (
    "Zenodo 10.5281/zenodo.13351508 (three corrosion regimes, "
    "characteristic spectra; arXiv 2407.20297)"
)


def build(out: Path) -> Path:
    """Builds the bank into `out` and returns the directory."""
    import numpy as np

    root = DATA / SLUG
    frequencies = np.logspace(-3.0, 5.0, 65).tolist()
    writer = BankWriter(
        SLUG,
        SOURCE,
        out,
        notes=(
            "Characteristic spectrum of each corrosion regime; grid = "
            "logspace(-3, 5, 65). The paper (2407.20297) states a linear "
            "sampling over 10^-3..10^5 Hz, but the data are smooth over "
            "three decades and 65 = 8 decades x 8/decade + 1, so the log "
            "grid is the working reading. The 1 000/regime generated sets "
            "live in the .rar archives (RAR5; add an extractor to adapt)."
        ),
    )
    for regime in REGIMES:
        array = np.load(root / f"{regime}_charac_EIS.npy", allow_pickle=True).ravel()
        writer.add(
            f"{regime.lower()}-charac",
            regime,
            frequencies,
            [complex(value) for value in array],
        )
    return writer.write()
