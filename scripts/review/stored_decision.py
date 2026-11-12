"""Offline decision of a stored run with the engine's `reclassify` command.

The pipeline gives a noise-free spectrum (Lin-KK `noise_free`) the exact-fit
limit 1e-8 in its library-insufficiency gate, but `report.json` does not carry
that flag: it lives in the sibling `final_report.json`. Without it `reclassify`
falls back to the stored effective limit (0.1) and turns those
`LibraryInsufficient` runs into later states. `reclassify` here restores the
engine's rule, so its state equals the stored one with the production
thresholds.
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

NOISE_FREE_EXACT_FIT = 1e-8


def noise_free(report: Path) -> bool:
    final = report.parent / "final_report.json"
    if not final.is_file():
        return False
    return bool((json.loads(final.read_text()).get("lin_kk") or {}).get("noise_free"))


def reclassify(binary: Path, report: Path, window: float | None = None,
               fit_limit: float | None = None) -> dict:
    """`eis reclassify` payload; `fit_limit=None` uses the engine's own limit."""
    if fit_limit is None and noise_free(report):
        fit_limit = NOISE_FREE_EXACT_FIT
    command = [str(binary), "reclassify", "--input", str(report)]
    if window is not None:
        command += ["--support-window", str(window)]
    if fit_limit is not None:
        command += ["--fit-limit", str(fit_limit)]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{report}: {result.stderr.strip()}")
    return json.loads(result.stdout)
