#!/usr/bin/env python3
"""Collect the JES submission files under names ECS accepts.

ECS file names may use only letters, numerals and underscores, with an
extension. The files are copied from their sources in the repository into
``paper/submission/upload/`` (ignored by git), and the highlights are written
as the separate Word file "Highlights" that ECS asks for.

    make submission
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
PAPER = ROOT / "paper"
OUT = PAPER / "submission" / "upload"
TEMPLATE = PAPER / "submission" / "templates" / "ECS-Research-Manuscript-Template.docx"
VALID = re.compile(r"[A-Za-z0-9_]+\.[a-z]+")

FILES = {
    "manuscript.pdf": PAPER / "MANUSCRIPT.pdf",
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
    subprocess.run(["pandoc", "--from", "markdown", "--to", "docx", "--reference-doc", str(TEMPLATE),
                    "-o", str(target)], input="\n".join(bullets) + "\n", text=True, check=True)


def main() -> int:
    if not shutil.which("pandoc"):
        raise SystemExit("pandoc is required")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    for name, source in FILES.items():
        if not source.is_file():
            raise SystemExit(f"missing {source.relative_to(ROOT)}")
        shutil.copy2(source, OUT / name)
    highlights(OUT / "Highlights.docx")
    bad = [p.name for p in OUT.iterdir() if not VALID.fullmatch(p.name)]
    if bad:
        raise SystemExit(f"file names ECS does not accept: {bad}")
    for path in sorted(OUT.iterdir()):
        print(f"{path.relative_to(ROOT)}  {path.stat().st_size:>10,d}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
