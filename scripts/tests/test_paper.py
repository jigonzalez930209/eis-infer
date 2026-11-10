"""Tests for the public paper package."""

from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts" / "paper"))

import consistency  # noqa: E402
import references  # noqa: E402
import registry_tokens  # noqa: E402

sys.path.insert(0, str(ROOT))
from scripts.evaluation import reports  # noqa: E402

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

    def test_reference_markers_resolve(self) -> None:
        catalogue = references.load()
        for path in (ROOT / "paper" / "MANUSCRIPT.md", ROOT / "paper" / "SUPPLEMENT.md"):
            text = path.read_text(encoding="utf-8")
            self.assertEqual(references.unresolved(text, catalogue), [], path.name)

    def test_expected_figure_count(self) -> None:
        figures = sorted((ROOT / "paper" / "figures" / "final").glob("fig*.svg"))
        # fig01–fig09 plus the case-study figure (fig_case_nyquist_bode).
        self.assertEqual(len(figures), 10)

    def test_capsule_sources_exist(self) -> None:
        for name in ("spectrum-01", "spectrum-02", "spectrum-03"):
            self.assertTrue(
                (ROOT / "reproduction" / "data" / f"{name}.csv").is_file(), name
            )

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

    def test_registry_numerators_are_stored_or_derived(self) -> None:
        self.assertEqual(consistency.check_numerators(consistency.entries()), [])

    def test_registry_counts_are_not_retyped(self) -> None:
        self.assertEqual(consistency.check_retyped(consistency.entries()), [])

    def test_references_are_cited_in_order_of_appearance(self) -> None:
        self.assertEqual(consistency.check_references(), [])

    def test_structural_class_ignores_series_order(self) -> None:
        pairs = (
            ("L0-R0-p(R1,C1)", "R0-L0-p(R1,C1)"),
            ("R0-p(R1,C1)-p(R2,CPE2)", "p(R2,CPE2)-R0-p(R1,C1)"),
            ("R0-W1-p(R1,CPE1)", "p(R1,CPE1)-W1-R0"),
        )
        for first, second in pairs:
            self.assertEqual(reports.canonical(first), reports.canonical(second))
            self.assertEqual(reports.structural_class(first), reports.structural_class(second))

    def test_native_147_engine_evidence_matches_registry(self) -> None:
        import json

        registry = consistency.entries()
        engine = json.loads((ROOT / "paper/evidence/autoeis_native_147/engine_summary.json").read_text())
        self.assertEqual(registry["R-NATIVE-147-ENGINE"]["numerator"], engine["answered"])
        self.assertEqual(registry["R-NATIVE-147-ENGINE-TRUTH"]["numerator"], engine["canonical_matches"])


if __name__ == "__main__":
    unittest.main()
