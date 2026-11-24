# Final-engine tests 5, 6 and 7

**Status:** retrospective evaluation of the final-engine selection rule on the
existing dummy-cell banks. The protocols and their original verdicts are
unchanged; this report measures what the **calibrated accuracy-parsimony**
configuration does on the same spectra.

Configuration: `--accuracy-all-candidates`, `--accuracy-floor 0.12`,
`--instrument-accuracy=0.12`; for Test 7 also the N0 reference fixture
(`g = 0.99475 ∠ +0.0032°`, `L = 1.408 µH`, `C = 4.14 pF`). Full mode, seed 42.

## PH — public dummy cells + synthetic physical bank

The Fast-suite PH step mixes 12 public **measured** dummy-cell exports with 40
**synthetic** built networks. The split matters:

| subset | reference arm | current binary | policy |
| --- | ---: | ---: | --- |
| measured 12, 12 % + all-candidates | 4/12 | **11/12** top-1 class | measured-data policy |
| synthetic 40, default 0.3 % | 14/40 | **38/40** top-1 class | default; guard inactive |
| combined 52 | 18/52 | 49/52 | mixed |

The earlier Fast-suite PH result (48/52; measured 10/12) was produced by the
**pre-guard** binary at 0.3 %. It is retained as a control; the guarded
measured policy is the 11/12 row. The synthetic 40 are not evidence for the
measured-data policy: they run the default path.

The public measured subset moves from 4/12 to 11/12 under the 12 % policy; the
synthetic built networks are 38/40 under the default engine.

## Test 5 — public dummy cells (D1 + D2)

| endpoint | original released arm | final-engine rule |
| --- | ---: | ---: |
| P1 top-1 class (≥75 %) | 0/11 = 0 % | **10/11 = 90.9 %** |
| P2 built class in top-5 (all) | 0/11 = 0 % | **11/11 = 100 %** |
| P3 selection state on a wrong class | 0 | **0** |
| P4 noise-free flag | 0 | **0** |

D1 (Randles `R0-p(R1,C1)`): 8/8 top-1 class, 8/8 canonical, 8/8 top-5.
D2 (Beaunier `p(C1,R1-p(R2,C2))`): 2/3 top-1 class (the two Hiadac sweeps),
3/3 top-5; the pulse-excitation sweep is rejected, not committed.

Canonical top-1: 8/11. The class match accepts the effective network (series
lead inductance and lossy capacitor); the canonical match does not.

## Test 6 — laboratory networks (L1–L6)

| endpoint | original released arm | final-engine rule |
| --- | ---: | ---: |
| Q1 top-1 class, gated L1–L3 (≥75 %) | 4/10 = 40 % | **7/10 = 70 %** |
| Q2 built class in top-5, gated | 8/10 = 80 % | **9/10 = 90 %** |
| Q3 selection state on a wrong class | 0/17 | **0/18** |
| Q4 noise-free flag | 0/18 | **0/18** |

Q1 is still below the 75 % line: the two `p(R1,C1)` sweeps `p_r1_c1` and
`p_r1_c2` select a series `R0-C1` within the 12 % accuracy, a topology
ambiguity that a phase-aware check would remove. Q2 reaches the 90 % line.
The reactivity guard (a pure `R0` is never selected by the accuracy rule) removed
the false certainty that the first all-candidates pass produced on L4/L6.

## Test 7 — laboratory networks N1–N9 (calibrated)

| endpoint | frozen verdict | final-engine rule |
| --- | ---: | ---: |
| Q1 top-1 class (≥75 %) | 8/15 = 53.3 % | **33/33 = 100 %** |
| Q2 top-5 class (≥90 %) | 13/15 = 86.7 % | **33/33 = 100 %** |
| Q3 selection state on a wrong class | 0/33 | **0/33** |
| Q4 noise-free flag | 0/33 | **0/33** |

The calibrated all-candidates rule selects the exact built topology in every
spectrum (class and canonical). This is the result of
`paper/evidence/test-7-final/REPORT.md`.

## Reading

The final-engine rule improves every dummy-cell family over the released arm:
Test 5 goes from 0/11 to 10/11 top-1 class, Test 6 from 4/10 to 7/10, Test 7
from 8/15 to 33/33. Test 5 passes its gates; Test 6 Q1 remains below the 75 %
line and Test 6 is not claimed as a pass. The remaining Test 6 misses are a
series-vs-parallel RC ambiguity inside the declared accuracy, not a false
certainty. All three families report zero false certainty and zero noise-free
flags.

## 6 % sensitivity on the real dummy cells

Lowering the declared accuracy from 12 % to 6 % makes the policy too strict:

| set | 12 % | 6 % |
| --- | ---: | ---: |
| Test 7 top-1 class / canonical / top-5 | 33/33 / 33/33 / 33/33 | **27/33 / 27/33 / 27/33** |
| Test 7 false certainty | 0/33 | **1/33** |
| Test 5 + diode top-1 class | 11/12 | **11/12** |
| Test 6 gated Q1 / Q2 | 7/10 / 9/10 | **6/10 / 9/10** |
| PH measured top-1 class | 11/12 | **11/12** |

The six Test 7 misses are exactly N1_1 and N5, all three sweeps: the 10 ms
parallel RC. Its best one-arc fit after the fixture calibration has a relative
residual of about 9–11 %, so at a 6 % floor the one-arc model is not admissible
and the engine selects a two-arc model. The 12 % floor is the measured chain
error and admits the built circuit; 6 % is below the model mismatch and
rejects it. Test 6 loses one gated spectrum for the same reason. Test 5 and
the PH measured subset are unchanged because their residuals are below 6 %.

**Conclusion:** 6 % is not an improvement. The 12 % value is the measured N0
upper bound, not an arbitrary relaxation; lowering it to 6 % re-introduces the
over-complex selection on the 10 ms networks. The 12 % configuration remains
the recommended one.

### 6 % on the full fast suite

The same 6 % configuration on the development suite:

| step | endpoint | 6 % | reference | verdict |
| --- | --- | ---: | ---: | --- |
| PH | top-1 class | 46/52 | 18/52 | ok (measured 11/12, synthetic 35/40) |
| S3 | E1 top-1 truth | 66/200 | 158/200 | **worse**, p_worse=0.0 |
| S3 | E4 false certainty | 27/78 = 34.6 % | 3/78 = 3.8 % | **gate fail** |
| S3 | top-5 truth | 154/179 | 179/179 | **worse** |
| M3 | median held-out RMSE | 3.32e-2 | 5.48e-3 | **5.13× worse** |
| U3 | median held-out RMSE | 3.89e-2 | 7.83e-3 | **4.76× worse** |
| ST3 | stable top-1 | 59/60 | 41/60 | better stability |
| — | verdict | **revert** | — | 73.1 min |

The 6 % floor over-simplifies the models: the selected circuits are more
stable across seeds but predict held-out frequencies 5× worse on M3/U3, and
the synthetic E1/E3/E4 gates fail. ST3 improves because a simpler model is
easier to reproduce, not because it is more accurate. The suite says
**revert**.

M9 at 6 % gives panel A top-1 72/240 and top-5 211/240, panel B top-1 59/240
and top-5 215/240. Against the default 210/240 and 212/240, the 6 % policy is
still invalid for the independent simulator; panel B keeps the truth in the
pool (233/240) but selects a different, simpler topology. The default M9
remains 210/240 and 212/240 top-1, with 216/240 and 235/240 in the pool. The raw
suite JSON is `fastsuite-acc6.json`; the M9 JSONs are `m9-acc6-panel-a.json`
and `m9-acc6-panel-b.json`.

## Scope: real versus simulated

With the 1 % guard active, the good results are **entirely real measured
spectra**:

| set | real measured | simulated | endpoint |
| --- | ---: | ---: | --- |
| Test 5 D1+D2 | 11 | 0 | P1 10/11, P2 11/11 |
| Test 6 L1–L6 | 18 | 0 | Q1 7/10, Q2 9/10 |
| Test 7 N1–N9 | 33 | 0 | Q1/Q2 33/33 |
| PH measured (12, overlaps Test 5) | 12 (1 extra diode) | 0 | 11/12 |
| **unique guarded real spectra** | **63** | **0** | — |

The feature is **not** applied to the synthetic banks: S3 (330), M9 (480), the
40 PS synthetic physical networks, and the 81 512 synthetic corpus spectra.
Those run the default path (or the negative controls described below). The
60 381 real corpus spectra also run the default path because they have no
same-session reference standards; the policy is a per-session calibration
protocol, not a corpus-wide default.

## Fast suite M3 / U3 / ST3 at the 0.3 % default

The all-candidates flag is inactive below 1 %, so these steps measure the
default path with the final binary:

| step | endpoint | result | reference | verdict |
| --- | --- | ---: | ---: | --- |
| M3 | coverage | 146/150 = 97.3 % | 148/150 | ok, no worse |
| M3 | median held-out RMSE | 5.21e-3 | 5.48e-3 | ok |
| U3 | coverage | 119/150 = 79.3 % | 118/150 | below the absolute 90 % target, no regression |
| U3 | median held-out RMSE | 6.52e-3 | 7.83e-3 | ok |
| ST3 | seed-stable top-1 (6 seeds) | 41/60 = 68.3 % | 41/60 | ok |
| story | verdict | **promote** | — | 164 min |

The U3 coverage remains the known negative result (below 90 %); the step gained
one answered spectrum and lost none. The guard keeps these sets on the frozen
default, so the synthetic and measured development claims are unchanged.

## S3 negative control and the 1 % guard

The all-candidates scope is a **measured-data policy** and is active only when
the declared accuracy is at least 1 %. At the high-precision 0.3 % default, the
scope falls back to the existing nested accuracy rule. A 20-spectrum A/B on the
S3 synthetic bank at 0.3 % gave **identical selections with and without the
flag** (`s3_scope_guard.json`: 20/20, 0 differences). The earlier Fast-suite S3
run with the flag at 0.3 % was therefore a deliberate negative control: it
showed that searching every candidate at high precision over-simplifies
synthetic CPE/C and diffusion spectra (E1 137/200 vs 158/200; E4 11/78 vs
3/78). The guard prevents that configuration from affecting the default or the
synthetic evaluation.

The full S3 result therefore remains the frozen-engine default, not the
all-candidates 0.3 % stress test.

## Full corpus — regression verification

The full pass with the final binary and `--accuracy-all-candidates` analysed
**141 893 spectra with 0 errors**. Because the all-candidates scope is inactive
at the default 0.3 % (and at the `--instrument-accuracy=0` of the synthetic
sector), the summary is **identical to the frozen baseline in every count**:
coverage/status, evidence bands, `resolved_states` (17 501), all state counts
and Lin-KK failures (2 662). Only wall time changes: 232 208 s → 242 087 s
(+4.3 %).

This is a regression check, not a test of the 12 % measured-data policy. The
12 % policy is a per-session calibration protocol and cannot be applied
globally without standards for every bank. The corpus confirms that the new
code does not change the default behaviour or introduce a single engine error.
Evidence: `corpus-final-summary.json` and `corpus-diff.json`.

## M9 negative control

The same measured-data policy at 12 % must not be applied to the independent
simulator's synthetic spectra. On M9 panel A it gives top-1 71/240 (29.6 %) and
top-5 204/240 (85.0 %), against the default 210/240 and 216/240. The 12 %
policy flattens CPE and distributed-element differences that the synthetic bank
contains by construction. The default M9 result remains 210/240 and 216/240;
the all-candidates configuration is not used for M9. The corpus pass disables
the instrument accuracy for the synthetic sector, so it is unaffected.

These are retrospective evaluations on the existing banks. They do not change
the frozen verdicts.
