# ScholarOne submission form (JES)

What to enter at each step of the JES submission site (ScholarOne Manuscripts),
from the ECS author instructions
(https://www.electrochem.org/publications/publish-journals, read 2026-12-21).
The steps are named as ScholarOne usually names them; if the JES site orders
them differently, the fields are the same. Every file to upload is built by
`make submission` in `paper/submission/upload/`.

## Before starting

- Log in with the existing ScholarOne account of the corresponding author. ECS
  asks authors not to create a second account. One account serves JES, JSS,
  ECSA and ECSSP.
- **Blocking:** every author, co-authors included, needs a ScholarOne account
  with an ORCID iD that the author linked personally (name, then "Email/Name",
  then connect ORCID; a green check mark confirms it). ORCID iDs are required
  for publication. ECS does not accept ORCID iDs written in the manuscript, or
  requests by e-mail to link them.
- A submission left as a draft may be deleted after seven days.
- Do not delete a submission that is returned for correction and send it as
  new.

## First screen: "Upload your Word or PDF file to pre-fill submission fields"

ScholarOne reads the uploaded file and tries to fill in the title, the
abstract and the authors. This step is optional. Either upload
`upload/manuscript.docx` and then check every field against this page, or
choose "continue without pre-filling" and paste the fields below. Pasting is
safer, because automatic extraction can mangle the superscripts, the
affiliations and the en dashes of "Kramers–Kronig" and "resistor–capacitor".
If you use pre-fill, check in the file step that the file was not added twice,
or with the wrong designation.

## Step 1. Type, title and abstract

- **Manuscript type:** Research Article. Do not choose Communication (limited to
  2500 words) or Perspective.
- **Title** (13 words; at most 15 allowed):

  EIS-Infer: Automated Equivalent-Circuit Selection That Abstains, Tested on Simulated Spectra and Dummy Cells

- **Abstract** (198 words; at most 200 allowed). The abstract
  has no references, no figure numbers and no undefined acronyms:

  Equivalent-circuit analysis of an impedance spectrum usually ends with one circuit, even when others describe the data equally well. EIS-Infer, an open-source method, checks the measurement, selects a circuit, lists its competitors and, when the data do not justify one, abstains with a reason. On synthetic spectra from its own equations and an independent simulator, it selected the generating circuit in 79 % and 88 % of cases, and on 80 of them named the exact circuit in 77, AutoEIS in 3. Measured spectra received a commitment in one in six to one in three. On laboratory dummy cells, which neither tool recovered reliably, a pre-specified test failed: the method attributed lead and instrument responses to the cell, but never committed to a wrong class. A rule adopted afterwards, declaring the impedance accuracy as three times the Kramers–Kronig residual, recovered the built class of three resistor–capacitor networks in a blind test, but hid diffusion in noisy ferri/ferrocyanide cells; through a measured chain, up to 47 % of commitments on simulated spectra were wrong, with or without it. On laboratory ferricyanide spectra a pre-specified test also failed. The accuracy of the measurement chain is part of choosing a circuit.

- **Technical division / topic** (if asked): Physical and Analytical
  Electrochemistry, Electrocatalysis, and Photoelectrochemistry. If a second
  topic is allowed: Sensors.

## Step 2. File upload

For a new submission ECS requires only the complete manuscript as one PDF (with
figures and tables, without the cover letter), plus the graphical abstract.
The Word source, the figure files and the tables are asked for at revision, as
"Source Files (incl. Word, TeX, Figures etc)".

| file | file type in the drop-down list |
| --- | --- |
| `manuscript.pdf` | Complete Document for Review (PDF Only) |
| `GA_eis_infer.png` | Source File (required; the name begins with "GA"; not in the manuscript, not as supplementary material) |
| `Highlights.docx` | Source File (optional for JES; a Word file named exactly "Highlights.docx", because the source of the manuscript is Word) |
| `supplementary_material.pdf` | Supplementary material (the supplementary data type of the list), with the caption below |

Not uploaded at this step: `cover_letter.pdf` (it goes in the cover-letter
field of a later step), and `manuscript.docx` and `figure1.tif` to
`figure6.tif` (they are kept for the revision). Then click "Upload Selected
Files", open "View PDF Proof" to check the line numbers, the figures and the
tables, and click "Save and Continue".

**Caption of the supplementary file** (paste it into its description field):

Supplementary material for "EIS-Infer: Automated Equivalent-Circuit Selection
That Abstains, Tested on Simulated Spectra and Dummy Cells" (PDF, 25 pages):
terms and configuration of the method (Section S1), validity states, checked in
order (S2), ranking, fitting and element equations (S3), evaluation data
(S4), comparison with AutoEIS (S5), reserved partition (S6), laboratory dummy
cells (S7), full-corpus pass (S8), reproduction and build provenance (S9),
robustness analyses (S10) and ferricyanide at a glassy-carbon and a gold disc
(S11); Tables S1–S13 and Figure S1 (Nyquist plots of a dummy cell and a
ferri/ferrocyanide cell).

## Step 3. Attributes (keywords)

ECS requires at least three keywords, entered here and not in the manuscript.
If the site offers a fixed list, choose the closest terms.

electrochemical impedance spectroscopy; equivalent-circuit analysis; automated model selection; abstention; benchmark; dummy cells; reproducibility

## Step 4. Authors and institutions

In this order (the order was agreed by all authors):

1. José Iván González Jorge, corresponding author (submitting author):
   jigonzalez@docente.ffyb.uba.ar; affiliations 1 and 2; ORCID 0009-0008-0561-3451
   (linked in his account).
2. Romina Carballo: affiliations 1 and 2; e-mail and ORCID **[to complete]**.
3. María Celina Bonetto: affiliations 1 and 2; e-mail and ORCID **[to complete]**.
4. Santiago Sobral: affiliation 2; e-mail and ORCID **[to complete]**.
5. Eduardo Mayo Yanes: affiliation 3; e-mail and ORCID **[to complete]**.

Affiliations:

1. Facultad de Farmacia y Bioquímica, Universidad de Buenos Aires, Buenos Aires, Argentina.
2. Instituto de Química y Fisicoquímica Biológicas (IQUIFIB), CONICET–Universidad de Buenos Aires, Buenos Aires, Argentina.
3. Department of Chemistry, Guangdong Technion-Israel Institute of Technology, 241 Daxue Road, Jinping, Shantou, Guangdong 515063, China.

The submitting author is the corresponding author and cannot be changed after
submission. He confirms that every co-author has a linked ORCID and agreed to
the order. No author is to be marked as an ECS member (*), retired (r) or
deceased (†).

## Step 5. Reviewers

Suggested reviewers are in `suggested_reviewers.md`. Before submission, the PI
must confirm their current affiliations and add institutional e-mails, which
the form requires. Leave "opposed reviewers" empty.

## Step 6. Details and comments

- **Cover letter:** upload `cover_letter.pdf` or paste the text of
  `cover_letter.md` (dated 22 December 2026; if the date of submission differs,
  change it there, in `paper/complete.tex` and in `scripts/paper/paper_date.py`, and
  rebuild).
- **Funding** ("Policies and Information"): no funder. The Acknowledgments say
  "this work received no specific funding", and ECS requires the funders in the
  form to match the Acknowledgments. The institutional support of UBA and
  CONICET is acknowledged but is not a grant.
- **Competing interests:** none. The declaration is in the Acknowledgments, as
  ECS asks: "the authors declare no competing financial interest or personal
  relationship that could have influenced this work".
- **Previously published, preprint or under consideration elsewhere:** no.
- **Ethics statement:** not applicable. The study involves no humans or
  animals.
- **Third-party material:** none reproduced. All public datasets are cited in
  the supplement.
- **Generative AI:** disclosed in the Acknowledgments (tool, model, version,
  provider and use, as the ECS policy suggests). If the form asks, give the
  same text: "The Claude Opus 5.5 model (claude-opus-5-5) of Anthropic was used
  to assist with software development, data-analysis and figure-generation
  scripts and language editing; every figure is drawn from the authors'
  measured and computed data, and the authors reviewed and verified all output
  and take full responsibility for the content."
- **Data and code:** the statement is the last paragraph of the
  Acknowledgments. Software: doi:10.5281/zenodo.25250501. Dataset:
  doi:10.5281/zenodo.25241406.
- **Open access or subscription:** decide this before submitting. Subscription
  publication costs nothing. Open access costs USD 2115 (the 2026 APC, set by
  the date of first submission), with a 75 % discount for ECS members in good
  standing, or an ECS Plus credit if the institution has one. Open access
  articles use CC BY or CC BY-NC-ND.
- **Accepted Manuscript option** (posting the accepted version within 24 h of
  scheduling): an authors' decision.
- **Copyright / publishing agreement:** fill in, sign and date it in the form.
  It is required before acceptance.

## Step 7. Review and submit

The submitting author confirms the ECS checklist:

- the article fits the scope of JES and is a research article;
- a PDF of the complete manuscript is included;
- review is single-blind, so reviewers see the authors' names;
- the abstract is cleared for assessment;
- the article is concise and meets the journal's requirements;
- the names, contact details and affiliations of all authors are available, and
  each author meets the ECS authorship policy (ICMJE criteria);
- all citations and references are included and formatted;
- the supplementary material is included and organized;
- the ECS ethics and research data policies are understood.

Open the PDF that ScholarOne builds ("View PDF") and check it before
confirming.
