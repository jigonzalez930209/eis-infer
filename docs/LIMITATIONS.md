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
All values below are from the final engine (`paper/results_registry.json`).

- The production Top-1 is stable on 47/100 of the critical 100 × 20 spectra and
  the raw Top-5 on 17/100 at 1 024 starts. This is a measured limitation.
- The 100 × 20 causal audit classifies 19 000/19 000 seed pairs: 76.5 %
  stable, 23.0 % candidate-set change, 0.4 % AICc-order change and 19 alias-only pairs.
- The 1 024-start budget is retained. 512 starts reproduce the 1 024-start Top-1
  on 87.7 % of 1 000 spectrum–seed pairs; no adaptive policy reached the 95 % gate
  (the adaptive replay was run on an earlier build).
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- The full Top-5 per-model campaign reports 750/750 models, 64.5 % bootstrap
  success and 98.5 % finite profiles.
- `TopologyDependent` is a native state for a mixed Top-5.
- DRT is useful for candidate generation: on 304 synthetic spectra, Top-5 recall
  228 vs 200 and Top-1 truth 222 vs 195 without DRT.
- L-curve is the production DRT selector; GCV/mGCV/LOO over-resolve on this
  grid.
- Track C and Track D are controls, not a leaderboard. Track D native workflow:
  workspace 126/147 canonical vs AutoEIS 11/147 on the supported sample, where
  AutoEIS cannot express the W, Wo, Ws and Gerischer families (not a comparison of
  accuracy); the
  equal-CPU subset answers 14/14 vs 0/14 at 60 CPU-seconds per spectrum.
- The integrated 300-spectrum matrix shows no candidate that dominates the
  baseline.
- Re-evaluation set B answers 96.7 % (145/150) and set C 96.0 % (96/100), with
  median held-out relative RMSE 5.24e-3 and 6.14e-3; both sets were opened during
  development and used to choose the final configuration
  (`paper/evidence/engine_comparison.json`), so they are development estimates.
- The prospective sealed test (100 spectra, 19 banks outside every partition, whose
  earlier sample informed the Lin-KK rule) answers 72.0 %
  (72/100) with median held-out relative RMSE 6.67e-3: it fails the coverage gate.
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
- "Equivalent-circuit selection is unstable in general": the instability was
  measured with one engine and is mainly seed-dependent candidate discovery.
- "Sets B and C confirm the engine": the final configuration was chosen with them.
- "`LibraryInsufficient` shows that the circuit is missing from the library": it
  means no acceptable fit within the library.
- Any reading of the BatteryDEV or `corrosion-bayesian-sets` results as results on
  measured spectra.
- "The decision states are correct": they were never checked against spectra of
  known circuit.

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

The record is deliberately reported including its failures. The values in this
section are those of the builds that opened each set at the time, not of the final
engine:

- First confirmation: 150 spectra, coverage 86.7 % (130/150), NO-GO.
- Diagnostic replay: coverage 150/150; the 20 `data_invalid` cases were a
  quality-report artefact of the split; not promotional.
- Corrected set A: QC-before-split plus a strict ratio gate; 54.7 % (82/150), NO-GO.
  Sixty-three of the 68 abstentions came from a 4-points-per-parameter clause
  frozen without calibration.
- Corrected set B (disjoint from set A): the ratio clause became a warning; coverage 96.0 % (144/150), GO.
- Sealed final test: 96.0 % (96/100), GO. Disjoint from A and B; opened once after the set-B GO.
- First prospective sealed test (23-bank pool): 70.0 % (70/100), opened once with an
  earlier build; replayed with the final engine at 69.0 % (69/100).
- Final engine: every campaign rerun; the four sets above become re-evaluation sets
  (set B 96.7 %, set C 96.0 %), and a second prospective sealed test, frozen before
  its run, answers 72.0 % (72/100), NO-GO on coverage.

The first corrected NO-GO remains published. The re-evaluation and sealed sets are
closed and are never reused as confirmation.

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
- The critical 100 × 20 stability campaign ran in quick mode (four base library
  candidates, no structural enumeration); it was not repeated in full mode.
- 1 316 of the 2 969 development spectra and the whole held-out front are synthetic
  or noise-free (BatteryDEV fits below 1e-6 relative RMSE; corrosion sets generated
  with 2 % noise); the tuning set holds 108 such spectra of 172.
- The internal held-out front and two rules of the decision cascade were
  development-exposed (commit `02ea22a`, `engine_comparison.json`).
- The validity states have not been validated against the synthetic banks of known
  circuit.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- the full development history and historical tags;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

Those are either in the private archive, in the manuscript/supplement, or in
the published evidence record.
