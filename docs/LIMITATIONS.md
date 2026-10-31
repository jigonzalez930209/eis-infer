# Limitations and claims

**Status:** public release  
**Scope:** what the evidence supports and what it does not.

## 1. Allowed claims

- The engine reproduces deterministic fits, rankings and reports for the same
  input, seed and configuration.
- The raw Top-5 is the AICc order after certification and canonical
  deduplication, before the parsimony policy; the production Top-5 applies the
  frozen window-8 policy. Both are fixed, auditable candidate sets and their
  stability is reported as a distribution, not as a probability of truth.
- Top-1 is stable on 35 % of the critical 100 × 20 spectra and Top-5 on 22 %
  at 1 024 starts. This is a measured limitation.
- The 100 × 20 causal audit classifies 19 000/19 000 seed pairs: 77.7 %
  stable, 17.1 % AICc order and 5.3 % candidate set.
- The 1 024-start budget is retained. 512 starts reproduces 86.0 % and the best
  adaptive replay 88.5 % at 0.86× cost, below the 95 % gate.
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- The full Top-5 per-model campaign reports 750/750 models, 64.9 % bootstrap
  success and 96.0 % finite profiles.
- `TopologyDependent` is a native state for a mixed Top-5.
- DRT is useful for candidate generation: 304-spectrum Top-5 recall 186 vs
  134 and Top-1 truth 170 vs 128 without DRT, at +5.9 % median time.
- L-curve is the production DRT selector; GCV/mGCV/LOO over-resolve on this
  grid.
- Track C and Track D are controls, not a leaderboard. Track D equal-deadline
  workspace 121/147 canonical vs AutoEIS 11/147 on the supported sample; the
  equal-CPU subset answers 14/14 vs 2/14 at 60 CPU-seconds per process.
- The integrated 300-spectrum matrix shows no candidate that dominates the
  baseline.
- The second corrected confirmation coverage is 96.0 % (144/150) and the final test is
  96.0 % (96/100), with median train-only relative RMSE 5.29e-3 and 6.14e-3.
- QC-before-split removes the earlier `data_invalid` failure mode; the correction is
  methodological and auditable.

## 2. Forbidden claims

- "The framework outperforms the historical selector" or "is the best EIS
  selector".
- "The framework identifies the true circuit" or "the Top-1 is the physical
  truth".
- "The 95 % predictive interval is calibrated".
- "Universal abstention is calibrated".
- "DRT peaks prove a physical mechanism".
- "AutoEIS fails in general" from the reduced-budget sample.
- "The workspace is universally faster or more accurate" from a single
  toolchain or synthetic sample.
- Any claim that an expert panel, multi-institutional validation or
  independent reproduction was completed.

## 3. Negative results preserved

| proposal | evidence | decision |
| --- | --- | --- |
| Calibrated probabilistic intervals | ±5-point band | missed on at least one scheme; not adopted |
| Universal abstention | cross-bank transfer | fails; not adopted |
| Calibrated topology probability | 192-spectrum audit | ECE 0.055–0.078 > 0.05; not adopted |
| Adaptive start budget | 50 × 20 × 4 budgets | 88.5 % at 0.86×; rejected |
| Alternative optimizers | six-strategy pilot | none dominates; not promoted |
| Alternative DRT solvers | 100-spectrum audit | none promoted |
| Predictive tie-break | policy grid | no policy dominates |
| Universal superiority | external tracks | not demonstrated |

## 4. Historical sequence

The record is deliberately reported including its failures:

- First confirmation: 150 spectra, coverage 86.7 % (130/150), NO-GO.
- Diagnostic replay: coverage 150/150; the 20 `data_invalid` cases were a
  quality-report artefact of the split; not promotional.
- Corrected set A: QC-before-split plus a strict ratio gate; 54.7 % (82/150), NO-GO.
  Sixty-three of the 68 abstentions came from a 4-points-per-parameter clause
  frozen without calibration.
- Corrected set B (disjoint from set A): the ratio clause became a warning; coverage 96.0 % (144/150), GO.
- Sealed final test: 96.0 % (96/100), GO. Disjoint from A and B; opened once after the set-B GO.
- This release: editorial and packaging closure; no algorithm change, no new dataset,
  no new threshold.

The first corrected NO-GO remains published. The second corrected and final-test sets are closed and are
never reused as confirmation.

## 5. Human-only and external limitations

- No expert panel, dummy cells or multi-institutional validation.
- No independent third-party reproduction.
- A seed panel measures initialization dependence; it does not find a winning
  seed, and its frequencies are not probabilities.
- The DMCF consensus is not a prospective confirmation of a production default.
- The labelled denominators of 10 and 6 spectra are too small for a ranking
  claim; Top-1/3/5 are secondary.
- The corrected sets exclude every individually opened spectrum, but every licensed
  bank participated in the aggregate corpus pass; the sets do not claim a
  virgin bank.
- Unsupported AutoEIS families (W/Wo/Ws/Gerischer) remain unsupported, not
  failed.
- The full-sample equal-CPU external extension was not run.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- the full development history and historical tags;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

Those are either in the private archive, in the manuscript/supplement, or in
the published evidence record.
