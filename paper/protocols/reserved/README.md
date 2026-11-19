# Reserved partition (unsealed revision)

`RESERVED.csv` lists 798 measured spectra from 31 banks of the public corpus
(doi:10.5281/zenodo.23835930) that no engine had run on when it was written:
every spectrum named in a test manifest, a development bank or a campaign is
excluded. At most 40 spectra per bank are taken, in the order of
SHA-256(salt | bank | id) with the salt in `scripts/revision/reserved.py`, so
the pick does not depend on the engine.

Rules for the revision:

1. No engine runs on these spectra until the revised engine is frozen.
   Before every development run, `python3 scripts/revision/reserved.py check <campaign dir>` must pass.
2. Together with the laboratory spectra of test 7 (not yet measured), this is the
   only data on which the revised engine is evaluated prospectively.
3. Spectra of banks that were partly used in development (for example
   `buchicchio`, `nasa-pcoe`) are unseen spectra of seen datasets, like part U
   of the sealed test; the paper must say so.

Rebuild: `python3 scripts/revision/reserved.py build --corpus <extracted corpus root>`.
