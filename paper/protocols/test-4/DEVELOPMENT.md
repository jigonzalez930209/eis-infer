# Engine revision for sealed test 4 — development log

## Data

Everything here comes from development data (`PROTOCOL.md` §4):
* the opened test 3, which is S3, M3, U3 and the stability subset ST3;
* the synthetic validation draws V1 (seed 118294061) and V2 (seed 772201944);
* dev-A and dev-B.

No engine has been run on any spectrum that test 4 seals.

The scorecard is `scripts/test4/score.py`. It uses the endpoint code of the
sealed tests and pairs every run with the stored outputs of c5 (the test-3
candidate) and of the baseline.

## Starting point (c5 on test 3)

c5 passed E1, E4, E6 and E8. It failed:
* **E2:** 25 vs 26 of 60;
* **E3:** 27/29, Wilson lower bound 0.78;
* **E5:** 0/52;
* **E7:** coverage 0.787.

## Kept

### c6a — sweep-drift test (E5)

Lin-KK gets one extra regressor, `t_k·Ẑ_k`: a measurement that changes
linearly over the sweep.
* **Method.** It is fitted beside an N/2-term ladder and gives an F statistic
  and the drift fraction β. With one ladder element per point (the main
  Lin-KK fit) the drift is absorbed: c5 passes all 52 drift spectra.
* **Prototype check.** The prototype β tracks the true drift with correlation
  0.96.
* **Rule.** Drift is detected when F > 15 and |β| ≥ 2.5 %. The thresholds were
  chosen on S3, V1 and V2 so that every draw passes on its own.

Decision with the author: detected drift sets the validity state
`DataInvalid`, but the run **still answers**.
* The drift test flags about 20 % of real spectra (zhu-zenodo, liion, SOEC).
* As a rejection, it would have cut E6 coverage from 0.98 to about 0.75.

| draw | drift detected (52) | false `DataInvalid` (278) |
| --- | ---: | ---: |
| S3 | 38 (0.73) | 6 (0.022) |
| V1 | 42 (0.81) | 10 (0.036) |
| V2 | 43 (0.83) | 7 (0.025) |

Selection, coverage and held-out error are unchanged.

### c6b — `NoiseCorrelated` state (E3)

Three of the five wrong `Resolved` runs over S3, V1 and V2 have correlated
(AR(1)) noise. The information criterion assumes independent errors.
* **Rule.** When the Lin-KK residual signs fail the runs test
  (z < −1.96, on a spectrum that carries noise), no selection state is
  granted.
* **Synthetic effect.** Pooled `Resolved` precision goes from 91/96 to 85/88.

| draw | `Resolved` correct / total | Wilson lower bound |
| --- | --- | ---: |
| S3 | 25/25 | 0.867 |
| V1 | 32/33 | 0.847 |
| V2 | 28/30 | 0.787 |

Cost on real data: `Resolved` falls from 37 to 4 (M3) and from 17 to 10 (U3).
The residuals of real instruments are mostly correlated. Not yet discussed
with the author.

## Rejected

* **Non-converged fits inside the support window as competitors.** Offline,
  this blocked 26 of 33 correct `Resolved` runs.
* **S1 (every move around the runners-up).** dev-A20 13/20 vs 15/20.
* **S2 (refit the five leaders with 4 096 starts after the neighbourhood).**
  dev-A20 14/20 vs 15/20, with 1.3× the time.
* **S3 (a runner-up also tries `+L` when the leader carries an inductance).**
  * The motivating case: in `…0018` the DRT reports no inductance (no
    positive Im), yet circuits with L win by 52 AICc, and only one seed finds
    them.
  * Result: dev-A 31/50 vs 33/50 (0 gained, 2 lost).
* **Lesson.** Every extra exploration tried (S1, S3, earlier C3) adds
  seed-dependent near-ties. Every cut (C1, C4, C5 of the 2026-11-05 lab)
  costs truth.

## Open

* **E7 (U3 coverage 118/150).** The unanswered runs come from:
  * nasa-pcoe: mixed-sign spectra, outliers, all candidates non-identifiable;
  * buchicchio: split density;
  * too few points for the split;
  * Lin-KK failures.
* **E2 (seed stability).** Most of the remaining instability is a circuit one
  or two edits away, found by one or two seeds.
