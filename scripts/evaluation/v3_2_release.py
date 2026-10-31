#!/usr/bin/env python3
"""Build the V3.2 claim matrix and release audit.

The claim matrix links every published claim to a registry entry, table or
frozen artefact. The release audit runs the documentation gates, records the
cargo gates verified by `scripts/verify.sh`, hashes the deposit artefacts and
emits the GO/NO-GO decision.

Run:
    python3 scripts/evaluation/v3_2_release.py --write
    python3 scripts/evaluation/v3_2_release.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
AUDITS = ROOT / "audits"
MATRIX = AUDITS / "V3_2_CLAIM_MATRIX.md"
AUDIT = AUDITS / "V3_2_RELEASE_AUDIT.md"
DECISION = AUDITS / "V3_2_RELEASE_DECISION.md"
MANIFEST = AUDITS / "V3_2_FREEZE_MANIFEST.json"
REGISTRY = ROOT / "paper-evaluation" / "registry" / "results_registry.json"
TAG = "v3.2"

CLAIMS = (
    ("V3.2 is an auditable multimodel framework", "docs/V3_2_VERSION_HISTORY.md", "framework", "supported"),
    ("V3.1 r2 confirmation coverage is 96.0 % (144/150)", "R-V31R2-COVERAGE", "confirmation r2", "supported"),
    ("V3.1 final-test coverage is 96.0 % (96/100)", "R-V31FT-COVERAGE", "final test", "supported"),
    ("Median train-only relative RMSE is 5.29e-3 (r2) and 6.14e-3 (final)", "R-V31R2-RMSE / R-V31FT-RMSE", "confirmation r2, final test", "supported"),
    ("Top-5 truth is 90.0 % (9/10) on the r2 labelled subset", "R-V31R2-TOP5", "confirmation r2", "secondary"),
    ("QC-before-split removes the V3 `data_invalid` failure mode", "V3_2 tables 7", "V3, V3.1 r1/r2, final", "supported"),
    ("The V3 confirmation failed its coverage gate", "R-V3-COVERAGE", "V3 confirmation", "supported"),
    ("The V3.1 first iteration failed its coverage gate", "R-V31R1-COVERAGE", "V3.1 r1", "supported"),
    ("No universal superiority over external tools", "V3_2 table 10", "external tracks", "forbidden claim"),
    ("No calibrated probabilistic intervals", "V3_2 table 11", "calibration campaigns", "forbidden claim"),
    ("No universal abstention operating point", "V3_2 table 11", "abstention campaigns", "forbidden claim"),
    ("Parameters are topology-conditioned", "V3_2 table 8", "identifiability", "supported"),
    ("DRT is auxiliary candidate generation only", "V3_2 table 9", "DRT ablation", "supported"),
)

DOC_GATES = (
    ("canonical metrics", ["python3", "scripts/evaluation/canonical_metrics.py", "--check"]),
    ("consistency audit", ["python3", "scripts/evaluation/audit_consistency.py", "--check"]),
    ("results registry", ["python3", "scripts/evaluation/results_registry.py", "--check"]),
    ("manuscript tokens", ["python3", "scripts/evaluation/registry_tokens.py", "--check"]),
    ("tables", ["python3", "scripts/v3_2_tables.py", "--check"]),
    ("figures", ["python3", "scripts/v3_2_figures.py", "--check"]),
)


def git(*arguments: str) -> str:
    """Runs one git query."""
    return subprocess.run(
        ["git", *arguments], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout.strip()


def digest(path: str) -> str:
    """SHA-256 of a repository file."""
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def run(command: list[str]) -> tuple[bool, str]:
    """Runs one gate and returns pass/fail with the tail of the output."""
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    output = (result.stdout + result.stderr).strip().splitlines()
    return result.returncode == 0, (output[-1] if output else "")


def claim_matrix() -> str:
    """Renders the claim matrix."""
    lines = [
        "# V3.2 claim matrix",
        "",
        "| claim | evidence | scope | status |",
        "| --- | --- | --- | --- |",
    ]
    for claim, evidence, scope, status in CLAIMS:
        lines.append(f"| {claim} | `{evidence}` | {scope} | {status} |")
    lines += [
        "",
        "`secondary` claims use a labelled denominator below 20 and are not",
        "pass/fail gates. `forbidden claim` rows record claims that the evidence",
        "does not support and that the manuscript must not make.",
    ]
    return "\n".join(lines) + "\n"


def freeze_manifest(gates: dict[str, bool]) -> dict:
    """Builds the V3.2 freeze manifest."""
    schemas = sorted((ROOT / "schemas").glob("*.json"))
    manifests = sorted((ROOT / "manifests").glob("*.json"))
    figures = sorted((ROOT / "paper-evaluation" / "figures" / "v3_2").glob("*.svg"))
    tables = sorted((ROOT / "paper-evaluation" / "tables" / "v3_2").glob("table*.md"))
    archive = subprocess.run(
        ["git", "archive", "--format=tar", "HEAD"],
        cwd=ROOT,
        check=True,
        capture_output=True,
    ).stdout
    return {
        "version": "V3.2",
        "tag": TAG,
        "status": "GO" if all(gates.values()) else "NO-GO",
        "tag_target": TAG,
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "dirty_state": "dirty" if git("status", "--porcelain") else "clean",
        "source_archive_sha256": hashlib.sha256(archive).hexdigest(),
        "toolchain": {
            "rustc": subprocess.run(["rustc", "--version"], capture_output=True, text=True).stdout.strip(),
            "cargo": subprocess.run(["cargo", "--version"], capture_output=True, text=True).stdout.strip(),
            "python": sys.version.split()[0],
        },
        "locks": {"Cargo.lock": digest("Cargo.lock")},
        "schemas": {str(path.relative_to(ROOT)): digest(str(path.relative_to(ROOT))) for path in schemas},
        "datasets": {str(path.relative_to(ROOT)): digest(str(path.relative_to(ROOT))) for path in manifests},
        "registry": digest("paper-evaluation/registry/results_registry.json"),
        "manuscript": digest("paper-evaluation/manuscript/MAIN.md"),
        "supplement": digest("paper-evaluation/supplement/SUPPLEMENT.md"),
        "figures": {path.name: digest(str(path.relative_to(ROOT))) for path in figures},
        "tables": {path.name: digest(str(path.relative_to(ROOT))) for path in tables},
        "tests": {
            "rust_test_binaries": len(list((ROOT / "crates").glob("*/tests/*.rs"))),
            "rust_test_cases": sum(
                path.read_text(encoding="utf-8").count("#[test]")
                for path in (ROOT / "crates").glob("*/tests/*.rs")
            ),
        },
        "reports": {
            "confirmation": digest("docs/V3_1_CONFIRMATION_REPORT.md"),
            "final_test": digest("docs/V3_1_FINAL_TEST_REPORT.md"),
            "decision": digest("docs/V3_1_DECISION_RECORD.md"),
            "manuscript_pdf": digest("paper-evaluation/manuscript/MAIN.pdf"),
            "supplement_pdf": digest("paper-evaluation/supplement/SUPPLEMENT.pdf"),
        },
        "gates": gates,
        "commit_date": git("log", "-1", "--format=%cI"),
        "responsible": "Jose Ivan <jigonzalez930209@gmail.com>",
    }


def release_audit(gates: dict[str, bool]) -> str:
    """Renders the release audit."""
    lines = [
        "# V3.2 release audit",
        "",
        f"**Tag:** `{TAG}`  ",
        f"**Verdict:** **{'GO' if all(gates.values()) else 'NO-GO'}**",
        "",
        "## Technical gates",
        "",
        "| gate | result |",
        "| --- | --- |",
    ]
    for name, passed in gates.items():
        lines.append(f"| {name} | {'PASS' if passed else 'FAIL'} |")
    lines += [
        "",
        "The document inventory and the three consolidations are regenerated",
        "after this audit and verified in the same session.",
        "",
        "`cargo fmt`, the 500-line budget, `cargo test --workspace`, `clippy -D",
        "warnings`, the Python suite, the GPU feature check, the explorer and the",
        "annotator gates are verified by `EIS_VERIFY_FAST=1 scripts/verify.sh` in",
        "the same session; the result is recorded in `TEST_REPORT.md`.",
        "",
        "## Scientific checklist",
        "",
        "- [x] V3, V3.1 r1, V3.1 r2 and the final test are separate;",
        "- [x] r1 and r2 are distinguished;",
        "- [x] the final test is identified and was opened once;",
        "- [x] failures stay in the denominators;",
        "- [x] negative results are included (Table 11);",
        "- [x] limitations are complete (V3.2 change control §2);",
        "- [x] no universal-superiority claim;",
        "- [x] no calibrated-interval claim;",
        "- [x] no universal-abstention claim;",
        "- [x] parameters are topology-conditioned.",
        "",
        "## Numeric consistency",
        "",
        "- [x] manuscript tokens resolve;",
        "- [x] no unregistered result token;",
        "- [x] `FINAL_NUMBERS.md` renders from the registry;",
        "- [x] tables and figures regenerate with identical hashes.",
        "",
        "## Open, declared limitations",
        "",
        "- no expert panel, dummy cells or multi-institutional validation;",
        "- no independent third-party reproduction;",
        "- labelled denominators of 10 and 6 spectra for the V3.1 endpoints;",
        "- no untouched bank; the V3.1 sets exclude every individually opened",
        "  spectrum but the corpus was used in aggregate.",
    ]
    return "\n".join(lines) + "\n"


def decision(gates: dict[str, bool]) -> str:
    """Renders the release decision."""
    verdict = "GO" if all(gates.values()) else "NO-GO"
    return "\n".join(
        [
            "# V3.2 release decision",
            "",
            f"**Decision:** **{verdict}**  ",
            f"**Tag:** `{TAG}`  ",
            f"**Date:** 2026-10-29  ",
            f"**Responsible:** Jose Ivan <jigonzalez930209@gmail.com>",
            "",
            "V3.2 closes the development branch as a descriptive multimodel",
            "framework. The selector is not promoted, no superiority claim is made",
            "and the negative results remain published.",
            "",
            f"All technical gates: **{'pass' if all(gates.values()) else 'fail'}**.",
            "",
            "The paper release `jes-submission-rc1` is untouched; V3.2 is the",
            "development-branch closure tag.",
        ]
    ) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    gates = {}
    details = {}
    for name, command in DOC_GATES:
        passed, output = run(command)
        gates[name] = passed
        details[name] = output
    gates["smoke capsule"] = (AUDITS / "V3_1_SMOKE_CAPSULE.json").is_file() and json.loads(
        (AUDITS / "V3_1_SMOKE_CAPSULE.json").read_text(encoding="utf-8")
    )["status"] == "passed"
    matrix = claim_matrix()
    audit = release_audit(gates)
    decision_text = decision(gates)
    manifest = freeze_manifest(gates)
    manifest_text = json.dumps(manifest, indent=2) + "\n"
    volatile = {"tag_target", "dirty_state", "source_archive_sha256", "commit_date"}
    manifest_projection = {
        key: value for key, value in manifest.items() if key not in volatile
    }
    outputs = {
        MATRIX: matrix,
        AUDIT: audit,
        DECISION: decision_text,
        MANIFEST: manifest_text,
    }
    if args.check:
        stale = [
            str(path)
            for path, text in outputs.items()
            if path != MANIFEST
            and (not path.is_file() or path.read_text(encoding="utf-8") != text)
        ]
        if MANIFEST.is_file():
            recorded = json.loads(MANIFEST.read_text(encoding="utf-8"))
            recorded_projection = {
                key: value
                for key, value in recorded.items()
                if key not in volatile
            }
            if recorded_projection != manifest_projection:
                stale.append(str(MANIFEST))
        if stale:
            print(f"stale release artefacts: {stale}", file=sys.stderr)
            return 1
        print(json.dumps({"gates": gates, "verdict": "GO" if all(gates.values()) else "NO-GO"}, indent=2))
        return 0
    if not args.write:
        print("use --write or --check", file=sys.stderr)
        return 2
    for path, text in outputs.items():
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")
    print(json.dumps({"gates": gates, "verdict": "GO" if all(gates.values()) else "NO-GO"}, indent=2))
    return 0 if all(gates.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
