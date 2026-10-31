#!/usr/bin/env python3
"""Compile the manuscript Markdown to a PDF with Tectonic.

The ECS author guidelines do not require a specific LaTeX template for a
research article; this script uses a clean single-column `article` layout,
keeps the Markdown source as the single source of truth, and embeds the
generated figures and tables as appendices.

Usage:
    python3 scripts/evaluation/make_pdf.py \
        --input paper-evaluation/manuscript/MAIN.md \
        --output paper-evaluation/manuscript/MAIN.pdf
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
FIGURES = ROOT / "paper-evaluation" / "figures"
TABLES = ROOT / "paper-evaluation" / "tables"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from evaluation import registry_tokens  # noqa: E402


def escape(text: str) -> str:
    """Escape the LaTeX special characters used by the manuscript prose."""
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    # Keep inline math and code spans untouched by the caller.
    return "".join(replacements.get(character, character) for character in text)


def inline(text: str) -> str:
    """Convert inline Markdown to LaTeX, protecting code and math."""
    placeholders = {}

    def hold(value: str) -> str:
        key = f"@@{len(placeholders)}@@"
        placeholders[key] = value
        return key

    text = re.sub(r"`([^`]+)`", lambda match: hold(r"\texttt{" + escape(match.group(1)) + "}"), text)
    text = re.sub(r"\$([^$]+)\$", lambda match: hold("$" + match.group(1) + "$"), text)
    text = re.sub(r"\\\((.*?)\\\)", lambda match: hold(r"\(" + match.group(1) + r"\)"), text)
    text = escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\\emph{\1}", text)
    for key, value in placeholders.items():
        text = text.replace(escape(key), key).replace(key, value)
    return text


def table(lines: list[str]) -> str:
    rows = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    if not rows:
        return ""
    columns = max(len(row) for row in rows)
    alignment = "l" + "r" * (columns - 1)
    output = [r"\begin{center}\small", rf"\begin{{longtable}}{{{alignment}}}", r"\toprule"]
    for index, row in enumerate(rows):
        row += [""] * (columns - len(row))
        output.append(" & ".join(inline(cell) for cell in row) + r" \\")
        if index == 0:
            output.append(r"\midrule")
    output += [r"\bottomrule", r"\end{longtable}", r"\end{center}"]
    return "\n".join(output)


def convert(markdown: str) -> tuple[str, str, str]:
    lines = markdown.splitlines()
    title = "Manuscript"
    author = ""
    note = ""
    body: list[str] = []
    index = 0
    in_abstract = False
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if stripped.startswith("# ") and title == "Manuscript":
            title = stripped[2:].strip()
            index += 1
            continue
        if stripped.startswith("**") and stripped.endswith("**") and not author:
            author = stripped[2:-2].strip()
            index += 1
            continue
        if stripped.startswith("*") and stripped.endswith("*") and not note and not stripped.startswith("**"):
            note = stripped[1:-1].strip()
            index += 1
            continue
        if stripped == "## Abstract":
            in_abstract = True
            body.append(r"\begin{abstract}")
            index += 1
            continue
        if in_abstract and stripped.startswith("## "):
            body.append(r"\end{abstract}")
            in_abstract = False
        if stripped.startswith("### "):
            body.append(r"\subsection{" + inline(stripped[4:].strip()) + "}")
            index += 1
            continue
        if stripped.startswith("## "):
            body.append(r"\section{" + inline(stripped[3:].strip()) + "}")
            index += 1
            continue
        if stripped.startswith("|"):
            block = []
            while index < len(lines) and lines[index].strip().startswith("|"):
                block.append(lines[index])
                index += 1
            body.append(table(block))
            continue
        if stripped.startswith("- "):
            items = []
            while index < len(lines) and lines[index].strip().startswith("- "):
                items.append(lines[index].strip()[2:])
                index += 1
            body.append(r"\begin{itemize}")
            body.extend(r"\item " + inline(item) for item in items)
            body.append(r"\end{itemize}")
            continue
        if re.match(r"^\d+\.\s", stripped):
            items = []
            while index < len(lines) and re.match(r"^\d+\.\s", lines[index].strip()):
                items.append(re.sub(r"^\d+\.\s", "", lines[index].strip()))
                index += 1
            body.append(r"\begin{enumerate}")
            body.extend(r"\item " + inline(item) for item in items)
            body.append(r"\end{enumerate}")
            continue
        if stripped.startswith("> "):
            quote = []
            while index < len(lines) and lines[index].strip().startswith("> "):
                quote.append(lines[index].strip()[2:])
                index += 1
            body.append(r"\begin{quote}" + inline(" ".join(quote)) + r"\end{quote}")
            continue
        if stripped == "---":
            body.append(r"\bigskip\noindent\rule{\linewidth}{0.4pt}\bigskip")
            index += 1
            continue
        if not stripped:
            body.append("")
            index += 1
            continue
        if stripped.startswith("$$"):
            block = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("$$"):
                block.append(lines[index])
                index += 1
            index += 1
            body.append("\\[" + "\n".join(block) + "\\]")
            continue
        # A paragraph is a run of plain lines: joining them before the inline
        # conversion keeps bold and emphasis that wrap across source lines.
        paragraph = [stripped]
        index += 1
        while index < len(lines):
            following = lines[index].strip()
            if (
                not following
                or following.startswith(("#", "|", "- ", "> ", "---", "$$"))
                or re.match(r"^\d+\.\s", following)
            ):
                break
            paragraph.append(following)
            index += 1
        body.append(inline(" ".join(paragraph)))
    if in_abstract:
        body.append(r"\end{abstract}")
    return title, author, note + "\n" + "\n".join(body)


V32_FIGURES = (
    ("fig01_architecture", "Pipeline and data scopes: measurement, train-only modelling and test-only evaluation."),
    ("fig02_timeline", "Confirmation history: the V3 and V3.1 iteration-1 failures stay visible."),
    ("fig03_stability", "Multiseed stability over 100 spectra and 20 seeds at 1 024 starts."),
    ("fig04_budget", "Start budget agreement and optimizer strategies."),
    ("fig05_envelope", "Top-5 disagreement envelope on a representative held-out case."),
    ("fig06_confirmation", "Coverage and train-only RMSE for every confirmation set and the final test."),
    ("fig07_identifiability", "Topology-conditioned parameter states and per-rank uncertainty success."),
    ("fig08_drt", "DRT candidate-source ablation."),
    ("fig09_external", "External comparison tracks: descriptive, not a leaderboard."),
    ("fig10_quadrant", "Stability quadrants with their recommended action."),
)


def figure_appendix() -> str:
    v32 = FIGURES / "v3_2"
    if v32.is_dir():
        output = [r"\clearpage\appendix\section*{Figures}"]
        for name, caption in V32_FIGURES:
            path = v32 / f"{name}.png"
            if not path.exists():
                continue
            output.append(
                r"\begin{figure}[p]\centering"
                + rf"\includegraphics[width=\linewidth]{{{path}}}"
                + rf"\caption{{{caption}}}"
                + r"\end{figure}"
            )
        return "\n".join(output)
    mapping = [
        ("figure1_pipeline", "Pipeline and information boundary. The reference is fitted outside the ranking."),
        ("figure2_outcomes", "Outcome classes are separate; an inconclusive comparison is not a failure."),
        ("figure3_bank_rates", "Coverage and certified positive relation by bank. Coverage is not accuracy."),
        ("figure4_rms_floor", "RMSE-floor sensitivity; the held-out certified rate is flat."),
        ("figure5_parsimony", "Parsimony-window sensitivity; there is no 8–16 plateau."),
        ("figure6_seed_stability", "Seed-stability screen by difficulty category."),
        ("figure7_historical_vs_certified", "Historical rule versus certified positive relation."),
        ("figure8_external_controls", "Same-topology fitting controls."),
    ]
    output = [r"\clearpage\appendix\section*{Figures}"]
    for name, caption in mapping:
        path = FIGURES / f"{name}.png"
        if not path.exists():
            continue
        output.append(
            r"\begin{figure}[p]\centering"
            + rf"\includegraphics[width=\linewidth]{{{path}}}"
            + rf"\caption{{{caption}}}"
            + r"\end{figure}"
        )
    return "\n".join(output)


def table_appendix() -> str:
    v32 = TABLES / "v3_2"
    directory = v32 if v32.is_dir() else TABLES
    output = [r"\clearpage\section*{Tables}"]
    for path in sorted(directory.glob("*.md")):
        text = path.read_text()
        title, _, _ = convert(text)
        body = convert(text)[2]
        output.append(r"\subsection*{" + inline(title) + "}")
        output.append(body)
    return "\n".join(output)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--with-appendices", action="store_true")
    parser.add_argument(
        "--tex",
        type=Path,
        default=None,
        help="also write the generated LaTeX source to this path",
    )
    args = parser.parse_args()
    source = registry_tokens.render(
        args.input.read_text(encoding="utf-8"), registry_tokens.load()
    )
    title, author, body = convert(source)
    center = [r"{\Large\bfseries %s}" % escape(title)]
    if author:
        center.append(r"{\large %s}" % escape(author))
    center.append(r"{\small %s}" % escape("V3.2 — development-branch closure"))
    preamble = r"""
\documentclass[11pt]{article}
\usepackage[letterpaper,margin=1in]{geometry}
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{graphicx}
\usepackage[hidelinks]{hyperref}
\usepackage{microtype}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
\begin{document}
\begin{center}
""" + r"\\[6pt]".join(center) + r"""
\end{center}
\vspace{1em}
"""
    document = preamble + body
    if args.with_appendices:
        document += "\n" + figure_appendix() + "\n" + table_appendix()
    document += "\n\\end{document}\n"
    if args.tex is not None:
        args.tex.parent.mkdir(parents=True, exist_ok=True)
        args.tex.write_text(document, encoding="utf-8")
    with tempfile.TemporaryDirectory() as directory:
        tex_path = Path(directory) / "manuscript.tex"
        tex_path.write_text(document)
        process = subprocess.run(
            ["tectonic", "--keep-logs", str(tex_path)],
            cwd=directory,
            capture_output=True,
            text=True,
            timeout=600,
        )
        if process.returncode != 0:
            print(process.stdout[-4000:])
            print(process.stderr[-4000:])
            raise SystemExit("tectonic failed")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(directory) / "manuscript.pdf", args.output)
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
