#!/usr/bin/env python3
"""Builds the mirror root that re-runs the paper campaigns with this engine.

The campaign harness lives in the v0.2 evaluation archive
(`eis-infer-rs-v0.2`: `scripts/`, `benchmarks/`, `data/`, `manifests/`,
`paper-evaluation/`). The mirror reuses it without writing into it:

* `scripts/` and `manifests/` are copied; the only edit is the report name
  (`report_v2.json` → `report.json`, the public engine's name for the same
  versioned report);
* this repository's eval binary is copied to `target/eval/eis` and linked as
  `target/debug/eis` and `target/release/eis` (the harness defaults);
* `benchmarks/` is rebuilt as real directories whose input files are links
  into the archive; the archived `results/` trees are skipped and the
  archived `pipeline*` result files are linked file by file (the frozen
  samples resolve against them), so every output lands in the mirror;
* the few `paper-evaluation/` inputs the campaigns read are copied.

    python3 scripts/campaigns_v03/setup_mirror.py \\
        --archive ../eis-infer-rs-v0.2 --mirror ../eis-infer-v03-eval \\
        --binary target/eval/eis

Build the binary first: `cargo build --locked --profile eval
--no-default-features -p eis-pipeline --bin eis`. Never write through a link:
the bank re-runs use `<variant>_v03/` directories (`rerun_banks.py`).
"""
import argparse
import json
import os
import shutil
from pathlib import Path

INPUTS = [
    'paper-evaluation/development/stability_100x20/summary.json',
    'paper-evaluation/development/large_campaign_sample.json',
    'paper-evaluation/reevaluation/summary.json',
    'paper-evaluation/reevaluation/outcomes.csv',
]


def link(src: Path, dst: Path) -> bool:
    if os.path.lexists(dst):
        return False
    dst.parent.mkdir(parents=True, exist_ok=True)
    os.symlink(src, dst)
    return True


def manifest_paths(node):
    if isinstance(node, dict):
        for key, value in node.items():
            if key in ('path', 'spectrum_path', 'input', 'source') and isinstance(value, str) and '/' in value:
                yield value
            else:
                yield from manifest_paths(value)
    elif isinstance(node, list):
        for item in node:
            yield from manifest_paths(item)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, required=True)
    parser.add_argument('--mirror', type=Path, required=True)
    parser.add_argument('--binary', type=Path, required=True)
    args = parser.parse_args()
    archive, mirror = args.archive.resolve(), args.mirror.resolve()
    mirror.mkdir(parents=True, exist_ok=True)
    # Scripts and manifests, with the report name of the public engine.
    for name in ('scripts', 'manifests'):
        if not (mirror / name).exists():
            shutil.copytree(archive / name, mirror / name)
    for path in (mirror / 'scripts').rglob('*.py'):
        text = path.read_text(encoding='utf-8')
        if 'report_v2' in text:
            path.write_text(text.replace('report_v2.json', 'report.json').replace('"report_v2"', '"report"'),
                            encoding='utf-8')
    # The engine under every path the harness defaults to.
    (mirror / 'target' / 'eval').mkdir(parents=True, exist_ok=True)
    shutil.copy2(args.binary, mirror / 'target' / 'eval' / 'eis')
    for profile in ('debug', 'release'):
        (mirror / 'target' / profile).mkdir(parents=True, exist_ok=True)
        link(mirror / 'target' / 'eval' / 'eis', mirror / 'target' / profile / 'eis')
    link(archive / 'data', mirror / 'data')
    # Benchmarks: real directories, input files linked, outputs skipped.
    linked = 0
    for root, dirs, files in os.walk(archive / 'benchmarks'):
        dirs[:] = [d for d in dirs if d != 'results' and not d.startswith('pipeline')]
        rel = Path(root).relative_to(archive)
        for name in files:
            linked += link(Path(root) / name, mirror / rel / name)
    # The archived bank pipelines, file by file (the frozen samples resolve
    # against their outcomes; the confirmation inputs are their spectra).
    for bank in (archive / 'benchmarks').iterdir():
        if not bank.is_dir():
            continue
        for variant in bank.iterdir():
            if not (variant.is_dir() and variant.name.startswith('pipeline')):
                continue
            for root, _, files in os.walk(variant):
                rel = Path(root).relative_to(archive)
                for name in files:
                    linked += link(Path(root) / name, mirror / rel / name)
    for manifest in (mirror / 'manifests').glob('*.json'):
        for rel in manifest_paths(json.loads(manifest.read_text())):
            if (archive / rel).exists():
                linked += link(archive / rel, mirror / rel)
    for rel in INPUTS:
        (mirror / rel).parent.mkdir(parents=True, exist_ok=True)
        if not (mirror / rel).exists():
            src = archive / rel
            if not src.exists():  # e.g. outcomes.csv ships only in paper/evidence
                src = Path(__file__).resolve().parents[2] / 'paper' / 'evidence' / Path(rel).relative_to('paper-evaluation')
            shutil.copy2(src, mirror / rel)
    (mirror / 'logs').mkdir(exist_ok=True)
    print(f'mirror ready at {mirror} ({linked} links)')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
