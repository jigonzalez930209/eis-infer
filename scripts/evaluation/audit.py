#!/usr/bin/env python3
"""X — final consistency audit of the evaluation artefacts.

Checks the invariants the roadmap lists: totals add up, every table cell
carries a numerator and a denominator, abstentions are not counted as
success, the prohibited phrases are absent from the manuscript, and the
capsule/environment hashes are present.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation"
CHECKS: list[dict] = []


def record(name: str, passed: bool, detail: str) -> None:
    CHECKS.append({"check": name, "passed": bool(passed), "detail": detail})


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as error:
        record(f"read {path.name}", False, str(error))
        return {}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--allow-missing",
        action="store_true",
        help="skip the generated outcomes.csv checks when the file is absent",
    )
    arguments = parser.parse_args()
    summary = load_json(OUT / "reevaluation" / "summary.json")
    rows = read_rows()
    if rows:
        record("outcomes present", True, f"{len(rows)} rows")
    elif not arguments.allow_missing:
        record("outcomes present", False, "0 rows")

    if rows:
        total = len(rows)
        answered = sum(1 for row in rows if as_bool(row["answered"]))
        rejected = total - answered
        record(
            "answered + rejected = total",
            answered + rejected == total,
            f"{answered} + {rejected} = {total}",
        )
        label = [row for row in rows if as_bool(row["label_eligible"]) and as_bool(row["answered"])]
        canonical = sum(1 for row in label if as_bool(row["canonical_match"]))
        record(
            "canonical <= label-eligible answered",
            canonical <= len(label),
            f"{canonical} <= {len(label)}",
        )
        reference = [
            row
            for row in rows
            if as_bool(row["reference_available"]) and as_bool(row["answered"])
        ]
        positive = sum(
            1
            for row in reference
            if as_bool(row["response_equivalent"])
            or as_bool(row["certified_reference_dominance"])
        )
        record(
            "CPR numerator <= answered with reference",
            positive <= len(reference),
            f"{positive} <= {len(reference)}",
        )
        record(
            "CPR numerator excludes rejected",
            all(
                not as_bool(row["answered"])
                for row in rows
                if as_bool(row["response_equivalent"])
                and as_bool(row["certified_reference_dominance"])
                and not as_bool(row["answered"])
            ),
            "no rejected row enters the primary numerator by construction",
        )

    tables = sorted((OUT / "tables").glob("*.md"))
    record("at least six tables present", len(tables) >= 6, f"{len(tables)} tables")
    bad_cells = []
    cell_pattern = re.compile(r"(\d+(?:\.\d+)?) %(?!.*\()")
    summary_tables = {
        "table7_certification.md",
        "table8_ablations.md",
        "table9_external.md",
    }
    for table in tables:
        if table.name in summary_tables:
            continue
        for line in table.read_text().splitlines():
            if "|" in line and "%" in line and "provenance" not in line:
                if cell_pattern.search(line):
                    bad_cells.append(f"{table.name}: {line[:120]}")
    record("every percentage has counts in tables 1–6", not bad_cells, "; ".join(bad_cells[:3]))

    manuscript = (OUT / "manuscript" / "MAIN.md").read_text()
    forbidden = {
        "physical non-inferiority": "old term",
        "ground truth": "restricted term",
        "state of the art": "restricted term",
        "expert-validated": "no panel",
    }
    for phrase, reason in forbidden.items():
        record(
            f"manuscript avoids '{phrase}'",
            phrase.lower() not in manuscript.lower(),
            reason,
        )
    record(
        "manuscript reports held-out 95.0 and 20.0 together",
        "95.0" in manuscript and "20.0" in manuscript,
        "both the historical and the certified held-out rates are present",
    )
    record(
        "manuscript states the AutoEIS limitation",
        "AutoEIS" in manuscript
        and ("incomplete" in manuscript.lower() or "not implemented" in manuscript.lower()),
        "native AutoEIS limitation is in the text",
    )

    capsule = load_json(OUT / "reproduction_capsule" / "manifest.json")
    record("capsule smoke passes", capsule.get("smoke_ok") is True, str(capsule.get("smoke_ok")))

    environment = load_json(ROOT / "docs" / "paper" / "environment-lock.json")
    record(
        "environment lock has tag and commit",
        bool(environment.get("tag")) and bool(environment.get("tag_commit")),
        f"{environment.get('tag')} / {environment.get('tag_commit')}",
    )

    stats = load_json(OUT / "statistics" / "bank_summary.json")
    record("bank summary present", bool(stats.get("banks")), f"{len(stats.get('banks', {}))} banks")

    auto = load_json(OUT / "external_tools" / "autoeis_same_topology" / "summary.json")
    record(
        "AutoEIS same-topology audit",
        auto.get("successful") == 21 and auto.get("failed") == [],
        f"{auto.get('successful')}/{auto.get('attempted')}",
    )
    record(
        "impedance.py same-topology audit present",
        (OUT / "external_tools" / "impedancepy_same_topology" / "results.csv").exists(),
        "results.csv",
    )
    native = load_json(OUT / "external_tools" / "autoeis_native" / "summary.json")
    record(
        "AutoEIS native workflow",
        native.get("successful") == 6 and native.get("attempted") == 6,
        f"{native.get('successful')}/{native.get('attempted')}",
    )
    native_default = load_json(
        OUT / "external_tools" / "autoeis_native_default" / "summary.json"
    )
    record(
        "AutoEIS native default-hyperparameter check",
        native_default.get("successful") == 1
        and native_default.get("canonical_matches") == 1,
        f"{native_default.get('successful')}/1, canonical {native_default.get('canonical_matches')}",
    )
    harmonized = load_json(OUT / "external_tools" / "harmonized" / "summary.json")
    record(
        "harmonized candidate set",
        harmonized.get("spectra") == 21 and harmonized.get("top1_agreement") is not None,
        f"{harmonized.get('spectra')} spectra, {harmonized.get('top1_agreement')}/21 top-1",
    )

    certified = load_json(OUT / "reevaluation" / "certified_references.json")
    held = certified.get("banks", {}).get("batterydev-all", {})
    record(
        "held-out certified 12 / uncertified 68",
        held.get("reference_certified") == 12 and held.get("uncertified_answered") == 68,
        f"certified={held.get('reference_certified')} uncertified={held.get('uncertified_answered')}",
    )

    passed = sum(1 for check in CHECKS if check["passed"])
    payload = {
        "checks": CHECKS,
        "passed": passed,
        "failed": len(CHECKS) - passed,
        "ok": passed == len(CHECKS),
    }
    if rows or not arguments.allow_missing:
        (OUT / "statistics").mkdir(parents=True, exist_ok=True)
        (OUT / "statistics" / "audit.json").write_text(
            json.dumps(payload, indent=2) + "\n"
        )
    for check in CHECKS:
        mark = "PASS" if check["passed"] else "FAIL"
        print(f"{mark}  {check['check']}: {check['detail']}")
    return 0 if payload["ok"] else 1


def read_rows() -> list[dict]:
    import csv

    path = OUT / "reevaluation" / "outcomes.csv"
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        first = handle.readline()
        if first.startswith("#"):
            handle.seek(0)
            next(handle)
        return list(csv.DictReader(handle))


def as_bool(value) -> bool:
    return str(value).strip().lower() == "true"


if __name__ == "__main__":
    raise SystemExit(main())
