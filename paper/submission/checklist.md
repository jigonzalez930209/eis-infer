# Submission checklist

## Files

- [x] `paper/MANUSCRIPT.pdf`
- [x] `paper/MANUSCRIPT.md`
- [x] `paper/SUPPLEMENT.pdf`
- [x] `paper/SUPPLEMENT.md`
- [x] `paper/figures/jes/` (figures 1–6, PDF and TIFF, 8.2 cm, 300 dpi as ECS requires, RGB; no letter below 7 pt, about 1.6 mm capital height; panel letters lowercase)
- [x] `paper/EIS-INFER-complete.pdf` (manuscript and supplement)
- [x] `paper/submission/cover_letter.md` and `cover_letter.pdf` (`make paper`; one page)
- [x] `paper/submission/highlights.md` (five bullets of at most 85 characters, no jargon or acronyms; uploaded as the Word file `Highlights.docx` in the ECS template style (author instructions 1.6); also in the cover letter, as the ECS template asks)
- [x] `paper/submission/keywords.md` (entered in the submission system, not the manuscript)
- [x] `paper/submission/graphical_abstract.md` and the separate image `GA_eis_infer.png` (600 dpi)
- [x] `paper/submission/author_contributions.md` (author statement: authors, affiliations, CRediT, declaration)
- [x] `paper/submission/code_availability.md`
- [x] `paper/submission/data_availability.md`
- [x] `paper/submission/conflict_of_interest.md`
- [x] Software archived at Zenodo (draft 25250501, DOI 10.5281/zenodo.25250501 reserved and cited; commit `95f7b3c`)
- [x] Eduardo Mayo Yanes is listed without an affiliation, at his request.
- [x] CRediT roles of all five authors, confirmed by each author (2026-12-16)
- [x] ORCID of the corresponding author (0009-0008-0561-3451); ECS takes it from the ScholarOne account, never from the manuscript (author instructions 3.1a)
- [ ] **Before submission:** ORCID of the co-authors (none invented)
- [ ] Suggested reviewers completed by the PI: verify current affiliations and add institutional emails (entered in the submission system from `suggested_reviewers.md`; the cover letter no longer lists them)
- [x] Journal template: ECS provides no LaTeX class and requires no template; the Word file uses the ECS research-manuscript template
- [x] Word source file `paper/MANUSCRIPT.docx` (`make docx`: pandoc with the ECS research-manuscript template in `paper/submission/templates/`; ECS styles by name, no duplicate or undefined styles; figures and tables where they are referenced, as the author instructions ask for the initial submission (1.3); equations numbered on their line; passes `wordcraft-cli validate`)
- [x] Potentiostat named as TEQ4Z only; no manufacturer given

- [x] Upload folder `paper/submission/upload/` (`make submission`): file names of letters, numerals and underscores only, as ECS requires
- [x] Data availability statement as the last paragraph of the Acknowledgments: the author instructions (1.2) list the only sections a manuscript includes, and "Data availability" is not one of them
- [x] Review PDF `upload/manuscript.pdf` converted from `MANUSCRIPT.docx` with WordCraft (`make submission`): ECS asks for "the source file that was used to create the manuscript PDF file submitted for review" (1.4); `paper/MANUSCRIPT.pdf` (LaTeX) stays the repository copy
- [x] Headings Method and Conclusion, as in the author instructions (1.2); the older template says Experimental and Conclusions
- [x] Acronyms defined at first use (RC, CI, pp; generative artificial intelligence written out); edited book cited with "Editors" as in the ECS examples
- [x] No ECS member, retired or deceased author to mark (*, r, †)
- [x] Figure S1 (Nyquist) marks labeled frequencies and has equal axes (ECS style for EIS plots)
- [ ] **Blocking:** every author, co-authors included, has an ECS ScholarOne account with an ORCID iD linked by the author in person
- [ ] Affiliation of Eduardo Mayo Yanes: the manuscript says "Independent researcher", the author statement says none; make them agree
- [x] AI disclosure in the Acknowledgments: tool and model (Claude Opus 5.5), version (claude-opus-5-5), provider (Anthropic) and use, as the ECS generative AI policy asks

## Preflight

- [x] Every result in the body text is a registry token resolved from `paper/evidence/engine/summary.json` and, for the calibrated reanalysis and the declared-accuracy rules, `paper/evidence/accuracy-window/` (`scripts/paper/registry_build.py`, `registry_tokens.py --check`); numbers written out (abstract, conclusions, highlights, cover letter, Tables S5 and S8–S11) were checked against the registry and the evidence (`paper/audits/REVIEW_AUDIT.md`).
- [x] One engine, `be536a4` (binary SHA-256 `b98b82ce…f8e3`); its default configuration reproduces every full-corpus report of build `1dda2ea`, which ran the prospective evaluations. The analyses of Section S10 ran on a rebuild of the same source (`ed5a615e…55f6`).
- [x] Development and prospective sets labelled in Table 2; only the laboratory dummy cells and the reserved partition are prospective.
- [x] Laboratory acceptance criteria of the protocol (Q1 75 %, Q2 90 %): the prospective run fails Q1 and Q2 and passes Q3 and Q4; the calibrated and noise-floor reanalyses are labelled post hoc and exploratory.
- [x] AutoEIS comparison run step by step with its documented configuration; environment pinned.
- [x] Robustness analyses in Section S10 (factor of the noise-floor rule, S3 replicate, risk and coverage, AutoEIS subset, plain-AICc baseline); known weaknesses in `paper/audits/WEAKNESSES.md` and the plan for the hardest ones in `paper/audits/ROADMAP.md`.
- [x] Figures 1–6 generated from the evidence at 8.2 cm (`scripts/paper/jes_figures.py`); graphical abstract from the same evidence.
- [x] ECS template: title of at most 15 words, abstract of at most 200 words, headings Introduction, Method, Results, Discussion, Conclusion (author instructions 1.2); abstract without undefined acronyms or references to figures, tables or equations; supplementary material cited as Sections, Tables and Figures S; no Bode and Nyquist plots of the same data (Figure S1 is Nyquist only).
- [x] Track changes and comments removed: no insertions, deletions or comment marks, and no comments part in `MANUSCRIPT.docx` (author instructions 1.2)
- [x] Descriptive caption of the supplementary file written in `paper/submission/supplementary_caption.md` (author instructions 1.3: "Label these files clearly, providing a descriptive caption for each file"); paste it at upload
- [ ] Files opened from a clean environment.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- Publish the Zenodo software record (25250501) at submission; re-run `scripts/corpus/zenodo_software_draft.py` first if the repository changed.
- External review and reproduction.
- Expert panel.
