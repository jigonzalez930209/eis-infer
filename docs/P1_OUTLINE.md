# P1 — outline of the rewritten paper (frozen engine `1dda2ea`)

Scope chosen 2026-11-22: lean method + benchmark. Every number comes from the
frozen engine; the campaigns run with the earlier engine are dropped (not
reported as the current engine). Snapshot of the final engine only: no
development history in the text (memory rule), but each set is labelled by
its role (development vs prospective), which the integrity of the claims needs.

## Working title

EIS-Infer: automated equivalent-circuit selection that abstains, tested on an
independent simulator, against AutoEIS and on laboratory dummy cells

## Thesis (one sentence)

An automated equivalent-circuit analysis can name the generating circuit at a
high rate, certify few wrong circuits, and say when it cannot decide — and its
claims can be checked on data it never saw.

## Structure (~6 500 words, JES)

1. **Introduction** (keep the framing: non-uniqueness, automation, model sets,
   abstention; shorten).
2. **Methods**
   - 2.1 Engine: candidate library (tiers: heuristic, literature, diffusion,
     structural enumeration, ML proposals), multistart LM fit, AICc ranking
     with the parsimony rule (window 8, iterated to a fixed point, never
     dropping an evidenced diffusion element), decision states (support
     window 4), Lin-KK validity, instrument-accuracy selection on measured data.
   - 2.2 Evaluation sets and their roles (table):
     development — S3 (330 labelled synthetic), M9 (480, independent simulator
     impedance.py), M3/U3 (300 measured), ST3 (60 × 6 seeds), PH (12 public
     dummy cells + 40 physical synthetics); prospective — test 7 (33 lab
     dummy-cell spectra, protocol frozen before the run) and the reserved
     partition (798 unseen measured spectra); descriptive — full-corpus pass.
   - 2.3 Endpoints (E1, E3, E4, E5, E8; Q1–Q4; R1–R3) and statistics.
   - 2.4 AutoEIS comparison protocol.
3. **Results and discussion**
   - 3.1 Labelled synthetic spectra (S3): top-1 159/200, top-5 186/200;
     selection states 70, of which 66 correct (Wilson 0.86–0.98);
     out-of-library false certainty 7/78; drift detection 38/52 with 6/278
     false; noise-free flag 51/52, 0 false.
   - 3.2 Independent simulator (M9): 210/240 and 212/240; residual errors
     classified (exact Foster/Cauer equivalence, series-vs-nested ambiguity,
     arcs outside the window).
   - 3.3 Comparison with AutoEIS (E1): 80 spectra; engine 77 exact / 80 class,
     AutoEIS 3 / 17, no answer on 31; 4.7 s vs 41 min per spectrum.
   - 3.4 Measured spectra: coverage (M3 146/150, U3 119/150), held-out RMSE,
     selection states (M3 25, U3 27; mustafa 25/30, galeotti 23/30, leonardi
     17/30, nrel 2/30 — non-identifiable primary), full-corpus pass.
   - 3.5 Stability across seeds (ST3 41/60).
   - 3.6 Dummy cells: public (PH) and laboratory test 7 — frozen gates fail
     (Q1 8/15, Q2 13/15), 0/33 false certainty, element values (R 28/37
     within 2 %, C 21/25 within 5 %); post-hoc relaxed gates reported as such.
   - 3.7 Prospective reserved partition: no shift on measured banks.
   - 3.8 Limitations (development sets reused in tuning, effective vs built
     networks, AutoEIS single configuration, unlabelled measured data).
4. **Conclusions**

## Supplement

Sealing and protocols (test 7 freeze/bind/open, deviations, reserved plan),
fast-suite design, M9 generator, E1 setup, per-bank tables, the full-corpus
summary.

## Registry

New entries from the new evidence folder `paper/evidence/frozen-engine/`
(collected summaries); the old c7r entries are removed with their text.

## Compute still running

Full-corpus pass with `1dda2ea` (~6 h); M9 re-scored with the frozen binary.
