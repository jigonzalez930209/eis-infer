#!/usr/bin/env python3
"""Collect the JES submission files under names ECS accepts.

ECS file names may use only letters, numerals and underscores, with an
extension. The files are copied from their sources in the repository into
``paper/submission/upload/`` (ignored by git), and the highlights are written
as the separate Word file "Highlights" that ECS asks for. The manuscript PDF
for review is converted from the Word manuscript with WordCraft
(``wordcraft-cli``), because ECS asks for "the source file that was used to
create the manuscript PDF file submitted for review" (author instructions 1.4).

    make submission
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PAPER = ROOT / "paper"
OUT = PAPER / "submission" / "upload"
TEMPLATE = PAPER / "submission" / "templates" / "ECS-Research-Manuscript-Template.docx"
VALID = re.compile(r"[A-Za-z0-9_]+\.[a-z]+")

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_docx  # noqa: E402
import paper_date  # noqa: E402

FILES = {
    "manuscript.docx": PAPER / "MANUSCRIPT.docx",
    "supplementary_material.pdf": PAPER / "SUPPLEMENT.pdf",
    "cover_letter.pdf": PAPER / "submission" / "cover_letter.pdf",
    "GA_eis_infer.png": PAPER / "submission" / "GA_eis_infer.png",
    **{f"figure{n}.tif": PAPER / "figures" / "jes" / f"figure{n}.tif" for n in range(1, 7)},
}


def highlights(target: Path) -> None:
    bullets = [line for line in (PAPER / "submission" / "highlights.md").read_text(encoding="utf-8").splitlines()
               if line.startswith("- ")]
    if not 3 <= len(bullets) <= 5 or any(len(b[2:]) > 85 for b in bullets):
        raise SystemExit("highlights: 3-5 bullets of at most 85 characters are required")
    # The format of the manuscript file: the ECS template with its body text style.
    with tempfile.TemporaryDirectory() as tmp:
        reference = make_docx.reference_doc(TEMPLATE, Path(tmp) / "reference.docx")
        subprocess.run(["pandoc", "--from", "markdown", "--to", "docx", "--reference-doc", str(reference),
                        "-o", str(target)], input="\n".join(bullets) + "\n", text=True, check=True,
                       env=paper_date.environment())
    make_docx.finish(target, title="Highlights")


def manuscript_pdf(target: Path) -> None:
    """The review PDF, converted from the Word source so that both are the same manuscript."""
    subprocess.run(["wordcraft-cli", "convert", str(PAPER / "MANUSCRIPT.docx"), str(target), "--strict"],
                   check=True, stdout=subprocess.DEVNULL)


def main() -> int:
    for tool in ("pandoc", "wordcraft-cli"):
        if not shutil.which(tool):
            raise SystemExit(f"{tool} is required")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name, source in FILES.items():
        if not source.is_file():
            raise SystemExit(f"missing {source.relative_to(ROOT)}")
        shutil.copy2(source, OUT / name)
    highlights(OUT / "Highlights.docx")
    manuscript_pdf(OUT / "manuscript.pdf")
    bad = [p.name for p in OUT.iterdir() if not VALID.fullmatch(p.name)]
    if bad:
        raise SystemExit(f"file names ECS does not accept: {bad}")
    for path in sorted(OUT.iterdir()):
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size:>10,d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
