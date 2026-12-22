#!/usr/bin/env python3
"""Compile the manuscript Markdown to a PDF with pdflatex (Tectonic when pdflatex is missing).

The ECS author guidelines do not require a specific LaTeX template for a
research article; this script uses a clean single-column `article` layout,
keeps the Markdown source as the single source of truth, and embeds the
generated figures and tables as appendices.

Usage:
    python3 scripts/paper/make_pdf.py \
        --input paper/MANUSCRIPT.md \
        --output paper/MANUSCRIPT.pdf
"""

from __future__ import annotations

import argparse
import json
import os
import math
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
FIGURES = ROOT / "paper" / "figures" / "final"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import references  # noqa: E402
import paper_date  # noqa: E402
import registry_tokens  # noqa: E402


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


def breakable(code: str) -> str:
    """Escaped code with break points after separators, so long identifiers wrap."""
    for separator in ("/", r"\_", "-", ".", ","):
        code = code.replace(separator, separator + r"\allowbreak{}")
    # Long hashes (SHA-256) may break every eight characters.
    code = re.sub(r"[0-9a-f]{16,}", lambda m: r"\allowbreak{}".join(
        m.group(0)[i:i + 8] for i in range(0, len(m.group(0)), 8)), code)
    # CamelCase state names (ParametersNotIdentifiable) may break between words.
    return re.sub(r"(?<=[a-z])(?=[A-Z])", r"\\allowbreak{}", code)


EMAIL = re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")


def mailto(address: str) -> str:
    """An e-mail address as a mailto link, its f-ligatures broken so the address
    copies out of the PDF as typed (Tectonic maps them to U+FB00…FB02)."""
    return r"\href{mailto:%s}{%s}" % (address, re.sub(r"f(?=[fil])", "f{}", escape(address)))


def plain(text: str) -> str:
    """Escape text, keeping e-mail addresses as links."""
    parts = re.split(f"({EMAIL.pattern})", text)
    return "".join(mailto(part) if index % 2 else escape(part) for index, part in enumerate(parts))


def inline(text: str) -> str:
    """Convert inline Markdown to LaTeX, protecting code and math."""
    placeholders = {}

    def hold(value: str) -> str:
        key = f"@@{len(placeholders)}@@"
        placeholders[key] = value
        return key

    text = re.sub(r"`([^`]+)`", lambda match: hold(r"\texttt{" + breakable(escape(match.group(1))) + "}"), text)
    text = re.sub(r"(doi:|https?://)(\S+?)(\.?)(?=\s|$)",
                  lambda match: hold(match.group(1) + breakable(escape(match.group(2))) + match.group(3)), text)
    text = EMAIL.sub(lambda match: hold(mailto(match.group(0))), text)
    text = re.sub(r"\$([^$]+)\$", lambda match: hold("$" + match.group(1) + "$"), text)
    text = re.sub(r"\\\((.*?)\\\)", lambda match: hold(r"\(" + match.group(1) + r"\)"), text)
    text = escape(text)
    # Long slash compounds (Fe3O4@MoS2/MoO3/rGO) may break after a slash.
    text = re.sub(r"\S{16,}", lambda match: match.group(0) if "@@" in match.group(0)
                  else match.group(0).replace("/", r"/\allowbreak{}"), text)
    # Keep grouped numbers ("2 928") and percentages ("96.0 %") on one line.
    text = re.sub(r"(?<=\d) (?=\d{3}(?!\d))", "~", text)
    text = re.sub(r"(?<=\d) (?=\\%)", "~", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\\textbf{\1}", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\\emph{\1}", text)
    for key, value in placeholders.items():
        text = text.replace(escape(key), key).replace(key, value)
    return text


def affiliated(text: str) -> str:
    """Escape a front-matter line, turning ``^1,2^`` marks into superscripts."""
    parts = re.split(r"\^([^^]+)\^", text)
    return "".join(
        r"\textsuperscript{" + part.replace("\\*", "*") + "}" if index % 2 else plain(part)
        for index, part in enumerate(parts)
    )


# The PDF metadata name the corresponding author.
PDF_AUTHOR = "José Iván González Jorge"


# Lines (of the body \baselineskip) a table may take and still move whole to the
# next page; a longer one starts at the top of a page, below at most a heading.
LONG_TABLE = 45
NEARLY_A_PAGE = 50


def cell_length(cell: str) -> float:
    """Printed width of a cell in characters; code (typewriter) is wider than text."""
    length = len(re.sub(r"[*`{}\\]", "", cell))
    return length * 1.15 if "`" in cell else length


def column_weights(rows: list[list[str]]) -> list[float]:
    """Relative column widths. When every column fits on the line at its natural
    width (longest body cell, or longest header word), the widths follow it and
    nothing wraps; otherwise they follow the square root of the longest cell, so
    wide text columns wrap and the table stays inside the text block."""
    columns = max(len(row) for row in rows)
    def at(row, column):
        return row[column] if column < len(row) else ""
    natural = [max([max((cell_length(word) for word in at(rows[0], column).split()), default=0)]
                   + [cell_length(at(row, column)) for row in rows[1:]]) + 1
               for column in range(columns)]
    if sum(natural) + 2 * columns <= 104:
        return [max(length, 3) for length in natural]
    lengths = [max(min(len(re.sub(r"[*`{}\\]", "", at(row, column))), 60) for row in rows)
               for column in range(columns)]
    return [max(length, 4) ** 0.5 for length in lengths]


def right_aligned(lines: list[str], columns: int) -> list[bool]:
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
            flags = [cell.endswith(":") and not cell.startswith(":") for cell in cells]
            return flags + [False] * (columns - len(flags))
    return [False] * columns


def table_lines(lines: list[str]) -> int:
    """Printed lines of a Markdown table, wrapped as table() sets its columns."""
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in lines]
    rows = [row for row in rows if not all(re.fullmatch(r":?-{2,}:?", cell) for cell in row)]
    if not rows:
        return 0
    weights = column_weights(rows)
    fractions = [weight / sum(weights) for weight in weights]
    return sum(max(math.ceil(len(re.sub(r"[*`{}\\]", "", cell)) / max(fraction * 110, 1)) or 1
                   for cell, fraction in zip(row, fractions)) for row in rows)


def table(lines: list[str], caption: str = "") -> str:
    rows = []
    for line in lines:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if all(re.fullmatch(r":?-{2,}:?", cell) for cell in cells):
            continue
        rows.append(cells)
    if not rows:
        return ""
    columns = max(len(row) for row in rows)
    for row in rows:
        row += [""] * (columns - len(row))
    # Column widths follow the square root of the longest cell, so wide text
    # columns wrap and the table stays inside the text block (no overflow).
    lengths = [
        max(min(len(re.sub(r"[*`{}\\]", "", row[column])), 60) for row in rows)
        for column in range(columns)
    ]
    weights = column_weights(rows)
    total = sum(weights)
    # With many columns the padding (2 x 3 pt per column) exceeds the 10 % left
    # free, so the widths share what remains of the line after the padding.
    if columns >= 9:
        widths = [rf"\dimexpr({weight / total:.3f}\linewidth-6pt)\relax" for weight in weights]
    else:
        widths = [rf"{0.9 * weight / total:.3f}\linewidth" for weight in weights]
    # Columns marked "---:" in the Markdown (counts) are set flush right.
    right = right_aligned(lines, columns)
    spec = ""
    for index, (width, flush) in enumerate(zip(widths, right)):
        # A flush-right count followed by flush-left text gets a wider gap.
        if index and right[index - 1] and not flush:
            spec += r"@{\hspace{14pt}}"
        spec += rf">{{\{'raggedleft' if flush else 'raggedright'}\arraybackslash}}p{{{width}}}"
    size = r"\footnotesize" if columns >= 4 or max(lengths) > 30 else r"\small"
    # Short tables move to the next page whole instead of splitting after the
    # header. The space kept counts the wrapped lines of the header and the
    # first rows: when they do not fit, longtable breaks before its first row
    # and repeats the header alone at the top of the next page.
    fractions = [weight / total for weight in weights]

    def lines_of(row: list[str]) -> int:
        return max(math.ceil(len(re.sub(r"[*`{}\\]", "", cell)) / max(fraction * 110, 1)) or 1
                   for cell, fraction in zip(row, fractions))

    head = sum(lines_of(row) for row in rows[:4])
    # A table must never start where it does not fit: when a table runs past
    # the foot of the page, TeX takes the page break at longtable's own start,
    # and longtable then prints its continuation header above the caption on
    # the next page. So \needspace keeps the whole table (it moves whole) or,
    # for a table longer than LONG_TABLE lines, nearly a page (it starts at the
    # top of a page; the text block holds about 56 lines).
    whole = sum(lines_of(row) for row in rows) + (math.ceil(len(caption) / 110) + 2 if caption else 2)
    keep = max(whole, head + (6 if caption else 4)) + 3
    keep = keep if keep <= LONG_TABLE else NEARLY_A_PAGE
    output = [
        rf"\needspace{{{keep}\baselineskip}}",
        r"\begin{center}" + size + r"\setlength{\tabcolsep}{3pt}",
        rf"\begin{{longtable}}{{{spec}}}",
    ]
    # A starred row end forbids a page break after the row: the caption, the
    # header and the first two rows stay together, so a table near the foot of a
    # page moves whole instead of leaving its header alone on either page.
    if caption:
        output.append(r"\caption*{\normalsize " + inline(caption) + r"}\\*[-2pt]")
    header = " & ".join(inline(cell) for cell in rows[0]) + r" \\*"
    # The header row repeats on every page a long table runs onto.
    output += [r"\toprule", header, r"\midrule", r"\endfirsthead",
               r"\toprule", header, r"\midrule", r"\endhead"]
    for number, row in enumerate(rows[1:]):
        end = r" \\*" if number < 2 and len(rows) > 4 else r" \\"
        output.append(" & ".join(inline(cell) for cell in row) + end)
    output += [r"\bottomrule", r"\end{longtable}", r"\end{center}"]
    return "\n".join(output)


def heading_space(lines: list[str], index: int, base: int) -> int:
    """Lines to keep free under a heading: enough for the table that follows it."""
    ahead = index + 1
    caption = 0
    # A "**Table N.**" caption may sit between the heading and its table.
    while ahead < len(lines) and (not lines[ahead].strip() or lines[ahead].strip().startswith("**Table")):
        if lines[ahead].strip():
            caption += math.ceil(len(lines[ahead].strip()) / 110) + 1
        ahead += 1
    block = []
    while ahead < len(lines) and lines[ahead].strip().startswith("|"):
        block.append(lines[ahead])
        ahead += 1
    rows = table_lines(block)
    if not rows:
        return base
    whole = caption + rows + 3
    # The heading keeps room for its table as table() does, plus its own lines.
    return base + (whole if whole <= LONG_TABLE else NEARLY_A_PAGE)


# JES: one column is 8.2 cm wide; every figure is generated at its final width.
COLUMN = "8.2cm"
# Height of the placeholder used while a figure file does not exist yet.
PLACEHOLDER_HEIGHT = {"figure1": "6.5cm", "figure2": "11cm", "figure3": "8cm", "figure4": "9cm",
                      "figureS1": "7.5cm", "figureS2": "9cm", "figureS3": "6cm", "figureS4": "7.5cm"}


def figure_block(name: str, caption: str, width: str | None = None, wrap: bool = False) -> str:
    """The figure at its final width, or a sized placeholder.

    A one-column figure marked ``wrap`` carries its caption beside it, so the
    text block's width beyond one journal column is not left empty.
    """
    width = width or COLUMN
    graphic = graphic_for(name, width)
    if wrap:
        # Caption beside the one-column figure: the text block is wider than
        # two journal columns, so the space next to the figure holds its caption.
        return (
            "\\begin{figure}[tbp]\n\\begin{minipage}[t]{" + width + "}\\vspace{0pt}\n" + graphic
            + "\n\\end{minipage}\\hfill\n\\begin{minipage}[t]{\\dimexpr\\linewidth-" + width + "-0.5cm\\relax}"
            + "\\vspace{0pt}\n\\caption{" + inline(caption) + "}\n\\end{minipage}\n\\end{figure}"
        )
    return (
        "\\begin{figure}[tbp]\n\\centering\n" + graphic + "\n"
        + "\\caption{" + inline(caption) + "}\n\\end{figure}"
    )


def graphic_for(name: str, width: str) -> str:
    """The figure file (JES figures first), or a placeholder of the planned size."""
    for folder, suffix in ((FIGURES.parent / "jes", ".pdf"), (FIGURES, ".pdf"), (FIGURES, ".png")):
        path = folder / f"{name}{suffix}"
        if path.exists():
            return rf"\includegraphics[width={width}]{{{path}}}"
    height = PLACEHOLDER_HEIGHT.get(name, "7cm")
    return rf"\fbox{{\parbox[c][{height}][c]{{{width}}}{{\centering\itshape {escape(name)}}}}}"


def figure_pair(first: tuple[str, str], second: tuple[str, str]) -> str:
    """Two one-column figures side by side in one float, each with its caption below."""
    halves = []
    for name, caption in (first, second):
        halves.append(
            "\\begin{minipage}[t]{" + COLUMN + "}\\vspace{0pt}\\centering\n" + graphic_for(name, COLUMN)
            + "\n\\caption{" + inline(caption) + "}\n\\end{minipage}"
        )
    return "\\begin{figure}[tbp]\n" + "\\hfill\n".join(halves) + "\n\\end{figure}"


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
        if stripped.startswith("**") and stripped.endswith("**") and not author and not stripped.startswith("**Table"):
            author = stripped[2:-2].strip()
            index += 1
            continue
        if stripped.startswith("*") and stripped.endswith("*") and not stripped.startswith("**"):
            value = affiliated(stripped[1:-1].strip())
            note = value if not note else note + r"\\" + "\n" + value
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
            body.append(rf"\needspace{{{heading_space(lines, index, 4)}\baselineskip}}\subsection{{" + inline(stripped[4:].strip()) + "}")
            index += 1
            continue
        if stripped.startswith("## "):
            body.append(rf"\needspace{{{heading_space(lines, index, 5)}\baselineskip}}\section{{" + inline(stripped[3:].strip()) + "}")
            index += 1
            continue
        pair_match = re.fullmatch(r"\[\[FIGURE (\S+) pair \| (.*)\]\]", stripped)
        if pair_match:
            ahead = index + 1
            while ahead < len(lines) and not lines[ahead].strip():
                ahead += 1
            second = re.fullmatch(r"\[\[FIGURE (\S+) pair \| (.*)\]\]", lines[ahead].strip()) if ahead < len(lines) else None
            if not second:
                raise SystemExit(f"figure {pair_match.group(1)}: a 'pair' figure needs a second one right after it")
            body.append(figure_pair((pair_match.group(1), pair_match.group(2)), (second.group(1), second.group(2))))
            index = ahead + 1
            continue
        figure_match = re.fullmatch(r"\[\[FIGURE (\S+)( wrap)?(?: width=(\S+))? \| (.*)\]\]", stripped)
        if figure_match:
            body.append(figure_block(figure_match.group(1), figure_match.group(4), figure_match.group(3),
                                     wrap=bool(figure_match.group(2))))
            index += 1
            continue
        # A caption is a bold "Table N." line, optionally followed by plain text.
        caption_match = re.fullmatch(r"\*\*(Table S?[0-9]+[a-z]?\..*?)\*\*(.*)", stripped)
        if caption_match:
            ahead = index + 1
            while ahead < len(lines) and not lines[ahead].strip():
                ahead += 1
            if ahead < len(lines) and lines[ahead].strip().startswith("|"):
                block = []
                index = ahead
                while index < len(lines) and lines[index].strip().startswith("|"):
                    block.append(lines[index])
                    index += 1
                body.append(table(block, "**" + caption_match.group(1) + "**" + caption_match.group(2)))
                continue
        if stripped.startswith("```"):
            block = []
            index += 1
            while index < len(lines) and not lines[index].strip().startswith("```"):
                block.append(lines[index])
                index += 1
            index += 1
            body.append("{\\footnotesize\n\\begin{verbatim}\n" + "\n".join(block) + "\n\\end{verbatim}\n}")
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
                or following.startswith(("#", "|", "- ", "> ", "---", "$$", "```"))
                or re.match(r"^\d+\.\s", following)
            ):
                break
            paragraph.append(following)
            index += 1
        body.append(inline(" ".join(paragraph)))
    if in_abstract:
        body.append(r"\end{abstract}")
    return title, author, note + "\n" + "\n".join(body)


FIGURE_LIST = (
    ("fig01_framework", "How a spectrum becomes a report. A, the three data scopes of the pipeline: measurement quality (green) is judged on the full spectrum before any split; modelling (blue) uses only the training subset of a deterministic 20 \\% split; evaluation (pink) uses only the held-out points; the decision state (orange) is the report's verdict. B, the validity cascade, where the first check that holds sets the state and a spectrum that passes all nine is Resolved, and the consensus axis, evaluated separately across seeds (Table 3)."),


    ("fig02_stability", "Multiseed stability of 100 battery spectra over 20 seeds, 1 024 starts per seed, in quick mode (reduced library budget, no structural enumeration). A, the share of spectra whose raw Top-1, raw Top-5 and policy Top-5 are identical in all 20 seeds. B, the Jaccard overlap of the raw Top-5 sets, averaged over seed pairs; the dashed line is the 0.80 stability gate. C, the entropy of the raw Top-1 choice across seeds (0 = the same model in every seed). D, the 3 088 ordered seed pairs whose selected circuit changes (each of the 1 544 pairs of Table 4 counted in both directions), classified by cause: the selection of the first seed was not generated by the other seed, generated but not certified, or certified and ranked lower."),
    ("fig03_quadrant", "Topology and parameter stability of 100 batterydev500 spectra (noise-free) over 11 seeds. Each spectrum is placed on two questions: is its selected circuit the same in every seed (topology), and are the parameters of that circuit stable across seeds, with a median coefficient of variation of at most 0.5 (parameters)? Numbers are spectra."),

    ("fig04_top5", "Predictive spread versus held-out error for 1 779 splits with a defined spread (300 design spectra in six splitting schemes). A, each point is one split: the spread (x) is the largest disagreement among the five models on held-out frequencies, and the error (y) is the relative RMSE on those frequencies. B, the spread for each scheme; boxes show the median and quartiles, and outliers are not drawn. The spread is a descriptive disagreement of the five models, not a confidence interval."),
    ("fig05_identifiability", "Parameter states for 6 439 parameters of 750 models (150 spectra, five Top-5 circuits each). A, each parameter receives one state; the cross-topology flag (\\texttt{topology\\_dependent} in the report) is a parameter-level flag that does not enter the validity cascade and is distinct from the spectrum-level \\texttt{TopologyDependent} validity state of Table 3. B, success rates of bootstrap resampling and of the profile likelihood, by rank in the AICc order (1 = best model)."),
    ("fig06_external", "External controls. A, equation check: the maximum relative complex error for each element against the $10^{-6}$ tolerance (dashed line). B, same-topology fitting: all three tools fit every spectrum. C, harmonised ranking of 147 synthetic spectra: the same seven candidates and stored fits of the released engine, ranked by the minimum-RMSE rule for both tools and, for EIS-Infer, by AICc. No comparison of each tool's own workflow, budget or speed is reported (supplementary material, S12)."),

    ("fig07_drt", "Candidate-source ablation on 304 synthetic spectra. A, the share of spectra whose generating circuit is the top model, or is in the Top-5, with and without DRT candidates. B, median run time per spectrum. DRT adds candidates; it is not a test of mechanism."),
    ("fig08_confirmation", "Coverage and prediction error of the four re-evaluation sets and of the two measured parts of the sealed test. A, report coverage, the share of spectra that receive a model set and a reason code (not the share that is \\texttt{Resolved}); B, the median relative RMSE on held-out points. Grey: the first re-evaluation set and set A (supplementary material); green: the reported re-evaluation endpoints, sets B and C, opened during development; orange: the sealed test, part M (unseen spectra of two measured banks) and part U (unseen spectra of 19 further measured banks), opened once. The dashed lines are the coverage target of 90 \\% and the error gate, a median relative RMSE of at most $8.9 \\times 10^{-3}$, 1.5 times the design median."),
    ("fig09_physical", "A measured Randles dummy cell of the physical-circuit test (D1, \\texttt{r-1kohm}, primary run). A, Nyquist plot of the measurement with the default engine's Top-1, \\texttt{L0-R0-p(R1,CPE1)-p(R2,CPE2)}, and the built network \\texttt{R0-p(R1,C1)}, which the instrument-accuracy mode selects; the curves coincide at this scale. B, relative residual of the two fits by frequency: the built network, ranked 23rd of 26 by default, has a systematic residual that is largest above 1 kHz; its root-mean-square value ($1.8 \\times 10^{-3}$) is within the declared relative accuracy floor (0.3 \\%, dashed), although single points exceed it, and several times the Lin-KK residual that measures the noise (dotted); the default Top-1 fits to the noise level ($4.0 \\times 10^{-4}$). C, the schematic and the two selections with their fitted values (CPE coefficients omitted here; every parameter is in supplementary material, S21): the default Top-1 adds a series inductance (L0) and a small arc (R1, below 5 \\% of the built resistance) to the schematic; the percentages are the errors of the mode's elements from the nominal values."),


)


CASE_FIGURE = (
    "fig_case_nyquist_bode",
    "One real spectrum (galeotti-lipo, LiPO\\_2-c020-s009) read through the report. A, Nyquist plot of the "
    "measured points with the fits of the three best circuits (relative RMSE in the legend); the first two "
    "circuits give the same response, so their curves coincide in B and C. B, relative residual of each fit at the measured frequencies. C, "
    "difference in |Z| of each circuit from the primary model, inside the measured band (shaded) and one decade "
    "beyond it; the maximum divergence in the title is relative to the three curves' mean. D, parameters of the "
    "primary model (values from the stored production report) with their states from the identifiability "
    "campaign; the cross-topology flag is the parameter-level flag of Figure 4.",
)


def figure_appendix() -> str:
    v32 = FIGURES
    if v32.is_dir():
        output = [r"\clearpage\appendix\section*{Figures}"]
        for name, caption in FIGURE_LIST:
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


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--with-appendices", action="store_true")
    parser.add_argument("--supplement", action="store_true", help="number figures S1, S2, ...")
    parser.add_argument(
        "--references",
        type=Path,
        default=None,
        help="reference catalogue to number from (default paper/references.json)",
    )
    parser.add_argument(
        "--captions",
        type=Path,
        default=None,
        help="JSON {figure name: caption} replacing the default captions",
    )
    parser.add_argument(
        "--title-source",
        type=Path,
        default=None,
        help="manuscript whose title a supplement carries (default paper/MANUSCRIPT.md)",
    )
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
    catalogue = references.load(args.references) if args.references else None
    catalogue = references.local(source, catalogue)
    source = references.render(source, catalogue)
    title, author, body = convert(source)
    if "[[REFERENCES]]" in body:
        reference_body = convert(references.bibliography(catalogue))[2]
        body = body.replace("[[REFERENCES]]", reference_body)
    overrides = json.loads(args.captions.read_text(encoding="utf-8")) if args.captions else {}
    figure_list = [(name, overrides.get(name, caption)) for name, caption in FIGURE_LIST]
    for index, (name, caption) in enumerate(figure_list, 1):
        path = FIGURES / f"{name}.png"
        if not path.exists():
            continue
        # Figure 1 carries the whole framework; it gets a page of its own.
        placement, width, height = ("p", "1.0", "0.82") if index == 1 else ("htbp", "0.95", "0.52")
        block = (
            f"\\begin{{figure}}[{placement}]\n\\centering\n"
            f"\\includegraphics[width={width}\\linewidth,height={height}\\textheight,keepaspectratio]{{{path}}}\n"
            f"\\caption{{{caption}}}\n"
            "\\end{figure}"
        )
        body = body.replace(f"[[FIG{index:02d}]]", block)
    # The real-spectrum case study is numbered in the text (Figure 2) but is not
    # part of FIGURE_LIST. Until its image exists, a placeholder keeps the
    # numbering and the caption in place.
    case_name, case_caption = CASE_FIGURE
    case_caption = overrides.get(case_name, case_caption)
    case_path = FIGURES / f"{case_name}.png"
    if case_path.exists():
        case_block = (
            "\\begin{figure}[htbp]\n\\centering\n"
            f"\\includegraphics[width=0.95\\linewidth,height=0.55\\textheight,keepaspectratio]{{{case_path}}}\n"
        )
    else:
        case_block = (
            "\\begin{figure}[htbp]\n\\centering\n"
            "\\fbox{\\parbox[c][0.4\\textheight][c]{0.85\\linewidth}{\\centering\\itshape "
            "Figure pending: the report of the real spectrum is not yet generated (xxxx).}}\n"
        )
    body = body.replace("[[FIGCASE]]", case_block + f"\\caption{{{case_caption}}}\n\\end{{figure}}")
    center = [r"{\Large\bfseries %s}" % escape(title)]
    pdf_title = title
    if args.supplement:
        manuscript = (args.title_source or ROOT / "paper" / "MANUSCRIPT.md").read_text(encoding="utf-8")
        pdf_title = f"{title}: {manuscript.splitlines()[0].lstrip('# ').strip()}"
    if author:
        center.append(r"{\large %s}" % affiliated(author))
    engine = "pdflatex" if shutil.which("pdflatex") else "tectonic"
    font_preamble = r"""\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\usepackage{newunicodechar}
\newunicodechar{ }{~}
\newunicodechar{—}{\textemdash}
\newunicodechar{–}{\textendash}
\newunicodechar{×}{\ensuremath{\times}}
\newunicodechar{±}{\ensuremath{\pm}}
\newunicodechar{→}{\ensuremath{\rightarrow}}
\newunicodechar{Δ}{\ensuremath{\Delta}}
\newunicodechar{↔}{\ensuremath{\leftrightarrow}}
\newunicodechar{≥}{\ensuremath{\geq}}
\newunicodechar{≤}{\ensuremath{\leq}}
\newunicodechar{⊃}{\ensuremath{\supset}}
\newunicodechar{⇒}{\ensuremath{\Rightarrow}}
\newunicodechar{−}{\ensuremath{-}}
\newunicodechar{χ}{\ensuremath{\chi}}
\newunicodechar{²}{\textsuperscript{2}}
\newunicodechar{…}{\ldots}
\newunicodechar{á}{\'a}
\newunicodechar{é}{\'e}
\newunicodechar{ö}{\"o}
\newunicodechar{Ω}{\ensuremath{\Omega}}
\newunicodechar{µ}{\ensuremath{\mu}}
\newunicodechar{∥}{\ensuremath{\parallel}}
\newunicodechar{‖}{\ensuremath{\parallel}}
\newunicodechar{μ}{\ensuremath{\mu}}
\newunicodechar{°}{\ensuremath{^{\circ}}}
\newunicodechar{φ}{\ensuremath{\phi}}
\newunicodechar{α}{\ensuremath{\alpha}}
\newunicodechar{í}{\'{\i}}
\newunicodechar{ä}{\"a}
\newunicodechar{à}{\`a}
\newunicodechar{ò}{\`o}
\newunicodechar{ü}{\"u}
\newunicodechar{ß}{\ss{}}
\newunicodechar{š}{\v{s}}
\newunicodechar{Š}{\v{S}}
\newunicodechar{č}{\v{c}}
\newunicodechar{Č}{\v{C}}
\newunicodechar{ć}{\'c}
\newunicodechar{Ć}{\'C}
\newunicodechar{ž}{\v{z}}
\newunicodechar{Ž}{\v{Z}}
\newunicodechar{đ}{\dj{}}
\newunicodechar{ů}{\r{u}}
\newunicodechar{ř}{\v{r}}
\newunicodechar{ě}{\v{e}}
\newunicodechar{ý}{\'y}
\newunicodechar{ó}{\'o}
\newunicodechar{ú}{\'u}
\newunicodechar{ñ}{\~n}
\newunicodechar{ç}{\c{c}}
\newunicodechar{è}{\`e}
\newunicodechar{ê}{\^e}
\newunicodechar{ô}{\^o}
\newunicodechar{ő}{\H{o}}
\newunicodechar{ł}{\l{}}
\newunicodechar{ń}{\'n}
\newunicodechar{ś}{\'s}
\newunicodechar{ź}{\'z}
\newunicodechar{ż}{\.z}
\newunicodechar{ą}{\k{a}}
\newunicodechar{ę}{\k{e}}
\newunicodechar{ï}{\"i}
\newunicodechar{ë}{\"e}
\newunicodechar{â}{\^a}
\newunicodechar{î}{\^i}
\newunicodechar{ã}{\~a}
\newunicodechar{õ}{\~o}
\newunicodechar{Á}{\'A}
\newunicodechar{É}{\'E}
\newunicodechar{Ö}{\"O}
\newunicodechar{Ü}{\"U}
\newunicodechar{Ä}{\"A}
\newunicodechar{ø}{\o{}}
\newunicodechar{å}{\aa{}}
\newunicodechar{æ}{\ae{}}"""
    preamble = (r"""
\documentclass[10pt]{article}
\usepackage[letterpaper,margin=0.85in]{geometry}
__FONT_PREAMBLE__
\usepackage{amsmath,amssymb}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{needspace}
\usepackage{array}
\usepackage{graphicx}
\usepackage[font=small,labelfont=bf]{caption}
\usepackage[hidelinks]{hyperref}
\hypersetup{pdftitle={__PDF_TITLE__},pdfauthor={__PDF_AUTHOR__}}
% A fixed trailer /ID: pdfTeX otherwise derives it from the temporary path.
\ifdefined\pdftrailerid\pdftrailerid{__PDF_TITLE__}\fi
\usepackage{microtype}
% No hanging punctuation in the monospace font: a hung period reads as overflow.
\SetProtrusion[name=lmtt-none]{encoding=T1,family=lmtt}{. = {,0}, / = {,0}, - = {,0}, {,} = {,0}, ) = {,0}}
% Long code spans (circuit strings) may otherwise overrun the margin.
\setlength{\emergencystretch}{6em}
\setlength{\parindent}{0pt}
\setlength{\parskip}{6pt}
% The Markdown headings carry their own numbers ("2.14 ...", "S19. ...").
\setcounter{secnumdepth}{0}
\begin{document}
\begin{center}
""" + r"\\[6pt]".join(center) + r"""
\end{center}
\vspace{1em}
""").replace("__FONT_PREAMBLE__", font_preamble).replace("__PDF_TITLE__", pdf_title).replace(
        "__PDF_AUTHOR__", PDF_AUTHOR
    )
    # Supporting-information figures are numbered S1, S2, ...
    prefix = "\\renewcommand{\\thefigure}{S\\arabic{figure}}\n" if args.supplement else ""
    document = preamble + prefix + body
    document += "\n\\end{document}\n"
    if args.tex is not None:
        args.tex.parent.mkdir(parents=True, exist_ok=True)
        args.tex.write_text(document, encoding="utf-8")
    with tempfile.TemporaryDirectory() as directory:
        tex_path = Path(directory) / "manuscript.tex"
        tex_path.write_text(document, encoding="utf-8")
        environment = paper_date.environment()
        if engine == "tectonic":
            process = subprocess.run(
                ["tectonic", "--keep-logs", str(tex_path)],
                cwd=directory,
                capture_output=True,
                text=True,
                timeout=600,
                env=environment,
            )
        else:
            process = None
            for _ in range(2):
                process = subprocess.run(
                    [
                        engine,
                        "-interaction=nonstopmode",
                        "-halt-on-error",
                        "-output-directory",
                        directory,
                        str(tex_path),
                    ],
                    cwd=directory,
                    capture_output=True,
                    text=True,
                    errors="replace",
                    timeout=600,
                    env=environment,
                )
                if process.returncode != 0:
                    break
        pdf_name = "manuscript.pdf"
        if process is None or process.returncode != 0:
            print((process.stdout if process else "")[-4000:])
            print((process.stderr if process else "")[-4000:])
            raise SystemExit("PDF compilation failed")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(Path(directory) / pdf_name, args.output)
    print(f"wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
