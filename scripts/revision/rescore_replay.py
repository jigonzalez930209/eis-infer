import json,sys,shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'review'))
from stored_decision import reclassify
B,SRC,DST=Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3])
if DST.exists(): shutil.rmtree(DST)
shutil.copytree(SRC,DST,ignore=shutil.ignore_patterns('fits','uncertainty','*.csv','drt.json'))
shutil.copytree(SRC/'inputs-S',DST/'inputs-S',dirs_exist_ok=True)
reps=[p for p in DST.glob('[SU]/*/report.json')]
def fix(p):
    st=reclassify(B,p)['state']; r=json.loads(p.read_text()); r['model_set_decision']['state']=st; p.write_text(json.dumps(r))
with ThreadPoolExecutor(16) as ex: list(ex.map(fix,reps))
