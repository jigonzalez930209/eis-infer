#!/usr/bin/env python3
"""Development harness: seed stability of one engine configuration.

Runs `eis analyze` on a deterministic sample of the stability campaign with
several root seeds and reports, over the sample, how many spectra keep the
same selected circuit, the same support set (ΔAICc ≤ 8) and the same five
best circuits in every seed, plus the median wall time per run. Circuits are
compared by commutative signature, so two spellings of one network agree.

The campaign spectra were opened in the sealed tests; they are development
data in the unsealed revision.

    python3 scripts/revision/stability_eval.py --binary target/release/eis \
        --out <dir> [--spectra 20] [--seeds 1,2,3,4,5] [-- <extra eis args>]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics
import subprocess
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CAMPAIGN = ROOT / "datasets" / "campaigns" / "stability_100x20" / "spectra"
SUPPORT = 8.0


def _split(inner: str) -> list[str]:
    out, depth, cur = [], 0, ""
    for ch in inner:
        if ch == "," and depth == 0:
            out.append(cur)
            cur = ""
            continue
        depth += (ch == "(") - (ch == ")")
        cur += ch
    return out + [cur]


def signature(code: str) -> str:
    """Commutative signature: element indices dropped, series and parallel
    children sorted and flattened."""
    s = code.replace(" ", "")
    pos = 0

    def node():
        nonlocal pos
        if s.startswith(("p(", "s("), pos):
            kind = s[pos]
            pos += 2
            children = []
            while True:
                children.append(seq())
                if s[pos] == ",":
                    pos += 1
                    continue
                pos += 1
                return norm(kind, children)
        name = re.match(r"[A-Za-z]+", s[pos:]).group(0)
        pos += len(name)
        while pos < len(s) and s[pos].isdigit():
            pos += 1
        return name

    def seq():
        nonlocal pos
        items = [node()]
        while pos < len(s) and s[pos] == "-":
            pos += 1
            items.append(node())
        return norm("s", items) if len(items) > 1 else items[0]

    def norm(kind, children):
        parts = []
        for child in children:
            if child.startswith(f"{kind}("):
                parts += _split(child[2:-1])
            else:
                parts.append(child)
        return f"{kind}({','.join(sorted(parts))})"

    try:
        return seq()
    except (AttributeError, IndexError):
        return code


def sample(n: int) -> list[Path]:
    files = sorted(CAMPAIGN.glob("*.csv"))
    files.sort(key=lambda p: hashlib.sha256(f"stability-sample|{p.name}".encode()).hexdigest())
    return files[:n]


def run(binary: Path, path: Path, seed: int, out: Path, extra: list[str]) -> dict:
    out.mkdir(parents=True, exist_ok=True)
    report = out / "report.json"
    started = time.time()
    if not report.is_file():
        command = [str(binary), "analyze", "--input", str(path), "--output", str(out),
                   "--no-uncertainty", "--seed", str(seed), *extra]
        subprocess.run(command, capture_output=True, text=True, check=False)
    seconds = time.time() - started
    if not report.is_file():
        return {"error": True, "seconds": seconds}
    ranking = json.loads(report.read_text(encoding="utf-8"))["ranking"]
    entries = [e for e in ranking["entries"] if e.get("discarded") is None]
    selected = ranking.get("returned_decision") or ""
    top5 = [m["circuit"] for m in ranking["raw_top5"]["models"]]
    return {
        "selected": signature(selected) if selected else None,
        "support": sorted({signature(e["circuit"]) for e in entries
                           if e.get("delta_aicc") is not None and e["delta_aicc"] <= SUPPORT}),
        "top5": sorted(signature(c) for c in top5),
        "seconds": seconds,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--spectra", type=int, default=20)
    parser.add_argument("--seeds", default="1,2,3,4,5")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--only", default="", help="comma-separated substrings; keep matching spectra of the sample")
    parser.add_argument("extra", nargs="*")
    args = parser.parse_args()
    seeds = [int(s) for s in args.seeds.split(",")]
    files = sample(args.spectra)
    if args.only:
        files = [f for f in files if any(part in f.name for part in args.only.split(","))]
    jobs = [(f, s) for f in files for s in seeds]
    with ThreadPoolExecutor(args.jobs) as pool:
        results = list(pool.map(
            lambda job: run(args.binary, job[0], job[1], args.out / job[0].stem / f"seed-{job[1]}", args.extra),
            jobs))
    by_file: dict[str, list[dict]] = {}
    for (f, _), result in zip(jobs, results):
        by_file.setdefault(f.stem, []).append(result)
    counts = {"selected": 0, "support": 0, "top5": 0}
    rows = []
    for name, runs in by_file.items():
        ok = [r for r in runs if not r.get("error")]
        row = {"spectrum": name, "runs": len(ok)}
        for key in counts:
            same = len(ok) == len(runs) and all(r[key] == ok[0][key] for r in ok)
            row[key] = same
            counts[key] += same
        row["selections"] = sorted({r["selected"] or "-" for r in ok})
        rows.append(row)
    seconds = [r["seconds"] for r in results if not r.get("error")]
    summary = {"spectra": len(by_file), "seeds": seeds, "extra": args.extra, **counts,
               "errors": sum(1 for r in results if r.get("error")),
               "median_seconds": statistics.median(seconds) if seconds else None}
    (args.out / "summary.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1),
                                           encoding="utf-8")
    print(json.dumps(summary))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
