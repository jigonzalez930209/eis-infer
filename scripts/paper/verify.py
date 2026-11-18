#!/usr/bin/env python3
"""Release checks for the paper package.

Checks the registry tokens, the generated tables, the checksum record, the
expected paper files and the absence of project version labels.

Run:
    python3 scripts/paper/verify.py
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import registry_tokens  # noqa: E402

PAPER = ROOT / "paper"
REQUIRED = (
    "paper/MANUSCRIPT.md",
    "paper/MANUSCRIPT.pdf",
    "paper/SUPPLEMENT.md",
    "paper/SUPPLEMENT.pdf",
    "paper/FINAL_NUMBERS.md",
    "paper/results_registry.json",
    "paper/audits/RELEASE_AUDIT.md",
    "paper/audits/EQUATION_AUDIT.md",
    "paper/audits/CLAIM_MATRIX.md",
    "paper/submission/checklist.md",
    "reproduction/README.md",
)
VERSION = re.compile(r"\b" + chr(86) + r"[0-9](?:\.[0-9]+)?\b|" + chr(86) + r"3_[0-9]")


def run(command: list[str]) -> tuple[bool, str]:
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
    output = (result.stdout + result.stderr).strip().splitlines()
    return result.returncode == 0, (output[-1] if output else "")


def main() -> int:
    failures = []
    missing = [path for path in REQUIRED if not (ROOT / path).is_file()]
    if missing:
        failures.append(f"missing files: {missing}")

    text = (PAPER / "MANUSCRIPT.md").read_text(encoding="utf-8")
    unresolved = registry_tokens.unresolved(text, registry_tokens.load())
    if unresolved:
        failures.append(f"unresolved registry tokens: {unresolved[:5]}")

    ok, detail = run([sys.executable, "scripts/paper/tables.py", "--check"])
    print(f"tables: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("tables")

    ok, detail = run([sys.executable, "scripts/paper/references.py", "--check"])
    print(f"references: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("references")

    ok, detail = run([sys.executable, "scripts/paper/consistency.py"])
    print(f"consistency: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("consistency")

    ok, detail = run([sys.executable, "scripts/paper/schema_check.py"])
    print(f"schemas: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("schemas")

    ok, detail = run([sys.executable, "scripts/paper/seal_check.py"])
    print(f"seals: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("seals")

    ok, detail = run([sys.executable, "scripts/paper/checksums.py", "--check"])
    print(f"checksums: {'PASS' if ok else 'FAIL'} ({detail})")
    if not ok:
        failures.append("checksums")

    import re as _re

    abstract = _re.search(r"## Abstract\n(.*?)\n---", text, _re.S)
    if abstract:
        abstract_words = len(_re.findall(r"\S+", abstract.group(1)))
        abstract_numbers = _re.findall(r"\d+(?:\.\d+)?\s*%|\d+/\d+|\{\{R-[A-Z0-9-]+\}\}", abstract.group(1))
        # JES limit: 200 words, counted after the registry tokens are rendered.
        abstract_words = len(_re.findall(r"\S+", registry_tokens.render(abstract.group(1).split("**Keywords:**")[0], registry_tokens.load())))
        if abstract_words > 200:
            failures.append(f"abstract too long: {abstract_words} words (JES limit 200)")
        if len(abstract_numbers) > 5:
            failures.append(f"abstract has {len(abstract_numbers)} numeric results")
    body_tables = len(_re.findall(r"\*\*Table [1-9]\.", text))
    # JES submission: at most three tables in the manuscript.
    if body_tables > 3:
        failures.append(f"expected at most 3 body tables, found {body_tables}")

    tables = sorted((PAPER / "tables" / "final").glob("table*.md"))
    figures = sorted((PAPER / "figures" / "final").glob("fig*.svg"))
    if len(tables) != 12:
        failures.append(f"expected 12 tables, found {len(tables)}")
    if len(figures) != 10:
        failures.append(f"expected 10 figures (9 + the case study), found {len(figures)}")
    # JES figures: one TIFF (journal) and one PDF (build) per figure.
    jes = PAPER / "figures" / "jes"
    expected = [f"figure{n}" for n in ("1", "2", "3", "4", "S1", "S2", "S3", "S4")]
    missing_jes = [name for name in expected for suffix in (".tif", ".pdf") if not (jes / f"{name}{suffix}").is_file()]
    if missing_jes:
        failures.append(f"missing JES figure files: {missing_jes}")

    scanned = list(PAPER.glob("*.md")) + list((PAPER / "audits").glob("*.md"))
    scanned += list((PAPER / "tables" / "final").glob("*.md"))
    scanned += list((PAPER / "submission").glob("*.md"))
    scanned += list((ROOT / "docs").glob("*.md"))
    hits = []
    for path in scanned:
        for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if VERSION.search(line):
                hits.append(f"{path.relative_to(ROOT)}:{number}")
    if hits:
        failures.append(f"project version labels: {hits[:5]}")

    if failures:
        for failure in failures:
            print(f"FAIL: {failure}", file=sys.stderr)
        return 1
    print("PASS: registry tokens, tables, checksums, paper files and version labels")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
