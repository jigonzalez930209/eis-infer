# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/jes/` (figures 1–4, PDF and TIFF)
- [x] `paper/EIS-INFER-complete.pdf` (manuscript and supplement)
- [x] `paper/submission/cover_letter.md` and `cover_letter.pdf` (`make paper`)
- [x] `paper/submission/highlights.md`
- [x] `paper/submission/keywords.md` (entered in the submission system, not the manuscript)
- [x] `paper/submission/graphical_abstract.md` and the separate image `GA_eis_infer.png` (600 dpi)
- [x] `paper/submission/author_contributions.md` (author statement: authors, affiliations, CRediT, declaration)
- [x] `paper/submission/code_availability.md`
- [x] `paper/submission/data_availability.md`
- [x] `paper/submission/conflict_of_interest.md`
- [x] Eduardo Mayo Yanes is listed without an affiliation, at his request.
- [ ] **Blocking:** CRediT roles of the four co-authors, confirmed by each author
- [ ] ORCID of every author (none invented)
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required (JES/ECS template)

## Preflight

- [x] Every number of the manuscript and supplement is a registry token resolved from `paper/evidence/frozen-engine/summary.json` (`scripts/paper/registry_build.py`, `registry_tokens.py --check`).
- [x] One engine throughout: frozen build `1dda2ea` (binary SHA-256 `d6e14a3c…92ba`).
- [x] Development and prospective sets labelled in Table 2; only the laboratory dummy cells and the reserved partition are prospective.
- [x] Acceptance criteria Q1 55 % ± 5 %, Q2 85 % ± 2 % stated, with the disclosure that they were adopted after the opening of the laboratory test (frozen values 75 % and 90 %).
- [x] AutoEIS comparison run step by step with its documented configuration; environment pinned.
- [x] Figures 2–4 generated from the evidence at 8.2 cm (`scripts/paper/frozen_figures.py`); graphical abstract from the same evidence.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- External review and reproduction.
- Expert panel.
