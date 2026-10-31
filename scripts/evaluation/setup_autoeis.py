#!/usr/bin/env python3
"""Reproducible AutoEIS environment fix.

AutoEIS 0.0.44 pins ``EquivalentCircuits.jl`` to ``master`` through
``juliapkg.json``. The current master has a broken ``evaluate_fitness!``
path that terminates the embedded Julia interpreter, and its Optim
compatibility is inconsistent. This script pins the registry release
EquivalentCircuits.jl 0.3.1 and Optim 1.7.0, which the AutoEIS step-by-step
workflow can drive.

It edits only the AutoEIS environment under ``~/.cache/eis-autoeis-venv``;
the repository is untouched. Run once before ``autoeis_native.py``:

    ~/.cache/eis-autoeis-venv/bin/python scripts/evaluation/setup_autoeis.py
    ~/.cache/eis-autoeis-venv/bin/python scripts/evaluation/setup_autoeis.py --check
"""

from __future__ import annotations

import argparse
import json
import shutil
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="only print the installed versions")
    args = parser.parse_args()
    import autoeis
    import juliapkg

    if not args.check:
        manifest = Path(autoeis.__file__).resolve().parent / "juliapkg.json"
        backup = manifest.with_suffix(".json.pre-jes")
        if not backup.exists():
            shutil.copyfile(manifest, backup)
        payload = json.loads(manifest.read_text())
        payload.setdefault("packages", {})["EquivalentCircuits"] = {
            "uuid": "da5bd070-f609-4e16-a30d-de86b3faa756",
            "version": "0.3.1",
        }
        manifest.write_text(json.dumps(payload, indent=2) + "\n")
        juliapkg.resolve(force=True)
        autoeis.jl.seval(
            r'''
import Pkg
Pkg.add(Pkg.PackageSpec(name="Optim", version="1.7.0"))
Pkg.resolve()
'''
        )
    versions = autoeis.jl.seval(
        r'''
import EquivalentCircuits, Optim
(string(pkgversion(EquivalentCircuits)), string(pkgversion(Optim)))
'''
    )
    print(f"EquivalentCircuits {versions[0]}, Optim {versions[1]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
