#!/usr/bin/env python3
"""Compile the manuscript Markdown to Word with pandoc and the ECS template.

ECS recommends Word for submission. The Markdown stays the single source: the
same registry tokens and numbered references as ``make_pdf.py`` are rendered,
figures are embedded from ``paper/figures/jes/`` (rasterised at 300 dpi), and
paragraphs take the styles of the ECS research-manuscript template
(``paper/submission/templates/ECS-Research-Manuscript-Template.docx``).

The Word file is the source of the PDF submitted for review (ECS author
instructions 1.4), so it follows the instructions for the initial submission:
figures and tables appear where they are referenced in the text (1.3), and the
PDF is converted from it (``submission_package.py``). Equations are numbered
in their line. Pandoc matches a
custom style by its name ("ECS Manuscript Body Text Style"), not by its id; the
styles pandoc needs and the template lacks (table, caption, figure, table cell,
code) are added to a copy of the template, based on the ECS body text style.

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
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent.parent
JES = ROOT / "paper" / "figures" / "jes"
TEMPLATE = ROOT / "paper" / "submission" / "templates" / "ECS-Research-Manuscript-Template.docx"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import references  # noqa: E402
import registry_tokens  # noqa: E402
import paper_date  # noqa: E402

FIGURE = re.compile(r"\[\[FIGURE (\S+)(?: wrap| pair)?(?: width=\S+)? \| (.*)\]\]")
TABLE_CAPTION = re.compile(r"\*\*(Table S?[0-9]+[a-z]?\..*?)\*\*(.*)")
TAG = re.compile(r"\\tag\{([^}]*)\}")

# Style names of the ECS template (pandoc's custom-style takes the name).
TITLE = "ECS Title Style"
# Author in the document properties of the Word files, as in the PDF metadata.
AUTHOR_META = "José Iván González Jorge"
AUTHORS = "ECS Authors List Style"
AFFILIATIONS = "ECS Affiliations Style"
PRIMARY = "ECS Primary Subhead Style"
BODY = "ECS Manuscript Body Text Style"
SECONDARY = "ECS Secondary Heading Style"  # a character style (italic) in the template

TEXT_CM = 15.9   # A4 less the template's 2.54 cm margins
CHAR_CM = 0.24   # a 12-pt Times character, bold header included
CELL_CM = 0.45   # cell margins and slack

# Styles pandoc writes that the ECS template does not define. Cells, captions
# and references take the ECS body text style, as the template requires for
# tables; figures are centered and kept with their captions, which are
# single-spaced at 10 pt so the tallest figure fits on a page with its caption.
EXTRA_STYLES = {
    "BodyText": """<w:style w:type="paragraph" w:styleId="BodyText"><w:name w:val="Body Text"/>
<w:basedOn w:val="ECSManuscriptBodyTextStyle"/><w:qFormat/></w:style>""",
    "FirstParagraph": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="FirstParagraph">
<w:name w:val="First Paragraph"/><w:basedOn w:val="BodyText"/><w:next w:val="BodyText"/><w:qFormat/></w:style>""",
    "Compact": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="Compact"><w:name w:val="Compact"/>
<w:basedOn w:val="ECSManuscriptBodyTextStyle"/><w:qFormat/><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr></w:style>""",
    "Caption": """<w:style w:type="paragraph" w:styleId="Caption"><w:name w:val="caption"/>
<w:basedOn w:val="ECSManuscriptBodyTextStyle"/><w:next w:val="ECSManuscriptBodyTextStyle"/><w:qFormat/>
<w:pPr><w:spacing w:before="120" w:after="120" w:line="240" w:lineRule="auto"/></w:pPr></w:style>""",
    "ImageCaption": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="ImageCaption"><w:name w:val="Image Caption"/>
<w:basedOn w:val="Caption"/><w:pPr><w:keepLines/></w:pPr><w:rPr><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:style>""",
    "TableCaption": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="TableCaption"><w:name w:val="Table Caption"/>
<w:basedOn w:val="Caption"/><w:pPr><w:keepNext/></w:pPr></w:style>""",
    "Figure": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="Figure"><w:name w:val="Figure"/>
<w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="0" w:after="0"/><w:jc w:val="center"/></w:pPr></w:style>""",
    "CaptionedFigure": """<w:style w:type="paragraph" w:customStyle="1" w:styleId="CaptionedFigure">
<w:name w:val="Captioned Figure"/><w:basedOn w:val="Figure"/><w:pPr><w:keepNext/></w:pPr></w:style>""",
    "VerbatimChar": """<w:style w:type="character" w:customStyle="1" w:styleId="VerbatimChar"><w:name w:val="Verbatim Char"/>
<w:rPr><w:rFonts w:ascii="Courier New" w:hAnsi="Courier New" w:cs="Courier New"/><w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:style>""",
    "Table": """<w:style w:type="table" w:customStyle="1" w:styleId="Table"><w:name w:val="Table"/>
<w:basedOn w:val="TableNormal"/><w:qFormat/>
<w:tblPr><w:tblInd w:w="0" w:type="dxa"/>
<w:tblBorders><w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>
<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/></w:tblBorders>
<w:tblCellMar><w:top w:w="28" w:type="dxa"/><w:left w:w="85" w:type="dxa"/>
<w:bottom w:w="28" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar></w:tblPr>
<w:tblStylePr w:type="firstRow"><w:rPr><w:b/></w:rPr><w:tcPr><w:tcBorders>
<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tcBorders><w:vAlign w:val="bottom"/></w:tcPr>
</w:tblStylePr></w:style>""",
}

# Top-level paragraphs take the ECS body style; table cells and captions keep theirs.
LUA_FILTER = r"""
function Pandoc(doc)
  local out = {}
  for _, block in ipairs(doc.blocks) do
    if block.t == "Para" then
      table.insert(out, pandoc.Div({block}, {["custom-style"] = "%s"}))
    else
      table.insert(out, block)
    end
  end
  doc.blocks = out
  return doc
end
""" % BODY


def styled(style: str, text: str) -> str:
    return f'::: {{custom-style="{style}"}}\n{text}\n:::'


def reference_doc(template: Path, target: Path) -> Path:
    """A copy of the ECS template with the styles pandoc needs and the template lacks."""
    with zipfile.ZipFile(template) as source, zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as out:
        for item in source.infolist():
            data = source.read(item.filename)
            if item.filename == "word/styles.xml":
                styles = data.decode("utf-8")
                missing = [xml for sid, xml in EXTRA_STYLES.items() if f'w:styleId="{sid}"' not in styles]
                styles = styles.replace("</w:styles>", "".join(missing) + "</w:styles>")
                # A main heading stays on the page of the text it heads.
                styles = re.sub(r'(w:styleId="ECSPrimarySubheadStyle".*?<w:pPr>)', r"\1<w:keepNext/>",
                                styles, count=1, flags=re.S)
                data = styles.encode("utf-8")
            out.writestr(item, data)
    return target


def raster(name: str, workdir: Path) -> Path | None:
    """The JES figure as a PNG at the 300 dpi ECS requires, so Word shows it at its printed size."""
    pdf = JES / f"{name}.pdf"
    if not pdf.exists():
        return None
    stem = workdir / name
    subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", str(pdf), str(stem)], check=True)
    return stem.with_suffix(".png")


def figure_caption(name: str, caption: str) -> str:
    """Caption with its label, merged into the bold title when there is one."""
    label = f"Figure {re.sub(r'[^0-9]', '', name)}."
    if caption.startswith("**"):
        return f"**{label} {caption[2:]}"
    return f"**{label}** {caption}"


def sized_table(rows: list[str]) -> list[str]:
    """Pipe table whose separator row gives each column a width by its content.

    Pandoc reads relative column widths from the dashes of the separator row;
    equal dashes give equal columns, which squeezes the descriptive ones. Each
    column gets the width of its longest word (header included), so no word is
    split, and the rest of the text width is shared by the length of its text.
    """
    def cells(row: str) -> list[str]:
        return [cell.strip() for cell in row.strip().strip("|").split("|")]

    def math(tex: str) -> str:
        # Word cannot break an inline equation: it counts as one word of its visible characters.
        tex = re.sub(r"\\(?:mathrm|mathit|text)|\\[,;:! ]|[{}_^\s]", "", tex)
        tex = re.sub(r"\\(max|min|ln|log|exp)", r"\1", tex)
        tex = re.sub(r"\\[a-zA-Z]+", "x", tex)
        return tex + "x" * round(0.4 * len(tex))  # the math font is wider than Times

    def visible(cell: str) -> str:
        cell = re.sub(r"\$([^$]*)\$", lambda m: math(m.group(1)), cell)
        return re.sub(r"\[@[^]]*\]", "[00]", cell).replace("**", "").replace("`", "")

    body = [[visible(cell) for cell in cells(row)] for row in rows
            if not re.fullmatch(r"\|?[\s:|-]+\|?", row.strip())]
    columns = [[row[index] for row in body if index < len(row)] for index in range(len(body[0]))]
    minimum = [CHAR_CM * max(len(word) for cell in column for word in cell.split() or [""]) + CELL_CM
               for column in columns]
    text = [sum(len(cell) for cell in column) or 1 for column in columns]
    spare = max(0.0, TEXT_CM - sum(minimum))
    widths = [low + spare * share / sum(text) for low, share in zip(minimum, text)]
    separator = "| " + " | ".join("-" * max(3, round(10 * width)) for width in widths) + " |"
    return [rows[0], separator, *rows[2:]]


def numbered_equations(text: str) -> str:
    """Display math with its equation number on the same line (pandoc drops \\tag)."""
    def block(match: re.Match[str]) -> str:
        math = match.group(1)
        tag = TAG.search(math)
        if not tag:
            return match.group(0)
        math = TAG.sub("", math).rstrip()
        return f"$$\n{math} \\qquad\\qquad ({tag.group(1)})\n$$"

    return re.sub(r"\$\$\n(.*?)\n\$\$", block, text, flags=re.S)


def finish(docx: Path, title: str = "", author: str = AUTHOR_META) -> None:
    """Tidy what pandoc writes: footnote separators listed, no empty comments part,
    and the title and author in the document properties (pandoc leaves them empty).

    Pandoc writes its own settings.xml without the ``footnotePr`` that names the
    separator notes of footnotes.xml; ECMA-376 says unlisted separators are not
    loaded, and a strict validator rejects the file. Pandoc also always writes a
    comments part, empty here; ECS manuscript files do not include comments
    (author instructions 1.2), so an empty one is removed with its references.
    """
    with zipfile.ZipFile(docx) as source:
        items = [(item, source.read(item.filename)) for item in source.infolist()]
    parts = {item.filename: data.decode("utf-8") for item, data in items if item.filename.endswith((".xml", ".rels"))}
    settings = parts.get("word/settings.xml", "")
    notes = parts.get("word/footnotes.xml", "")
    ids = re.findall(r'<w:footnote w:type="(?:separator|continuationSeparator)" w:id="(-?\d+)"', notes)
    if ids and "<w:footnotePr>" not in settings and "<w:compat>" in settings:
        listing = "<w:footnotePr>" + "".join(f'<w:footnote w:id="{i}"/>' for i in sorted(ids, key=int)) + "</w:footnotePr>"
        parts["word/settings.xml"] = settings.replace("<w:compat>", listing + "<w:compat>", 1)
    core = parts.get("docProps/core.xml")
    if core is not None:
        for tag, value in (("dc:title", title), ("dc:creator", author)):
            text = escape(value)
            core = re.sub(rf"<{tag}>.*?</{tag}>|<{tag}/>", f"<{tag}>{text}</{tag}>", core, flags=re.S)
        if "<cp:lastModifiedBy>" not in core:
            core = core.replace("</cp:coreProperties>", f"<cp:lastModifiedBy>{escape(author)}</cp:lastModifiedBy></cp:coreProperties>")
        parts["docProps/core.xml"] = core
    drop = set()
    if "word/comments.xml" in parts and "<w:comment " not in parts["word/comments.xml"]:
        drop.add("word/comments.xml")
        rels = "word/_rels/document.xml.rels"
        parts[rels] = re.sub(r'<Relationship [^>]*Target="comments\.xml"[^>]*/>', "", parts[rels])
        parts["[Content_Types].xml"] = re.sub(r'<Override [^>]*PartName="/word/comments\.xml"[^>]*/>', "",
                                              parts["[Content_Types].xml"])
    with zipfile.ZipFile(docx, "w", zipfile.ZIP_DEFLATED) as out:
        for item, data in items:
            if item.filename not in drop:
                out.writestr(item, parts[item.filename].encode("utf-8") if item.filename in parts else data)


def to_pandoc(markdown: str, workdir: Path) -> str:
    lines = numbered_equations(markdown).splitlines()
    out: list[str] = []
    title_done = author_done = False
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if stripped.startswith("# ") and not title_done:
            out.append(styled(TITLE, stripped[2:].strip()))
            title_done = True
        elif stripped.startswith("**") and stripped.endswith("**") and not author_done \
                and not stripped.startswith("**Table"):
            out.append(styled(AUTHORS, stripped))
            author_done = True
        elif stripped.startswith("*^") and stripped.endswith("*") and not stripped.startswith("**"):
            out.append(styled(AFFILIATIONS, stripped[1:-1].strip()))
        elif stripped.startswith("### "):
            out.append(styled(BODY, f'[{stripped[4:].strip()}]{{custom-style="{SECONDARY}"}}'))
        elif stripped.startswith("## "):
            out.append(styled(PRIMARY, stripped[3:].strip()))
        elif (match := FIGURE.fullmatch(stripped)):
            png = raster(match.group(1), workdir)
            caption = figure_caption(match.group(1), match.group(2))
            # The bare file name (found through --resource-path): pandoc copies the
            # image path into the picture's name, and a temporary path would leak.
            out.extend(["", f"![{caption}]({png.name})" if png else f"*[{match.group(1)}]* {caption}", ""])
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
                out.extend([*sized_table(block), "", f": **{match.group(1)}**{match.group(2)}"])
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
        reference = reference_doc(args.reference_doc, workdir / "reference.docx")
        subprocess.run(
            [pandoc, str(workdir / "body.md"), "--from", "markdown-citations",
             "--to", "docx", "--reference-doc", str(reference),
             "--lua-filter", str(workdir / "styles.lua"), "--resource-path", str(workdir),
             "-o", str(args.output)],
            check=True, env=paper_date.environment(),
        )
        title = next((line[2:].strip() for line in source.splitlines() if line.startswith("# ")), "")
        finish(args.output, title=title)
    shown = args.output.resolve()
    print(f"wrote {shown.relative_to(ROOT) if shown.is_relative_to(ROOT) else shown}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
