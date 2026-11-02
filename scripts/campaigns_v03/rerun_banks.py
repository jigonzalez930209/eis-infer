#!/usr/bin/env python3
"""Re-runs every bank pipeline of the v0.2 evaluation with the v0.3 engine.

For each bank and variant (`pipeline`, `pipeline-holdout`) the exact spectra
of the stored v0.2 run are analysed again with the settings recorded in
their `run_config.yaml` (mode, uncertainty, reference expression), into a new
`<variant>_v03/results/<id>/` directory of this mirror root. Nothing is
written under the archived `pipeline*` trees.
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
# The v0.2 archive and the mirror root (`setup_mirror.py`), from the environment.
A = os.path.join(os.environ['EIS_ARCHIVE'], 'benchmarks')
M = os.path.join(os.environ['EIS_MIRROR'], 'benchmarks')
BINARY = os.path.join(os.environ['EIS_MIRROR'], 'target', 'eval', 'eis')
BANKS = sys.argv[1].split(',') if len(sys.argv) > 1 else None

def jobs():
    for bank in sorted(os.listdir(A)):
        if BANKS and bank not in BANKS:
            continue
        for variant in ('pipeline', 'pipeline-holdout'):
            results = os.path.join(A, bank, variant, 'results')
            if not os.path.isdir(results):
                continue
            for sid in sorted(os.listdir(results)):
                stored = os.path.join(results, sid)
                config = os.path.join(stored, 'run_config.yaml')
                manifest = os.path.join(stored, 'run_manifest.json')
                if not (os.path.isfile(config) and os.path.isfile(manifest)):
                    continue
                yield bank, variant, sid, stored

def run(job):
    bank, variant, sid, stored = job
    out = os.path.join(M, bank, f'{variant}_v03', 'results', sid)
    if os.path.isfile(os.path.join(out, 'final_report.json')):
        return 'skip'
    text = open(os.path.join(stored, 'run_config.yaml')).read()
    file_name = json.load(open(os.path.join(stored, 'run_manifest.json')))['file_name']
    candidates = [os.path.join(A, bank, variant, 'spectra', file_name),
                  os.path.join(A, bank, 'spectra', file_name)]
    source = next((path for path in candidates if os.path.isfile(path)), candidates[0])
    if not os.path.isfile(source):
        return f'missing {bank}/{file_name}'
    mode = re.search(r'^mode: (\w+)', text, re.M).group(1).lower()
    command = [BINARY, 'analyze', '--input', source, '--output', out, '--mode', mode,
               '--artifacts', 'report']
    if re.search(r'^run_uncertainty: false', text, re.M):
        command.append('--no-uncertainty')
    reference = re.search(r'^reference_expression: "?([^"\n]*)"?$', text, re.M)
    if reference and reference.group(1) not in ('', 'null'):
        command += ['--reference-expression', reference.group(1)]
    os.makedirs(out, exist_ok=True)
    result = subprocess.run(command, capture_output=True, text=True)
    return 'ok' if result.returncode == 0 else f'fail {bank}/{sid}: {result.stderr[-200:]}'

if __name__ == '__main__':
    todo = list(jobs())
    print(len(todo), 'runs', flush=True)
    counts = {}
    with ThreadPoolExecutor(4) as pool:
        for status in pool.map(run, todo):
            key = status.split(' ')[0]
            counts[key] = counts.get(key, 0) + 1
            if key not in ('ok', 'skip'):
                print(status, flush=True)
    print(counts, flush=True)
