#!/usr/bin/env python3
"""Test-4 S (synthetic, with truth) and U replay: Resolved precision guard.

Reduced copy of scripts/fastsuite/replay_test4.py (no stability part); the
engine inherits the environment (experiment switches).

    replay_s.py <eis binary> <out dir> [parts=S,U]
"""
import hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts'/'test3')); sys.path.insert(0, str(ROOT/'scripts'/'test4'))
import analyse, endpoints, runs  # noqa: E402
T4 = Path.home()/'github'/'eis-infer-final-eval'/'paper-evaluation'/'test-4'
binary, OUT = Path(sys.argv[1]), Path(sys.argv[2])
EXTRA = os.environ.get("REPLAY_EXTRA", "").split()
wanted = (sys.argv[3] if len(sys.argv) > 3 else 'S,U').split(',')
manifest = json.loads(analyse.manifest_path('test-4').read_text())
items = {f"{i['bank']}__{i['spectrum_id']}": i for i in manifest['spectra']}
path = lambda i: T4/'inputs'/f"{i['bank']}__{hashlib.sha1(i['spectrum_id'].encode()).hexdigest()[:12]}.csv"
synthetic, truth = runs.synthetic_inputs(analyse.synthetic_dir('test-4'), OUT/'inputs-S')
parts = {'S': synthetic, 'U': {k: path(i) for k, i in items.items() if i['part'] == 'U'}}
parts = {p: d for p, d in parts.items() if p in wanted}
jobs = [(p, k, src) for p, d in parts.items() for k, src in d.items()]


def one(job):
    p, k, src = job
    out = OUT/p/k
    if (out/'final_report.json').exists() or (out/'engine_error.txt').exists():
        return
    analyse.run_one(binary, src, out, k, [*runs.SINGLE_ARGS, *EXTRA])


with ThreadPoolExecutor(7) as pool:
    list(pool.map(one, jobs))
read = lambda d, k: endpoints.read_run(k, d/'final_report.json') if (d/'final_report.json').exists() else analyse.failed(k)
cand = {p: {k: read(OUT/p/k, k) for k in d} for p, d in parts.items()}
base = {p: {k: read(T4/p/'candidate'/k, k) for k in d} for p, d in parts.items()}
res = {}
if 'S' in parts:
    s = endpoints.synthetic_endpoints(truth, cand['S'], base['S'])
    res.update({k: s[k] for k in ('E3', 'E4') if k in s})
if 'U' in parts:
    res['U_resolved'] = [sum(r[k].resolved for k in r) for r in (cand['U'], base['U'])]
(OUT/'summary.json').write_text(json.dumps(res, indent=1, default=str))
print(json.dumps(res, default=str))
