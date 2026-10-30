"""Tests for the public paper package."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "paper"))

import registry_tokens  # noqa: E402

VERSION = re.compile(r"\b" + chr(86) + r"[0-9](?:\.[0-9]+)?\b|" + chr(86) + r"3_[0-9]")


class PaperPackageTest(unittest.TestCase):
    def test_registry_tokens_resolve(self) -> None:
        text = (ROOT / "paper" / "MANUSCRIPT.md").read_text(encoding="utf-8")
        missing = registry_tokens.unresolved(text, registry_tokens.load())
        self.assertEqual(missing, [])

    def test_required_artefacts_exist(self) -> None:
        required = (
            "paper/MANUSCRIPT.md",
            "paper/MANUSCRIPT.pdf",
            "paper/SUPPLEMENT.md",
            "paper/SUPPLEMENT.pdf",
            "paper/results_registry.json",
            "paper/FINAL_NUMBERS.md",
            "paper/tables/final/table01_datasets.md",
            "paper/figures/final/fig01_framework.svg",
            "reproduction/README.md",
        )
        for path in required:
            self.assertTrue((ROOT / path).is_file(), path)

    def test_no_project_version_labels(self) -> None:
        paths = list((ROOT / "paper").glob("*.md"))
        paths += list((ROOT / "paper" / "audits").glob("*.md"))
        paths += list((ROOT / "paper" / "tables" / "final").glob("*.md"))
        paths += list((ROOT / "docs").glob("*.md"))
        hits = []
        for path in paths:
            for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                if VERSION.search(line):
                    hits.append(f"{path.relative_to(ROOT)}:{number}")
        self.assertEqual(hits, [])


if __name__ == "__main__":
    unittest.main()
