# Test 7 — deviations

**2026-11-24 — the relaxed reading below is withdrawn.** The paper reports
test 7 only against the frozen gates (FAIL: Q1 8/15, Q2 13/15; Q3 and Q4 pass)
and reports the reference-standard calibration as a separate, exploratory
reanalysis. The relaxed-gate record is archived in
`evidence/archive/paper-development/evidence/test-7-posthoc-relaxed-gates.json`.

## 2026-11-22 — relaxed Q1/Q2 gates, set after the opening (post hoc)

**What.** After the test was opened (`2fdd4a0`, primary result FAIL: Q1 8/15,
Q2 13/15), the authors set relaxed gates: Q1 top-1 class at 55 % ± 5 % and Q2
raw Top-5 class at 85 % ± 2 %, read as pass lines of 50 % and 83 %.

**Status.** Post hoc. The gates were chosen with the result known, so they are
not a prospective test. The frozen protocol (`PROTOCOL.md`, hashed in the
manifest) and the primary result (`paper/evidence/test-7/results.json`) are
unchanged; the primary verdict stays FAIL. The relaxed reading is reported
beside it, labelled post hoc, in `evidence/archive/paper-development/evidence/test-7-posthoc-relaxed-gates.json`.

**Effect.**

| gate | value | frozen gate | relaxed gate (post hoc) |
| --- | --- | --- | --- |
| Q1 top-1 class (N1–N5) | 8/15 = 53.3 % (Wilson 30.1–75.2 %) | ≥ 75 %: fail | ≥ 50 %: pass |
| Q2 Top-5 class (N1–N5) | 13/15 = 86.7 % (Wilson 62.1–96.3 %) | ≥ 90 %: fail | ≥ 83 %: pass |
| Q3 false certainty | 0/33 | 0: pass | unchanged |
| Q4 noise-free flag | 0/33 | 0: pass | unchanged |

Under the relaxed gates all four pass. Both Q1 and Q2 sit inside their
tolerance bands rather than above the nominal values (55 %, 85 %), and their
Wilson intervals include both the frozen and the relaxed lines.
