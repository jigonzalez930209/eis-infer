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
- [x] `paper/submission/scholarone_form.md`: what to enter at each step of the ScholarOne form, including title, abstract, keywords, authors, file designations, funding, declarations, open access and copyright (from the ECS author instructions, read 2026-12-21)
- [x] Software archived at Zenodo (draft 25250501, DOI 10.5281/zenodo.25250501 reserved and cited; commit `95f7b3c`)
- [x] Eduardo Mayo Yanes is listed with the Department of Chemistry, Guangdong Technion-Israel Institute of Technology, Shantou, China (affiliation 3, changed 2026-12-22) in the manuscript, the author statement and `CITATION.cff`.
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
- [x] Affiliation of Eduardo Mayo Yanes agrees everywhere: Department of Chemistry, Guangdong Technion-Israel Institute of Technology (decision of 2026-12-22, replaces "Independent researcher")
- [x] AI disclosure in the Acknowledgments: tool and model (Claude Opus 5.5), version (claude-opus-5-5), provider (Anthropic) and use, as the ECS generative AI policy asks

## Preflight

- [x] Every result in the body text is a registry token resolved from `paper/evidence/engine/summary.json` and, for the calibrated reanalysis and the declared-accuracy rules, `paper/evidence/accuracy-window/` (`scripts/paper/registry_build.py`, `registry_tokens.py --check`); numbers written out (abstract, conclusions, highlights, cover letter, Tables S5 and S8–S11) were checked against the registry and the evidence (`paper/audits/REVIEW_AUDIT.md`).
- [x] Engine provenance: the engine of the paper is `a058d00` (`be536a4` with the opt-in `--profile-overdispersion` flag and graded drift; binary SHA-256 `7cdf5e4d…a904`). Every evidence set with a drift-flagged spectrum was re-run with it; the others are carried over, since it leaves every report without a drift flag unchanged (3045 paired spectra). The prospective evaluations (build `1dda2ea`) are reported as run. The opening paragraph of the supplement and Table S13 say so, and each registry entry names its build in `source.engine_commit`.
- [x] Development and prospective sets labelled in Table 2; only the laboratory dummy cells and the reserved partition are prospective.
- [x] Laboratory acceptance criteria of the protocol (Q1 75 %, Q2 90 %): the prospective run fails Q1 and Q2 and passes Q3 and Q4; the calibrated and noise-floor reanalyses are labelled post hoc and exploratory.
- [x] AutoEIS comparison run step by step with its documented configuration; environment pinned.
- [x] Robustness analyses in Section S10 (factor of the noise-floor rule, S3 replicate, risk and coverage, AutoEIS subset, plain-AICc baseline); known weaknesses in `paper/audits/WEAKNESSES.md` and the plan for the hardest ones in `paper/audits/ROADMAP.md`.
- [x] Figures 1–6 generated from the evidence at 8.2 cm (`scripts/paper/jes_figures.py`); graphical abstract from the same evidence.
- [x] ECS template: title of at most 15 words, abstract of at most 200 words, headings Introduction, Method, Results, Discussion, Conclusion (author instructions 1.2); abstract without undefined acronyms or references to figures, tables or equations; supplementary material cited as Sections, Tables and Figures S; no Bode and Nyquist plots of the same data (Figure S1 is Nyquist only).
- [x] Track changes and comments removed: no insertions, deletions or comment marks, and no comments part in `MANUSCRIPT.docx` (author instructions 1.2)
- [x] Descriptive caption of the supplementary file written in `paper/submission/supplementary_caption.md` (author instructions 1.3: "Label these files clearly, providing a descriptive caption for each file"); paste it at upload
- [x] Clean environment (2026-12-18): in a fresh clone, `verify.py` passes and `evidence_summary.py` and `registry_build.py --write` reproduce the committed files byte for byte. The upload folder is gitignored and rebuilt by `make submission` (pandoc and Tectonic needed); still open the uploaded PDFs and the Word file once by hand before submitting.

## Human-only blockers

- Reviewer names.
- Make the code repository public with the library release and re-check the URL.
- Publish the Zenodo software record (25250501) at submission; re-run `scripts/corpus/zenodo_software_draft.py` first if the repository changed.
- External review and reproduction.
- Expert panel.

## Open questions from the review of 2026-12-17

Decisions for the authors. The first three were applied on 2026-12-18; the description under each is the problem as found.

- [x] **Engine provenance** (resolved 2026-12-18: supplement opening paragraph, Sections S8 and S9, Table S13 with `a058d00`, per-entry `engine_commit` in the registry). The supplement says "Every result comes from one
  engine, source commit `be536a4`", but on 2026-12-14 every evidence set with a
  drift-flagged spectrum was re-run with the graded-drift engine `a058d00`
  (binary `7cdf5e4d…`; `paper/evidence/equivalence/graded-drift.json`): the
  measured corpus (quick and full), the reserved partition, test 8P, S3, the S3
  replicate with its sensitivity runs and the S3 extrapolation. On 3045 paired
  spectra without drift nothing changed. Table S13 lacks the `a058d00` build,
  and the Method says all results come from one version.
- [x] **Reserved partition: which result is primary?** Resolved 2026-12-18 with option (a): the plan's run (`1dda2ea`) is primary again in `paper/evidence/reserved-e3/`, Figure 6 and the text; the `a058d00` re-run is in `graded-drift-rerun/` and reported as a later analysis (Method, Results, Section S6, tokens `R-RESX-*`). The plan's run (build
  `1dda2ea`, once) gave coverage −0.85 pp (95 % CI −4.3 to +2.6); the re-run with
  `a058d00`, which the paper now reports without saying so, gives −1.8 pp (−5.2
  to +1.6), and its Mantel–Haenszel interval excludes zero (−4.3 to −0.4).
  Commitments are +0.8 pp in both. The Method says the reserved spectra "were
  analyzed once with a fixed version". Options: (a, recommended) the prospective
  result as primary and the re-run as a declared later analysis; (b) keep the
  re-run as primary and declare it, with the prospective numbers beside it. The
  original evidence is in git (`24ac0a8:paper/evidence/reserved-e3/`).
- [x] **Test 8P re-run** (resolved 2026-12-18: the blind result is kept as `paper/evidence/test-8-public/result-blind.json`; Section S7 declares the re-run, which reproduces all 17 values the paper takes from it). The blind result was committed once (`fb81e2a`); the
  file now holds the `a058d00` re-run. Every gate count the paper reports is
  identical in both (only unreported agreement counters changed), but the re-run
  should be declared.
- [x] **Reference electrode of test 9** (resolved 2026-12-18: a chlorided silver wire immersed in the solution, Ag/AgCl quasi-reference, the laboratory standard; the 2026-12-10 set used an earlier wire of the same kind; stated in the Results and Section S11). The ferricyanide spectra are reported
  at 110 mV, but neither the protocol nor the laboratory record names the
  reference electrode (type and filling). JES expects "vs …".
- [ ] **Zenodo software record 25250501** should archive the engine that
  produced the reported results (`a058d00` or later), and the repository must be
  public before submission: the paper calls its protocols commits of a public
  repository.

## Review of 2026-12-21 (fixed in the documents only)

The engine and its results are unchanged. These changes were made to the text,
the figures and the layout:

- [x] Abstract: AutoEIS result qualified (neither tool recovered the laboratory dummy cells reliably); wrong commitments through a measured chain stated (up to 47 %); the post hoc glassy-carbon subset is left out of the abstract; 198 words.
- [x] Conclusion: share of stable commitments over the corpus; operational limit of the noise-floor rule on diffusion and nested systems through an uncalibrated chain; gold result beside glassy carbon.
- [x] Discussion: seventh limit states that the benefit of $\hat c$ is not shown and that the profile is two-point; ninth limit adds the operational consequence; eleventh limit added (constant-phase exponent above 1 from the nested refit).
- [x] Test 9: the absence of ferrocyanide (no reversible rest potential, net reduction current under DC bias) given as the likely cause of the drift (Results, Section S11); chloride adsorption on gold named as a candidate cause.
- [x] Notation: series order does not matter (`L0-R0-…` and `R0-L0-…` are one circuit; tables show the report's spelling).
- [x] "described in the Method" removed (ECS: no references to section titles).
- [x] Figure 1a and Figure 5a caption: the rule at an accuracy of 1 % or more picks the simplest converged circuit, certified or not (as `accuracy.rs` and Table S2 say).
- [x] Figure 2b: room for the count after the bar; Figure 3b: shorter panel title; Figure 4a: y range −75 to 50 %, and the caption explains the 100 kHz point.
- [x] Tables S4 and S6: natural column widths, counts set flush right (`make_pdf.py`).
- [x] Cover page of `EIS-INFER-complete.pdf`: affiliation 3 of Eduardo Mayo Yanes.
- [x] AI disclosure: figure-generation scripts named; figures drawn from the authors' data.
- [x] Dates: cover letter and cover page of the complete PDF dated 22 December 2026; every PDF and Word file carries that date, the title and the author in its metadata (`scripts/paper/paper_date.py`, fixed PDF trailer /ID), so two builds give identical bytes.
- [ ] Not fixable in the documents (they need engine changes or new runs): bounding the constant-phase exponent at 1 in the nested refit; an ablation of $\hat c$ on correlated noise; multi-seed runs for every evaluation; a test of the rules with a calibrated chain on diffusion systems; LCR measurement of the components; an equimolar ferri/ferrocyanide series.
