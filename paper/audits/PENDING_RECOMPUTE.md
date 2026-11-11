# Pending before submission

Every `[TBD]` in `paper/MANUSCRIPT.md`, `paper/SUPPLEMENT.md` and
`paper/submission/` is listed here. `grep -rn "TBD" paper/*.md paper/submission/*.md`
must return nothing before submission.

## 1. Recompute on the released-engine mirror (fresh mirror of commit a8c050f)

The engine now prints every validity condition from `eis reclassify`
(`conditions` block, the cascade's own support set). Rebuild it first:

    cargo build --release -p eis-pipeline
    export EIS_MIRROR=<released-engine mirror> EIS_BIN=target/release/eis
    python3 scripts/review/stability_layers.py   # needs stability_100x20_union and replication150
    python3 scripts/review/criteria_states.py    # stops if "none" != Resolved

| value | file / location | JSON key |
| --- | --- | --- |
| replication raw rank 1..5, raw Top-5 set (main text: Top-1 and Top-5) | MANUSCRIPT Results "best-ranked circuit"; SUPPLEMENT layer table | `replication_150x11.stable.raw_rank_k`, `.raw_top5_set` |
| selected circuit and ranked Top-5, critical and fixed pool | SUPPLEMENT layer table | `critical_100x20*.stable.selected`, `.ranked_top5_set` |
| support set 58 / 75 / 158 (verify; abstract and GA use 58/75) | ABSTRACT, Results, SUPPLEMENT, GA | `*.stable.support_set` (now from the cascade's support set; the old values came from `confidence_set`) |
| check: design `selected` = 226 and `ranked_top5_set` = 160 | registry consistency | `design_300x11.stable` |
| check: `raw_rank_1` 79 / 94 / 215, `raw_top5_set` 53 / 66 / 143 | unchanged values | same |
| ranked lower split: new candidate / same candidates (critical 819, fixed pool 286, design 764) | MANUSCRIPT Results (two TBD); SUPPLEMENT cause table | `change_causes.ranked_lower_new_candidate`, `.ranked_lower_same_candidates` |
| check: critical unordered pairs = 1 544 | consistency with Table 4 | `critical_100x20.unordered_pairs_with_a_change` |
| criterion changes winner in >= 1 seed, of 100 critical spectra (nominal AICc, effective BIC, nominal BIC) | MANUSCRIPT Results (nominal AICc); SUPPLEMENT | `critical_100x20.*_changes_winner_in_some_seed` |
| co-occurrence: valid runs, present / alone per condition | SUPPLEMENT co-occurrence table | `design_300x11.valid_runs`, `.conditions_present`, `.conditions_alone` |

If `support_set` changes, regenerate the GA (`scripts/paper/graphical_abstract.py`)
and update the abstract, Results, Conclusion-free text and `graphical_abstract.md`.
Then `make tables figures paper check checksums`.

The proposals under `proposals/` (concise, accessible) follow production
automatically where they include it verbatim. After the values are filled, run
`python3 scripts/paper/proposals.py check`: every block flagged STALE was
rewritten in a proposal from text that has now changed. Show the change with
`proposals.py diff <variant>`, carry it into `proposals/<variant>/src/`, then
`proposals.py stamp <variant>` and `make proposals`.

## 2. Authors

- CRediT roles of Romina Carballo, María Celina Bonetto, Santiago Sobral and
  Eduardo Mayo Yanes (MANUSCRIPT Author contributions; `submission/author_contributions.md`).
- Eduardo Mayo Yanes: affiliation kept empty for now; the submission system may
  require one ("Independent researcher, city, country").

## 3. Other

- Repository DOI: deposit the submitted release on Zenodo and replace
  "[to be inserted on deposit]" in Data and code availability and `submission/code_availability.md`.
- Suggested reviewers in the cover letter: verify affiliations, add emails.
- D1: send `submission/d1_query_email.md`; update SUPPLEMENT S21 with the answer.
- Length: the main text is about 12 200 words. Two alternatives are built under `proposals/`
  (concise: body about 9 800 words; accessible: about 10 200); decide which, if any, replaces production.
- Cover letter PDF: `scripts/paper/cover_letter.py` needs `xelatex` (not installed on this machine);
  `paper/submission/cover_letter.pdf` still has the old text. Rebuild it, then `make checksums`.
