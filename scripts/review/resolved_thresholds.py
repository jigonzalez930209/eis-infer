#!/usr/bin/env python3
"""`Resolved` as a function of the two decision thresholds.

The engine exposes two offline options for this recomputation, `reclassify
--support-window` and `reclassify --fit-limit`. Both rebuild the descriptive
decision from the stored ranking and never refit.

The script reads the 300 x 11 design campaign. A noise-free spectrum keeps the
engine's exact-fit limit (1e-8), which is not a decision threshold but part of
the data contract; the fit-limit curve therefore excludes those runs.

    EIS_MIRROR=<mirror> python3 scripts/review/resolved_thresholds.py
    EIS_BIN=target/release/eis python3 ...
"""

from __future__ import annotations

import collections
import json
import os
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper" / "evidence" / "review" / "resolved_thresholds.json"
WINDOWS = (2.0, 4.0, 6.0, 8.0, 10.0, 12.0, 16.0)
FIT_LIMITS = (0.05, 0.075, 0.1, 0.15, 0.2)
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
PRODUCTION_WINDOW = 8.0
PRODUCTION_FIT_LIMIT = 0.1
NOISE_FREE_EXACT_FIT = 1e-8


def reports() -> list[Path]:
    mirror = Path(os.environ["EIS_MIRROR"]) / "paper-evaluation" / "development" / "representative300" / "runs"
    return sorted(mirror.glob("seed-*/*/report.json"))


def noise_free(report: Path) -> bool:
    final = report.parent / "final_report.json"
    if not final.is_file():
        return False
    payload = json.loads(final.read_text())
    return bool((payload.get("lin_kk") or {}).get("noise_free"))


def reclassify(binary: Path, report: Path, window: float | None, fit_limit: float | None) -> str:
    command = [str(binary), "reclassify", "--input", str(report)]
    if window is not None:
        command += ["--support-window", str(window)]
    if fit_limit is not None:
        command += ["--fit-limit", str(fit_limit)]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"{report}: {result.stderr.strip()}")
    return json.loads(result.stdout)["state"]


def count(binary: Path, paths: list[Path], window: float | None, fit_limit: float | None,
          exact: dict[Path, bool]) -> dict:
    def one(report: Path) -> bool:
        limit = NOISE_FREE_EXACT_FIT if fit_limit is None and exact[report] else fit_limit
        return reclassify(binary, report, window, limit) in RESOLVED
    with ThreadPoolExecutor(max(1, (os.cpu_count() or 4) - 4)) as pool:
        answers = list(pool.map(one, paths))
    resolved = sum(answers)
    return {"resolved": resolved, "runs": len(paths), "rate": resolved / len(paths) if paths else None}


def main() -> int:
    binary = Path(os.environ.get("EIS_BIN", ROOT / "target" / "release" / "eis"))
    if not binary.is_file():
        raise SystemExit(f"engine binary not found: {binary}")
    paths = reports()
    exact = {path: noise_free(path) for path in paths}
    noisy = [path for path in paths if not exact[path]]
    result = {
        "campaign": "design_300x11",
        "runs": len(paths),
        "noise_free_runs": len(paths) - len(noisy),
        "resolved": "state in {stable_selection, ambiguous_selection, no_consensus} after reclassify",
        "by_support_window": {
            str(window): count(binary, paths, window, None, exact) for window in WINDOWS
        },
        "by_fit_limit": {
            str(limit): count(binary, noisy, PRODUCTION_WINDOW, limit, exact) for limit in FIT_LIMITS
        },
        "baseline": count(binary, paths, PRODUCTION_WINDOW, None, exact),
        "note": (
            "Recomputed from stored reports with the released engine's reclassify command; no refit. "
            "The fit-limit curve excludes noise-free spectra, which keep the exact-fit limit 1e-8. "
            "The support-window curve uses each run's stored effective fit limit."
        ),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
