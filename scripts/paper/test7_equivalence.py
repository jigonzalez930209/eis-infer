#!/usr/bin/env python3
"""Report-by-report equivalence of the paper engine on the test-7 spectra.

The prospective test 7 ran with the frozen build 1dda2ea (``lab.py open``:
33 spectra, 11 seeds, ``runs.STABILITY_ARGS``). This script reruns exactly the
same jobs with another binary and compares every ``final_report.json`` and
``report.json`` with the frozen run, ignoring only wall-clock and path fields.

    python3 scripts/paper/test7_equivalence.py --frozen <test-7 opening run dir> \
        --work <disk dir> --out paper/evidence/equivalence/test7-diff.json --workers 14
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "test7"))
import lab  # noqa: E402
import runs  # noqa: E402

VOLATILE = re.compile(r"(second|elapsed|duration|wall|timestamp|generated_at|started|finished|_ms$|path$|^input$|^output$)",
                      re.IGNORECASE)


def strip(value):
    if isinstance(value, dict):
        return {k: strip(v) for k, v in value.items() if not VOLATILE.search(k)}
    if isinstance(value, list):
        return [strip(v) for v in value]
    return value


def differences(a, b, path=""):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in sorted(set(a) | set(b)):
            yield from differences(a.get(k), b.get(k), f"{path}.{k}")
    elif isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        for i, (x, y) in enumerate(zip(a, b)):
            yield from differences(x, y, f"{path}[{i}]")
    elif a != b:
        yield path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, default=ROOT / "target/release/eis")
    parser.add_argument("--frozen", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    lab.run_all(args.binary, args.work, args.workers)
    jobs = [(row["id"], seed) for row in lab.truth() for seed in runs.STABILITY_SEEDS]
    differing, paths = [], {}
    for key, seed in jobs:
        for name in ("final_report.json", "report.json"):
            old = strip(json.loads((args.frozen / key / f"seed-{seed}" / name).read_text()))
            new = strip(json.loads((args.work / key / f"seed-{seed}" / name).read_text()))
            diff = list(differences(old, new))
            if diff:
                differing.append(f"{key}/seed-{seed}/{name}")
                for p in diff:
                    paths[p] = paths.get(p, 0) + 1
    payload = {"binary_sha256": hashlib.sha256(args.binary.read_bytes()).hexdigest(),
               "frozen_run": str(args.frozen), "args": runs.STABILITY_ARGS, "seeds": list(runs.STABILITY_SEEDS),
               "spectra": len({k for k, _ in jobs}), "reports": 2 * len(jobs),
               "identical_except_timing": not differing, "differing_reports": differing,
               "differing_fields": dict(sorted(paths.items(), key=lambda kv: -kv[1])[:50])}
    args.out.write_text(json.dumps(payload, indent=1) + "\n")
    print(f"{payload['reports'] - len(differing)}/{payload['reports']} reports identical except timing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
