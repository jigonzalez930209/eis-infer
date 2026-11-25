import json,sys,collections,os
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'review'))
from stored_decision import reclassify
B=Path(sys.argv[1]); D=Path(sys.argv[2])
RES={"stable_selection","ambiguous_selection","no_consensus"}
for bank in sorted(p.name for p in D.iterdir() if p.is_dir()):
    reps=sorted((D/bank).glob('*/report.json'))
    with ThreadPoolExecutor(16) as ex: out=list(ex.map(lambda r: reclassify(B,r)['state'],reps))
    c=collections.Counter(out)
    print(f"{bank:22} {sum(c[s] for s in RES):3}/{len(out)} {dict(c.most_common())}")
