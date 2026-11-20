"""Lin-KK residual vs best circuit misfit per bank (missing-physics probe).
    kk_gap.py <runs dir (bank subdirs)> bank1,bank2"""
import json,sys,statistics as S
from pathlib import Path
T=Path(sys.argv[1])
print('| bank | Lin-KK rms | HF | mid | LF | approx-limited | best circuit rmse | gap × | inductive pts | est. noise |')
print('|---|---|---|---|---|---|---|---|---|---|')
for bank in sys.argv[2].split(','):
    rows=[]
    for d in (T/bank).iterdir():
        try: f=json.loads((d/'final_report.json').read_text()); r=json.loads((d/'report.json').read_text())
        except Exception: continue
        lk=f['lin_kk']; q=f['quality']
        ents=[e for e in r['ranking']['entries'] if e.get('relative_rmse') is not None]
        best=min(e['relative_rmse'] for e in ents) if ents else None
        rows.append((lk['relative_rms'],lk['high_frequency_residual'],lk['mid_frequency_residual'],lk['low_frequency_residual'],lk.get('approximation_limited'),best,q.get('inductive_fraction',0),q.get('estimated_noise',0)))
    m=lambda i:S.median(x[i] for x in rows if x[i] is not None)
    print(f"| {bank} | {m(0)*100:.2f} % | {m(1)*100:.2f} | {m(2)*100:.2f} | {m(3)*100:.2f} | {sum(bool(x[4]) for x in rows)}/{len(rows)} | {m(5)*100:.2f} % | {S.median(x[5]/x[0] for x in rows if x[5] and x[0]):.1f} | {m(6)*100:.0f} % | {m(7)*100:.3f} % |")
