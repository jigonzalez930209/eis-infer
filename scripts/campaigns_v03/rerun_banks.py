#!/usr/bin/env python3
"""Re-runs every bank pipeline of the v0.2 evaluation with the v0.3 engine.

For each bank and variant (`pipeline`, `pipeline-holdout`) the exact spectra
of the stored v0.2 run are analysed again with the settings recorded in
their `run_config.yaml` (mode, uncertainty, reference expression), into a new
`<variant>_v03/results/<id>/` directory of this mirror root. The earliest
v0.2 runs kept only `final_report.json`; they take the settings of their
sibling runs (`legacy_config`). Nothing is written under the archived
`pipeline*` trees.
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
            stored = [os.path.join(results, sid) for sid in sorted(os.listdir(results))]
            configs = [open(os.path.join(path, 'run_config.yaml')).read() for path in stored
                       if os.path.isfile(os.path.join(path, 'run_config.yaml'))]
            for path in stored:
                config = os.path.join(path, 'run_config.yaml')
                if os.path.isfile(config):
                    text = open(config).read()
                    file_name = json.load(open(os.path.join(path, 'run_manifest.json')))['file_name']
                else:
                    # Early v0.2 runs kept only the report: use the settings
                    # every other run of this bank and variant recorded.
                    report = os.path.join(path, 'final_report.json')
                    if not os.path.isfile(report):
                        continue
                    text = legacy_config(configs, path)
                    file_name = json.load(open(report))['input']['file_name']
                yield bank, variant, os.path.basename(path), text, file_name

def legacy_config(configs, path):
    """The run settings shared by the sibling runs; for a bank whose runs carry
    several reference expressions, the one of the siblings with the same
    identifier prefix (e.g. `coating-`)."""
    prefix = re.sub(r'\d+$', '', os.path.basename(path))
    settings = {re.sub(r'^reference_expression:.*$', '', text, flags=re.M) for text in configs}
    if len(settings) != 1:
        raise SystemExit(f'{path}: siblings disagree on the run settings')
    references = sorted({m.group(1) for text in configs
                         for m in re.finditer(r'^reference_expression: "?([^"\n]*)"?$', text, re.M)} - {'', 'null'})
    if len(references) > 1:
        siblings = os.listdir(os.path.dirname(path))
        same = [os.path.join(os.path.dirname(path), sid, 'run_config.yaml') for sid in siblings
                if re.sub(r'\d+$', '', sid) == prefix and sid != os.path.basename(path)]
        references = sorted({m.group(1) for config in same if os.path.isfile(config)
                             for m in re.finditer(r'^reference_expression: "?([^"\n]*)"?$', open(config).read(), re.M)})
        if len(references) != 1:
            raise SystemExit(f'{path}: no unique reference expression')
    return configs[0].replace(re.search(r'^reference_expression:.*$', configs[0], re.M).group(0),
                              f'reference_expression: "{references[0]}"' if references else 'reference_expression: null')

def run(job):
    bank, variant, sid, text, file_name = job
    out = os.path.join(M, bank, f'{variant}_v03', 'results', sid)
    if os.path.isfile(os.path.join(out, 'final_report.json')):
        return 'skip'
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
