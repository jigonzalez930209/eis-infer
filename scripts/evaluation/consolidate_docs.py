#!/usr/bin/env python3
"""Build one Markdown file with the complete workspace documentation.

Four scopes are supported:

``all`` (default)
    Every curated ``.md``/``.txt`` document in the workspace: the workspace
    rules, the master roadmap, ``docs/``, ``paper-evaluation/``, the
    benchmark overviews and ``models/README.md``.

``phase``
    Only the reference documents added or modified since the JES evaluation
    freeze tag ``jes-eval-freeze-2026-10-26``.

``literal``
    Every ``.md`` file that is not an engine artifact: no curated root list,
    no submission de-duplication and no graphify exclusion. This is the
    "all Markdown" compilation; per-spectrum ``final_report.md`` files under
    ``runs/``, ``results/`` and ``pipeline/`` remain excluded.

``authoritative``
    Only the documents named by ``docs/AUTHORITATIVE_DOCUMENTS.md`` plus the
    workspace rules, the release state and the current version records. This is
    the release/manuscript reading list, not the historical corpus.

Both scopes group the files by topic and write one entry per file:

1. an explicit anchor and the source path;
2. size, line count and SHA-256 digest;
3. the file content verbatim.

Engine run artifacts (``*/runs/*``, ``*/results/*``, ``*/smoke/*``),
downloaded datasets (``data/``), per-spectrum pipeline dumps, PDFs, CSV and
JSON data are not reference documents and are excluded. The per-spectrum
``final_report.md`` files remain in their run directories.

Run from the repository root:

    python3 scripts/evaluation/consolidate_docs.py
    python3 scripts/evaluation/consolidate_docs.py --scope phase
    python3 scripts/evaluation/consolidate_docs.py --check
"""

from __future__ import annotations

import argparse
import hashlib
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
DEFAULT_BASE = "jes-eval-freeze-2026-10-26"
DEFAULT_SCOPE = "all"
DEFAULT_OUTPUT = ROOT / "paper-evaluation" / "JES_EIS_PHASE_DOCS.md"

DOC_SUFFIXES = {".md", ".txt"}
PHASE_ROOTS = (
    "paper-evaluation",
    "docs/paper",
    "docs/preprint",
    "TEST_REPORT.md",
)
# The complete curated corpus. Raw datasets, generated graphs and per-spectrum
# pipeline output are excluded below.
ALL_ROOTS = (
    "AGENTS.md",
    "README.md",
    "TEST_REPORT.md",
    "FINAL_RELEASE_AUDIT.md",
    "REPRODUCTION_REPORT.md",
    "docs/",
    "paper-evaluation/",
    "benchmarks/",
    "models/README.md",
    "reviews/",
    "submission/",
    "audits/",
)
SUBMISSION_DUPLICATES = {
    "submission/manuscript.md",
    "submission/supplement.md",
    "submission/cover_letter.md",
    "submission/highlights.md",
    "submission/graphical_abstract.md",
    "submission/author_contributions.md",
    "submission/abstract.txt",
    "submission/conclusions.txt",
}
EXCLUDED_DOCUMENTS = {
    "paper-evaluation/JES_EIS_PHASE_DOCS.md",
    "paper-evaluation/ALL_MARKDOWN_DOCS.md",
    "audits/DOCUMENT_DUPLICATES.md",
}
EXCLUDED_PREFIXES = (
    "benchmarks/corpus-eval/",
    "docs/annotator/",
    "docs/archive/",
    "docs/web/",
    "graphify-out/",
)
# A path segment that marks engine output, a per-spectrum dump or a dataset.
ARTIFACT_MARKERS = (
    "/data/",
    "/node_modules/",
    "/pipeline/",
    "/pipeline-holdout/",
    "/results/",
    "/runs/",
    "/smoke/",
    "/target/",
)

# Topic order of the compilation. The first matching prefix wins. Documents
# that match no prefix are appended under "Other documents".
GROUPS = (
    (
        "Workspace rules and overview",
        ("AGENTS.md", "README.md"),
    ),
    ("Master roadmap", ("docs/roadmap_maestro_",)),
    (
        "Final release audit and reproduction",
        ("FINAL_RELEASE_AUDIT.md", "REPRODUCTION_REPORT.md"),
    ),
    (
        "Status, overview and verification",
        (
            "paper-evaluation/README.md",
            "paper-evaluation/ROADMAP_STATUS.md",
            "paper-evaluation/CHANGELOG.md",
            "paper-evaluation/SCIENTIFIC_CHANGELOG.md",
            "paper-evaluation/CONSISTENCY_AUDIT.md",
            "paper-evaluation/FINAL_NUMBERS.md",
            "paper-evaluation/RESPONSIBILITIES.md",
            "TEST_REPORT.md",
            "docs/ROADMAP_STATUS.md",
            "docs/preprint/README.md",
        ),
    ),
    ("Freeze, environment and change control", ("docs/paper/",)),
    ("Crate guides", ("docs/crates/",)),
    ("Preprint sources", ("docs/preprint/",)),
    ("Method, contracts and runbooks", ("docs/",)),
    ("Protocol and claim governance", ("paper-evaluation/protocol/",)),
    (
        "Core evaluation and certified references",
        ("paper-evaluation/reevaluation/",),
    ),
    ("Identifiability pilot", ("paper-evaluation/identifiability/",)),
    ("Statistics", ("paper-evaluation/statistics/",)),
    (
        "Manifests and normalized results",
        ("paper-evaluation/manifests/", "paper-evaluation/normalized_results/"),
    ),
    ("Tables", ("paper-evaluation/tables/",)),
    ("Robustness", ("paper-evaluation/robustness/",)),
    ("Internal baselines", ("paper-evaluation/internal_baselines/",)),
    ("External tools", ("paper-evaluation/external_tools/",)),
    ("Benchmarks and corpus", ("benchmarks/",)),
    ("Audits and errata", ("audits/",)),
    ("Human review package", ("reviews/",)),
    ("Editorial submission package", ("submission/",)),
    (
        "Reproduction, expert panel and figures",
        (
            "paper-evaluation/reproduction_capsule/",
            "paper-evaluation/expert_panel/",
            "paper-evaluation/figures/",
        ),
    ),
    (
        "Manuscript and supplement",
        ("paper-evaluation/manuscript/", "paper-evaluation/supplement/"),
    ),
)

# Read order inside a group. Unlisted documents follow alphabetically.
PREFERRED = (
    "AGENTS.md",
    "README.md",
    "TEST_REPORT.md",
    "FINAL_RELEASE_AUDIT.md",
    "REPRODUCTION_REPORT.md",
    "submission/checklist.md",
    "submission/reviewer_suggestions.md",
    "docs/ROADMAP_STATUS.md",
    "paper-evaluation/README.md",
    "paper-evaluation/ROADMAP_STATUS.md",
    "paper-evaluation/CHANGELOG.md",
    "paper-evaluation/SCIENTIFIC_CHANGELOG.md",
    "paper-evaluation/CONSISTENCY_AUDIT.md",
    "paper-evaluation/FINAL_NUMBERS.md",
    "paper-evaluation/RESPONSIBILITIES.md",
    "TEST_REPORT.md",
    "docs/preprint/README.md",
    "docs/paper/METHOD_FREEZE.md",
    "docs/paper/ENVIRONMENT.md",
    "docs/paper/CHANGE_CONTROL.md",
    "docs/paper/BUG_IMPACT_POLICY.md",
    "docs/paper/ENVIRONMENT_LOCK.md",
    "docs/crates/README.md",
    "docs/RUNBOOK.md",
    "docs/REAL_DATA_VALIDATION.md",
    "docs/EXTERNAL_VALIDATION.md",
    "docs/PRODUCTION_GATES.md",
    "docs/FIT_CERTIFICATION_V2.md",
    "docs/RESULT_CONTRACT_V2.md",
    "docs/STABILITY_AWARE_DECISION.md",
    "docs/RNG_POLICY.md",
    "docs/preprint/DRAFT.md",
    "docs/preprint/SUPPLEMENT.md",
    "docs/preprint/ABLATIONS.md",
    "docs/preprint/PAPER.md",
    "paper-evaluation/protocol/RESEARCH_QUESTIONS.md",
    "paper-evaluation/protocol/ENDPOINTS.md",
    "paper-evaluation/protocol/TERMINOLOGY_AND_CLAIMS.md",
    "paper-evaluation/protocol/DATA_SPLITS.md",
    "paper-evaluation/protocol/ERROR_MODEL.md",
    "paper-evaluation/manuscript/MAIN.md",
    "paper-evaluation/manuscript/HIGHLIGHTS.md",
    "paper-evaluation/manuscript/GRAPHICAL_ABSTRACT.md",
    "paper-evaluation/manuscript/AUTHOR_CONTRIBUTIONS.md",
    "paper-evaluation/manuscript/COVER_LETTER.md",
    "paper-evaluation/manuscript/SUBMISSION_CHECKLIST.md",
    "paper-evaluation/manuscript/SUBMISSION_PACKAGE.md",
    "paper-evaluation/manuscript/RESPONSES_TO_REVIEWERS.md",
    "paper-evaluation/supplement/SUPPLEMENT.md",
    "paper-evaluation/reevaluation/README.md",
    "paper-evaluation/reevaluation/certified_references.md",
    "paper-evaluation/robustness/README.md",
    "paper-evaluation/internal_baselines/README.md",
    "paper-evaluation/external_tools/README.md",
    "paper-evaluation/external_tools/AUTOEIS_ENV.md",
)


@dataclass(frozen=True)
class Document:
    """One source document and its content metadata."""

    path: Path
    relative: str
    text: str
    digest: str
    size: int
    lines: int


def run_git(*arguments: str) -> list[str]:
    """Run a git command and return its non-empty output lines."""
    result = subprocess.run(
        ("git", *arguments),
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
    )
    return [line for line in result.stdout.splitlines() if line.strip()]


def is_document_path(relative: str, excluded: set[str], scope: str) -> bool:
    """Return whether a repository path belongs to the requested corpus.

    ``scope`` is ``all`` for the complete curated corpus or ``phase`` for the
    documents changed since the evaluation freeze. Engine output, per-spectrum
    pipeline dumps and downloaded datasets never qualify.
    """
    if relative in excluded or relative in EXCLUDED_DOCUMENTS:
        return False
    if scope == "authoritative":
        scope_text = [
            "The release and manuscript reading list: the documents named by",
            "`docs/AUTHORITATIVE_DOCUMENTS.md`, the workspace rules and the",
            "current version records. Historical provenance is excluded.",
        ]
    elif scope == "literal":
        return (
            Path(relative).suffix.lower() == ".md"
            and not any(marker in f"/{relative}/" for marker in ARTIFACT_MARKERS)
        )
    if relative in SUBMISSION_DUPLICATES:
        return False
    if Path(relative).suffix.lower() not in DOC_SUFFIXES:
        return False
    if relative.startswith(EXCLUDED_PREFIXES):
        return False
    if any(marker in f"/{relative}/" for marker in ARTIFACT_MARKERS):
        return False
    roots = ALL_ROOTS if scope == "all" else PHASE_ROOTS
    if not relative.startswith(roots):
        return False
    if relative.startswith("benchmarks/"):
        # Only the benchmark overview and the top-level comparisons are prose;
        # every deeper file is a dataset or a per-spectrum pipeline dump.
        return relative in (
            "benchmarks/README.md",
            "benchmarks/expert-100/submissions/README.md",
        ) or (relative.count("/") == 2 and relative.endswith(".md"))
    return True


def authoritative_paths() -> list[str]:
    """Documents named by the authority map, plus the current release records."""
    root = ROOT / "docs" / "AUTHORITATIVE_DOCUMENTS.md"
    names: set[str] = set()
    if root.is_file():
        for match in re.finditer(r"`([^`]+)`", root.read_text(encoding="utf-8")):
            candidate = match.group(1).strip()
            if "/" in candidate and not candidate.startswith("http"):
                names.add(candidate)
    names |= {
        "AGENTS.md",
        "README.md",
        "TEST_REPORT.md",
        "docs/ROADMAP_STATUS.md",
        "docs/V3_2_VERSION_HISTORY.md",
        "docs/V3_2_CHANGE_CONTROL.md",
        "docs/V3_2_DECISION_RECORD.md",
        "audits/V3_2_RELEASE_AUDIT.md",
    }
    return sorted(
        name
        for name in names
        if (ROOT / name).is_file() and Path(name).suffix.lower() in DOC_SUFFIXES
    )


def collect_paths(base: str, excluded: set[str], scope: str) -> list[str]:
    """Collect the text documents of ``scope``.

    In ``all`` scope the corpus is every tracked or untracked curated file; in
    ``phase`` scope it is the files changed since ``base``. Deleted files are
    skipped because they have no current content. The working tree is read, so
    uncommitted edits are compiled as they are.
    """
    if scope == "authoritative":
        return [
            relative
            for relative in authoritative_paths()
            if relative not in excluded and relative not in EXCLUDED_DOCUMENTS
        ]
    if scope in ("all", "literal"):
        candidates = sorted(
            run_git("ls-files", "--cached", "--others", "--exclude-standard")
        )
    else:
        changed = run_git(
            "diff",
            "--name-only",
            "--diff-filter=ACMR",
            base,
            "--",
        )
        untracked = run_git("ls-files", "--others", "--exclude-standard")
        candidates = sorted({*changed, *untracked})
    return [
        relative
        for relative in candidates
        if is_document_path(relative, excluded, scope)
        and (ROOT / relative).is_file()
    ]


def load_document(relative: str) -> Document:
    """Read one document and compute its integrity metadata."""
    path = ROOT / relative
    raw = path.read_bytes()
    text = raw.decode("utf-8", errors="replace").replace("\r\n", "\n")
    return Document(
        path=path,
        relative=relative,
        text=text,
        digest=hashlib.sha256(raw).hexdigest(),
        size=len(raw),
        lines=text.count("\n") + (0 if text.endswith("\n") else 1),
    )


def group_documents(documents: list[Document]) -> list[tuple[str, list[Document]]]:
    """Assign documents to topic groups and order them for reading."""
    remaining = set(range(len(documents)))
    grouped: list[tuple[str, list[Document]]] = []
    for title, prefixes in GROUPS:
        selected = [
            index
            for index in remaining
            if documents[index].relative.startswith(prefixes)
        ]
        if not selected:
            continue
        selected.sort(key=lambda index: reading_key(documents[index]))
        grouped.append((title, [documents[index] for index in selected]))
        remaining.difference_update(selected)
    if remaining:
        leftovers = sorted(
            (documents[index] for index in remaining),
            key=lambda document: document.relative,
        )
        grouped.append(("Other documents", leftovers))
    return grouped


def reading_key(document: Document) -> tuple[int, str]:
    """Sort key that puts the important documents first in a group."""
    try:
        rank = PREFERRED.index(document.relative)
    except ValueError:
        rank = len(PREFERRED)
    return rank, document.relative


def slug(index: int) -> str:
    """Stable anchor for one entry."""
    return f"doc-{index:02d}"


def render(documents: list[Document], base: str, scope: str) -> str:
    """Render the complete consolidated Markdown file."""
    grouped = group_documents(documents)
    head = run_git("rev-parse", "HEAD")[0]
    branch = run_git("rev-parse", "--abbrev-ref", "HEAD")[0]
    total_bytes = sum(document.size for document in documents)
    metadata = [
        f"| repository | `{ROOT.name}` |",
        f"| branch | `{branch}` |",
        f"| HEAD | `{head}` |",
        f"| scope | `{scope}` |",
    ]
    if scope == "phase":
        base_commit = run_git("rev-parse", f"{base}^{{commit}}")[0]
        metadata.append(f"| phase baseline | `{base}` at `{base_commit}` |")
    metadata.extend(
        (
            f"| documents | {len(documents)} |",
            f"| total bytes | {total_bytes} |",
            "| generator | `python3 scripts/evaluation/consolidate_docs.py` |",
        )
    )
    if scope == "authoritative":
        scope_text = [
            "The release and manuscript reading list: the documents named by",
            "`docs/AUTHORITATIVE_DOCUMENTS.md`, the workspace rules and the",
            "current version records. Historical provenance is excluded.",
        ]
    elif scope == "literal":
        scope_text = [
            "This compilation covers every `.md` file that is not an engine",
            "artifact: no curated root list, no submission de-duplication and",
            "no graphify exclusion. Per-spectrum `final_report.md` files under",
            "`runs/`, `results/`, `pipeline/` and `pipeline-holdout/` remain in",
            "their directories and are not duplicated here.",
        ]
    elif scope == "all":
        scope_text = [
            "This compilation covers every curated `.md` and `.txt` document",
            "in the workspace: the workspace rules, the master and remaining",
            "roadmaps, `docs/`, `paper-evaluation/`, the final release audit,",
            "the review templates, the benchmark overviews and",
            "`models/README.md`. Downloaded datasets (`data/`), per-spectrum",
            "pipeline dumps, engine run artifacts (`*/runs/*`, `*/results/*`,",
            "`*/smoke/*`), PDFs, CSV and JSON data remain in their directories",
            "and are not duplicated here.",
        ]
    else:
        scope_text = [
            "This compilation covers the `.md` and `.txt` reference documents",
            "under `paper-evaluation/`, `docs/paper/` and `docs/preprint/`,",
            "plus `TEST_REPORT.md`, changed since the phase baseline. Engine",
            "run artifacts (`*/runs/*`, `*/results/*`, `*/smoke/*`), PDFs,",
            "CSV and JSON data remain in their directories and are not",
            "duplicated here.",
        ]
    scope_text.append(
        "The content of every entry is literal: internal headings, tables and"
    )
    scope_text.append("relative links keep their original form.")
    title = (
        "# EIS workspace — complete Markdown documentation"
        if scope == "literal"
        else "# JES EIS — consolidated workspace documentation"
    )
    lead = (
        "> One Markdown file with every non-artifact Markdown document."
        if scope == "literal"
        else "> One Markdown file with the curated documentation of the workspace."
    )
    lines: list[str] = [
        title,
        "",
        lead,
        "> Each entry starts with its source path and integrity metadata,",
        "> followed by the file content verbatim.",
        "",
        "| field | value |",
        "| --- | --- |",
        *metadata,
        "",
        "## Scope",
        "",
        *scope_text,
        "",
        "Regenerate with:",
        "",
        "```bash",
        "python3 scripts/evaluation/consolidate_docs.py",
        "python3 scripts/evaluation/consolidate_docs.py --scope phase",
        "python3 scripts/evaluation/consolidate_docs.py --scope literal \\",
        "  --out paper-evaluation/ALL_MARKDOWN_DOCS.md",
        "python3 scripts/evaluation/consolidate_docs.py --check",
        "```",
        "",
        "## Contents",
        "",
    ]
    number = 0
    index_rows: list[str] = []
    for title, group in grouped:
        index_rows.append(f"### {title}")
        index_rows.append("")
        for document in group:
            number += 1
            index_rows.append(
                f"- [{number:02d}. `{document.relative}`](#{slug(number)})"
            )
        index_rows.append("")
    lines.extend(index_rows)

    number = 0
    for title, group in grouped:
        lines.extend((f"## {title}", ""))
        for document in group:
            number += 1
            content = document.text.rstrip("\n")
            lines.extend(
                (
                    f'<a id="{slug(number)}"></a>',
                    f"### {number:02d}. `{document.relative}`",
                    "",
                    f"**Path:** `{document.relative}`  ",
                    f"**Size:** {document.size} bytes · "
                    f"**Lines:** {document.lines} · "
                    f"**SHA-256:** `{document.digest}`",
                    "",
                    content,
                    "",
                    "---",
                    "",
                )
            )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--scope",
        choices=("all", "phase", "literal", "authoritative"),
        default=DEFAULT_SCOPE,
        help="document corpus: complete workspace or phase changes (default: %(default)s)",
    )
    parser.add_argument(
        "--base",
        default=DEFAULT_BASE,
        help="phase baseline commit or tag (default: %(default)s)",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="output Markdown file (default: %(default)s)",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="verify that the output is current instead of writing it",
    )
    args = parser.parse_args()
    if args.scope == "phase":
        try:
            run_git("rev-parse", "--verify", args.base)
        except subprocess.CalledProcessError:
            print(f"unknown baseline: {args.base}", file=sys.stderr)
            return 2
    if args.scope == "authoritative" and args.out == DEFAULT_OUTPUT:
        output = ROOT / "paper-evaluation" / "AUTHORITATIVE_MARKDOWN_DOCS.md"
    else:
        output = args.out if args.out.is_absolute() else ROOT / args.out
    try:
        excluded = {output.resolve().relative_to(ROOT.resolve()).as_posix()}
    except ValueError:
        excluded = set()
    paths = collect_paths(args.base, excluded, args.scope)
    documents = [load_document(relative) for relative in paths]
    if not documents:
        print("no reference documents found", file=sys.stderr)
        return 1
    rendered = render(documents, args.base, args.scope)
    if args.check:
        if not output.is_file():
            print(f"missing consolidated file: {output}", file=sys.stderr)
            return 1
        current = output.read_text(encoding="utf-8")
        if current != rendered:
            print(f"stale consolidated file: {output}", file=sys.stderr)
            return 1
        print(f"current: {output} ({len(documents)} documents)")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(rendered, encoding="utf-8")
    print(f"wrote {output} ({len(documents)} documents, {len(rendered)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
