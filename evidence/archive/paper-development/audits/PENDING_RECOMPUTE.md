# Pending before submission

Every `[TBD]` in `paper/MANUSCRIPT.md`, `paper/SUPPLEMENT.md` and
`paper/submission/` is listed here. `grep -rn "TBD" paper/*.md paper/submission/*.md`
must return nothing before submission.

## 1. Recompute on the released-engine mirror — done (2026-11-11)

`stability_layers.py` and `criteria_states.py` were re-run on the c7r mirror
(`~/github/eis-infer-c7r-eval`) with the release build of HEAD; every value is
filled in MANUSCRIPT, SUPPLEMENT and the accessible proposal. The support set
of the critical sample (58, fixed pool 75) did not change, so the abstract and
the graphical abstract stay; the design support set is 169 (was 158).

`eis reclassify` reads only `report.json`, which does not carry the Lin-KK
`noise_free` flag, so it gave the 344 noise-free `LibraryInsufficient` design
runs the stored 0.1 limit instead of the engine's exact-fit limit and turned
96 of them into `Resolved` (533 instead of 437). `scripts/review/stored_decision.py`
now applies the engine's rule for every review script, and `criteria_states.py`
stops unless each reclassified state equals the stored one (3 300/3 300).

## 2. Authors

- CRediT roles of Romina Carballo, María Celina Bonetto, Santiago Sobral and
  Eduardo Mayo Yanes (MANUSCRIPT Author contributions; `submission/author_contributions.md`).
- Eduardo Mayo Yanes: affiliation kept empty for now; the submission system may
  require one ("Independent researcher, city, country").

## 3. Other

- Repository DOI: deposit the submitted release on Zenodo and replace
  "[to be inserted on deposit]" in Data and code availability and `submission/code_availability.md`.
- Suggested reviewers in the cover letter: verify affiliations, add emails.
- D1: no query will be sent to the dataset authors (decided 2026-12-16); S21 stays as written.
- Length: the main text is about 12 200 words. Two alternatives are built under `proposals/`
  (concise: body about 9 800 words; accessible: about 10 200); decide which, if any, replaces production.
- Cover letter PDF: rebuilt with tectonic (2026-11-11); current text.
