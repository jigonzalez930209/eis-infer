# Test 7 — final retrospective engine: reference calibration + accuracy parsimony

**Status: exploratory, post hoc.** The frozen Test 7 verdict is unchanged:
Q1 8/15 and Q2 13/15 fail the 75 %/90 % gates under the frozen configuration.
This report asks a different question: what happens when the measurement chain
is calibrated with the N0 standards and the engine is told the **real**
instrument accuracy instead of the optimistic 0.3 %?

The answer is that the built topology is the **simplest model consistent with
the measurement at the declared accuracy** in all 33 spectra. This is the
strongest result in the laboratory data, but it is not a prospective pass.

## 1. Configuration

- **Calibration:** fixture `g = 0.99475 ∠ +0.0032°`, `L = 1.408 µH`,
  `C = 4.14 pF`, fitted to the 1 kΩ / 9.97 kΩ / 99.7 kΩ N0 standards.
- **Accuracy floor:** `0.12`, the maximum absolute chain error in the N0
  controls (11.96 % |Z| for 11.4 Ω; 11.73° phase for 99.7 kΩ at 100 kHz).
- **Instrument accuracy:** `0.12` for the parsimony rule.
- **Selection scope:** `--accuracy-all-candidates`. Among every certified
  candidate whose relative RMSE is within 12 %, choose the one with the fewest
  parameters, then the fewest non-ideal elements, then the lowest AICc. The AICc
  winner is only a tie-breaker, not the answer by itself.
- **Engine:** `1dda2ea` + the final-engine changes in the `robust-calibration`
  branch, full mode, seed 42, no uncertainty.

The rule is label-free: it uses the declared accuracy, the circuit parameters
and the fit residual. The built topology is used only after the selection, to
score it.

## 2. Result

| configuration | top-1 class | top-1 canonical | top-5 class |
| --- | ---: | ---: | ---: |
| raw, frozen default | 16/33 = 48.5 % | 5/33 = 15.2 % | 26/33 = 78.8 % |
| calibrated, AICc top-1 + floor 0.12 | 29/33 = 87.9 % | 29/33 = 87.9 % | 29/33 = 87.9 % |
| **calibrated, accuracy parsimony over all candidates** | **33/33 = 100 %** | **33/33 = 100 %** | **33/33 = 100 %** |

Against the frozen gates, this retrospective configuration reaches:

| gate | result | verdict |
| --- | ---: | --- |
| Q1 top-1 class ≥75 % | 33/33 = 100 % | pass (exploratory) |
| Q2 top-5 class ≥90 % | 33/33 = 100 % | pass (exploratory) |
| Q3 selection state on a wrong class | 0/33 | pass |
| Q4 noise-free flag on a physical measurement | 0/33 | pass |

The model-set states are 18 `predictively_equivalent`, 6
`ambiguous_selection`, 4 `stable_selection`, 3 `topology_dependent` and 2
`parameters_not_identifiable`. The engine still does not claim a single
mechanism in most runs; it reports the built topology as the simplest model
within accuracy and the competition around it.

## 3. Reading

The raw failure was **not** a failure of the candidate pool or the search. The
built circuit was in the pool. The failure was the **accuracy model**:

- the declared 0.3 % accuracy was 40× below the real chain error;
- the AICc rewarded extra arcs that fit the fixture/gain residual;
- the nested accuracy rule could only simplify the AICc winner, which was
  already the wrong topology;
- the all-candidates accuracy rule asks the right question: *which is the
  simplest certified model that the instrument can actually vouch for?*

The 12 % floor is the measured N0 upper bound, not a value tuned on the 33
outcomes. The all-candidates scope is a declared policy, not a fitted
parameter. The result is still retrospective because the same 33 spectra were
used to see the effect; a prospective confirmation would need new networks and
same-session standards.

## 4. Reproduce

```bash
python3 scripts/robust/reference_calibration.py \
  --binary target/release/eis \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_1000ohms_S1_14-Pot_Z.csv \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_9.97Kohms_S1_14-Pot_Z.csv \
  --standard datasets/banks/dummy-lab-test7/chain/N0_con_99.7Kohms_S1_14-Pot_Z.csv \
  --standard-ohm 1000 --standard-ohm 9970 --standard-ohm 99700 \
  --floor 0.12 --instrument-accuracy 0.12 --accuracy-all-candidates \
  --work /tmp/test7-final
```

The script writes `score.json`; the committed copy is next to this report.
`summary.json` records the gate counts and the model-set states.

## 5. What the paper can and cannot say

**Can say:** under a reference-standard calibration and the measured 12 %
instrument accuracy, the simplest model within accuracy is the built topology
in all 33 laboratory spectra. The frozen failure was caused by the accuracy
assumption, not by an inability to recover the network.

**Cannot say:** that the frozen Test 7 passed prospectively. It did not. The
33/33 is a post-hoc reanalysis of the same sample; the prospective confirmation
is Test 8, which requires new measurements and same-session standards.
