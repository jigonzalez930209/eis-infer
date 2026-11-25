#!/usr/bin/env python3
"""A/B of two binaries (default flags: --instrument-accuracy) on the same sample: A = stored runs dir, B = new binary.
    ab_compare.py --binary B --base DIR_A --out DIR_B --banks a,b --n 30 --jobs 4"""
import argparse,json,sys,collections,statistics as S
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent)); import mode_compare as mc
R=mc.RESOLVED
def info(p):
    r=json.loads((p/'report.json').read_text()); d=r['model_set_decision']
    e=[x['relative_rmse'] for x in r['ranking']['entries'] if x.get('relative_rmse') is not None]
    return d['state'],d.get('primary_model'),min(e) if e else None,d.get('reason_codes',[])
ap=argparse.ArgumentParser(); ap.add_argument('--binary',type=Path); ap.add_argument('--base',type=Path); ap.add_argument('--out',type=Path)
ap.add_argument('--banks'); ap.add_argument('--n',type=int,default=30); ap.add_argument('--jobs',type=int,default=4); ap.add_argument('--extra',default='--instrument-accuracy')
a=ap.parse_args(); extra=a.extra.split()
jobs=[(b,p) for b in a.banks.split(',') for p in mc.sample(b,a.n)]
with ThreadPoolExecutor(a.jobs) as ex: list(ex.map(lambda j: mc.run(a.binary,j[1],a.out/j[0]/j[1].stem,extra),jobs))
for bank in a.banks.split(','):
    rows=[]
    for p in mc.sample(bank,a.n):
        A=a.base/bank/p.stem; B=a.out/bank/p.stem
        if (A/'report.json').exists() and (B/'report.json').exists(): rows.append((p.stem,info(A),info(B)))
    ra=sum(x[1][0] in R for x in rows); rb=sum(x[2][0] in R for x in rows)
    la=sum('La' in (x[2][1] or '') for x in rows)
    g=[x for x in rows if x[2][0] in R and x[1][0] not in R]; l=[x for x in rows if x[1][0] in R and x[2][0] not in R]
    rm=lambda i:S.median(x[i][2] for x in rows if x[i][2])
    st=collections.Counter(x[2][0] for x in rows)
    print(f"{bank:22} n={len(rows)} Resolved {ra}->{rb} (+{len(g)}/-{len(l)}) La-primary {la} best rmse med {rm(1)*100:.2f}%->{rm(2)*100:.2f}% {dict(st.most_common(4))}",flush=True)
    for x in l: print('   LOST',x[0],x[1][1],'->',x[2][1],x[2][0])
    for x in g: print('   GAIN',x[0],x[1][1],'->',x[2][1],x[2][0])
