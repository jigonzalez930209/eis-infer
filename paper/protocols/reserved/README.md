# Reserved partition

`RESERVED.csv` lists 798 measured spectra from 31 datasets of the public corpus
(doi:10.5281/zenodo.23835930) that no engine had analysed when it was written:
every spectrum named in a test manifest, a development set or a campaign is
excluded. At most 40 spectra per dataset are taken, in the order of
SHA-256(salt | dataset | id) with the salt in `scripts/benchmark/reserved.py`,
so the pick does not depend on the engine.

Spectra of datasets that were partly used in development (for example
`buchicchio`, `nasa-pcoe`) are unseen spectra of seen datasets; the paper says
so. The evaluation plan is `EVALUATION.md`; the results are in
`paper/evidence/reserved-e3/`.

Check that a directory holds no reserved spectrum:
`python3 scripts/benchmark/reserved.py check <dir>`.
Rebuild: `python3 scripts/benchmark/reserved.py build --corpus <extracted corpus root>`.
