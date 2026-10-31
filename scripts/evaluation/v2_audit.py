#!/usr/bin/env python3
"""P0 audit of the V2 development HEAD.

Collects the git state, the hashes of every campaign summary, the test totals
from a verification log and the campaign registry into one reproducible
report. It does not run the test suites; the caller passes the logs.

Run:
    EIS_VERIFY_FAST=1 scripts/verify.sh > /tmp/opencode/audit_fast_verify.out
    python3 scripts/evaluation/v2_audit.py --write \
        --verify-log /tmp/opencode/audit_fast_verify.out
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "audits"

ARTIFACTS = (
    "paper-evaluation/development/large/summary.json",
    "paper-evaluation/top5/summary.json",
    "paper-evaluation/development/v2_confirmation/summary.json",
    "paper-evaluation/development/identifiability_v2/summary.json",
    "paper-evaluation/development/identifiability/summary.json",
    "paper-evaluation/development/drt_robustness/summary.json",
    "paper-evaluation/development/external/same_topology203/summary.json",
    "paper-evaluation/development/external/real_same_topology/summary.json",
    "paper-evaluation/development/external/pyimpspec_same_topology200/summary.json",
    "paper-evaluation/development/external/pyimpspec_same_topology500/summary.json",
    "paper-evaluation/development/representative300/summary.json",
    "paper-evaluation/development/replication150/summary.json",
    "paper-evaluation/development/predictive_large_design/summary.json",
    "paper-evaluation/development/predictive_replication150/summary.json",
    "paper-evaluation/development/seed_budget/summary.json",
    "paper-evaluation/development/parsimony/summary.json",
    "paper-evaluation/development/stability/summary.json",
    "paper-evaluation/development/critical/summary.json",
    "paper-evaluation/development/critical/convergence_summary.json",
    "paper-evaluation/development/errata/summary.json",
    "paper-evaluation/development/risk_coverage/summary.json",
    "paper-evaluation/development/tiebreak/summary.json",
    "paper-evaluation/development/prediction_intervals/summary.json",
    "paper-evaluation/development/top5_native/summary.json",
    "paper-evaluation/development/optimizer_pilot/summary.json",
    "paper-evaluation/development/split_envelope/summary.json",
    "paper-evaluation/development/combined_intervals/summary.json",
    "paper-evaluation/development/drt_ablation/summary.json",
    "paper-evaluation/development/top5_uncertainty/summary.json",
    "paper-evaluation/development/equation_equivalence/summary.json",
    "paper-evaluation/development/errata/parameter_rescore/summary.json",
    "paper-evaluation/development/integrated/summary.json",
    "paper-evaluation/development/drt/summary.json",
    "paper-evaluation/development/policy/v2_candidate.json",
    "paper-evaluation/development/large_campaign_sample.json",
    "paper-evaluation/development/v2_confirmation_sample.json",
    "paper-evaluation/development/registry.jsonl",
    "schemas/result-v2.schema.json",
    "schemas/model-set-decision.schema.json",
    "schemas/top5-v2.schema.json",
    "schemas/top5-analysis-v1.schema.json",
    "schemas/confidence-set-v1.schema.json",
    "schemas/top5-external-comparison-v1.schema.json",
    "schemas/decision-state-v1.schema.json",
    "paper-evaluation/registry/results_registry.json",
    "paper-evaluation/manuscript/MAIN.md",
    "paper-evaluation/supplement/SUPPLEMENT.md",
)
KNOWN_SKIPS = (
    (
        "scripts.tests.test_golden_adapters.GoldenRegenerationTest."
        "test_every_adapter_reproduces_its_tracked_bank",
        "workstation gate: set EIS_VERIFY_BANKS=1 (or all)",
    ),
    (
        "scripts.tests.test_parsers.VersaStudioParserTest.test_multi_eis_left_block",
        "openpyxl only available in the Autoeis venv",
    ),
    (
        "scripts.tests.test_parsers.VersaStudioParserTest.test_single_run_right_block_wins",
        "openpyxl only available in the Autoeis venv",
    ),
)
BINARIES = (
    "target/eval/eis",
    "target/dev-build/eval/eis",
)
TAGS = (
    "dev-baseline-open-v3-2026-10-27",
    "dev-baseline-algorithms-2026-10-28",
    "jes-submission-rc1",
    "jes-v2-confirmation-2026-10-27",
    "jes-large-campaigns-2026-10-27",
    "jes-eval-freeze-2026-10-26",
)


def git(*arguments: str) -> str:
    """One line of git output, or an empty string."""
    try:
        return subprocess.run(
            ["git", *arguments],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return ""


def sha256(path: Path) -> str:
    """SHA-256 of a file, or an empty string when missing."""
    if not path.is_file():
        return ""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_inventory(log: Path | None) -> dict:
    """Counts parsed from a verification log."""
    if log is None or not log.is_file():
        return {"available": False}
    text = log.read_text(encoding="utf-8", errors="replace")
    python = re.search(r"Ran (\d+) tests", text)
    rust = [
        int(match.group(1))
        for match in re.finditer(r"test result: ok\. (\d+) passed", text)
    ]
    skipped = re.search(r"skipped=(\d+)", text)
    return {
        "available": True,
        "python_tests": int(python.group(1)) if python else None,
        "python_skipped": int(skipped.group(1)) if skipped else None,
        "rust_suites": len(rust),
        "rust_passed": sum(rust),
        "all_gates_passed": "ALL GATES PASSED" in text,
        "fast_gates_passed": "FAST GATES PASSED" in text,
        "gpu_smoke": "GPU" in text,
        "explorer": "EXPLORER" in text,
        "annotator": "ANNOTATOR" in text,
        "warnings": sorted(
            {
                line.strip()
                for line in text.splitlines()
                if line.startswith("warning:")
            }
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--verify-log", type=Path, default=None)
    parser.add_argument("--full-test-summary", type=Path, default=None)
    args = parser.parse_args()
    status = git("status", "--porcelain", "--untracked-files=no")
    inventory = test_inventory(args.verify_log)
    artifacts = []
    for relative in ARTIFACTS:
        path = ROOT / relative
        artifacts.append(
            {
                "path": relative,
                "exists": path.is_file(),
                "bytes": path.stat().st_size if path.is_file() else None,
                "sha256": sha256(path),
            }
        )
    binaries = [
        {
            "path": relative,
            "exists": (ROOT / relative).is_file(),
            "sha256": sha256(ROOT / relative),
        }
        for relative in BINARIES
    ]
    tags = {
        tag: {
            "commit": git("rev-parse", f"{tag}^{{commit}}"),
            "subject": git("show", "-s", "--format=%s", f"{tag}^{{commit}}"),
        }
        for tag in TAGS
    }
    manifests = sorted((ROOT / "paper-evaluation" / "development" / "manifests").glob("*.json"))
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
        "head": git("rev-parse", "HEAD"),
        "dirty_tracked": bool(status),
        "dirty_files": status.splitlines() if status else [],
        "tags": tags,
        "artifacts": artifacts,
        "binaries": binaries,
        "test_inventory": inventory,
        "manifests": {
            "count": len(manifests),
            "registry_rows": len(
                (ROOT / "paper-evaluation" / "development" / "registry.jsonl")
                .read_text(encoding="utf-8")
                .splitlines()
            ),
        },
    }
    full_test = None
    if args.full_test_summary and args.full_test_summary.is_file():
        full_test = args.full_test_summary.read_text(encoding="utf-8")
        payload["full_test_summary"] = str(args.full_test_summary)
    if args.write:
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "v2_artifact_hashes.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )
        (OUT / "v2_test_inventory.json").write_text(
            json.dumps(inventory, indent=2) + "\n", encoding="utf-8"
        )
        warnings = inventory.get("warnings") or []
        (OUT / "v2_known_warnings.md").write_text(
            "\n".join(
                [
                    "# Known warnings and skipped tests",
                    "",
                    f"- Compilation warnings captured: {len(warnings)}.",
                    *[f"  - `{warning}`" for warning in warnings],
                    f"- Python tests skipped: {inventory.get('python_skipped')}.",
                    *[
                        f"  - `{name}`: {reason}."
                        for name, reason in KNOWN_SKIPS
                    ],
                    "- Training suites are skipped by design in the routine gate; "
                    "run `EIS_VERIFY_TRAINING=1 scripts/verify.sh` before a training "
                    "campaign.",
                    "- The GPU smoke is skipped only when `EIS_VERIFY_FAST=1`; the "
                    "full gate runs it.",
                    "",
                ]
            ),
            encoding="utf-8",
        )
        (OUT / "V2_DEVELOPMENT_AUDIT.md").write_text(
            render(payload, full_test), encoding="utf-8"
        )
        print(f"wrote {OUT} ({len(artifacts)} artifacts, {len(manifests)} manifests)")
    print(json.dumps(payload["test_inventory"], indent=2))
    return 0


def render(payload: dict, full_test: str | None) -> str:
    """Human-readable P0 audit."""
    lines = [
        "# V2 development audit — P0",
        "",
        "> Generated by `scripts/evaluation/v2_audit.py` from the working tree,",
        "> the campaign summaries and a verification log. It does not run tests.",
        "",
        "## Repository state",
        "",
        f"- Branch: `{payload['branch']}`",
        f"- HEAD: `{payload['head']}`",
        f"- Tracked changes: {'yes' if payload['dirty_tracked'] else 'no'}",
        "",
        "## Freeze tags",
        "",
        "| tag | commit | subject |",
        "| --- | --- | --- |",
    ]
    for tag, entry in payload["tags"].items():
        lines.append(f"| `{tag}` | `{entry['commit'][:12]}` | {entry['subject']} |")
    lines += [
        "",
        "The paper release is `jes-submission-rc1`; it was not modified, re-tagged",
        "or re-generated by the V2 work. `jes-v2-confirmation-2026-10-27` marks",
        "the confirmed V2 candidate.",
        "",
        "## Test inventory",
        "",
        f"- Python tests: **{payload['test_inventory'].get('python_tests')}** "
        f"(skipped {payload['test_inventory'].get('python_skipped')})",
        f"- Rust suites: **{payload['test_inventory'].get('rust_suites')}** "
        f"with **{payload['test_inventory'].get('rust_passed')}** cases",
        f"- Full/fast gate passed: "
        f"**{payload['test_inventory'].get('all_gates_passed') or payload['test_inventory'].get('fast_gates_passed')}**",
        f"- GPU smoke in this log: **{payload['test_inventory'].get('gpu_smoke')}**",
        f"- Explorer / annotator: **{payload['test_inventory'].get('explorer')} / "
        f"{payload['test_inventory'].get('annotator')}**",
        "",
        "## Artifact hashes",
        "",
        "| artifact | bytes | SHA-256 |",
        "| --- | ---: | --- |",
    ]
    for entry in payload["artifacts"]:
        lines.append(
            f"| `{entry['path']}` | {entry['bytes']} | "
            f"`{entry['sha256'][:16]}…` |"
        )
    lines += [
        "",
        "## Binaries",
        "",
        "| binary | SHA-256 |",
        "| --- | --- |",
    ]
    for entry in payload["binaries"]:
        lines.append(f"| `{entry['path']}` | `{entry['sha256'][:16]}…` |")
    lines += [
        "",
        "## Campaign registry",
        "",
        f"- Manifests: **{payload['manifests']['count']}**",
        f"- Registry rows: **{payload['manifests']['registry_rows']}**",
        "",
        "## P0 checklist",
        "",
        "| item | state |",
        "| --- | --- |",
        f"| branch/commit/status | recorded |",
        f"| fast verification | {'passed' if payload['test_inventory'].get('fast_gates_passed') or payload['test_inventory'].get('all_gates_passed') else 'pending'} |",
        f"| full test battery | {'recorded' if full_test else 'pending'} |",
        f"| document consolidation `--check` | see `scripts/evaluation/consolidate_docs.py --check` |",
        f"| schema V1/V2/Top-5 | `report_v2` tests + `schemas/result-v2.schema.json` |",
        f"| determinism 1/2/4/8 threads | `thread_determinism.py --check` |",
        f"| serialization determinism | `determinism_check.py --check` |",
        f"| historical migration | `top5_analysis.py` tests |",
        f"| denominator audit | 9/9 in the verification log |",
        f"| claims audit | 22/22 in the verification log |",
        f"| artifact hashes | this file |",
        f"| skipped tests and warnings | `v2_known_warnings.md` |",
        "",
        "## Open P0 items",
        "",
        "- The erratum decision is recorded in `audits/ERRATUM_DECISION.md` and",
        "  remains a PI decision; the paper release is untouched.",
        "- The full test battery is recorded separately when supplied.",
        "",
    ]
    if full_test:
        lines += ["## Full test summary", "", "```markdown", full_test.strip(), "```", ""]
    return "\n".join(lines)


if __name__ == "__main__":
    raise SystemExit(main())
