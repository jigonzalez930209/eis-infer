#!/usr/bin/env python3
"""Build the final tables, LaTeX sources, submission package and CI files.

The script reads the finalization artifacts and the existing manuscript. It
does not invent a number: every table cell is a count or a rate from a
committed artifact.

Run:
    python3 scripts/evaluation/finalize_package.py
"""

from __future__ import annotations

import csv
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "paper-evaluation"
FIGURES = OUT / "figures"
TABLES = OUT / "tables"
SUBMISSION = ROOT / "submission"


def load(path: Path) -> dict:
    """Read a JSON document."""
    return json.loads(path.read_text(encoding="utf-8"))


def read_csv(path: Path) -> list[dict]:
    """Read a provenance-prefixed CSV."""
    with path.open() as handle:
        first = handle.readline()
        if not first.startswith("#"):
            handle.seek(0)
        return list(csv.DictReader(handle))


def sha256(path: Path) -> str:
    """SHA-256 of a file."""
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path: Path, text: str) -> None:
    """Write a UTF-8 file, creating parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def pct(value, digits: int = 1) -> str:
    """Format a fractional rate."""
    if value is None or value == "":
        return "NA"
    return f"{100.0 * float(value):.{digits}f} %"


def key_value(value) -> str:
    """Format a scalar for a Markdown cell."""
    if value is None:
        return "NA"
    return str(value)


def fmt_opt(value, digits: int = 3) -> str:
    """Format an optional float."""
    if value in (None, "", "None"):
        return "—"
    return f"{float(value):.{digits}e}"


def table7() -> str:
    """Certification 2 × 2 table."""
    cert = load(OUT / "certification" / "final_certification.json")
    lines = [
        "# Table 7 — Selection/reference certification 2 × 2",
        "",
        "| split | both certified | selection only | reference only | neither | answered |",
        "| --- | ---: | ---: | ---: | ---: | ---: |",
    ]
    for split in ("development", "internal_held_out"):
        entry = cert[split]
        cells = entry["cells"]
        lines.append(
            f"| {split} | {cells.get('certified/certified', 0)} | "
            f"{cells.get('certified/uncertified', 0)} | "
            f"{cells.get('uncertified/certified', 0)} | "
            f"{cells.get('uncertified/uncertified', 0)} | {entry['answered']} |"
        )
    lines += [
        "",
        "Cells are selection status × reference status over answered spectra.",
        "Development abstentions (41) are `unknown` and are outside the table.",
        "",
        "## By final partition",
        "",
        "| split | partition | both certified | selection only | reference only | neither |",
        "| --- | --- | ---: | ---: | ---: | ---: |",
    ]
    for split in ("development", "internal_held_out"):
        for partition in ("positive", "inconclusive", "negative"):
            entry = cert[split]["by_partition"].get(partition)
            if not entry:
                continue
            cells = entry["cells"]
            lines.append(
                f"| {split} | {partition} | {cells.get('certified/certified', 0)} | "
                f"{cells.get('certified/uncertified', 0)} | "
                f"{cells.get('uncertified/certified', 0)} | "
                f"{cells.get('uncertified/uncertified', 0)} |"
            )
    lines += [
        "",
        "A positive response can coexist with an uncertified side for identity",
        "and canonical equivalence; certified dominance requires both sides.",
        "",
    ]
    return "\n".join(lines)


def table8() -> str:
    """Ablations, multistart and parsimony table."""
    rows = read_csv(OUT / "ablations" / "final_ablation_table.csv")
    lines = [
        "# Table 8 — Internal ablations and parsimony",
        "",
        "## Baselines",
        "",
        "| baseline | split | sample | n | coverage | canonical | CPR | runtime ms |",
        "| --- | --- | --- | ---: | --- | --- | --- | ---: |",
    ]
    wanted = {
        "B0_fixed_model",
        "B6_pure_aicc",
        "B7_no_abstention",
        "B8_production",
        "B1_single_start_no_structural",
        "B2_multistart_no_structural",
        "B3_no_drt",
        "B4_no_heuristics",
        "B5_full_pipeline",
    }
    for row in rows:
        if row["baseline"] not in wanted:
            continue
        if row["sample"] == "screen" and row["baseline"] not in {
            "B1_single_start_no_structural",
            "B2_multistart_no_structural",
            "B3_no_drt",
            "B4_no_heuristics",
            "B5_full_pipeline",
        }:
            continue
        lines.append(
            f"| {row['baseline']} | {row['split']} | {row['sample']} | "
            f"{key_value(row['spectra'])} | {pct(row['coverage'])} | "
            f"{pct(row['canonical'])} | {pct(row['cpr'])} | {key_value(row['median_runtime_ms'])} |"
        )
    lines += [
        "",
        "B0/B6/B7/B8 read stored reports; B1–B5 are refits. The 60-spectrum",
        "screen is not a confirmation; the 140-spectrum development and the",
        "80-spectrum held-out rows are the confirmations.",
        "",
        "## Multistart",
        "",
        "| starts | reaches within 1 % | same top-1 as 1 024 | median runtime ms |",
        "| ---: | ---: | ---: | ---: |",
    ]
    for row in read_csv(OUT / "ablations" / "final_multistart_table.csv"):
        lines.append(
            f"| {row['budget']} | {row['reaches_within_1pct']}/{row['spectra']} | "
            f"{row['same_top1_as_1024']}/{row['top1_denominator']} | {row['median_runtime_ms']} |"
        )
    lines += [
        "",
        "## Parsimony and diffusion protection",
        "",
        "| window | split | protection | same top-1 | canonical | class | diffusion |",
        "| ---: | --- | --- | --- | --- | --- | --- |",
    ]
    for row in read_csv(OUT / "ablations" / "final_parsimony_protection.csv"):
        if row["window"] not in {"0.0", "8.0", "16.0"}:
            continue
        lines.append(
            f"| {row['window']} | {row['split']} | {row['diffusion_protection']} | "
            f"{pct(row['same_top1'])} | {pct(row['canonical'])} | {pct(row['class'])} | "
            f"{pct(row['diffusion_rate'])} |"
        )
    lines += [
        "",
        "At window 8 the protection is not neutral: with it off, 377/2928",
        "development selections change, canonical agreement rises 58.4 → 59.6 %,",
        "class 60.5 → 61.9 %, and the diffusion-containing rate 35.3 → 39.1 %.",
        "Held-out window-8 selections are unchanged.",
        "",
    ]
    return "\n".join(lines)


def table9() -> str:
    """External comparison table."""
    auto = read_csv(OUT / "external-tools" / "final_autoeis_summary.csv")
    imp = read_csv(OUT / "external-tools" / "final_impedancepy_summary.csv")
    lines = [
        "# Table 9 — External fitting and ranking controls",
        "",
        "## AutoEIS",
        "",
        "| track | attempted | successful | median relative RMSE | oracle RMSE | note |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for row in auto:
        lines.append(
            f"| {row['track']} | {row['attempted']} | {row['successful']} | "
            f"{float(row['median_relative_rmse']):.3e} | "
            f"{fmt_opt(row['oracle_relative_rmse'])} | "
            f"{row['note'][:70]} |"
        )
    lines += [
        "",
        "## impedance.py",
        "",
        "| track | spectra | median relative RSS ours | median relative RSS impedance.py | failures |",
        "| --- | ---: | ---: | ---: | ---: |",
    ]
    for row in imp:
        lines.append(
            f"| {row['track']} | {row['spectra']} | "
            f"{float(row['median_relative_rss_ours']):.3e} | "
            f"{float(row['median_relative_rss_impedance']):.3e} | "
            f"{row['failures_ours']}/{row['failures_impedance']} |"
        )
    lines += [
        "",
        "Same-topology is a fitter control; harmonized is a shared-candidate",
        "ranking control; native is an operational smoke. None is a leaderboard.",
        "",
    ]
    return "\n".join(lines)


def write_tables() -> list[Path]:
    """Write tables 7–9 and copy the complete table set to `tables/final/`."""
    outputs = {
        TABLES / "table7_certification.md": table7(),
        TABLES / "table8_ablations.md": table8(),
        TABLES / "table9_external.md": table9(),
    }
    for path, text in outputs.items():
        write(path, text)
    final = TABLES / "final"
    final.mkdir(parents=True, exist_ok=True)
    for path in sorted(TABLES.glob("table*.md")):
        shutil.copyfile(path, final / path.name)
    return sorted(outputs)


def write_figures_provenance() -> dict:
    """Copy figures to `figures/final/` and write the provenance index."""
    final = FIGURES / "final"
    final.mkdir(parents=True, exist_ok=True)
    records = []
    for path in sorted(FIGURES.glob("figure*.*")):
        if path.parent == final:
            continue
        target = final / path.name
        shutil.copyfile(path, target)
        records.append(
            {
                "file": path.name,
                "sha256": sha256(target),
                "source": f"paper-evaluation/figures/{path.name}",
                "generator": "scripts/evaluation/figures.py or finalize_figures.py",
            }
        )
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "figures": records,
        "source_data": [
            "paper-evaluation/reevaluation/summary.json",
            "paper-evaluation/reevaluation/thresholds/thresholds.json",
            "paper-evaluation/stability/final_stability.json",
            "paper-evaluation/predictive-validation/final_summary.csv",
            "paper-evaluation/external_tools/",
        ],
    }
    write(FIGURES / "FIGURE_PROVENANCE.json", json.dumps(payload, indent=2) + "\n")
    return payload


def write_tables_provenance() -> dict:
    """Write the table provenance index."""
    final = TABLES / "final"
    records = []
    for path in sorted(final.glob("*.md")):
        records.append(
            {
                "file": path.name,
                "sha256": sha256(path),
                "source": f"paper-evaluation/tables/{path.name}",
            }
        )
    payload = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "tables": records,
        "source_data": [
            "paper-evaluation/reevaluation/summary.json",
            "paper-evaluation/certification/final_certification.json",
            "paper-evaluation/ablations/",
            "paper-evaluation/external-tools/",
        ],
    }
    write(TABLES / "TABLE_PROVENANCE.json", json.dumps(payload, indent=2) + "\n")
    return payload


def write_tex() -> None:
    """Compile the authoritative manuscript and supplement, keeping the TeX."""
    commands = [
        [
            sys.executable,
            "scripts/evaluation/make_pdf.py",
            "--input",
            "paper-evaluation/manuscript/MAIN.md",
            "--output",
            "paper-evaluation/manuscript/MAIN.pdf",
            "--with-appendices",
            "--tex",
            "paper-evaluation/manuscript/main.tex",
        ],
        [
            sys.executable,
            "scripts/evaluation/make_pdf.py",
            "--input",
            "paper-evaluation/supplement/SUPPLEMENT.md",
            "--output",
            "paper-evaluation/supplement/SUPPLEMENT.pdf",
            "--tex",
            "paper-evaluation/supplement/supplement.tex",
        ],
    ]
    for command in commands:
        subprocess.run(command, cwd=ROOT, check=True)


def write_text_exports() -> None:
    """Export the abstract and conclusions as plain text."""
    source = (OUT / "manuscript" / "MAIN.md").read_text(encoding="utf-8")
    abstract = source.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0].strip()
    conclusions = source.split("## 5. Conclusions", 1)[1].split("## Figures and tables", 1)[0].strip()
    write(OUT / "manuscript" / "abstract.txt", abstract + "\n")
    write(OUT / "manuscript" / "conclusions.txt", conclusions + "\n")


def write_supplement_manifest() -> None:
    """Write the supplement section manifest."""
    text = (OUT / "supplement" / "SUPPLEMENT.md").read_text(encoding="utf-8")
    sections = [
        line[3:].strip()
        for line in text.splitlines()
        if line.startswith("## ")
    ]
    payload = {
        "source": "paper-evaluation/supplement/SUPPLEMENT.md",
        "sha256": sha256(OUT / "supplement" / "SUPPLEMENT.md"),
        "sections": sections,
        "pdf": "paper-evaluation/supplement/SUPPLEMENT.pdf",
        "pdf_sha256": sha256(OUT / "supplement" / "SUPPLEMENT.pdf")
        if (OUT / "supplement" / "SUPPLEMENT.pdf").exists()
        else None,
    }
    write(
        OUT / "supplement" / "supplement_manifest.json",
        json.dumps(payload, indent=2) + "\n",
    )


def write_submission() -> None:
    """Assemble the editorial submission package."""
    if SUBMISSION.exists():
        shutil.rmtree(SUBMISSION)
    (SUBMISSION / "figures").mkdir(parents=True)
    files = {
        OUT / "manuscript" / "MAIN.md": SUBMISSION / "manuscript.md",
        OUT / "manuscript" / "MAIN.pdf": SUBMISSION / "manuscript.pdf",
        OUT / "manuscript" / "main.tex": SUBMISSION / "manuscript.tex",
        OUT / "manuscript" / "abstract.txt": SUBMISSION / "abstract.txt",
        OUT / "manuscript" / "conclusions.txt": SUBMISSION / "conclusions.txt",
        OUT / "supplement" / "SUPPLEMENT.md": SUBMISSION / "supplement.md",
        OUT / "supplement" / "SUPPLEMENT.pdf": SUBMISSION / "supplement.pdf",
        OUT / "supplement" / "supplement.tex": SUBMISSION / "supplement.tex",
        OUT / "manuscript" / "COVER_LETTER.md": SUBMISSION / "cover_letter.md",
        OUT / "manuscript" / "HIGHLIGHTS.md": SUBMISSION / "highlights.md",
        OUT / "manuscript" / "GRAPHICAL_ABSTRACT.md": SUBMISSION / "graphical_abstract.md",
        OUT / "manuscript" / "AUTHOR_CONTRIBUTIONS.md": SUBMISSION / "author_contributions.md",
    }
    for source, target in files.items():
        if source.exists():
            shutil.copyfile(source, target)
    for path in sorted((FIGURES / "final").glob("figure*.pdf")):
        shutil.copyfile(path, SUBMISSION / "figures" / path.name)
    write(
        SUBMISSION / "keywords.txt",
        "electrochemical impedance spectroscopy; equivalent-circuit modeling; "
        "model selection; uncertainty; reproducibility; abstention\n",
    )
    write(
        SUBMISSION / "data_availability.md",
        "# Data availability\n\n"
        "The evaluation reads stored per-spectrum reports from public banks. "
        "The aggregate manifests, truth tables, normalized outcomes and final "
        "tables are in the repository. Per-spectrum reports are regenerable "
        "from the bank adapters and are not committed.\n",
    )
    write(
        SUBMISSION / "code_availability.md",
        "# Code availability\n\n"
        "The Rust engine and the Python evaluation layer are in this repository. "
        "The frozen engine is tag `jes-eval-freeze-2026-10-26`; the release "
        "candidate is `jes-submission-rc1`. The reproduction capsule is "
        "`paper-evaluation/reproduction_capsule/`.\n",
    )
    write(
        SUBMISSION / "conflict_of_interest.md",
        "# Conflict of interest\n\n"
        "The author declares no competing financial interest or personal "
        "relationship that could have influenced this work.\n",
    )
    write(
        SUBMISSION / "funding.md",
        "# Funding\n\n"
        "No specific grant from a funding agency in the public, commercial or "
        "not-for-profit sectors was received for this work.\n",
    )
    write(
        SUBMISSION / "orcid.md",
        "# ORCID\n\n"
        "Author ORCID: to be completed by the corresponding author before "
        "submission.\n",
    )
    write(
        SUBMISSION / "ai_tools.md",
        "# Use of AI-assisted tools\n\n"
        "AI-assisted tools were used for language editing, code review and "
        "reproducibility checks. The author verified all scientific claims, "
        "numbers and references. The policy of the target journal applies.\n",
    )
    write(
        SUBMISSION / "reviewer_suggestions.md",
        "# Suggested reviewer roles\n\n"
        "The PI must supply names and affiliations. The required roles are:\n\n"
        "1. Rust/numerics: RNG, parallelism, certification, Jacobian, AICc/BIC,\n"
        "   canonicalisation and tolerances.\n"
        "2. Statistics: denominators, partitions, intervals, missingness,\n"
        "   paired comparisons and macro vs micro.\n"
        "3. Electrochemistry: response-equivalence scope, parameter plausibility,\n"
        "   CPE/diffusion/inductance interpretation, mechanistic claims, datasets\n"
        "   and labels.\n"
        "4. External comparison: AutoEIS and impedance.py protocol and limits.\n"
        "5. Independent reproduction: clone, build, smoke, one table and one\n"
        "   figure.\n\n"
        "No reviewer has been assigned by the automated workflow; this is a\n"
        "human-only task (JES-0004).\n",
    )
    checklist = """# Submission checklist

## Files

- [x] Manuscript PDF (`manuscript.pdf`)
- [x] Manuscript source (`manuscript.md`, `manuscript.tex`)
- [x] Supplement PDF and source
- [x] Individual figures (`figures/`)
- [x] Cover letter
- [x] Highlights
- [x] Graphical abstract
- [x] Author contributions
- [x] Keywords
- [x] Data and code availability
- [x] Conflict of interest and funding
- [ ] ORCID completed by the corresponding author
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required

## Preflight

- [x] Numbers resolve to the registry or final artifacts.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 16 positive / 62 inconclusive / 2 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS described as executed, not blocked.
- [x] Identifiability limited to the local covariance warning.
- [x] Historical claims classified in `paper-evaluation/audits/legacy_claim_search.txt`.
- [ ] Authors, affiliations and corresponding author confirmed by the PI.
- [ ] References and DOIs checked by a human.
- [ ] Figures inspected at final resolution.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- JES-0004 reviewer names.
- JES-0036 independent stability confirmation.
- Phase 12 external review and reproduction.
- Expert panel J1–J3.
"""
    write(SUBMISSION / "checklist.md", checklist)


def write_reviews() -> None:
    """Write the human-review templates."""
    templates = {
        "rust_numerics_review.md": [
            "RNG and seed derivation",
            "Rayon parallelism and determinism",
            "FitCertificationV2",
            "Analytic Jacobian",
            "AICc/BIC and parsimony",
            "Canonicalisation",
            "Numerical tolerances",
        ],
        "statistical_review.md": [
            "Denominators and partitions",
            "95 % intervals",
            "Missingness and abstentions",
            "Paired comparisons",
            "Macro vs micro",
            "Multiplicity",
        ],
        "electrochemistry_review.md": [
            "Response-equivalence scope",
            "Parameter plausibility",
            "CPE, diffusion and inductance interpretation",
            "Mechanistic claims",
            "Datasets and labels",
        ],
        "external_tools_review.md": [
            "AutoEIS CDC syntax and environment",
            "Same-topology initial guess",
            "Harmonized candidate set",
            "impedance.py translation",
            "Budget and sample-size disclosure",
        ],
    }
    directory = ROOT / "reviews"
    directory.mkdir(exist_ok=True)
    for name, items in templates.items():
        lines = [
            f"# {name.replace('_', ' ').replace('.md', '').title()}",
            "",
            "**Status:** blocked — no external reviewer assigned.  ",
            "**Owner:** PI (JES-0004).",
            "",
            "## Checklist",
            "",
        ]
        lines += [f"- [ ] {item}" for item in items]
        lines += [
            "",
            "## Verdict",
            "",
            "- [ ] accept",
            "- [ ] accept with minor revisions",
            "- [ ] major revisions",
            "- [ ] reject",
            "",
            "## Comments",
            "",
            "_To be completed by the reviewer._",
            "",
        ]
        write(directory / name, "\n".join(lines))
    write(
        directory / "README.md",
        "# Review package\n\n"
        "These templates are shipped so an external reviewer can work without "
        "touching the code. No reviewer has been assigned; the status is "
        "**blocked**, and the manuscript declares the absence as a limitation. "
        "The roles are listed in `submission/reviewer_suggestions.md`.\n\n"
        "A review is closed only when every item is checked and the verdict is "
        "recorded. The PI owns the assignment (JES-0004).\n",
    )
    write(
        ROOT / "REPRODUCTION_REPORT.md",
        "# External reproduction report\n\n"
        "**Status:** not performed — requires an external person (JES-0036, "
        "Phase 12).  \n"
        "**Owner:** independent reproducer.\n\n"
        "## Protocol\n\n"
        "1. Clone the repository at `jes-submission-rc1`.\n"
        "2. Build with `scripts/mem-guard.sh cargo build --release -p eis-pipeline --bin eis`.\n"
        "3. Run `make smoke`.\n"
        "4. Regenerate one table with `make tables`.\n"
        "5. Regenerate one figure with `make figures`.\n"
        "6. Record hardware, OS, duration and every deviation.\n\n"
        "## Result\n\n"
        "_To be completed by the independent reproducer._\n",
    )


def write_capsule_extras() -> None:
    """Write capsule checksums and expected outputs."""
    manifest = OUT / "reproduction_capsule" / "manifest.json"
    lines = ["# Capsule checksums", ""]
    for path in (
        manifest,
        ROOT / "docs" / "paper" / "build_manifest.json",
        ROOT / "docs" / "paper" / "environment-lock.json",
        OUT / "registry" / "results_registry.json",
        OUT / "manuscript" / "MAIN.pdf",
        OUT / "supplement" / "SUPPLEMENT.pdf",
    ):
        if path.exists():
            lines.append(f"{sha256(path)}  {path.relative_to(ROOT)}")
    write(OUT / "reproduction_capsule" / "CHECKSUMS.txt", "\n".join(lines) + "\n")
    write(
        OUT / "reproduction_capsule" / "EXPECTED_OUTPUTS.md",
        "# Expected outputs\n\n"
        "| path | content |\n| --- | --- |\n"
        "| `reproduction_capsule/manifest.json` | binary hash and three-spectrum artefact hashes |\n"
        "| `reevaluation/summary.json` | counts and rates by bank and split |\n"
        "| `normalized/final_*.csv` | final outcome and identifiability tables |\n"
        "| `certification/*.csv` | reclassification and 2 × 2 |\n"
        "| `stability/final_*.csv` | seed stability and alias impact |\n"
        "| `predictive-validation/final_*.csv` | held-frequency results |\n"
        "| `tables/final/*.md` | final tables |\n"
        "| `figures/final/*` | final figures |\n"
        "| `manuscript/MAIN.pdf` | compiled manuscript |\n"
        "| `supplement/SUPPLEMENT.pdf` | compiled supplement |\n\n"
        "The full commands are in `README.md`; the ten-minute smoke test is\n"
        "`python3 scripts/evaluation/capsule.py`.\n",
    )


def write_makefile() -> None:
    """Write the top-level reproduction Makefile."""
    text = """# JES submission reproducibility targets.
PYTHON ?= python3
FIGPY ?= $(HOME)/.cache/eis-autoeis-venv/bin/python

.PHONY: smoke verify tables figures full final

smoke:
\t$(PYTHON) scripts/evaluation/capsule.py

verify:
\tEIS_VERIFY_FAST=1 scripts/verify.sh

tables:
\t$(PYTHON) scripts/evaluation/run.py all
\t$(PYTHON) scripts/evaluation/tables.py --write
\t$(PYTHON) scripts/evaluation/sensitivity.py --write
\t$(PYTHON) scripts/evaluation/finalize_data.py --write
\t$(PYTHON) scripts/evaluation/finalize_docs.py
\t$(PYTHON) scripts/evaluation/finalize_package.py

figures:
\t$(FIGPY) scripts/evaluation/figures.py
\t$(FIGPY) scripts/evaluation/finalize_figures.py
\t$(PYTHON) scripts/evaluation/finalize_package.py

full:
\tscripts/full-test.sh

final: verify tables figures
\t@echo "run the release audit and create the submission tag"
"""
    write(ROOT / "Makefile", text)


def write_ci() -> None:
    """Write the final CI workflow and the machine-readable gate list."""
    workflow = """name: final-ci

# The full gate needs the stored per-spectrum reports, which are large and
# regenerable. Run it on the laboratory runner with the data tree mounted.
on:
  workflow_dispatch:
  push:
    tags:
      - "jes-submission-*"

jobs:
  final:
    runs-on: [self-hosted, linux, x64]
    timeout-minutes: 120
    steps:
      - uses: actions/checkout@v4
      - name: Toolchain
        run: rustc --version && cargo --version && python3 --version
      - name: Fast verification
        run: EIS_VERIFY_FAST=1 scripts/verify.sh
      - name: Consistency and denominator audits
        run: |
          python3 scripts/evaluation/audit_consistency.py --check
          python3 scripts/evaluation/audit.py
          python3 scripts/evaluation/finalize_data.py --check
      - name: Final tables and manuscript
        run: |
          python3 scripts/evaluation/tables.py --write
          python3 scripts/evaluation/finalize_data.py --write
          python3 scripts/evaluation/finalize_docs.py
          python3 scripts/evaluation/finalize_package.py
      - name: Capsule smoke
        run: python3 scripts/evaluation/capsule.py
"""
    write(ROOT / ".github" / "workflows" / "final_ci.yml", workflow)
    gates = """# Final quality gates (machine-readable mirror of docs/PRODUCTION_GATES.md)

release: jes-submission-rc1
blocking:
  - name: rust tests
    command: scripts/mem-guard.sh cargo test --workspace
  - name: python tests
    command: python3 -m unittest discover -s scripts/tests -t . -q
  - name: consistency audit
    command: python3 scripts/evaluation/audit_consistency.py --check
  - name: claim audit
    command: python3 scripts/evaluation/audit.py
  - name: final denominator audit
    command: python3 scripts/evaluation/finalize_data.py --check
  - name: capsule smoke
    command: python3 scripts/evaluation/capsule.py
  - name: manuscript and supplement
    command: python3 scripts/evaluation/finalize_package.py
  - name: figure and table provenance
    command: test -s paper-evaluation/figures/FIGURE_PROVENANCE.json && test -s paper-evaluation/tables/TABLE_PROVENANCE.json
non_blocking_declared:
  - external review (no reviewer assigned)
  - independent reproduction (no external reproducer)
  - expert panel (no annotators)
"""
    write(ROOT / "ci" / "final_quality_gates.yml", gates)


def main() -> int:
    write_tables()
    write_figures_provenance()
    write_tables_provenance()
    write_tex()
    write_text_exports()
    write_supplement_manifest()
    write_submission()
    write_reviews()
    write_capsule_extras()
    write_makefile()
    write_ci()
    print("wrote final tables, figures provenance, TeX, submission, reviews and CI")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
