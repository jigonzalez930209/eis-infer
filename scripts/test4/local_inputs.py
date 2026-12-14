#!/usr/bin/env python3
"""Builds the development inputs of the test-4 scorecard from the public corpus.

For a machine without the evaluation mirror. It reads the published corpus
archive (Zenodo 10.5281/zenodo.23835930, `eis-corpus-normalized-v1.tar.zst`),
checks its SHA-256 against the record's `CHECKSUMS.txt`, unpacks every bank
into `$EIS_MIRROR/benchmarks/<bank>/` (the mirror layout) and writes the
test-3 input file of every measured test-3 spectrum it can find, checking its
points against the hash frozen in `paper/manifests/test-3-manifest.json`.

    python3 scripts/test4/local_inputs.py --archive-dir ~/eis-data/corpus

Covered: the U3 part and the stability spectra of the U banks; dev-A and
dev-B (`score.py` builds them from `benchmarks/`). Not covered: the M3 banks
(`soec-graz-stack`, `metsupercap-edlc`, `pouch-wind-64ah`,
`perovskite-urjc`), which are not in the corpus, and the c5/baseline
references, which exist only on the evaluation machine.

The banks hold spectra that test 4 seals (sampled U spectra). This script only
copies the bank files and never selects them; `score.py` runs only the test-3
items, the dev lists and the synthetic draws.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "test3"))
import analyse  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = "eis-corpus-normalized-v1.tar.zst"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--archive-dir", type=Path, required=True)
    args = parser.parse_args()
    mirror = Path(os.environ.get("EIS_MIRROR", Path.home() / "github" / "eis-infer-final-eval"))

    archive = args.archive_dir / ARCHIVE
    expected = {line.split()[1]: line.split()[0]
                for line in (args.archive_dir / "CHECKSUMS.txt").read_text().splitlines() if line.strip()}
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    if digest != expected.get(ARCHIVE):
        raise SystemExit(f"{archive}: SHA-256 {digest} does not match CHECKSUMS.txt")

    benchmarks = mirror / "benchmarks"
    with tempfile.TemporaryDirectory(dir=args.archive_dir) as tmp:
        subprocess.run(["tar", "--zstd", "-xf", str(archive), "-C", tmp], check=True)
        for spectra in sorted(Path(tmp).glob("*/banks/*/*/spectra.csv")):
            bank = spectra.parent.name
            target = benchmarks / bank
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(spectra.parent, target)
    print(f"banks unpacked into {benchmarks}")

    manifest_path = ROOT / "paper" / "manifests" / "test-3-manifest.json"
    if not manifest_path.exists():  # archived by the package pruning
        manifest_path = ROOT / "evidence" / "archive" / "paper-development" / "manifests" / "test-3-manifest.json"
    manifest = json.loads(manifest_path.read_text())
    available = {path.name for path in benchmarks.iterdir() if (path / "spectra.csv").exists()}
    covered = [item for item in manifest["spectra"] if item["bank"] in available]
    missing = sorted({item["bank"] for item in manifest["spectra"]} - available)
    inputs, _ = analyse.measured_inputs({"spectra": covered}, mirror,
                                        mirror / "paper-evaluation" / "test-3" / "inputs")
    parts = {part: sum(1 for item in covered if item["part"] == part) for part in ("M", "U")}
    print(f"{len(inputs)} test-3 inputs written and verified (M {parts['M']}, U {parts['U']}); "
          f"banks not in the corpus: {', '.join(missing) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
