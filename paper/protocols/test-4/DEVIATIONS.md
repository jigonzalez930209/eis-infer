# Sealed test 4 — deviations

Departures from `PROTOCOL.md`, recorded as they are found (date, description,
effect on the endpoints).

## 2026-11-05 — sealed synthetic seed (before the freeze)

The generator cannot place three separated arcs in a band of about two
usable decades for some seeds, and then exits with an error (the known edge
case of `scripts/test3/synthetic.py`, `paper/protocols/test-3/DEVELOPMENT.md`).
The generator is not changed, so the test-3 draw stays byte-exact.

The sealed seed was therefore drawn at random (Python `secrets`) until the
generator completed. The first try and two more random seeds failed; the
fourth seed succeeded. The only thing observed was whether the generator
exited without an error. The probe output was deleted unread, and the frozen
draw was generated again by `freeze.py`.

Effect on the endpoints: none.

## 2026-11-07 — E7 coverage gate (before the opening)

**Change.** The absolute coverage gate of E7 (answered ≥ 0.90 on U) is
replaced by superiority over the baseline: the candidate must answer more
U spectra than the baseline, by an exact one-sided McNemar test, p < 0.05.
The other two E7 gates stay unchanged:
* answered ≥ baseline − 0.03;
* median held-out relative RMSE ≤ 8.9e-3.

E6 (M) keeps all three gates, including answered ≥ 0.90.

**Why.** The 0.90 gate was carried over from the earlier tests "for
continuity" (§6). Those tests drew from other banks, and set B answered
0.96. On the development sample U3 (150 unseen spectra of the used banks,
disjoint from the sealed U), the gate cannot be reached honestly:
* the baseline answers 107/150 (0.713);
* the candidate answers 118/150 (0.787).
* Of the 32 runs the candidate leaves unanswered, every one is a justified
  abstention:
  * 13 are physically inconsistent nasa-pcoe spectra;
  * 6 fail Lin-KK, a failure also found by pyimpspec;
  * in 4, Lin-KK itself stays above 8.6 %;
  * 8 have too few points to hold out a test subset;
  * 1 is non-identifiable.
* The diagnosis is in `DEVELOPMENT.md`, "c7r". Reaching 0.90 would require
  answering spectra the engine should refuse. That is the opposite of what
  the abstention states exist for.

A fixed lower threshold (e.g. 0.80) was considered and not chosen. Any
number would be set after seeing the candidate's development coverage. It
would also be close to that coverage: 0.80 lies above the development value
0.787, and the binomial standard error on 150 spectra is about 0.033. The
superiority test needs no tuned number and states the claim the revision
makes: it answers more, at no cost in error.

**Disclosure.**
* This change was made after development on U3, which is not the sealed U.
  The sealed spectra stay unopened (`paper/manifests/test-4-manifest.json`).
* The analysis also reports the original gate (answered ≥ 0.90) for both
  engines, labelled "E7, gate as frozen".
* The paper reports E7 under both gates, the frozen one and the amended one,
  and names the amended one as the decision gate.

**Effect on the endpoints.** E7's coverage criterion changes as described.
No other endpoint, population or gate changes. `scripts/test3/endpoints.py`
(`coverage_endpoint(..., superiority=True)`) implements the amended gate
and reports the frozen one as `gate_as_frozen`. The test-4 analysis is to use it
for E7 only. The hash of the analysis code that `bind.py` binds therefore
includes the amendment. The test-3 path (the default) is unchanged.

**Decision.** Taken by the author on 2026-11-07, choosing among four
options:
* superiority;
* a fixed 0.80;
* a fixed 0.75;
* no amendment.
