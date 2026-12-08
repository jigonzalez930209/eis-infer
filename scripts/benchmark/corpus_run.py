#!/usr/bin/env python3
"""Full-corpus pass over the normalized corpus, skipping the reserved partition.

    corpus_run.py --corpus <eis-corpus-normalized-v1> --binary B --out DIR \
        [--mode quick] [--jobs 11] [--threads 2] [--banks a,b] [--limit N] [--hash-order] [-- <eis flags>]

Reads `banks/<sector>/<bank>/spectra.csv`, drops every spectrum listed in
`paper/protocols/reserved/RESERVED.csv` before anything is written or run
(`--reserved-only` keeps only those, for the post-freeze evaluation E3),
analyses the rest one spectrum at a time and keeps one compact row per
spectrum in `DIR/rows/<bank>.csv` (the per-spectrum reports are deleted).
Resumable: finished spectra already in a bank's CSV are skipped. The
instrument-accuracy mode (on by default) is a declaration about measured
data, so spectra of the `synthetic` sector run with `--instrument-accuracy=0`
(model-generated BatteryDEV banks sit in `batteries` and are listed in
MODEL_GENERATED for the same reason). The summary
(`DIR/summary.json`) counts states, evidence bands and Lin-KK failures by
sector and for real vs synthetic spectra.
"""
import argparse, collections, csv, hashlib, json, os, shutil, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reserved import MIN_POINTS, SALT, key, reserved_keys  # noqa: E402

FIELDS = ["sector", "bank", "id", "points", "status", "evidence_band", "state", "reasons",
          "primary", "selected", "kk_status", "kk_relative_rms", "seconds", "error"]
RESOLVED = {"stable_selection", "ambiguous_selection", "no_consensus"}
# Banks outside the `synthetic` sector whose spectra are model-generated
# (SUPPLEMENT S2: BatteryDEV, generated from the labelled circuits).
MODEL_GENERATED = {"batterydev-all", "batterydev-unlabeled", "batterydev500"}
MEASURED_OFF = ["--instrument-accuracy=0"]


def spectra(path):
    """The bank's spectra as {id: [(f, re, im), ...]} in file order."""
    groups = collections.OrderedDict()
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            groups.setdefault(row["id"], []).append((row["frequency_hz"], row["z_re"], row["z_im"]))
    return groups


def analyse(binary, flags, threads, sector, bank, ident, points, work):
    row = {"sector": sector, "bank": bank, "id": ident, "points": len(points)}
    folder = Path(tempfile.mkdtemp(dir=work))
    try:
        source = folder / "spectrum.csv"
        with source.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["frequency_hz", "z_re", "z_im"])
            writer.writerows(points)
        start = time.monotonic()
        done = subprocess.run([str(binary), "analyze", "--input", str(source), "--output", str(folder / "out"),
                               "--artifacts", "report", *flags],
                              stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True, check=False,
                              env={**os.environ, "RAYON_NUM_THREADS": str(threads)})
        row["seconds"] = round(time.monotonic() - start, 3)
        try:
            final = json.loads((folder / "out" / "final_report.json").read_text())
            report = json.loads((folder / "out" / "report.json").read_text())
        except (OSError, json.JSONDecodeError):
            row["error"] = (done.stderr or "no report").strip().splitlines()[-1][:200] if done.stderr else "no report"
            return row
        decision = final.get("decision") or {}
        kk = final.get("lin_kk") or {}
        msd = report.get("model_set_decision") or {}
        row.update(status=decision.get("status"), evidence_band=decision.get("evidence_band"),
                   selected=decision.get("selected_circuit"), state=msd.get("state"),
                   reasons="|".join(msd.get("reason_codes") or []), primary=msd.get("primary_model"),
                   kk_status=kk.get("status"), kk_relative_rms=kk.get("relative_rms"))
        return row
    finally:
        shutil.rmtree(folder, ignore_errors=True)


def summarise(rows):
    def block(subset):
        states = collections.Counter(r["state"] or "none" for r in subset)
        return {"spectra": len(subset),
                "errors": sum(1 for r in subset if r.get("error")),
                "status": dict(collections.Counter(r["status"] or "none" for r in subset)),
                "evidence_band": dict(collections.Counter(r["evidence_band"] or "none" for r in subset)),
                "resolved_states": sum(states[s] for s in RESOLVED),
                "states": dict(states.most_common()),
                "kk_fail": sum(1 for r in subset if (r["kk_status"] or "").lower() == "fail"),
                "seconds": round(sum(float(r["seconds"] or 0) for r in subset), 1)}
    out = {"all": block(rows),
           "real": block([r for r in rows if r["sector"] != "synthetic"]),
           "synthetic": block([r for r in rows if r["sector"] == "synthetic"])}
    for sector in sorted({r["sector"] for r in rows}):
        out[f"sector:{sector}"] = block([r for r in rows if r["sector"] == sector])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", type=Path, required=True)
    ap.add_argument("--binary", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--mode", default="quick", choices=["quick", "full", "diagnose"])
    ap.add_argument("--jobs", type=int, default=11)
    ap.add_argument("--threads", type=int, default=2)
    ap.add_argument("--banks", default="")
    ap.add_argument("--limit", type=int, default=0, help="spectra per bank (0 = all)")
    ap.add_argument("--reserved-only", action="store_true",
                    help="run only the reserved partition (E3, after the engine freeze)")
    ap.add_argument("--hash-order", action="store_true",
                    help="before --limit, keep spectra with >= MIN_POINTS points and order them by the salted "
                         "hash of reserved.py instead of file order (hash-drawn control of the reserved partition)")
    ap.add_argument("flags", nargs="*", help="extra eis analyze flags (after --)")
    a = ap.parse_args()
    flags = ["--mode", a.mode, "--no-uncertainty", *a.flags]
    reserved = reserved_keys()
    wanted = set(filter(None, a.banks.split(",")))
    (a.out / "rows").mkdir(parents=True, exist_ok=True)
    work = a.out / "work"
    work.mkdir(exist_ok=True)
    (a.out / "run.json").write_text(json.dumps({"binary": str(a.binary), "flags": flags, "corpus": str(a.corpus),
                                                 "reserved_excluded": len(reserved), "hash_order": a.hash_order,
                                                 "instrument_mode_off": ["sector:synthetic", *sorted(MODEL_GENERATED)]}, indent=1) + "\n")
    started = time.monotonic()
    skipped_reserved = 0
    for bank_csv in sorted(a.corpus.glob("banks/*/*/spectra.csv")):
        sector, bank = bank_csv.parent.parent.name, bank_csv.parent.name
        if wanted and bank not in wanted:
            continue
        groups = spectra(bank_csv)
        todo = [(i, p) for i, p in groups.items() if (key(bank, i) in reserved) == a.reserved_only]
        skipped_reserved += len(groups) - len(todo)
        if a.hash_order:
            todo = [(i, p) for i, p in todo if len(p) >= MIN_POINTS]
            todo.sort(key=lambda item: hashlib.sha256(f"{SALT}|{bank}|{item[0]}".encode()).hexdigest())
        if a.limit:
            todo = todo[:a.limit]
        out_csv = a.out / "rows" / f"{bank}.csv"
        done = set()
        if out_csv.exists():
            with out_csv.open(newline="") as handle:
                done = {r["id"] for r in csv.DictReader(handle)}
        todo = [(i, p) for i, p in todo if i not in done]
        if not todo:
            continue
        bank_flags = flags + (MEASURED_OFF if sector == "synthetic" or bank in MODEL_GENERATED else [])
        new = not out_csv.exists()
        with out_csv.open("a", newline="") as handle, ThreadPoolExecutor(a.jobs) as pool:
            writer = csv.DictWriter(handle, FIELDS)
            if new:
                writer.writeheader()
            for row in pool.map(lambda job: analyse(a.binary, bank_flags, a.threads, sector, bank, job[0], job[1], work),
                                todo):
                writer.writerow(row)
                handle.flush()
        print(f"{sector}/{bank}: {len(todo)} run, {len(groups) - len(done) - len(todo)} reserved/limited "
              f"after {(time.monotonic() - started) / 60:.1f} min", flush=True)
    rows = []
    for path in sorted((a.out / "rows").glob("*.csv")):
        with path.open(newline="") as handle:
            rows.extend(csv.DictReader(handle))
    hits = [r for r in rows if (key(r["bank"], r["id"]) in reserved) != a.reserved_only]
    if hits:
        what = "non-reserved" if a.reserved_only else "reserved"
        print(f"FAIL: {len(hits)} {what} spectra in the results", file=sys.stderr)
        return 1
    summary = {"reserved_excluded_this_run": skipped_reserved, **summarise(rows)}
    (a.out / "summary.json").write_text(json.dumps(summary, indent=1) + "\n")
    print(json.dumps(summary["all"], indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
