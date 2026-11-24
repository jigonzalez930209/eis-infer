#!/usr/bin/env python3
"""Build ``paper/results_registry.json`` from the frozen-engine evidence.

Every value the paper reports comes from the evidence:
``paper/evidence/frozen-engine/summary.json`` (written by
``scripts/paper/frozen_evidence.py``) through ``SPEC``, and the calibrated
reanalysis of the dummy cells (``CALIBRATED_SOURCES``) through
``CALIBRATED_SPEC``: an identifier, a label, a scope, a JSON pointer and a
display kind.
``FINAL_NUMBERS.md`` is regenerated as the human index of the registry.

Display kinds: ``rate`` (percent with the fraction and a 95 % Wilson
interval), ``fraction`` (``k/n``), ``count`` (an integer), ``scalar`` (a number
with a fixed format) and ``shift`` (a difference of proportions in percentage
points with its interval).

Usage:
    python3 scripts/paper/registry_build.py --write
    python3 scripts/paper/registry_build.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
REGISTRY = ROOT / "paper" / "results_registry.json"
FINAL_NUMBERS = ROOT / "paper" / "FINAL_NUMBERS.md"
SUMMARY = "paper/evidence/frozen-engine/summary.json"
GENERATED_AT = "2026-11-22"
ENGINE_COMMIT = "1dda2ea"
Z95 = 1.959963984540054

DEV, PROSPECTIVE, EXTERNAL, DESCRIPTIVE = "development", "prospective", "external comparison", "descriptive"

# id, label, scope, pointer, kind[, scalar format]
SPEC: list[tuple] = [
    # Labelled synthetic spectra (S3).
    ("R-S3-TOP1", "S3 top-1 truth, in-library Lin-KK-consistent spectra", DEV, "/fastsuite/S3/top1", "rate"),
    ("R-S3-TOP5", "S3 truth among the five best", DEV, "/fastsuite/S3/top5", "rate"),
    ("R-S3-RESOLVED", "S3 in-library spectra with a selection state", DEV, "/fastsuite/S3/resolved_in_library", "fraction"),
    ("R-S3-RESOLVED-CORRECT", "S3 selection states naming the truth", DEV, "/fastsuite/S3/resolved_correct", "rate"),
    ("R-S3-OOL-FALSE", "S3 out-of-library spectra given a selection state", DEV, "/fastsuite/S3/out_of_library_false_certainty", "rate"),
    ("R-S3-DRIFT", "S3 drifting spectra flagged DataInvalid", DEV, "/fastsuite/S3/drift_detected", "rate"),
    ("R-S3-FALSE-INVALID", "S3 consistent spectra flagged DataInvalid", DEV, "/fastsuite/S3/false_data_invalid", "rate"),
    ("R-S3-NOISEFREE", "S3 noise-free spectra flagged", DEV, "/fastsuite/S3/noise_free_flagged", "fraction"),
    ("R-S3-NOISEFREE-FALSE", "S3 noisy spectra flagged noise-free", DEV, "/fastsuite/S3/noise_free_false_flag", "fraction"),
    # Independent simulator (M9).
    ("R-M9A-TOP1", "M9 panel a top-1 truth", DEV, "/m9/a/top1", "rate"),
    ("R-M9B-TOP1", "M9 panel b top-1 truth", DEV, "/m9/b/top1", "rate"),
    ("R-M9A-POOL", "M9 panel a truth in the pool", DEV, "/m9/a/in_pool", "fraction"),
    ("R-M9B-POOL", "M9 panel b truth in the pool", DEV, "/m9/b/in_pool", "fraction"),
    ("R-M9A-FOSTER", "M9 panel a misses that are the Foster form of a Cauer truth", DEV, "/m9/a/misses_foster_cauer", "count"),
    ("R-M9A-AMBIGUOUS", "M9 panel a misses within ΔAICc 2", DEV, "/m9/a/misses_ambiguous", "count"),
    ("R-M9A-OTHER", "M9 panel a other misses", DEV, "/m9/a/misses_other", "count"),
    ("R-M9B-AMBIGUOUS", "M9 panel b misses within ΔAICc 2", DEV, "/m9/b/misses_ambiguous", "count"),
    ("R-M9B-OTHER", "M9 panel b other misses", DEV, "/m9/b/misses_other", "count"),
    ("R-M9-SECONDS", "M9 median wall time per spectrum (s)", DEV, "/m9/a/median_seconds", "scalar", "{:.1f}"),
    # AutoEIS comparison (E1).
    ("R-E1-ENGINE-ANSWERED", "E1 engine answered", EXTERNAL, "/e1/all/engine/answered", "fraction"),
    ("R-E1-ENGINE-EXACT", "E1 engine exact topology", EXTERNAL, "/e1/all/engine/exact", "fraction"),
    ("R-E1-ENGINE-CLASS", "E1 engine time-constant class", EXTERNAL, "/e1/all/engine/class", "fraction"),
    ("R-E1-AUTOEIS-ANSWERED", "E1 AutoEIS answered", EXTERNAL, "/e1/all/autoeis/answered", "fraction"),
    ("R-E1-AUTOEIS-EXACT", "E1 AutoEIS exact topology", EXTERNAL, "/e1/all/autoeis/exact", "fraction"),
    ("R-E1-AUTOEIS-CLASS", "E1 AutoEIS time-constant class", EXTERNAL, "/e1/all/autoeis/class", "fraction"),
    ("R-E1-AUTOEIS-SECONDS", "E1 AutoEIS median wall time per spectrum (s)", EXTERNAL, "/e1/autoeis_median_seconds", "scalar", "{:.0f}"),
    # Measured spectra.
    ("R-M3-COVERAGE", "M3 coverage", DEV, "/fastsuite/M3/coverage", "rate"),
    ("R-U3-COVERAGE", "U3 coverage", DEV, "/fastsuite/U3/coverage", "rate"),
    ("R-M3-RESOLVED", "M3 selection states", DEV, "/fastsuite/M3/resolved", "fraction"),
    ("R-U3-RESOLVED", "U3 selection states", DEV, "/fastsuite/U3/resolved", "fraction"),
    ("R-M3-RMSE", "M3 median held-out relative RMSE", DEV, "/fastsuite/M3/median_test_relative_rmse", "scalar", "{:.2e}"),
    ("R-U3-RMSE", "U3 median held-out relative RMSE", DEV, "/fastsuite/U3/median_test_relative_rmse", "scalar", "{:.2e}"),
    ("R-ST3-STABLE", "ST3 spectra stable across six seeds", DEV, "/fastsuite/ST3/stable", "rate"),
    ("R-BANK-MUSTAFA", "mustafa-lfp selection states", DEV, "/measured_banks/mustafa-lfp", "fraction"),
    ("R-BANK-GALEOTTI", "galeotti-lipo selection states", DEV, "/measured_banks/galeotti-lipo", "fraction"),
    ("R-BANK-LEONARDI", "leonardi-18650q selection states", DEV, "/measured_banks/leonardi-18650q", "fraction"),
    ("R-BANK-NREL", "nrel-capacity-eis selection states", DEV, "/measured_banks/nrel-capacity-eis", "fraction"),
    # Public dummy cells and physical synthetics (PH).
    ("R-PH-CLASS", "PH top-1 class match", DEV, "/fastsuite/PH/top1_class", "rate"),
    ("R-PH-TOP5", "PH constructed topology among the five best", DEV, "/fastsuite/PH/top5", "fraction"),
    ("R-PH-FALSE-CLASS", "PH selection states naming a wrong class", DEV, "/fastsuite/PH/false_certainty_class", "fraction"),
    ("R-PH-NOISEFREE", "PH noise-free flags", DEV, "/fastsuite/PH/noise_free", "fraction"),
    # Laboratory dummy cells (test 7).
    ("R-T7-Q1", "Test 7 Q1 top-1 class match, gated networks", PROSPECTIVE, "/test7/gates/Q1_top1_class", "rate"),
    ("R-T7-Q2", "Test 7 Q2 class among the five best, gated networks", PROSPECTIVE, "/test7/gates/Q2_top5_class", "rate"),
    ("R-T7-Q3", "Test 7 Q3 false certainty, every network", PROSPECTIVE, "/test7/gates/Q3_false_certainty", "fraction"),
    ("R-T7-Q4", "Test 7 Q4 noise-free flag, every network", PROSPECTIVE, "/test7/gates/Q4_noise_free", "fraction"),
    ("R-T7-CANONICAL", "Test 7 canonical top-1, gated networks", PROSPECTIVE, "/test7/top1_canonical_gated", "fraction"),
    ("R-T7-R-WITHIN", "Test 7 resistors within 2 % of the measured value", PROSPECTIVE, "/test7/resistors_within_2_percent", "fraction"),
    ("R-T7-C-WITHIN", "Test 7 capacitors within 5 % of the measured value", PROSPECTIVE, "/test7/capacitors_within_5_percent", "fraction"),
    # Reserved partition (E3).
    ("R-RES-COVERAGE", "Reserved measured coverage", PROSPECTIVE, "/reserved/measured/reserved/R1_coverage", "rate"),
    ("R-RES-COVERAGE-CONTROL", "Development-control measured coverage", DEV, "/reserved/measured/control/R1_coverage", "rate"),
    ("R-RES-COVERAGE-SHIFT", "Reserved minus control coverage (measured)", PROSPECTIVE, "/reserved/measured/shift/R1_coverage", "shift"),
    ("R-RES-STATES", "Reserved measured selection states", PROSPECTIVE, "/reserved/measured/reserved/R2_selection_state", "rate"),
    ("R-RES-STATES-CONTROL", "Development-control measured selection states", DEV, "/reserved/measured/control/R2_selection_state", "rate"),
    ("R-RES-STATES-SHIFT", "Reserved minus control selection states (measured)", PROSPECTIVE, "/reserved/measured/shift/R2_selection_state", "shift"),
    ("R-RES-KK", "Reserved measured Lin-KK failures", PROSPECTIVE, "/reserved/measured/reserved/R3_kk_fail", "rate"),
    ("R-RES-KK-CONTROL", "Development-control measured Lin-KK failures", DEV, "/reserved/measured/control/R3_kk_fail", "rate"),
    ("R-RES-KK-SHIFT", "Reserved minus control Lin-KK failures (measured)", PROSPECTIVE, "/reserved/measured/shift/R3_kk_fail", "shift"),
    ("R-RES-INVALID-SHIFT", "Reserved minus control DataInvalid (measured)", PROSPECTIVE, "/reserved/measured/shift/R3_data_invalid", "shift"),
    ("R-RES-N", "Reserved spectra", PROSPECTIVE, "/reserved/all_reserved_n", "count"),
]
# Full-corpus pass, when its summary has been collected.
CORPUS_SPEC: list[tuple] = [
    ("R-CORPUS-N", "Full-corpus spectra analysed", DESCRIPTIVE, "/corpus/n", "count"),
    ("R-CORPUS-COVERAGE", "Full-corpus coverage, measured spectra", DESCRIPTIVE, "/corpus/measured/coverage", "rate"),
    ("R-CORPUS-STATES", "Full-corpus selection states, measured spectra", DESCRIPTIVE, "/corpus/measured/states", "rate"),
    ("R-CORPUS-KK", "Full-corpus Lin-KK failures, measured spectra", DESCRIPTIVE, "/corpus/measured/kk_fail", "rate"),
]

# Measured-data policy (reference-standard calibration, declared 12 % accuracy,
# accuracy parsimony over all certified candidates): retrospective on the same
# dummy-cell spectra, so every entry is exploratory.
EXPLORATORY = "exploratory"
CALIBRATED_ENGINE = "3d996a2"
CALIBRATED_SOURCES = {
    "t7_aicc": "paper/evidence/test-7-calibrated/score-floor-0.12.json",
    "final": "paper/evidence/final-engine-tests/summary.json",
    "t7_acc06": "paper/evidence/final-engine-tests/test7-accuracy-0.06.json",
}
CALIBRATED_SPEC: list[tuple] = [
    ("R-T7C-AICC-CLASS", "Test 7 calibrated, AICc selection, class match", EXPLORATORY, "/t7_aicc/class", "fraction"),
    ("R-T7C-CLASS", "Test 7 calibrated, accuracy parsimony, class match", EXPLORATORY, "/final/t7/class", "fraction"),
    ("R-T7C-CANONICAL", "Test 7 calibrated, accuracy parsimony, canonical topology", EXPLORATORY, "/final/t7/canonical", "fraction"),
    ("R-T7C-TOP5", "Test 7 calibrated, accuracy parsimony, class among the five best", EXPLORATORY, "/final/t7/top5", "fraction"),
    ("R-T7C-FALSE", "Test 7 calibrated, selection states on a wrong class", EXPLORATORY, "/final/t7/false_certainty", "fraction"),
    ("R-T7C-NOISEFREE", "Test 7 calibrated, noise-free flags", EXPLORATORY, "/final/t7/noise_free", "fraction"),
    ("R-T7C-ACC06-CLASS", "Test 7 calibrated at a declared 6 % accuracy, class match", EXPLORATORY, "/t7_acc06/class", "fraction"),
    ("R-D12-CLASS", "Public dummy cells D1+D2 at 12 %, class match", EXPLORATORY, "/final/t5/class", "fraction"),
    ("R-D12-TOP5", "Public dummy cells D1+D2 at 12 %, class among the five best", EXPLORATORY, "/final/t5/top5", "fraction"),
    ("R-D12-FALSE", "Public dummy cells D1+D2 at 12 %, selection states on a wrong class", EXPLORATORY, "/final/t5/false_certainty", "fraction"),
    ("R-L-CLASS", "Laboratory networks L1–L3 at 12 %, class match", EXPLORATORY, "/final/t6/class", "fraction"),
    ("R-L-TOP5", "Laboratory networks L1–L3 at 12 %, class among the five best", EXPLORATORY, "/final/t6/top5", "fraction"),
    ("R-L-FALSE", "Laboratory networks L1–L6 at 12 %, selection states on a wrong class", EXPLORATORY, "/final/t6_all/false_certainty", "fraction"),
]


def calibrated_document() -> dict:
    """Numerator/denominator pairs of the measured-data policy evidence."""
    def pair(k, n):
        return {"numerator": int(k), "denominator": int(n)}

    def counts(block):
        n = block["n"]
        return {"class": pair(block["top1_class"], n), "canonical": pair(block["top1_canonical"], n),
                "top5": pair(block["top5_class"], n), "false_certainty": pair(block["false_certainty"], n),
                "noise_free": pair(block["noise_free"], n)}

    load = {key: json.loads((ROOT / path).read_text(encoding="utf-8")) for key, path in CALIBRATED_SOURCES.items()}
    final = load["final"]
    return {
        "t7_aicc": {"class": pair(load["t7_aicc"]["total"]["class_match"], load["t7_aicc"]["total"]["n"])},
        "t7_acc06": {"class": pair(load["t7_acc06"]["total"]["class_match"], load["t7_acc06"]["total"]["n"])},
        "final": {"t7": counts(final["test7"]["all"]), "t5": counts(final["test5"]["all"]),
                  "t6": counts(final["test6"]["gated"]), "t6_all": counts(final["test6"]["all"])},
    }


def resolve(document, pointer: str):
    node = document
    for token in pointer.strip("/").split("/"):
        node = node[token]
    return node


def grouped(value: int) -> str:
    return f"{value:,}".replace(",", " ") if value >= 10000 else str(value)


def wilson(k: int, n: int) -> dict:
    p = k / n
    centre = (p + Z95 ** 2 / (2 * n)) / (1 + Z95 ** 2 / n)
    half = Z95 * math.sqrt(p * (1 - p) / n + Z95 ** 2 / (4 * n * n)) / (1 + Z95 ** 2 / n)
    return {"low": max(0.0, centre - half), "high": min(1.0, centre + half)}


def entry(identifier, label, scope, pointer, kind, fmt=None, document=None) -> dict:
    node = resolve(document, pointer)
    out = {"id": identifier, "label": label, "kind": kind, "scope": scope, "status": "certified", "notes": ""}
    if kind in ("rate", "fraction"):
        k, n = node["numerator"], node["denominator"]
        fraction = f"{grouped(k)}/{grouped(n)}"
        out.update(value=k / n, numerator=k, denominator=n, rate=k / n, unit="fraction")
        if kind == "rate":
            ci = wilson(k, n)
            display = f"{100 * k / n:.1f} % ({fraction})"
            out.update(ci95=ci, display=display,
                       display_ci=f"{display}; 95 % CI {100 * ci['low']:.1f}–{100 * ci['high']:.1f}")
        else:
            out.update(display=fraction)
    elif kind == "count":
        out.update(value=int(node), unit="count", display=grouped(int(node)))
    elif kind == "scalar":
        out.update(value=float(node), unit="", display=fmt.format(float(node)))
    elif kind == "shift":
        d, (lo, hi) = node["difference"], node["ci95"]
        sign = lambda x: f"{100 * x:+.1f}".replace("-", "−")  # noqa: E731
        out.update(value=d, ci95={"low": lo, "high": hi}, unit="fraction",
                   display=f"{sign(d)} pp", display_ci=f"{sign(d)} pp (95 % CI {sign(lo)} to {sign(hi)})")
    out["source"] = {"files": [SUMMARY], "json_pointers": [pointer], "script": "scripts/paper/registry_build.py",
                     "engine_commit": ENGINE_COMMIT, "generated_at": GENERATED_AT}
    return out


USED_IN = ("paper/MANUSCRIPT.md", "paper/SUPPLEMENT.md")


def used_in(identifier: str) -> list[str]:
    found = []
    for relative in USED_IN:
        path = ROOT / relative
        if path.exists() and "{{" + identifier in path.read_text(encoding="utf-8"):
            found.append(relative)
    return found


def build() -> dict:
    document = json.loads((ROOT / SUMMARY).read_text(encoding="utf-8"))
    spec = SPEC + (CORPUS_SPEC if "corpus" in document else [])
    entries = []
    for item in spec:
        record = entry(*item, document=document)
        record["used_in"] = used_in(record["id"])
        entries.append(record)
    calibrated = calibrated_document()
    for item in CALIBRATED_SPEC:
        record = entry(*item, document=calibrated)
        source = CALIBRATED_SOURCES[item[3].strip("/").split("/")[0]]
        record["source"].update(files=[source], engine_commit=CALIBRATED_ENGINE)
        record["used_in"] = used_in(record["id"])
        entries.append(record)
    lock = ROOT / "Cargo.lock"
    return {
        "schema_version": "2.0",
        "release": f"frozen engine {ENGINE_COMMIT}",
        "note": "Every value is computed from the frozen-engine evidence; do not edit by hand.",
        "entries": entries,
        "generated_from": {"engine_commit": ENGINE_COMMIT, "environment_lock": "Cargo.lock",
                           "environment_lock_sha256": hashlib.sha256(lock.read_bytes()).hexdigest(),
                           "generated_at": GENERATED_AT, "generator": "scripts/paper/registry_build.py"},
    }


def final_numbers(payload: dict) -> str:
    lines = ["# Final numbers", "",
             f"Index of `paper/results_registry.json` (frozen engine `{ENGINE_COMMIT}`); generated by "
             "`scripts/paper/registry_build.py`.", "",
             "| id | label | value | scope |", "| --- | --- | --- | --- |"]
    for record in payload["entries"]:
        lines.append(f"| {record['id']} | {record['label']} | {record.get('display_ci', record['display'])} | {record['scope']} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true")
    mode.add_argument("--check", action="store_true")
    args = parser.parse_args()
    payload = build()
    text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    index = final_numbers(payload)
    if args.check:
        current = REGISTRY.read_text(encoding="utf-8") if REGISTRY.exists() else ""
        if text != current or index != FINAL_NUMBERS.read_text(encoding="utf-8"):
            print("stale registry: run scripts/paper/registry_build.py --write", file=sys.stderr)
            return 1
        print(f"registry current ({len(payload['entries'])} entries)")
        return 0
    REGISTRY.write_text(text, encoding="utf-8")
    FINAL_NUMBERS.write_text(index, encoding="utf-8")
    print(f"wrote {len(payload['entries'])} entries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
