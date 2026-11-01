# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/final/` (SVG, PDF, PNG)
- [x] `paper/tables/final/` (12 tables)
- [x] `paper/submission/cover_letter.md`
- [x] `paper/submission/highlights.md`
- [x] `paper/submission/graphical_abstract.md`
- [x] `paper/submission/author_contributions.md`
- [x] `paper/submission/code_availability.md`
- [x] `paper/submission/data_availability.md`
- [x] `paper/submission/conflict_of_interest.md`
- [ ] ORCID completed by the corresponding author (placeholder; no ORCID invented)
- [ ] Suggested reviewers completed by the PI
- [ ] Journal-specific LaTeX class, if required (JES/ECS template)

## Preflight

- [x] Headline tokens and registry entries resolve to `paper/results_registry.json`; tables read the frozen evidence.
- [x] No `physical non-inferiority` headline in the manuscript.
- [x] Held-out presented as 16 positive / 62 inconclusive / 2 negative.
- [x] Seed instability declared in the abstract and conclusions.
- [x] Uncertified references do not support primary dominance.
- [x] AutoEIS described as executed, not blocked.
- [x] Identifiability reported per parameter and per topology; the local covariance warning is a screen, not a structural test.
- [x] Authors, affiliation and corresponding author added (PI confirmation pending).
- [x] Numeric reference system and dataset citations added; [ ] DOIs checked by a human.
- [x] Single normalized dataset DOI inserted in the manuscript, data availability, datasets README and CITATION.cff.
- [ ] Optional: ask Zenodo support to remove the seven superseded sector records (`corpus/legacy/DELETION-REQUEST.md`).
- [ ] Figures inspected at final resolution.
- [ ] Track changes and comments removed.
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- Independent stability confirmation.
- External review and reproduction.
- Expert panel.
