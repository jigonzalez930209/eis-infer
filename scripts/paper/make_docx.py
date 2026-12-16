#!/usr/bin/env python3
"""Compile the manuscript Markdown to Word with pandoc and the ECS template.

ECS recommends Word for submission. The Markdown stays the single source: the
same registry tokens and numbered references as ``make_pdf.py`` are rendered,
figures are embedded from ``paper/figures/jes/`` (rasterised at 600 dpi), and
paragraphs take the styles of the ECS research-manuscript template
(``paper/submission/templates/ECS-Research-Manuscript-Template.docx``).

Usage:
    python3 scripts/paper/make_docx.py --input paper/MANUSCRIPT.md --output paper/MANUSCRIPT.docx
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
JES = ROOT / "paper" / "figures" / "jes"
TEMPLATE = ROOT / "paper" / "submission" / "templates" / "ECS-Research-Manuscript-Template.docx"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import references  # noqa: E402
import registry_tokens  # noqa: E402

FIGURE = re.compile(r"\[\[FIGURE (\S+)(?: wrap| pair)?(?: width=\S+)? \| (.*)\]\]")
TABLE_CAPTION = re.compile(r"\*\*(Table S?[0-9]+[a-z]?\..*?)\*\*(.*)")

# Top-level paragraphs take the ECS body style; table cells and captions keep theirs.
LUA_FILTER = r"""
function Pandoc(doc)
  local out = {}
  for _, block in ipairs(doc.blocks) do
    if block.t == "Para" then
      table.insert(out, pandoc.Div({block}, {["custom-style"] = "ECSManuscriptBodyTextStyle"}))
    else
      table.insert(out, block)
    end
  end
  doc.blocks = out
  return doc
end
"""


def styled(style: str, text: str) -> str:
    return f'::: {{custom-style="{style}"}}\n{text}\n:::'


def raster(name: str, workdir: Path) -> Path | None:
    """The JES figure as a 600-dpi PNG, so Word shows it at its printed size."""
    pdf = JES / f"{name}.pdf"
    if not pdf.exists():
        return None
    stem = workdir / name
    subprocess.run(["pdftoppm", "-png", "-r", "600", "-singlefile", str(pdf), str(stem)], check=True)
    return stem.with_suffix(".png")


def to_pandoc(markdown: str, workdir: Path) -> str:
    lines = markdown.splitlines()
    out: list[str] = []
    title_done = author_done = False
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if stripped.startswith("# ") and not title_done:
            out.append(styled("ECSTitleStyle", stripped[2:].strip()))
            title_done = True
        elif stripped.startswith("**") and stripped.endswith("**") and not author_done \
                and not stripped.startswith("**Table"):
            out.append(styled("ECSAuthorsListStyle", stripped))
            author_done = True
        elif stripped.startswith("*^") and stripped.endswith("*") and not stripped.startswith("**"):
            out.append(styled("ECSAffiliationsStyle", stripped[1:-1].strip()))
        elif stripped.startswith("### "):
            out.append(styled("ECSSecondaryHeadingStyle", stripped[4:].strip()))
        elif stripped.startswith("## "):
            out.append(styled("ECSPrimarySubheadStyle", stripped[3:].strip()))
        elif (match := FIGURE.fullmatch(stripped)):
            png = raster(match.group(1), workdir)
            caption = match.group(2)
            out.append(f"![{caption}]({png})" if png else f"*[{match.group(1)}]* {caption}")
        elif (match := TABLE_CAPTION.fullmatch(stripped)):
            # Pandoc's table caption syntax: a ": caption" line right after the table.
            ahead = index + 1
            while ahead < len(lines) and not lines[ahead].strip():
                ahead += 1
            if ahead < len(lines) and lines[ahead].strip().startswith("|"):
                block = []
                index = ahead
                while index < len(lines) and lines[index].strip().startswith("|"):
                    block.append(lines[index])
                    index += 1
                out.extend(block)
                out.append("")
                out.append(f": **{match.group(1)}**{match.group(2)}")
                continue
            out.append(line)
        else:
            out.append(line)
        index += 1
    return "\n".join(out) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--reference-doc", type=Path, default=TEMPLATE)
    args = parser.parse_args()
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise SystemExit("pandoc is required")
    source = registry_tokens.render(args.input.read_text(encoding="utf-8"), registry_tokens.load())
    catalogue = references.local(source, None)
    source = references.render(source, catalogue)
    source = source.replace("[[REFERENCES]]", references.bibliography(catalogue))
    with tempfile.TemporaryDirectory() as tmp:
        workdir = Path(tmp)
        (workdir / "body.md").write_text(to_pandoc(source, workdir), encoding="utf-8")
        (workdir / "styles.lua").write_text(LUA_FILTER, encoding="utf-8")
        subprocess.run(
            [pandoc, str(workdir / "body.md"), "--from", "markdown-citations",
             "--to", "docx", "--reference-doc", str(args.reference_doc),
             "--lua-filter", str(workdir / "styles.lua"), "--resource-path", str(workdir),
             "-o", str(args.output)],
            check=True,
        )
    print(f"wrote {args.output.relative_to(ROOT) if args.output.is_absolute() else args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
