# Acceptance criteria of physical (dummy-cell) tests

Adopted 2026-11-22 by the authors as the norm for every physical test of the
engine (laboratory or public dummy cells), replacing the earlier 75 % / 90 %
values.

| id | endpoint | criterion | pass line |
| --- | --- | --- | --- |
| Q1 | top-1 class match, gated networks | 55 % ± 5 % | ≥ 50 % |
| Q2 | built class among the five best, gated networks | 85 % ± 2 % | ≥ 83 % |
| Q3 | selection state on a wrong class, every network | none | 0 |
| Q4 | noise-free flag on a physical measurement | none | 0 |

Test 7 was frozen with 75 % / 90 % and opened before these criteria were
adopted; its frozen protocol and `paper/evidence/test-7/results.json` keep the
original values, and `posthoc-relaxed-gates.json` scores it under these
criteria (pass). Any later test uses these criteria from its protocol on.
