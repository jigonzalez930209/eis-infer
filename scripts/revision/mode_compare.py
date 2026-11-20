#!/usr/bin/env python3
"""Paired comparison default vs --instrument-accuracy per bank (scratch).

    mode_compare.py --binary B --out DIR --banks a,b --n 30 --jobs 4
"""
import argparse, collections, csv, json, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/evaluation"))
from reports import canonical  # noqa: E402

RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
MODES = {"base": [], "inst": ["--instrument-accuracy"]}


def sample(bank, n):
    files = sorted(p for p in (ROOT / "datasets/banks" / bank / "spectra").iterdir() if p.is_file())
    if len(files) <= n:
        return files
    step = len(files) / n
    return [files[int(i * step)] for i in range(n)]


def truth(bank):
    path = ROOT / "datasets/banks" / bank / "truth.csv"
    if not path.exists():
        return {}
    return {r["id"]: r.get("expression", "") for r in csv.DictReader(path.open())}


def nparams(expr):
    if not expr:
        return None
    sizes = {"R": 1, "C": 1, "L": 1, "CPE": 2, "W": 1, "Wo": 2, "Ws": 2, "G": 2}
    return sum(sizes.get(e, 2) for e in re.findall(r"([A-Za-z]+)\d+", expr))


def run(binary, path, out, extra):
    report = out / "report.json"
    t = 0.0
    if not report.exists():
        out.mkdir(parents=True, exist_ok=True)
        t0 = time.time()
        subprocess.run([str(binary), "analyze", "--input", str(path), "--output", str(out), *extra],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
        t = time.time() - t0
        for heavy in ("fits", "uncertainty"):
            subprocess.run(["rm", "-rf", str(out / heavy)], check=False)
    if not report.exists():
        return {"state": "error", "reasons": [], "primary": None, "t": t}
    r = json.loads(report.read_text())
    d = r.get("model_set_decision") or {}
    return {"state": d.get("state"), "reasons": d.get("reason_codes", []),
            "primary": d.get("primary_model"), "t": t}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--binary", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--banks", required=True)
    ap.add_argument("--n", type=int, default=30)
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    banks = a.banks.split(",")
    jobs = [(b, p, m) for b in banks for p in sample(b, a.n) for m in MODES]
    def go(j):
        b, p, m = j
        return b, p.stem, m, run(a.binary, p, a.out / m / b / p.stem, MODES[m])
    with ThreadPoolExecutor(a.jobs) as pool:
        results = list(pool.map(go, jobs))
    table = collections.defaultdict(dict)
    for b, s, m, r in results:
        table[(b, s)][m] = r
    summary = {}
    for bank in banks:
        tr = truth(bank)
        rows = [(s, v) for (b, s), v in table.items() if b == bank]
        st = {}
        for m in MODES:
            res = [s for s, v in rows if v[m]["state"] in RESOLVED]
            entry = {"resolved": len(res), "states": dict(collections.Counter(v[m]["state"] for _, v in rows)),
                     "blocking": dict(collections.Counter(c for _, v in rows if v[m]["state"] not in RESOLVED
                                                          for c in v[m]["reasons"]).most_common(5))}
            if any(tr.get(s) for s, _ in rows):
                ok = [s for s in res if tr.get(s) and canonical(table[(bank, s)][m]["primary"] or "") == canonical(tr[s])]
                entry["resolved_correct"] = len(ok)
                entry["primary_correct"] = sum(1 for s, v in rows if tr.get(s) and canonical(v[m]["primary"] or "") == canonical(tr[s]))
            entry["mean_params"] = round(sum(nparams(v[m]["primary"]) or 0 for _, v in rows) / max(1, len(rows)), 2)
            st[m] = entry
        gained = [s for s, v in rows if v["inst"]["state"] in RESOLVED and v["base"]["state"] not in RESOLVED]
        lost = [s for s, v in rows if v["base"]["state"] in RESOLVED and v["inst"]["state"] not in RESOLVED]
        changed = [(s, v["base"]["primary"], v["inst"]["primary"]) for s, v in rows
                   if canonical(v["base"]["primary"] or "") != canonical(v["inst"]["primary"] or "")]
        simpler = sum(1 for _, x, y in changed if (nparams(y) or 0) < (nparams(x) or 0))
        summary[bank] = {"n": len(rows), **st, "gained": gained, "lost": lost,
                         "primary_changed": len(changed), "primary_simpler": simpler, "changes": changed}
        line = f"{bank:24} n={len(rows):3} Resolved base {st['base']['resolved']:3} -> inst {st['inst']['resolved']:3}"
        line += f" (+{len(gained)}/-{len(lost)}) primary changed {len(changed)} (simpler {simpler})"
        line += f" params {st['base']['mean_params']}->{st['inst']['mean_params']}"
        if "resolved_correct" in st["base"]:
            line += f" | correct Resolved {st['base']['resolved_correct']}->{st['inst']['resolved_correct']}"
            line += f" correct primary {st['base']['primary_correct']}->{st['inst']['primary_correct']}"
        print(line, flush=True)
    (a.out / "summary.json").write_text(json.dumps(summary, indent=1))


if __name__ == "__main__":
    sys.exit(main())
