# Limitations and claims

**Status:** public release  
**Scope:** what the evidence supports and what it does not.

Every value below is from the released engine and resolves to
`paper/results_registry.json` (human index: `paper/FINAL_NUMBERS.md`) or to the
evidence under `paper/evidence/`. The manuscript sections named are those of
`paper/MANUSCRIPT.md`.

## 1. Allowed claims

- The engine reproduces deterministic fits, rankings and reports for the same
  input, seed and configuration.
- The raw Top-5 is the effective-AICc order after certification and canonical
  deduplication; the production Top-5 applies the window-8 parsimony policy.
  Both are fixed, auditable candidate sets and their stability is reported as a
  distribution, not as a probability of truth.
- The selected circuit is more stable than the model set. On the critical
  100 × 20 battery sample the production Top-1 is the same in every seed for
  79/100 spectra and the raw Top-5 for 53/100; on the 300 × 11 design the
  canonical Top-1 is stable for 75.3 % (226/300) and the raw Top-5 for 53.3 %
  (160/300); on the 150 × 11 replication, 72.7 % (109/150) and 55.3 % (83/150).
- The instability is caused by the search (candidate generation and fitting),
  not by the ranking criterion: with every seed fitting the union of candidates
  the stable Top-1 rises from 79/100 to 94/100 and the support set from 58/100
  to 75/100; the effective-AICc winner equals the nominal-AICc, effective-BIC
  and nominal-BIC winners in 2 874, 2 993 and 2 902 of 3 300 runs
  (`paper/evidence/review/`).
- A stable selection is not an identifiable one: of the 80 `StableSelection`
  spectra of the 20-seed sample, 56 have a primary model with an undetermined
  parameter and 22 are topology-dependent (Section 3.7).
- Disagreement envelopes are reproducible descriptive spreads; they are not
  calibrated predictive intervals.
- DRT is useful for candidate generation: removing it lowers the Top-1
  generating-topology recovery on 304 synthetic spectra from 70.7 % (215/304) to
  61.2 % (186/304).
- The external tools are controls, not a leaderboard. The element equations
  agree with `pyimpspec` on 160/160 vectors (maximum relative error 1.53e-15)
  and the same-topology fits agree with `pyimpspec`, `impedance.py` and AutoEIS.
  Each tool's own workflow, budget and speed are not compared: the tools search
  different libraries and AutoEIS cannot express the W, Wo, Ws and Gerischer
  families.
- Sealed test (protocol, sample, gates and analysis code committed before the
  engine was built; opened once): on 200 in-library, KK-consistent synthetic
  spectra the Top-1 is the generating circuit for 78.0 % (156/200); `Resolved`
  was issued 65 times and named the generating topology in 59; 2/78
  out-of-library spectra received a `Resolved` verdict; drift is flagged on
  41/52 drifting spectra and 10/278 consistent ones; the noise-free flag marks
  51/52 exact spectra and 0/278 noisy ones.
- On the measured parts of the sealed test a report was issued for 97.3 %
  (146/150) of M and 76.0 % (114/150) of U, with median held-out relative RMSE
  5.66e-3 and 6.11e-3.
- Re-evaluation set B answers 96.7 % (145/150) and set C 96.0 % (96/100). Both
  were opened during development, so they are development estimates.

## 2. Forbidden claims

- "The framework outperforms other selectors" or "is the best EIS selector".
- "The framework identifies the true circuit" or "the Top-1 is the physical
  truth".
- "The engine recovers the schematic of a physical circuit": the
  physical-circuit test failed (section 3).
- "The 95 % predictive interval is calibrated".
- "Universal abstention is calibrated".
- "DRT peaks prove a physical mechanism".
- "AutoEIS fails in general" from the reduced-budget sample.
- "The workspace is universally faster or more accurate" from a single
  toolchain or synthetic sample.
- Any claim that an expert panel, multi-institutional validation or independent
  reproduction was completed.
- "Equivalent-circuit selection is unstable in general": the instability was
  measured with one engine and is mainly seed-dependent search.
- "The sealed test passed its original gates": the coverage gate for part U was
  amended before the opening, and under the original 90 % gate it fails.
- "The sealed test covers a new measurement domain": every bank of M and U had
  other spectra available during development.
- "Sets A, B and C confirm the engine": they were opened during development.
- "`Resolved` is correct on measured spectra": its precision is known only on
  synthetic spectra of known circuit.
- "`LibraryInsufficient` shows that the circuit is missing from the library": it
  means no acceptable fit within the library.
- "The instrument-accuracy mode is validated": it was specified with the
  dummy-cell spectra in view and is an exploratory, opt-in policy.
- Any reading of the BatteryDEV or `corrosion-bayesian-sets` results as results
  on measured spectra.

## 3. Negative results preserved

| result | evidence | consequence |
| --- | --- | --- |
| Coverage on unseen measured spectra below target | sealed test, part U: 76.0 % (114/150) against a 90 % gate | reported under both the original and the amended gate (Table 5) |
| Physical-circuit test failed | 11 dummy-cell spectra: schematic topology Top-1 in 0/11 and in the raw Top-5 of 0/11 | reported in Section 3.9; no recovery claim |
| `Resolved` is rare on measured spectra | 0/150 in M, 8/150 in U, none of the 20-seed sample | reported as a finding; the report carries the reason for every abstention |
| The model set is less stable than the winner | 53/100 against 79/100 | the Top-5 is reported with its stability |
| Error weighting changes the answer | unit instead of modulus weighting: same Top-1 in 14 of 30 | declared as an assumption of the ranking |
| Minimum-RMSE ranking recovers fewer generating circuits | harmonised 147: 28/147 against 117/147 under AICc | the AICc reanalysis is post hoc and is reported as such |
| Smaller start budgets change the answer | 512 / 128 / 32 starts: same Top-1 as 1 024 in 93.5 % / 84.0 % / 77.0 % of pairs | the fixed budget of 1 024 starts is kept; no adaptive rule |
| Accuracy-aware policy removes real arcs | 80 clean battery spectra: applied to 25, removed an arc in 11 | the mode is off by default |
| Calibrated intervals, universal abstention threshold, calibrated topology probability | not offered | the report states it (supplementary material, S19) |

## 4. Evaluation sets

- **Re-evaluation sets.** A first set (150 spectra), set A (150), set B (150) and
  set C (100) are pairwise disjoint and were frozen apart from the development
  banks. They were opened while the engine was developed, and 23 of their
  spectra (1, 6, 9 and 7) were used to tune it. They are reported with and
  without those spectra and never as confirmations.
- **Sealed test.** 330 synthetic spectra (S), 150 measured spectra of two banks
  (M) and 150 of 19 further banks (U); a stability subset of 60 runs with 11
  seeds. One recorded deviation amended the coverage gate for U before the
  opening.
- **Physical-circuit test.** 12 public spectra of dummy cells built from
  resistors, capacitors and a diode, measured by others; 11 seeds, full mode, no
  split. It fails P1 and P2 and passes P3 and P4.
- **Earlier samples.** The manifests and opening records of every set that was
  ever frozen, the earlier prospective samples included, stay in
  `paper/manifests/`; `scripts/paper/seal_check.py` checks each opening record
  against its manifest.

Closed sets are never reused as confirmation.

## 5. Human-only and external limitations

- The physical check is small: 12 spectra of three dummy networks. No dummy cell
  with distributed elements, no mechanism-controlled experiment, no expert panel
  and no multi-institutional validation.
- No independent third-party reproduction.
- A seed panel measures initialisation dependence; it does not find a winning
  seed, and its frequencies are not probabilities.
- The labelled denominators of the measured re-evaluation sets are 10 and 6
  spectra, too small for a ranking claim; Top-1/3/5 are secondary.
- The re-evaluation sets exclude every individually opened spectrum, but every
  licensed bank took part in the aggregate corpus pass; no set is a virgin bank.
- AutoEIS families that are not supported (W, Wo, Ws, Gerischer) remain
  unsupported, not failed.
- The critical 100 × 20 stability campaign ran in quick mode (four base library
  candidates, no structural enumeration); the full-mode samples show the same
  contrast.
- 1 316 of the 2 969 development spectra (44 %) and the whole held-out front are
  synthetic or noise-free.
- The ranking assumes proportional noise, independent real and imaginary errors
  and an AR(1)-like correlation across frequency; the thresholds 2 and 8 are
  declared policy values on the adjusted scale.
- The parameter states are screens, not calibrated against a ground truth of
  identifiability. Every parameter, parasitic inductances included, has the same
  veto.
- The rate of `Resolved` was not measured as a function of the profile factor,
  the ΔAICc window, the spread limit or the order of the checks.

## 6. What the repository does not contain

- raw per-spectrum campaign trees;
- roadmaps, status sheets and intermediate campaign reports;
- a claim of journal acceptance or peer review.

The campaign trees are regenerable from the committed inputs with the released
engine; the reproduction map is in the supplementary material (S14).
