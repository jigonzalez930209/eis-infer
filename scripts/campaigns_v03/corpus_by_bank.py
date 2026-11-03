#!/usr/bin/env python3
"""The full-corpus quick pass, one bank at a time to fit the disk.

Runs `scripts/evaluate_corpus.py` (the v0.2 corpus runner, unchanged) on one
bank, keeps its compact `corpus_results.csv`, deletes the per-spectrum
reports, and finally summarises every row with the runner's own
`summarise`, so the summary has the v0.2 schema.
"""
import csv, json, os, shutil, subprocess, sys, time
from pathlib import Path
ROOT = Path(os.environ['EIS_MIRROR'])  # the mirror root (`setup_mirror.py`)
sys.path.insert(0, str(ROOT / 'scripts'))
import evaluate_corpus as corpus  # noqa: E402
OUT = ROOT / 'paper-evaluation' / 'corpus_survey_v03'
ROWS = OUT / 'rows'

def main() -> int:
    ROWS.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    for bank in corpus.discover_banks():
        done = ROWS / f'{bank}.csv'
        if done.exists():
            continue
        work = OUT / 'work' / bank
        subprocess.run([sys.executable, str(ROOT / 'scripts' / 'evaluate_corpus.py'), '--banks', bank,
                        '--mode', 'quick', '--workers', '24', '--out', str(work),
                        '--binary', str(ROOT / 'target' / 'eval' / 'eis')], check=True)
        shutil.copy(work / 'corpus_results.csv', done)
        shutil.rmtree(work)
        print(f'{bank} done after {(time.monotonic() - started) / 60:.1f} min', flush=True)
    rows = []
    for path in sorted(ROWS.glob('*.csv')):
        with path.open(newline='') as handle:
            for row in csv.DictReader(handle):
                for key, value in row.items():
                    if value in ('True', 'False'):
                        row[key] = value == 'True'
                    elif value == '':
                        row[key] = None
                row['hints'] = int(row['hints']) if row.get('hints') is not None else None  # summed by summarise
                rows.append(row)
    summary = corpus.summarise(rows, time.monotonic() - started, OUT, True)
    (OUT / 'corpus_summary.json').write_text(json.dumps(summary, indent=2) + '\n')
    print('summary written', len(rows), 'rows')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
