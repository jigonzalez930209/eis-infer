# Acceptance criteria of physical (dummy-cell) tests

| id | endpoint | criterion |
| --- | --- | --- |
| Q1 | top-1 class match, gated networks | ≥ 75 % |
| Q2 | built class among the five best, gated networks | ≥ 90 % |
| Q3 | selection state on a wrong class, every network | 0 |
| Q4 | noise-free flag on a physical measurement | 0 |

These are the values fixed in the Test 7 protocol before its opening, and the
values of the Test 8 protocol. No gate is moved after an opening.

Test 7 fails Q1 (8/15) and Q2 (13/15) and passes Q3 and Q4 (0/33). A relaxed
reading (Q1 ≥ 50 %, Q2 ≥ 83 %) was recorded on 2026-11-22 in
`paper/protocols/test-7/DEVIATIONS.md` and `posthoc-relaxed-gates.json`; it is
withdrawn and the paper does not use it. What is relaxed instead is the declared
instrument accuracy: the calibrated reanalysis (reference-standard fixture,
declared 12 % accuracy, accuracy parsimony over all candidates) gives 33/33 on
the same spectra and is reported as exploratory, post hoc
(`paper/evidence/test-7-final/`). The prospective confirmation is Test 8
(`paper/protocols/test-8/PROTOCOL.md`).
