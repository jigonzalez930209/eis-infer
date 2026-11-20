"""Blocker anatomy of stored runs: states, undetermined parameters of the primary,
nearest identifiable model, topology-dependent cases.
    blockers.py <runs dir (bank subdirs)> bank1,bank2"""
import json,sys,collections,statistics as S,re
from pathlib import Path
T=Path(sys.argv[1])
RES={'stable_selection','ambiguous_selection','no_consensus'}
for bank in sys.argv[2].split(','):
    st=collections.Counter(); und=collections.Counter(); rm=[]; ident_alt=[]; td=collections.Counter(); n=0
    for d in sorted((T/bank).iterdir()):
        p=d/'report.json'
        if not p.exists(): continue
        r=json.loads(p.read_text()); s=r['model_set_decision']['state']; st[s]+=1; n+=1
        ents=[e for e in r['ranking']['entries'] if e.get('discarded') is None and e.get('aicc') is not None]
        if not ents or s in RES: continue
        best=min(e['aicc'] for e in ents); prim=ents[0]; rm.append(prim['relative_rmse'])
        fitted={f['circuit']:f for f in r['fit']['fitted']}
        if s=='parameters_not_identifiable':
            for q in fitted.get(prim['circuit'],{}).get('parameters',[]):
                if not q['identifiable']: und[re.sub(r'\d','',q['name'])+('@bound' if q['at_bound'] else '')]+=1
            alt=[e for e in ents if e['identifiable'] and e['aicc']-best<=8]
            ident_alt.append(round(alt[0]['aicc']-best,1) if alt else None)
        if s=='topology_dependent':
            nid=[e for e in ents[1:] if not e['identifiable'] and e['aicc']-best<=8]
            td['primary wre>0.10 (ext. rule off)' if (prim.get('worst_relative_error') or 1)>0.10 else 'primary determined']+=1
            td['n non-ident rivals: '+str(min(len(nid),3))]+=1
    print(f"== {bank} n={n} {dict(st.most_common())}")
    if rm: print(f"   blocked: primary rmse median {S.median(rm):.3f} (min {min(rm):.3f}, max {max(rm):.3f})")
    if und: print('   undetermined params of primary:',dict(und.most_common(8)))
    if ident_alt: print('   not-ident: ΔAICc of nearest identifiable model in window:',sorted(ident_alt,key=lambda x:(x is None,x or 0)))
    if td: print('   topology_dependent:',dict(td))
