#!/usr/bin/env python3
"""Compile the cover letter Markdown to a PDF with Tectonic (or pdflatex).

The letter uses only paragraphs, a bulleted or numbered list, **bold**,
*italic* and `code`; a line ending in a backslash is a hard line break
(CommonMark), used for the address and the signature. The first heading is
dropped (it names the file, not the letter).

Run:
    python3 scripts/paper/cover_letter.py \
        --input paper/submission/cover_letter.md \
        --output paper/submission/cover_letter.pdf
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from make_pdf import PDF_AUTHOR, inline  # noqa: E402

PREAMBLE = r"""\documentclass[11pt]{article}
\usepackage[a4paper,margin=2.2cm]{geometry}
\usepackage{fontspec}
\usepackage{enumitem}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={Cover letter},pdfauthor={%s}}
\setlength{\parindent}{0pt}
\setlength{\parskip}{5pt}
\pagestyle{empty}
\begin{document}
"""


BREAK = "\x00"


def convert(markdown: str) -> str:
    """LaTeX body of the letter."""
    body: list[str] = []
    paragraph: list[str] = []
    items: list[str] = []
    kind = ""

    def flush() -> None:
        nonlocal kind
        if paragraph:
            text = " ".join(paragraph)
            body.append(" \\\\\n".join(inline(part.strip()) for part in text.split(BREAK)))
            body.append("")
            paragraph.clear()
        if items:
            env = "enumerate" if kind == "ol" else "itemize"
            body.append(f"\\begin{{{env}}}[leftmargin=*,itemsep=1pt,topsep=0pt]")
            body.extend(r"\item " + inline(item) for item in items)
            body.append(f"\\end{{{env}}}")
            body.append("")
            items.clear()
        kind = ""

    for raw in markdown.splitlines():
        line = raw.strip()
        if line.startswith("# "):
            continue
        if not line:
            flush()
            continue
        bullet = line.startswith("- ")
        numbered = line[:1].isdigit() and ". " in line[:4]
        if bullet or numbered:
            if paragraph:
                flush()
            new_kind = "ol" if numbered else "ul"
            if items and kind != new_kind:
                flush()
            kind = new_kind
            items.append(line.split(" ", 1)[1])
        elif items:
            items[-1] += " " + line
        else:
            paragraph.append(line[:-1] + BREAK if line.endswith("\\") else line)
    flush()
    return "\n".join(body)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    document = (PREAMBLE % PDF_AUTHOR) + convert(args.input.read_text(encoding="utf-8")) + "\n\\end{document}\n"
    engine = "tectonic" if shutil.which("tectonic") else "xelatex"
    with tempfile.TemporaryDirectory() as directory:
        tex = Path(directory) / "letter.tex"
        tex.write_text(document, encoding="utf-8")
        environment = dict(os.environ)
        environment.setdefault("SOURCE_DATE_EPOCH", "0")
        command = [engine, str(tex)] if engine == "tectonic" else [engine, "-interaction=nonstopmode", str(tex)]
        process = subprocess.run(command, cwd=directory, capture_output=True, text=True, env=environment)
        if process.returncode != 0:
            print(process.stdout[-3000:], process.stderr[-3000:])
            raise SystemExit("cover letter compilation failed")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(directory) / "letter.pdf", args.output)
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
