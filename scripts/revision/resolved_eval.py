#!/usr/bin/env python3
"""Resolved rate per measured bank (development harness, scratch).

Deterministic sample of N spectra per bank (evenly spaced in sorted order),
`eis analyze` with the given extra flags, reports state counts and the
reason codes of the non-Resolved runs. Reuses existing runs.

    resolved_eval.py --binary B --out DIR --banks a,b --n 30 [--jobs 4] -- <eis flags>
"""
import argparse, collections, json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}


def sample(bank: str, n: int) -> list[Path]:
    files = sorted(p for p in (ROOT / "datasets/banks" / bank / "spectra").iterdir() if p.is_file())
    if len(files) <= n:
        return files
    step = len(files) / n
    return [files[int(i * step)] for i in range(n)]


def run(binary, path, out, extra):
    report = out / "report.json"
    if not report.exists():
        out.mkdir(parents=True, exist_ok=True)
        subprocess.run([str(binary), "analyze", "--input", str(path), "--output", str(out), *extra],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    if not report.exists():
        return {"state": "error", "reasons": []}
    r = json.loads(report.read_text())
    d = r.get("model_set_decision") or {}
    return {"state": d.get("state"), "reasons": d.get("reason_codes", []), "primary": d.get("primary_model")}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--banks", required=True)
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("extra", nargs="*")
    a = ap.parse_args()
    jobs = [(b, p) for b in a.banks.split(",") for p in sample(b, a.n)]
    with ThreadPoolExecutor(a.jobs) as pool:
        results = list(pool.map(lambda j: (j[0], j[1].stem, run(a.binary, j[1], a.out / j[0] / j[1].stem, a.extra)), jobs))
    summary = {}
    for bank in a.banks.split(","):
        rows = [r for b, _, r in results if b == bank]
        states = collections.Counter(r["state"] for r in rows)
        reasons = collections.Counter(c for r in rows if r["state"] not in RESOLVED for c in r["reasons"])
        res = sum(states[s] for s in RESOLVED)
        summary[bank] = {"n": len(rows), "resolved": res, "states": dict(states), "blocking": dict(reasons.most_common())}
        print(f"{bank:22} resolved {res:3}/{len(rows):3}  {dict(states.most_common())}")
        print(f"{'':22} blocking {dict(reasons.most_common(6))}")
    (a.out / "summary.json").write_text(json.dumps({"extra": a.extra, "banks": summary}, indent=1))


if __name__ == "__main__":
    sys.exit(main())
