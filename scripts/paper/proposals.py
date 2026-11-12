#!/usr/bin/env python3
"""Build the alternative versions of the paper kept under `proposals/`.

The production manuscript (`paper/MANUSCRIPT.md`, `paper/SUPPLEMENT.md`) is
never modified here. Each proposal is a set of Markdown templates in
`proposals/<variant>/src/` that mix new text with directives, one per line:

    <!-- include block MANUSCRIPT "### Heading" -->
        copies, verbatim and current, the production block that starts at that
        heading and ends at the next heading of any level;
    <!-- include section SUPPLEMENT "## S10. Robustness" -->
        the same, but up to the next heading of the same or a higher level
        (the heading with all its subsections);
    <!-- derived block MANUSCRIPT "### Heading" sha=0123456789ab -->
        declares that the text that follows was rewritten from that production
        block, as it was when the hash was stamped; `check` reports the block as
        stale when production has changed since, and `diff` shows the change;
    <!-- template ../../concise/src/SUPPLEMENT.md -->
        expands another template in place.

Any other HTML comment (notes for the authors) is removed from the output.
Included blocks follow production automatically (filled values, corrections);
derived blocks must be updated by hand when `check` flags them, then stamped.

Commands:

    python3 scripts/paper/proposals.py render [variant ...]   # Markdown into out/
    python3 scripts/paper/proposals.py check  [variant ...]   # stale, lost, unresolved
    python3 scripts/paper/proposals.py diff   variant         # production changes of stale blocks
    python3 scripts/paper/proposals.py stamp  variant [--heading H]
    python3 scripts/paper/proposals.py words                  # word counts, production included
    python3 scripts/paper/proposals.py pdf    [variant ...]   # manuscript, supplement, complete PDF
    python3 scripts/paper/proposals.py all                    # render, check, words, pdf

`make proposals` runs `all`.
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import references  # noqa: E402
import registry_tokens  # noqa: E402

PROPOSALS = ROOT / "proposals"
SNAPSHOTS = PROPOSALS / ".snapshots"
PRODUCTION = {
    "MANUSCRIPT": ROOT / "paper" / "MANUSCRIPT.md",
    "SUPPLEMENT": ROOT / "paper" / "SUPPLEMENT.md",
}
DOCUMENTS = ("MANUSCRIPT", "SUPPLEMENT")
HEADING = re.compile(r"^(#{1,6})\s+(.*\S)\s*$")
DIRECTIVE = re.compile(
    r"^<!--\s*(include|derived)\s+(block|section)\s+(MANUSCRIPT|SUPPLEMENT)\s+\"(.+?)\""
    r"(?:\s+sha=([0-9a-f]+|new))?\s*-->\s*$"
)
TEMPLATE = re.compile(r"^<!--\s*template\s+(\S+)\s*-->\s*$")
COMMENT = re.compile(r"<!--.*?-->\n?", re.S)


# --------------------------------------------------------------------------- production blocks


def headings(lines: list[str]) -> list[tuple[int, int, str]]:
    """(line index, level, text) of every Markdown heading outside code fences."""
    found, fenced = [], False
    for index, line in enumerate(lines):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        match = None if fenced else HEADING.match(line)
        if match:
            found.append((index, len(match.group(1)), match.group(2)))
    return found


def extract(document: str, heading: str, mode: str) -> str:
    """The production text of a block or a section, without trailing blank lines."""
    lines = PRODUCTION[document].read_text(encoding="utf-8").splitlines()
    marks = headings(lines)
    matches = [m for m in marks if m[2] == heading]
    if not matches:
        raise SystemExit(f"{document}: no heading {heading!r}")
    if len(matches) > 1:
        raise SystemExit(f"{document}: heading {heading!r} is not unique")
    start, level, _ = matches[0]
    end = len(lines)
    for index, other_level, _ in marks:
        if index <= start:
            continue
        if mode == "block" or other_level <= level:
            end = index
            break
    block = lines[start:end]
    while block and not block[-1].strip():
        block.pop()
    return "\n".join(block)


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def blocks(document: str) -> list[str]:
    lines = PRODUCTION[document].read_text(encoding="utf-8").splitlines()
    return [text for _, _, text in headings(lines)]


# --------------------------------------------------------------------------- templates


def variants() -> list[str]:
    return sorted(p.name for p in PROPOSALS.iterdir() if (p / "src").is_dir()) if PROPOSALS.is_dir() else []


def expand(path: Path, used: list[dict], seen: tuple[Path, ...] = ()) -> str:
    """Expand the directives of one template; record every production block it uses."""
    if path in seen:
        raise SystemExit(f"template cycle at {path}")
    output = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        nested = TEMPLATE.match(line)
        if nested:
            output.append(expand((path.parent / nested.group(1)).resolve(), used, seen + (path,)))
            continue
        match = DIRECTIVE.match(line)
        if not match:
            output.append(line)
            continue
        kind, mode, document, heading, sha = match.groups()
        current = extract(document, heading, mode)
        used.append({"kind": kind, "mode": mode, "document": document, "heading": heading,
                     "sha": sha, "current": digest(current), "file": path, "line": number})
        if kind == "include":
            output.append(current)
    return "\n".join(output)


def clean(text: str) -> str:
    """Remove author notes and directives, and collapse the blank lines they leave."""
    text = COMMENT.sub("", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip() + "\n"


def render(variant: str) -> tuple[dict[str, str], list[dict]]:
    used: list[dict] = []
    rendered = {}
    for document in DOCUMENTS:
        template = PROPOSALS / variant / "src" / f"{document}.md"
        rendered[document] = clean(expand(template.resolve(), used))
    return rendered, used


def catalogue_for(rendered: dict[str, str]) -> dict:
    """References numbered by first citation in this manuscript, then its supplement."""
    payload = json.loads(references.REFERENCES.read_text(encoding="utf-8"))
    entries = {entry["key"]: entry for entry in payload["entries"]}
    order: list[str] = []
    for document in DOCUMENTS:
        for match in references.MARKER.finditer(rendered[document]):
            for part in match.group(1).split(";"):
                key = part.strip().lstrip("@").strip()
                if key in entries and key not in order:
                    order.append(key)
    order += [key for key in entries if key not in order]
    return {**payload, "entries": [entries[key] for key in order]}


def out_dir(variant: str) -> Path:
    return PROPOSALS / variant / "out"


def write(variant: str) -> tuple[dict[str, str], list[dict]]:
    rendered, used = render(variant)
    out = out_dir(variant)
    out.mkdir(parents=True, exist_ok=True)
    for document, text in rendered.items():
        (out / f"{document}.md").write_text(text, encoding="utf-8")
    (out / "references.json").write_text(
        json.dumps(catalogue_for(rendered), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return rendered, used


# --------------------------------------------------------------------------- checks


def check(variant: str) -> list[str]:
    rendered, used = render(variant)
    problems = []
    for item in used:
        if item["kind"] != "derived":
            continue
        where = f"{item['file'].relative_to(ROOT)}:{item['line']}"
        if item["sha"] in (None, "new"):
            problems.append(f"unstamped  {where}  {item['document']} {item['heading']!r}")
        elif item["sha"] != item["current"]:
            problems.append(f"STALE      {where}  {item['document']} {item['heading']!r} "
                            f"(production changed: {item['sha']} -> {item['current']})")
    # Every production block must reach the proposal, verbatim or rewritten.
    covered = set()
    for item in used:
        names = [item["heading"]]
        if item["mode"] == "section":
            lines = PRODUCTION[item["document"]].read_text(encoding="utf-8").splitlines()
            marks = headings(lines)
            start = next(i for i, (_, _, t) in enumerate(marks) if t == item["heading"])
            level = marks[start][1]
            for _, other_level, text in marks[start + 1:]:
                if other_level <= level:
                    break
                names.append(text)
        covered.update((item["document"], name) for name in names)
    for document in DOCUMENTS:
        for heading in blocks(document):
            if (document, heading) not in covered:
                problems.append(f"not used   {document} {heading!r}")
    entries = registry_tokens.load()
    for document, text in rendered.items():
        tokens = registry_tokens.unresolved(text, entries)
        if tokens:
            problems.append(f"tokens     {document}: {tokens[:5]}")
        missing = references.unresolved(text)
        if missing:
            problems.append(f"references {document}: {missing[:5]}")
        tbd = len(re.findall(r"\[TBD", text))
        if tbd:
            problems.append(f"TBD        {document}: {tbd} placeholders (filled in production first)")
    return problems


def diff(variant: str) -> None:
    _, used = render(variant)
    for item in used:
        if item["kind"] != "derived" or item["sha"] == item["current"]:
            continue
        snapshot = SNAPSHOTS / f"{item['sha']}.md"
        current = extract(item["document"], item["heading"], item["mode"])
        print(f"=== {item['document']} {item['heading']!r} ({item['file'].relative_to(ROOT)}:{item['line']})")
        if not snapshot.is_file():
            print("    no snapshot of the stamped text; showing the current production block")
            print(current)
            continue
        old = snapshot.read_text(encoding="utf-8").splitlines()
        for line in difflib.unified_diff(old, current.splitlines(), "stamped", "production", lineterm="", n=1):
            print(line)


def stamp(variant: str, only: str | None) -> None:
    """Record the current production hash of derived blocks (after they were reviewed)."""
    SNAPSHOTS.mkdir(parents=True, exist_ok=True)
    for template in sorted((PROPOSALS / variant / "src").glob("*.md")):
        lines = template.read_text(encoding="utf-8").splitlines()
        changed = False
        for index, line in enumerate(lines):
            match = DIRECTIVE.match(line)
            if not match or match.group(1) != "derived":
                continue
            _, mode, document, heading, sha = match.groups()
            if only and heading != only:
                continue
            current = extract(document, heading, mode)
            value = digest(current)
            (SNAPSHOTS / f"{value}.md").write_text(current + "\n", encoding="utf-8")
            if sha != value:
                lines[index] = f'<!-- derived {mode} {document} "{heading}" sha={value} -->'
                changed = True
                print(f"stamped {template.relative_to(ROOT)}:{index + 1} {heading!r} {value}")
        if changed:
            template.write_text("\n".join(lines) + "\n", encoding="utf-8")


# --------------------------------------------------------------------------- word counts


def count(text: str) -> dict[str, int]:
    """Words as printed: registry tokens rendered, citations rendered as numbers."""
    text = references.render(registry_tokens.render(text, registry_tokens.load()))
    sections: dict[str, list[str]] = {}
    current = "front"
    for line in text.splitlines():
        match = HEADING.match(line)
        if match and len(match.group(1)) <= 2:
            current = match.group(2)
            continue
        sections.setdefault(current, []).append(line)
    words = lambda lines: len(re.findall(r"\S+", "\n".join(lines)))
    prose = lambda lines: [line for line in lines if not line.strip().startswith("|")
                           and not line.strip().startswith("[[")]
    order = list(sections)
    body_names = order[order.index("Introduction"): order.index("Conclusion") + 1] \
        if "Introduction" in order and "Conclusion" in order else order
    body = [line for name in body_names for line in sections[name]]
    return {
        "total": words([line for lines in sections.values() for line in lines]),
        "body": words(body),
        "body_prose": words(prose(body)),
        "abstract": words(prose(sections.get("Abstract", []))),
    }


def words() -> None:
    rows = [("production", PRODUCTION["MANUSCRIPT"].read_text(encoding="utf-8"),
             PRODUCTION["SUPPLEMENT"].read_text(encoding="utf-8"))]
    for variant in variants():
        rendered, _ = render(variant)
        rows.append((variant, rendered["MANUSCRIPT"], rendered["SUPPLEMENT"]))
    print(f"{'version':<12}{'total':>8}{'body':>8}{'prose':>8}{'abstract':>10}{'supplement':>12}")
    for name, manuscript, supplement in rows:
        c = count(manuscript)
        s = len(re.findall(r"\S+", registry_tokens.render(supplement, registry_tokens.load())))
        print(f"{name:<12}{c['total']:>8}{c['body']:>8}{c['body_prose']:>8}{c['abstract']:>10}{s:>12}")
    print("total: whole manuscript file; body: Introduction to Conclusion; "
          "prose: body without tables and figure markers")


# --------------------------------------------------------------------------- PDFs


def make_pdf(source: Path, output: Path, catalogue: Path, extra: list[str]) -> None:
    command = [sys.executable, str(ROOT / "scripts" / "paper" / "make_pdf.py"),
               "--input", str(source), "--output", str(output), "--references", str(catalogue), *extra]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, errors="replace")
    if result.returncode:
        print(result.stdout[-3000:], result.stderr[-3000:])
        raise SystemExit(f"PDF failed: {source}")


def pages(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))


def latex(text: str) -> str:
    return text.replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def complete(variant: str, title: str, label: str) -> Path:
    """Manuscript and supplement in one PDF, with a cover page and a contents page."""
    out = out_dir(variant)
    manuscript, supplement = out / "MANUSCRIPT.pdf", out / "SUPPLEMENT.pdf"
    first_supplement = 3 + pages(manuscript)
    tex = rf"""\documentclass[11pt]{{article}}
\usepackage[letterpaper,margin=2.2cm]{{geometry}}
\usepackage[utf8]{{inputenc}}
\usepackage[T1]{{fontenc}}
\usepackage{{lmodern}}
\usepackage{{pdfpages}}
\usepackage[hidelinks]{{hyperref}}
\hypersetup{{pdftitle={{{latex(title)}}},pdfauthor={{José Iván González}}}}
\begin{{document}}
\begin{{titlepage}}
\centering
\vspace*{{3cm}}
{{\LARGE\bfseries {latex(title)}\par}}
\vspace{{1.2cm}}
{{\Large Manuscript and supplementary material\par}}
\vspace{{0.6cm}}
{{\large\itshape Proposal: {latex(label)}\par}}
\vspace{{0.4cm}}
{{\normalsize Not the version under review by the authors (paper/MANUSCRIPT.md).\par}}
\vfill
{{\small Generated by scripts/paper/proposals.py from proposals/{variant}/src.\par}}
\end{{titlepage}}
\thispagestyle{{empty}}
\begin{{center}}{{\Large\bfseries Contents}}\end{{center}}
\vspace{{1cm}}
\begin{{tabular}}{{@{{}}p{{0.8\linewidth}}r@{{}}}}
Manuscript & 3\\
Supplementary material & {first_supplement}\\
\end{{tabular}}
\clearpage
\includepdf[pages=-,fitpaper=true]{{{manuscript}}}
\includepdf[pages=-,fitpaper=true]{{{supplement}}}
\end{{document}}
"""
    target = out / "COMPLETE.pdf"
    with tempfile.TemporaryDirectory() as directory:
        path = Path(directory) / "complete.tex"
        path.write_text(tex, encoding="utf-8")
        # Same engine choice as make_pdf.py; tectonic reruns by itself.
        if shutil.which("tectonic"):
            commands = [["tectonic", path.name]]
        else:
            commands = [["pdflatex", "-interaction=nonstopmode", "-halt-on-error", path.name]] * 2
        for command in commands:
            result = subprocess.run(command, cwd=directory, capture_output=True, text=True, errors="replace")
            if result.returncode:
                print(result.stdout[-3000:])
                raise SystemExit("complete PDF failed")
        shutil.copyfile(Path(directory) / "complete.pdf", target)
    return target


def pdf(variant: str) -> None:
    rendered, _ = write(variant)
    out = out_dir(variant)
    catalogue = out / "references.json"
    extra = []
    source = PROPOSALS / variant / "src" / "captions.json"
    if source.is_file():
        # A caption is replaced (a string) or keeps the production caption
        # behind a plain-language lead ({"lead": ...}), so it stays current.
        import make_pdf as builder  # noqa: PLC0415
        defaults = dict(builder.FIGURE_LIST) | {builder.CASE_FIGURE[0]: builder.CASE_FIGURE[1]}
        captions = {}
        for name, value in json.loads(source.read_text(encoding="utf-8")).items():
            if name not in defaults:
                raise SystemExit(f"{source}: unknown figure {name}")
            captions[name] = value if isinstance(value, str) else f"{value['lead']} {defaults[name]}"
        target = out / "captions.json"
        target.write_text(json.dumps(captions, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        extra = ["--captions", str(target)]
    make_pdf(out / "MANUSCRIPT.md", out / "MANUSCRIPT.pdf", catalogue, extra)
    make_pdf(out / "SUPPLEMENT.md", out / "SUPPLEMENT.pdf", catalogue,
             extra + ["--supplement", "--title-source", str(out / "MANUSCRIPT.md")])
    title = rendered["MANUSCRIPT"].splitlines()[0].lstrip("# ").strip()
    label_file = PROPOSALS / variant / "src" / "LABEL"
    label = label_file.read_text(encoding="utf-8").strip() if label_file.is_file() else variant
    target = complete(variant, title, label)
    print(f"wrote {out.relative_to(ROOT)}/MANUSCRIPT.pdf, SUPPLEMENT.pdf, {target.name}")


# --------------------------------------------------------------------------- main


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("render", "check", "diff", "stamp", "words", "pdf", "all"))
    parser.add_argument("variants", nargs="*")
    parser.add_argument("--heading", help="stamp only this production heading")
    parser.add_argument("--strict", action="store_true", help="check: fail on stale or lost blocks")
    args = parser.parse_args()
    chosen = args.variants or variants()
    unknown = [v for v in chosen if v not in variants()]
    if unknown:
        raise SystemExit(f"unknown variants: {unknown}; available: {variants()}")
    if args.command in ("diff", "stamp") and len(chosen) != 1:
        raise SystemExit(f"{args.command} takes one variant")
    status = 0
    if args.command in ("render", "all"):
        for variant in chosen:
            write(variant)
            print(f"rendered proposals/{variant}/out/MANUSCRIPT.md, SUPPLEMENT.md")
    if args.command in ("check", "all"):
        for variant in chosen:
            problems = check(variant)
            print(f"{variant}: {'OK' if not problems else f'{len(problems)} items'}")
            for problem in problems:
                print(f"  {problem}")
            serious = [p for p in problems if p.startswith(("STALE", "not used", "tokens", "references", "unstamped"))]
            if serious and args.strict:
                status = 1
    if args.command == "diff":
        diff(chosen[0])
    if args.command == "stamp":
        stamp(chosen[0], args.heading)
    if args.command in ("words", "all"):
        words()
    if args.command in ("pdf", "all"):
        for variant in chosen:
            pdf(variant)
    return status


if __name__ == "__main__":
    raise SystemExit(main())
