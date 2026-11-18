"""Pilot screening of test 7 (declared before the freeze; not the sealed sample).

    python3 paper/protocols/test-7/pilot/pilot.py build|run|score

Imports the nine 2026-11-18 sweeps of `evidence/20261118 - copia/` with the
test-7 importer (no re-gridding, nothing fitted), runs the released engine
(11 seeds, full mode, 1 024 starts, as protocol §6) and scores them with the
test-6 definitions. Run outputs go to `runs/` (git-ignored); `score.json` and
`seeds.csv` are committed. These files are excluded from the sealed sample.
"""
import json, sys, subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parents[4]
for f in ("test7", "test6", "test5", "fastsuite", "test3", "test4"):
    sys.path.insert(0, str(ROOT / "scripts" / f))
import import_lab, endpoints, physical as test5, physical_set, runs
SRC = ROOT / "evidence" / "20261118 - copia"
OUT = Path(__file__).parent
BIN = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "target/release/eis"
ENGINE_SHA256 = "79d228d68ff0842d0941347587d1e7aafb83fd7e34c84354ad59d53de5b10ec5"
# file -> (population, constructed topology, nominal values)
FILES = {
 "1k-1uF serie.teq4Z": ("N1", "R0-C1", "R0=1k C1=1u"),
 "p(10k,100nF).teq4Z": ("N2", "p(R1,C1)", "R1=10k C1=100n"),
 "p(100,100nF).teq4Z": ("N2*", "p(R1,C1)", "R1=100 C1=100n"),
 "100-p(1k,1uF).teq4Z": ("N3", "R0-p(R1,C1)", "R0=100 R1=1k C1=1u"),
 "100-p(1k,100nF).teq4Z": ("N3*", "R0-p(R1,C1)", "R0=100 R1=1k C1=100n"),
 "100-p(1k,100nF)-p(10k,1uF).teq4Z": ("N4", "R0-p(R1,C1)-p(R2,C2)", "R0=100 R1=1k C1=100n R2=10k C2=1u"),
 "100-p(1k,100nF)-p(100k,1uF).teq4Z": ("N4*", "R0-p(R1,C1)-p(R2,C2)", "R0=100 R1=1k C1=100n R2=100k C2=1u"),
 "p(10nF, 1k -p(1uF, 10k)).teq4Z": ("N5", "p(C1,R1-p(R2,C2))", "C1=10n R1=1k R2=10k C2=1u"),
 "1k.teq4Z": ("Rprec", "R0", "R0=1k"),
}
def build():
    for name in FILES:
        import_lab.write_spectrum(OUT / "bank" / f"{import_lab.spectrum_id(name)}.csv", import_lab.read_teq4z(SRC / name))
def run(workers=26):
    if test5.sha256(BIN) != ENGINE_SHA256: raise SystemExit(f"{BIN} is not the released engine")
    jobs = [(import_lab.spectrum_id(n), s) for n in FILES for s in runs.STABILITY_SEEDS]
    def one(job):
        key, seed = job
        t = OUT / "runs" / key / f"seed-{seed}"
        if (t / "final_report.json").exists(): return
        r = subprocess.run([str(BIN), "analyze", "--input", str(OUT / "bank" / f"{key}.csv"), "--output", str(t),
                            *runs.STABILITY_ARGS, "--seed", str(seed)], capture_output=True, text=True)
        if r.returncode: raise RuntimeError(f"{key} {seed}: {r.stderr[-300:]}")
    with ThreadPoolExecutor(workers) as p: list(p.map(one, jobs))
def score():
    rows = []
    for name, (pop, built, nominal) in FILES.items():
        key = import_lab.spectrum_id(name); d = OUT / "runs" / key
        seeds = {s: endpoints.read_run(key, d / f"seed-{s}" / "final_report.json") for s in runs.STABILITY_SEEDS}
        p = seeds[42]; final = json.loads((d / "seed-42" / "final_report.json").read_text())
        k = lambda c: physical_set.matches(c, built, True, lossy=True)
        rows.append({"file": name, "pop": pop, "built": built, "nominal": nominal, "selected": p.selected,
            "state": p.state, "resolved": p.resolved, "canon": physical_set.matches(p.selected, built, False),
            "class": k(p.selected), "top5_class": any(k(c) for c in p.top5), "top5": list(p.top5),
            "noise_free": p.noise_free, "class_seeds": sum(k(r.selected) for r in seeds.values()),
            "distinct_top1": sorted({physical_set.reports.canonical(r.selected or "") for r in seeds.values()}),
            "lin_kk": {x: final["lin_kk"].get(x) for x in ("status", "relative_rms")},
            "params": {n: v.get("value") for n, v in test5.read_parameters(final, p.selected).items()} if p.selected else {}})
    (OUT / "score.json").write_text(json.dumps(rows, indent=1, default=str) + "\n")
    with (OUT / "seeds.csv").open("w") as h:
        h.write("file,seed,top1,state\n")
        for name in FILES:
            key = import_lab.spectrum_id(name)
            for s in runs.STABILITY_SEEDS:
                r = endpoints.read_run(key, OUT / "runs" / key / f"seed-{s}" / "final_report.json")
                h.write(f'"{name}",{s},{r.selected},{r.state}\n')
if __name__ == "__main__":
    {"build": build, "run": run, "score": score}[sys.argv[1]]()
