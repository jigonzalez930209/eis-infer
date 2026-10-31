#!/usr/bin/env python3
"""V3.2 repository inventory, duplicates, references and stale claims.

Phase A of `docs/roadmap_cierre_v3_2_purga_repo_manuscrito_figuras_tablas_formulas.md`:
know what exists before deleting or rewriting anything.

Outputs:
    audits/V3_2_FILE_INVENTORY.csv
    audits/V3_2_DUPLICATE_REPORT.md
    audits/V3_2_REFERENCE_GRAPH.json
    audits/V3_2_STALE_CLAIMS.md

Run:
    python3 scripts/evaluation/v3_2_inventory.py --write
    python3 scripts/evaluation/v3_2_inventory.py --check
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from evaluation import consolidate_docs  # noqa: E402

AUDITS = ROOT / "audits"
INVENTORY = AUDITS / "V3_2_FILE_INVENTORY.csv"
DUPLICATES = AUDITS / "V3_2_DUPLICATE_REPORT.md"
GRAPH = AUDITS / "V3_2_REFERENCE_GRAPH.json"
STALE = AUDITS / "V3_2_STALE_CLAIMS.md"

TEXT_SUFFIXES = {".md", ".txt", ".json", ".csv", ".py", ".rs", ".sh", ".toml", ".yaml", ".yml"}
GENERATED = {
    "paper-evaluation/JES_EIS_PHASE_DOCS.md",
    "paper-evaluation/ALL_MARKDOWN_DOCS.md",
    "paper-evaluation/AUTHORITATIVE_MARKDOWN_DOCS.md",
    "audits/DOCUMENT_DUPLICATES.md",
    "audits/DOCUMENT_INVENTORY.csv",
    "audits/CANONICAL_METRICS.md",
    "audits/CANONICAL_METRICS.json",
    "audits/CURRENT_METRICS.csv",
    "paper-evaluation/v3.1/CHECKSUMS.json",
}
TEMPORARY_PATTERNS = (".tmp", ".bak", "~", ".DS_Store", "__pycache__", ".swp")
# The inventory reports scan the corpus; scanning themselves would make the
# output depend on its own previous version.
GENERATED_REPORTS = {
    "audits/V3_2_FILE_INVENTORY.csv",
    "audits/V3_2_DUPLICATE_REPORT.md",
    "audits/V3_2_STALE_CLAIMS.md",
    "audits/V3_2_REFERENCE_GRAPH.json",
}

STALE_PATTERNS = (
    ("historical-functional-96.6", r"96\.6\s*%"),
    ("historical-functional-95.0", r"95\.0\s*%"),
    ("b7-cpr-78.0", r"78\.0\s*%"),
    ("legacy-nonidentifiable-1400", r"1[.,]400\s*/\s*2[.,]928"),
    ("old-engine-commit", r"\b528d583\b|\bf451c10\b"),
    ("v3-code-head", r"\b010bb17\b|\bca7c88c\b"),
    ("status-contradiction", r"\bNO-GO\b"),
)
CONTEXT_WORDS = (
    "historical",
    "superseded",
    "erratum",
    "published",
    "record",
    "archived",
    "provenance",
    "r1",
    "v3 ",
    "v3.1",
    "negative",
    "not adopted",
    "rejected",
    "failed",
)


def git(*arguments: str) -> str:
    """Runs one git query."""
    return subprocess.run(
        ["git", *arguments], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout


def tracked() -> list[str]:
    """Every tracked path, sorted."""
    return sorted(line for line in git("ls-files").splitlines() if line)


def last_commits() -> dict[str, tuple[str, str]]:
    """Last commit hash and date for every tracked file, in one git pass."""
    out = git("log", "--format=@@%h|%cs", "--name-only")
    current = ("", "")
    table: dict[str, tuple[str, str]] = {}
    for line in out.splitlines():
        if line.startswith("@@"):
            commit, date = line[2:].split("|", 1)
            current = (commit, date)
        elif line and current[0] and line not in table:
            table[line] = current
    return table


def sha256(path: Path) -> str:
    """SHA-256 of one file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def authoritative_paths() -> set[str]:
    """Paths named by the authority map, plus the V3.2 records."""
    paths: set[str] = set()
    text = (ROOT / "docs" / "AUTHORITATIVE_DOCUMENTS.md").read_text(encoding="utf-8")
    for match in re.finditer(r"`([^`]+)`", text):
        candidate = match.group(1).strip()
        if "/" in candidate and not candidate.startswith("http"):
            paths.add(candidate)
    paths |= {
        "AGENTS.md",
        "README.md",
        "TEST_REPORT.md",
        "docs/ROADMAP_STATUS.md",
        "docs/V3_2_VERSION_HISTORY.md",
        "docs/V3_2_CHANGE_CONTROL.md",
        "docs/V3_2_DECISION_RECORD.md",
        "paper-evaluation/manuscript/MAIN.md",
        "paper-evaluation/supplement/SUPPLEMENT.md",
        "paper-evaluation/FINAL_NUMBERS.md",
        "paper-evaluation/registry/results_registry.json",
        "FINAL_RELEASE_AUDIT.md",
        "REPRODUCTION_REPORT.md",
        "audits/CURRENT_DEVELOPMENT_STATE.md",
        "audits/ERRATUM_DECISION.md",
        "audits/V3_QC_SPLIT_ERRATUM.md",
    }
    paths |= {
        "audits/V3_1_NO_LEAKAGE_AUDIT.md",
        "audits/V3_1_CONFIRMATION_AUTHORIZATION.md",
        "audits/V3_1_R2_AUTHORIZATION.md",
        "audits/V3_CONFIRMATION_FAILURE_REPORT.md",
    }
    return paths


def classify(path: str, text: str, duplicates: set[str], authority: set[str]) -> str:
    """Assigns one class from the roadmap §3 taxonomy."""
    name = Path(path).name
    if any(pattern in path for pattern in TEMPORARY_PATTERNS):
        return "TEMPORARY"
    if path in GENERATED:
        return "GENERATED_ARTIFACT"
    if path in duplicates:
        return "DUPLICATE"
    if path in authority:
        return "AUTHORITATIVE_SOURCE"
    if path.startswith(("schemas/", "manifests/")):
        return "CANONICAL_DATA"
    if path.startswith(("paper-evaluation/development/", "benchmarks/")) and name in (
        "summary.json",
        "per_spectrum.csv",
        "results.csv",
        "truth.csv",
        "paired.json",
        "manifest.json",
    ):
        return "CANONICAL_DATA"
    if path.startswith("graphify-out/"):
        return "GENERATED_ARTIFACT"
    if path.startswith(("crates/", "scripts/")) or name in ("Cargo.toml", "Cargo.lock", "Makefile"):
        return "SOURCE_CODE"
    if path.startswith("reviews/") or path == "audits/v2_known_warnings.md":
        return "HISTORICAL_PROVENANCE"
    if path.startswith("benchmarks/") and name == "README.md":
        return "ACTIVE_TECHNICAL_DOC"
    if path.startswith(("submission/", "models/")) or path in (
        "benchmarks/README.md",
        "benchmarks/batterydev-all/comparison.md",
        "benchmarks/batterydev500/comparison.md",
        "benchmarks/frozen500/comparison.md",
    ):
        return "ACTIVE_TECHNICAL_DOC"
    if path.startswith("docs/archive/") or "HISTORICAL" in text[:2000]:
        return "HISTORICAL_PROVENANCE"
    if path.startswith("docs/preprint/"):
        return "HISTORICAL_PROVENANCE"
    if path.startswith("docs/") and path.endswith(".md"):
        return "ACTIVE_TECHNICAL_DOC"
    if path.startswith(("paper-evaluation/", "logs/")):
        return "GENERATED_ARTIFACT"
    if path.endswith((".md", ".txt")):
        return "UNKNOWN_REVIEW_REQUIRED"
    return "CANONICAL_DATA"


def duplicates(
    paths: list[str], graph: dict[str, list[str]]
) -> tuple[dict[str, list[str]], set[str]]:
    """Exact duplicate groups by content hash, keeping the referenced copy."""
    by_hash: dict[str, list[str]] = defaultdict(list)
    for path in paths:
        full = ROOT / path
        if not full.is_file() or full.stat().st_size > 4 << 20:
            continue
        by_hash[sha256(full)].append(path)
    groups = {digest: group for digest, group in by_hash.items() if len(group) > 1}
    losers: set[str] = set()
    authority = authoritative_paths()
    for group in groups.values():
        # Only documentation copies and tool caches are purge candidates.
        # Frozen package copies (figures, tables, submission assembly) and the
        # determinism runs are intentionally identical and stay as evidence.
        candidates = [
            path
            for path in group
            if (path.endswith((".md", ".txt")) or path.startswith("graphify-out/cache/"))
            and not path.startswith("submission/")
        ]
        if len(candidates) < 2:
            continue
        keep = max(
            candidates,
            key=lambda path: (
                len(graph.get(path, [])),
                path in authority,
                -len(path),
            ),
        )
        losers |= {path for path in candidates if path != keep}
    return groups, losers


def references(paths: list[str]) -> dict[str, list[str]]:
    """Inbound references to tracked files from text files."""
    tracked_set = set(paths)
    inbound: dict[str, list[str]] = defaultdict(list)
    pattern = re.compile(r"[A-Za-z0-9_@./-]+\.(?:md|json|csv|rs|py|sh|toml|ya?ml)")
    for path in paths:
        if path in GENERATED_REPORTS:
            continue
        full = ROOT / path
        if full.suffix.lower() not in TEXT_SUFFIXES or not full.is_file():
            continue
        if full.stat().st_size > 1 << 20:
            continue
        try:
            text = full.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        found: set[str] = set()
        for match in pattern.finditer(text):
            token = match.group(0).lstrip("./")
            for candidate in (token, f"docs/{token}", f"audits/{token}", f"scripts/{token}"):
                if candidate in tracked_set and candidate != path:
                    found.add(candidate)
                    break
        for target in found:
            inbound[target].append(path)
    return {key: sorted(value) for key, value in sorted(inbound.items())}


def stale_claims(paths: list[str]) -> list[dict]:
    """Lines that carry a forbidden number or a status that needs context."""
    rows = []
    for path in paths:
        if path in GENERATED_REPORTS:
            continue
        full = ROOT / path
        if full.suffix.lower() not in {".md", ".txt"} or not full.is_file():
            continue
        if full.stat().st_size > 2 << 20:
            continue
        text = full.read_text(encoding="utf-8", errors="replace")
        historical = path.startswith(("docs/archive/", "docs/preprint/")) or "HISTORICAL" in text[:2000]
        for number, (name, pattern) in enumerate(STALE_PATTERNS, start=1):
            for match in re.finditer(pattern, text):
                line = text.count("\n", 0, match.start()) + 1
                context = text[max(0, match.start() - 160): match.end() + 160].lower()
                contextualized = historical or any(word in context for word in CONTEXT_WORDS)
                rows.append(
                    {
                        "file": path,
                        "line": line,
                        "pattern": name,
                        "match": match.group(0),
                        "context": "historical/contextualized" if contextualized else "review",
                    }
                )
    return rows


def render_inventory(rows: list[dict]) -> str:
    """CSV text of the inventory."""
    buffer = io.StringIO()
    writer = csv.DictWriter(
        buffer,
        lineterminator="\n",
        fieldnames=(
            "path",
            "class",
            "sha256",
            "bytes",
            "lines",
            "last_commit",
            "last_date",
            "inbound_references",
        ),
    )
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def render_duplicates(
    groups: dict[str, list[str]], losers: set[str], graph: dict[str, list[str]]
) -> str:
    """Markdown duplicate report."""
    lines = [
        "# V3.2 duplicate report",
        "",
        f"Exact duplicate groups (by SHA-256): **{len(groups)}**",
        "",
        "The keeper is the copy with the most inbound references; frozen package",
        "copies (figures, tables, submission assembly) and determinism runs are",
        "intentionally identical and are never purge candidates.",
        "",
        "| sha256 | files | keeper | inbound |",
        "| --- | --- | --- | ---: |",
    ]
    for digest, group in sorted(groups.items()):
        candidates = [
            path
            for path in group
            if (path.endswith((".md", ".txt")) or path.startswith("graphify-out/cache/"))
            and not path.startswith("submission/")
        ]
        keep = (
            max(
                candidates,
                key=lambda path: (
                    len(graph.get(path, [])),
                    path in authoritative_paths(),
                    -len(path),
                ),
            )
            if candidates
            else sorted(group)[0]
        )
        lines.append(
            f"| `{digest[:12]}…` | {'<br>'.join(sorted(group))} | `{keep}` | "
            f"{len(graph.get(keep, []))} |"
        )
    deletable = sorted(path for path in losers if not graph.get(path))
    retained = sorted(path for path in losers if graph.get(path))
    lines += [
        "",
        f"Copies classed `DUPLICATE`: **{len(losers)}**.",
        f"Deletable (no inbound reference): **{len(deletable)}**.",
        "",
        *[f"- `{path}`" for path in deletable],
        "",
        f"Retained because scripts or provenance files reference them: **{len(retained)}**.",
        "",
        *[f"- `{path}` → {', '.join(graph[path][:3])}" for path in retained],
        "",
        "No file is deleted by this report; the purge is a separate, logged step.",
    ]
    return "\n".join(lines) + "\n"


def render_stale(rows: list[dict]) -> str:
    """Markdown stale-claim report."""
    review = [row for row in rows if row["context"] == "review"]
    lines = [
        "# V3.2 stale claims and historical numbers",
        "",
        f"Occurrences: **{len(rows)}**; requiring review: **{len(review)}**.",
        "",
        "| file | line | pattern | match | context |",
        "| --- | ---: | --- | --- | --- |",
    ]
    for row in rows[:400]:
        lines.append(
            f"| `{row['file']}` | {row['line']} | `{row['pattern']}` | "
            f"`{row['match']}` | {row['context']} |"
        )
    lines += [
        "",
        "`historical/contextualized` means the line lives in an archived document or",
        "names the V3 record, the erratum or a negative decision. `review` means the",
        "line must be checked before the V3.2 manuscript freeze.",
    ]
    return "\n".join(lines) + "\n"


def build() -> tuple[str, str, str, str, dict]:
    """Builds every artefact."""
    paths = tracked()
    commits = last_commits()
    graph = references(paths)
    groups, losers = duplicates(paths, graph)
    authority = authoritative_paths()
    # classify needs the duplicate set before the graph
    preliminary = {}
    for path in paths:
        full = ROOT / path
        text = ""
        if full.suffix.lower() in {".md", ".txt"} and full.is_file() and full.stat().st_size < 2 << 20:
            text = full.read_text(encoding="utf-8", errors="replace")
        preliminary[path] = classify(path, text, losers, authority)
    rows = []
    for path in paths:
        full = ROOT / path
        size = full.stat().st_size if full.is_file() else 0
        text_lines = 0
        if full.suffix.lower() in TEXT_SUFFIXES and full.is_file() and size < 2 << 20:
            text_lines = full.read_text(encoding="utf-8", errors="replace").count("\n") + 1
        commit, date = commits.get(path, ("", ""))
        is_self = path == "audits/V3_2_FILE_INVENTORY.csv"
        rows.append(
            {
                "path": path,
                "class": preliminary[path],
                # A file cannot contain its own hash; the inventory row is a
                # fixed-point marker instead.
                "sha256": "self" if is_self else (sha256(full) if full.is_file() else ""),
                "bytes": 0 if is_self else size,
                "lines": 0 if is_self else text_lines,
                "last_commit": commit,
                "last_date": date,
                "inbound_references": len(graph.get(path, [])),
            }
        )
    stale = stale_claims([row["path"] for row in rows])
    summary = {
        "files": len(rows),
        "classes": dict(Counter(row["class"] for row in rows)),
        "duplicate_groups": len(groups),
        "duplicate_losers": len(losers),
        "stale_occurrences": len(stale),
        "stale_review": sum(1 for row in stale if row["context"] == "review"),
        "unreferenced_markdown": sum(
            1
            for row in rows
            if row["path"].endswith(".md")
            and row["class"] in {"ACTIVE_TECHNICAL_DOC", "HISTORICAL_PROVENANCE", "AUTHORITATIVE_SOURCE"}
            and row["inbound_references"] == 0
        ),
    }
    return (
        render_inventory(rows),
        render_duplicates(groups, losers, graph),
        json.dumps({"references": graph}, indent=2) + "\n",
        render_stale(stale),
        summary,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    inventory, duplicates_md, graph_json, stale_md, summary = build()
    if args.check:
        current = {
            INVENTORY: inventory,
            DUPLICATES: duplicates_md,
            GRAPH: graph_json,
            STALE: stale_md,
        }
        stale_files = [
            str(path) for path, text in current.items() if not path.is_file() or path.read_text(encoding="utf-8") != text
        ]
        if stale_files:
            print(f"stale inventory artefacts: {stale_files}", file=sys.stderr)
            return 1
        print(json.dumps(summary, indent=2))
        return 0
    if not args.write:
        print("use --write or --check", file=sys.stderr)
        return 2
    for path, text in (
        (INVENTORY, inventory),
        (DUPLICATES, duplicates_md),
        (GRAPH, graph_json),
        (STALE, stale_md),
    ):
        path.write_text(text, encoding="utf-8")
        print(f"wrote {path}")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
