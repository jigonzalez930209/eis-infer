# E3 on the reserved partition (2026-11-22)

The files in this folder are the run of the plan, the primary result the
paper reports. `graded-drift-rerun/` holds a later re-run (see the end).

Plan: `paper/protocols/reserved/EVALUATION.md` (committed `3d25011` before the
run). Engine: build `1dda2ea` (binary SHA-256 `d6e14a3c…92ba`), quick mode,
`--no-uncertainty`. Reserved: 798 spectra (31 banks). Development control:
the first 40 non-reserved spectra of each bank in file order, same binary and
flags (830 spectra). Script: `scripts/benchmark/e3_reserved.py`;
`results.json` holds every endpoint per bank.

| banks | endpoint | reserved | control | shift [95 % CI] |
| --- | --- | --- | --- | --- |
| measured (709 / 750) | R1 coverage | 0.869 | 0.877 | −0.009 [−0.043, +0.026] |
| | R2 selection states | 0.169 | 0.161 | +0.008 [−0.030, +0.046] |
| | R3 Lin-KK fail | 0.052 | 0.067 | −0.015 [−0.039, +0.010] |
| | R3 DataInvalid | 0.235 | 0.237 | −0.002 [−0.045, +0.042] |
| model-generated (80 / 80) | R1 coverage | 1.000 | 1.000 | 0 |
| | R2 selection states | 0.225 | 0.412 | **−0.188 [−0.322, −0.043]** |

Median run time: measured 2.1 s (reserved) vs 2.9 s (control).

On the measured banks the reserved spectra behave like the development
spectra of the same banks: no endpoint moves by more than 1.5 percentage
points, so there is no sign that the development tuned the engine to the
seen measured spectra.

The model-generated drop exceeds the 10-point rule of the plan and is
reported as such. Its source is the control's composition: the first 40
`batterydev-all` spectra in file order are all of one family (`L-R-RCPE`,
the simplest), while the reserved 40 span nine families picked by hash
(R2 22/40 vs 9/40). The homogeneous `batterydev-unlabeled` bank gives 9/40
(reserved) vs 11/40 (control).

## Files

- `results.json`: the run of the plan (build `1dda2ea`), every endpoint per bank.
- `stratified.json`: Mantel–Haenszel and dataset-bootstrap shifts of the same
  run (`scripts/paper/reserved_stratified.py`, 2026-12-11).
- `hash-control.json`: post hoc control drawn by the same salted hash
  (2026-12-08, same binary and flags); Section S6.

## Re-run with graded drift (2026-12-14, post hoc)

`graded-drift-rerun/` holds the same three analyses re-run with engine
`a058d00` (binary SHA-256 `7cdf5e4d…a904`), which corrects a linear drift
instead of rejecting the spectrum. 151 of the 798 reserved spectra carry a
drift flag; spectra without one cannot change
(`paper/evidence/equivalence/graded-drift.json`). Selection states and Lin-KK
failures are identical to the run of the plan; `DataInvalid` falls and the
control's coverage rises (measured coverage shift −1.8 pp, 95 % CI −5.2 to
+1.6; Mantel–Haenszel −2.4 pp, −4.3 to −0.4). The paper reports the run of the
plan as primary and this re-run as a later analysis (Section S6).
