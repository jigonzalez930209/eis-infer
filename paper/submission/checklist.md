# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/final/` (SVG, PDF, PNG)
- [x] `paper/tables/final/` (12 tables)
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

- [x] Headline tokens and registry entries resolve to `paper/results_registry.json`; tables read the frozen evidence.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 45 positive / 9 inconclusive / 26 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS controls executed step by step; the one-call workflow is documented as unavailable in 0.0.44.
- [x] Identifiability reported per parameter and per topology; the local covariance warning is a screen, not a structural test.
- [x] Five authors, two affiliations, corresponding author and acknowledgments (UBA, CONICET) added; the PDF metadata name the corresponding author.
- [x] Numeric reference system and dataset citations added; [x] DOIs checked against doi.org, Crossref and DataCite on 2026-11-10 (two wrong DOIs corrected, four added).
- [x] Single normalized dataset DOI inserted in the manuscript, data availability, datasets README and CITATION.cff.
- [ ] Optional: ask Zenodo support to remove the seven superseded sector records (`corpus/legacy/DELETION-REQUEST.md`).
- [x] Figures inspected at final resolution; every figure keeps lettering of at least 1.6 mm at 8.2 cm (Figure 1, 2D and 8D were re-laid out).
- [x] Title, abstract and graphical abstract aligned: topological instability and parameter identifiability; predictive disagreement is reported as a descriptive envelope, not a decision axis.
- [x] `Resolved` threshold sensitivity recomputed from stored reports with the offline `reclassify` command (support window and fit limit).
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- External review and reproduction.
- Expert panel.
