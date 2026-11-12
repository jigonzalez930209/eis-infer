# Proposals: alternative versions of the paper

The version under review by the authors is `paper/MANUSCRIPT.md` and
`paper/SUPPLEMENT.md`. Nothing in this directory modifies it, and its build
(`make paper`) is unchanged. Three alternatives are kept here so that the authors
can compare them before deciding:

| proposal | main text | what changes |
| --- | --- | --- |
| production (`paper/`) | body ≈ 11 600 words | — |
| `concise/` | body ≈ 9 800 words | Same structure, claims and numbers. Detail that does not carry the five propositions moves, verbatim, to the supplement: the derivation and approximations of the effective AICc and the full measurement-quality rules (S18), the full description and results of the exploratory instrument-accuracy mode (S21), and smaller passages (S10, S17). Duplicated explanations are removed. |
| `accessible/` | body ≈ 10 200 words | The content of `concise/`, rewritten for readers outside the specialty without lowering the rigour: each section states its point first ("In short"), sentences are shorter, terms are defined once (Box 1), Methods follow the six steps of the engine, Results follow the five findings, lists replace long enumerations, and the figure captions open with a plain-language sentence. The supplement adds a reader's guide. |
| `essential/` | body ≈ 7 400 words | Concise and accessible at once, built from `accessible/`: same structure, claims, numbers, tables and figures, with every explanation given once and each section opening with its point. Detail not needed to follow the argument (build hashes, secondary definitions, campaign settings, the instrument-accuracy mode, the long form of the limitations) moves verbatim to a new supplement section, S23. |

Word counts: `python3 scripts/paper/proposals.py words` (body = Introduction to
Conclusion, tables included, registry values and citations rendered as printed).

## Build

    make proposals                                   # everything, both proposals
    python3 scripts/paper/proposals.py pdf concise   # one proposal

Each proposal writes `out/MANUSCRIPT.pdf`, `out/SUPPLEMENT.pdf` and
`out/COMPLETE.pdf` (both together, with a cover and a contents page), plus the
rendered Markdown and its reference catalogue. References are numbered by first
citation in each proposal.

## How a proposal stays in step with production

The sources are templates in `<proposal>/src/`. A line

    <!-- include block MANUSCRIPT "Heading" -->

copies the production block verbatim at build time, so filled values and
corrections arrive automatically. Text rewritten in a proposal is marked

    <!-- derived block MANUSCRIPT "Heading" sha=... -->

with the hash of the production block it was written from. When production
changes, `proposals.py check` reports that block as STALE, `proposals.py diff
<proposal>` shows what changed in production since then (snapshots in
`.snapshots/`), and after the proposal is updated `proposals.py stamp
<proposal>` records the new hash. `check` also fails if a production block is
used nowhere in a proposal, so nothing can be lost silently.

The `[TBD]` values of production appear in the proposals until they are filled
in production.
