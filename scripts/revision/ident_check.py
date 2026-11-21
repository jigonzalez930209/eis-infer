#!/usr/bin/env python3
"""Byte-identity check of two engine binaries on a corpus sample.

    ident_check.py --corpus <normalized-v1> --a BIN --b BIN --out DIR
        [--per-bank 6] [--mode quick] [--jobs 22] [-- <eis flags>]

Takes the first N non-reserved spectra of every bank, runs both binaries
with the same flags and compares `report.json` and `final_report.json`
after dropping the fields that change from run to run (durations, run ids,
the engine commit). Prints the per-binary wall time and every mismatch.
"""
import argparse, csv, json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reserved import key, reserved_keys  # noqa: E402
from corpus_run import spectra, MODEL_GENERATED, MEASURED_OFF  # noqa: E402

VOLATILE = {"duration_ms", "run_id", "engine_commit", "elapsed_ms", "elapsed_seconds",
            "generated_at", "started_at", "finished_at", "timestamp", "created_at", "wall_seconds", "seconds"}


def scrub(value):
    if isinstance(value, dict):
        return {k: scrub(v) for k, v in value.items() if k not in VOLATILE}
    if isinstance(value, list):
        return [scrub(v) for v in value]
    return value


def run(binary, source, out, flags, threads):
    start = time.monotonic()
    subprocess.run([binary, "analyze", "--input", str(source), "--output", str(out), "--artifacts", "report", *flags],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
                   env={**os.environ, "RAYON_NUM_THREADS": str(threads)})
    return time.monotonic() - start


def load(folder):
    out = {}
    for name in ("report.json", "final_report.json"):
        try:
            out[name] = scrub(json.loads((folder / name).read_text()))
        except (OSError, json.JSONDecodeError):
            out[name] = None
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", type=Path, required=True)
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--per-bank", type=int, default=6)
    ap.add_argument("--mode", default="quick")
    ap.add_argument("--jobs", type=int, default=22)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("flags", nargs="*")
    a = ap.parse_args()
    reserved = reserved_keys()
    jobs = []
    for bank_csv in sorted(a.corpus.glob("banks/*/*/spectra.csv")):
        sector, bank = bank_csv.parent.parent.name, bank_csv.parent.name
        groups = spectra(bank_csv)
        picked = [(i, p) for i, p in groups.items() if key(bank, i) not in reserved][:a.per_bank]
        extra = MEASURED_OFF if sector == "synthetic" or bank in MODEL_GENERATED else []
        for ident, points in picked:
            folder = a.out / bank / ident.replace("/", "_")
            folder.mkdir(parents=True, exist_ok=True)
            source = folder / "spectrum.csv"
            with source.open("w", newline="") as handle:
                writer = csv.writer(handle)
                writer.writerow(["frequency_hz", "z_re", "z_im"])
                writer.writerows(points)
            jobs.append((folder, ["--mode", a.mode, *a.flags, *extra]))
    times = {"a": 0.0, "b": 0.0}

    def one(job):
        folder, flags = job
        ta = run(a.a, folder / "spectrum.csv", folder / "a", flags, a.threads)
        tb = run(a.b, folder / "spectrum.csv", folder / "b", flags, a.threads)
        return folder, ta, tb, load(folder / "a") == load(folder / "b")

    bad = []
    with ThreadPoolExecutor(a.jobs) as pool:
        for folder, ta, tb, same in pool.map(one, jobs):
            times["a"] += ta
            times["b"] += tb
            if not same:
                bad.append(str(folder))
    print(f"spectra {len(jobs)}  identical {len(jobs) - len(bad)}  "
          f"cpu-seconds a {times['a']:.1f}  b {times['b']:.1f}  ratio b/a {times['b'] / max(times['a'], 1e-9):.3f}")
    for folder in bad:
        print("MISMATCH", folder)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
