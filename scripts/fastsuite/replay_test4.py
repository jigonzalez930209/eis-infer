#!/usr/bin/env python3
"""Replay of sealed test 4's sets for one build, paired against the stored c7r outputs.

A check of the fast suite on independent sets: the opened test-4 draws and
measured parts (S, M, U and the stability subset with the suite's six seeds),
scored with the sealed tests' endpoint code against the released engine's
stored outputs. About 80 minutes on 28 threads.

    EIS_MIRROR=<mirror> python3 scripts/fastsuite/replay_test4.py <eis binary> <tag> [score]
"""
import hashlib, json, os, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/'scripts'/'test3')); sys.path.insert(0, str(ROOT/'scripts'/'test4'))
import analyse, endpoints, runs, score
MIRROR = Path(os.environ.get('EIS_MIRROR', Path.home()/'github'/'eis-infer-final-eval')); T4 = MIRROR/'paper-evaluation'/'test-4'
OUT = Path.home()/'eis-dev-work'/'replay4'
# The suite's six seeds by default; REPLAY_SEEDS=all gives the sealed test's eleven.
SEEDS = runs.STABILITY_SEEDS if os.environ.get('REPLAY_SEEDS') == 'all' else (42, 1, 2, 3, 4, 5)
binary, tag = Path(sys.argv[1]), sys.argv[2]
manifest = json.loads(analyse.manifest_path('test-4').read_text())
items = {f"{i['bank']}__{i['spectrum_id']}": i for i in manifest['spectra']}
path = lambda i: T4/'inputs'/f"{i['bank']}__{hashlib.sha1(i['spectrum_id'].encode()).hexdigest()[:12]}.csv"
synthetic, truth = runs.synthetic_inputs(analyse.synthetic_dir('test-4'), OUT/'inputs-S')
parts = {'S': synthetic,
         'M': {k: path(i) for k, i in items.items() if i['part'] == 'M'},
         'U': {k: path(i) for k, i in items.items() if i['part'] == 'U'}}
stab = {k: path(i) for k, i in items.items() if i.get('stability')}
jobs = [(p, k, src, None) for p, d in parts.items() for k, src in d.items()] + \
       [('stability', k, src, s) for k, src in stab.items() for s in SEEDS]
def one(job):
    p, k, src, seed = job
    out = OUT/tag/p/k if seed is None else OUT/tag/p/k/f'seed-{seed}'
    if (out/'final_report.json').exists() or (out/'engine_error.txt').exists(): return
    args = runs.SINGLE_ARGS if seed is None else [*runs.STABILITY_ARGS, '--seed', str(seed)]
    analyse.run_one(binary, src, out, k, args)
if 'score' not in sys.argv:
    with ThreadPoolExecutor(14) as pool: list(pool.map(one, jobs))
def read(d, k):
    return endpoints.read_run(k, d/'final_report.json') if (d/'final_report.json').exists() else analyse.failed(k)
cand = {p: {k: read(OUT/tag/p/k, k) for k in d} for p, d in parts.items()}
base = {p: {k: read(T4/p/'candidate'/k, k) for k in d} for p, d in parts.items()}
cs = {k: [read(OUT/tag/'stability'/k/f'seed-{s}', k) for s in SEEDS] for k in stab}
bs = {k: [read(T4/'stability'/'candidate'/k/f'seed-{s}', k) for s in SEEDS] for k in stab}
res = endpoints.synthetic_endpoints(truth, cand['S'], base['S'])
kk = [k for k, r in truth.items() if r['class'] == 'in_library' and r['stratum'] in endpoints.KK_CONSISTENT]
res['E1']['mcnemar'] = score.mcnemar([(endpoints.truth_match(cand['S'][k], truth[k]['expression']),
                                       endpoints.truth_match(base['S'][k], truth[k]['expression'])) for k in kk])
res['top5_in_kk'] = [sum(analyse.top5_match(r[k], truth[k]['expression']) for k in kk) for r in (cand['S'], base['S'])]
for p in ('M', 'U'):
    res[p] = endpoints.coverage_endpoint(cand[p], base[p])
    res[p]['mcnemar_answered'] = score.mcnemar([(cand[p][k].answered, base[p][k].answered) for k in sorted(cand[p])])
    res[p]['resolved'] = [sum(r[k].resolved for k in r) for r in (cand[p], base[p])]
canon = endpoints.reports.canonical
res['E2'] = score.mcnemar([(len({canon(r.selected or '') for r in cs[k]}) == 1, len({canon(r.selected or '') for r in bs[k]}) == 1) for k in sorted(cs)])
res['E2']['stable'] = [sum(len({canon(r.selected or '') for r in v[k]}) == 1 for k in v) for v in (cs, bs)]
(OUT/f'{tag}-vs-c7r-{len(SEEDS)}seeds.json').write_text(json.dumps(res, indent=1, default=str))
print(json.dumps({k: res[k] for k in ('E1', 'E3', 'E4', 'E5', 'E8', 'top5_in_kk', 'E2')}, default=str)[:2500])
for p in ('M', 'U'): print(p, {x: res[p].get(x) for x in ('answered', 'baseline_answered', 'median_test_relative_rmse', 'mcnemar_answered', 'resolved')})
