#!/usr/bin/env python3
"""E1 ablation inside EIS-Infer: what the search and each ranking rule add.

On the 80 spectra of the AutoEIS comparison (``paper/evidence/engine/e1_rows.json``)
the engine is run with the configuration of the stored E1 runs (full mode,
1 024 starts, seed 42, random log-frequency split of 20 %, seed 7) in four
arms that remove one component at a time:

* ``list-plain``: the 29 circuits of the plain-AICc baseline
  (``e1_aicc_baseline.CANDIDATES``, every generating circuit of the sample)
  fitted by the engine's optimizer and ranked by plain AICc
  (``--candidates``, no parsimony window, no effective-sample correction);
* ``list-parsimony``: the same list with the parsimony window;
* ``list-default``: the same list with the parsimony window and the
  correlation (effective-sample) factor of equation (2);
* ``library-plain``: the full library and search, ranked by plain AICc.

The full engine (library, search, parsimony and correlation factor) is the
stored E1 run. Exact match: same canonical topology; class match: the
tolerances of the paper (``physical_set.matches`` lossy).

    python3 scripts/paper/e1_ablation.py --binary <eis> --s3 <dir with s3-sea-*.csv> \
        --work <scratch> --out paper/evidence/engine/e1_ablation.json
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts" / "fastsuite"))
sys.path.insert(0, str(ROOT / "scripts" / "paper"))
import physical_set  # noqa: E402

BASE = ["--mode", "full", "--multistarts", "1024", "--seed", "42", "--artifacts", "report",
        "--split-scheme", "random-log-frequency", "--split-fraction", "0.2", "--split-seed", "7"]
PLAIN = ["--parsimony-delta-aicc", "0", "--effective-sample", "off"]


def candidates() -> str:
    # Read the list from the baseline script without importing impedance.py.
    source = (ROOT / "scripts/paper/e1_aicc_baseline.py").read_text(encoding="utf-8")
    scope: dict = {}
    start = source.index("S3_LIBRARY = [")
    end = source.index("CANDIDATES = S3_LIBRARY + M9")
    exec(source[start:end], scope)  # noqa: S102 - two list literals of our own script
    return ";".join(scope["S3_LIBRARY"] + scope["M9"])


def arms() -> dict[str, list[str]]:
    listed = ["--candidates", candidates()]
    return {"list-plain": listed + PLAIN,
            "list-parsimony": listed + ["--effective-sample", "off"],
            "list-default": listed,
            "library-plain": PLAIN}


def run(binary: Path, spectrum: Path, output: Path, extra: list[str]) -> None:
    if (output / "final_report.json").is_file():
        return
    command = [str(binary), "analyze", "--input", str(spectrum), "--output", str(output), *BASE, *extra]
    subprocess.run(command, check=True, capture_output=True, text=True, env={**os.environ, "RAYON_NUM_THREADS": "2"})


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--s3", type=Path, required=True)
    parser.add_argument("--work", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=14)
    args = parser.parse_args()

    rows = json.loads((ROOT / "paper/evidence/engine/e1_rows.json").read_text())

    def source(row: dict) -> Path:
        if row["set"] == "S3":
            return args.s3 / f"{row['id']}.csv"
        return ROOT / "datasets/banks" / f"m9-impedancepy-{row['set'][-1]}" / "spectra" / f"{row['id']}.csv"

    plan = arms()
    jobs = [(source(row), args.work / arm / row["set"] / row["id"], extra)
            for arm, extra in plan.items() for row in rows]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job: run(args.binary, *job), jobs))

    out_rows = []
    for row in rows:
        record = {"id": row["id"], "set": row["set"], "truth": row["truth"],
                  "engine": {"selected": row["engine"], "exact": row["engine_exact"], "class": row["engine_class"]}}
        for arm in plan:
            report = json.loads((args.work / arm / row["set"] / row["id"] / "final_report.json").read_text())
            selected = (report.get("decision") or {}).get("selected_circuit")
            exact = bool(selected) and physical_set.matches(selected, row["truth"], False)
            record[arm] = {"selected": selected, "exact": bool(exact),
                           "class": bool(exact or (selected and physical_set.matches(selected, row["truth"], True,
                                                                                     lossy=True)))}
        out_rows.append(record)
    summary = {arm: {"exact": sum(r[arm]["exact"] for r in out_rows), "class": sum(r[arm]["class"] for r in out_rows),
                     "n": len(out_rows)} for arm in [*plan, "engine"]}
    args.out.write_text(json.dumps({"config": BASE, "arms": {a: plan[a][2:] if a.startswith("list") else plan[a]
                                                             for a in plan},
                                    "summary": summary, "rows": out_rows}, indent=1) + "\n", encoding="utf-8")
    for arm, block in summary.items():
        print(arm, f"exact {block['exact']}/{block['n']}", f"class {block['class']}/{block['n']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
