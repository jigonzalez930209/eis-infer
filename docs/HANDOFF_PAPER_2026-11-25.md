# Handoff — paper ready for submission (2026-11-25)

Branch `robust-calibration`. Engine of the paper: `be536a4` (binary SHA-256
`b98b82ce…f8e3`); its default configuration reproduces the frozen build
`1dda2ea` on the full corpus.

## State

- `make check` passes; manuscript, supplement, cover letter, complete PDF,
  figures 2–5 (JES) and graphical abstract regenerated from the evidence.
- `cargo test --release --workspace` passes.
- The paper package (`paper/`) holds only the reported evaluations; material
  of earlier evaluations is in `evidence/archive/paper-development/`.

## Decisions taken

- Test 7 (laboratory dummy cells) is reported against its frozen gates:
  prospective FAIL (Q1 8/15, Q2 13/15; Q3 and Q4 pass). The calibrated and
  noise-floor reanalyses are exploratory, post hoc.
- The declared accuracy is read from the measurement before the analysis
  (manuscript Table 1, equation 4): 0 for model-generated spectra; 0.3 %
  default; `max(1 %, 3 × Lin-KK relative residual)` from the noise floor; the
  chain floor of the de-embedded standards when standards on the same chain
  exist. The engine has no automatic mode: the user passes the value with
  `--accuracy-floor a --instrument-accuracy=a --accuracy-all-candidates`.
- Reported limits: the noise-floor rule is validated on RC networks only (on
  the LC networks L4–L5 it made 3/7 wrong commitments) and costs top-1 on M9
  (210→148, 212→124 of 240).
- Only the final engine and its results appear in the paper; no development
  history.
- The 33/33 reanalysis is presented as post hoc in the abstract, highlights,
  conclusions and cover letter; the rule is a hypothesis for test 8.

## Robustness analyses (supplement S10, `paper/audits/WEAKNESSES.md`)

- Factor of the noise-floor rule: 33/33 calibrated at every k from 2 to 7
  and leaving each network out; LC networks: wrong commitments 3 at k = 3,
  0 at k = 4 (`scripts/paper/accuracy_factor.py`).
- S3R replicate (seed 348790058): 163/200, commitments 83/89, out-of-library
  false certainty 9/78 (above 10 %) (`scripts/paper/s3_replicate.py`).
- Risk and coverage on S3R: engine 98 commitments, 15 wrong; naive AICc gap
  >= 4: 56, 23 wrong (`scripts/paper/risk_coverage.py`).
- AutoEIS on the 40 circuits it can express: 37 vs 3; plain-AICc baseline
  with impedance.py: 60/80 (`scripts/paper/e1_aicc_baseline.py`).
- These ran on a rebuild of `be536a4` (SHA-256 `ed5a615e…55f6`).
- Added 2026-11-27, rebuild of `be536a4` (SHA-256 `ed3fdea1…6209`):
  - Constants on S3R (ĉ floor 0.1/0.4, identifiability 0.25/1.0, parsimony
    2/4/16): top-1 163/200 over floor and identifiability, 152–165 over
    parsimony, out-of-library 9/78 everywhere (`scripts/paper/s3r_sensitivity.py`).
  - Test-7 equivalence: 726/726 reports identical except timing
    (`scripts/paper/test7_equivalence.py`).
  - Validity thresholds on the 32 062 measured spectra: `DataInvalid` 12.7–22.1 %
    over the grid, 17.0 % at production (`scripts/paper/validity_sensitivity.py`).
  - Full mode on the 32 062 measured spectra (~26 h, 28 threads): states
    32.6 % vs 32.8 % quick; circuit agreement 66.8 % where both commit
    (`scripts/paper/quick_vs_full.py`; rows in
    `paper/evidence/equivalence/quick-vs-full/rows/*.csv.gz`).

## Test 8P (2026-11-28)

Blind test of the noise-floor rule on public measured networks, registered
before download (`paper/protocols/test-8-public/`, commits `0f4bfbf` →
`62aa36e` → `fb81e2a`): RC class 390/390, 0 wrong commitments, Warburg 0/3 on
the ferri/ferrocyanide cells (fails Q5). Inductor and CPE networks have no
public data; they stay with the laboratory test 8. Supplement S7, Table S12.

## Pending

- Laboratory: LCR of the 11.4 Ω and 100.6 Ω standards; test 8
  (`paper/protocols/test-8/`), deposited on OSF before measuring.

## Library fix in this round

`eis calibrate-standard` weighed each standard by 1/|Z|⁴ (a 1/|Z|² weight on
an already relative residual). Now weight 1, and `fixture.json` reports per
standard the largest and RMS relative deviation after de-embedding and their
maximum, `chain_floor` (commit `be536a4`, test
`standards_of_different_magnitude_weigh_alike`).

## Rebuild on another machine

```bash
scripts/mem-guard.sh cargo build --release -p eis-pipeline   # 14 GiB machines: keep the guard
python3 scripts/paper/accuracy_window.py --work <disk dir, not tmpfs> \
    --out paper/evidence/accuracy-window/summary.json         # ~1 000 runs, about 1 h on 28 threads
# M9 control: default runs first (eis bench on each bank), then
python3 scripts/paper/accuracy_noise_m9.py \
    --panel a datasets/banks/m9-impedancepy-a <runs a> \
    --panel b datasets/banks/m9-impedancepy-b <runs b> \
    --work <disk dir> --out paper/evidence/accuracy-window/m9-noise-rule.json
python3 scripts/paper/registry_build.py --write
make figures paper complete
python3 scripts/paper/checksums.py --write
make check
```

Run directories are large (about 1 GB for the sweep): put `--work` on disk,
not on `/tmp`. The paper itself needs only the committed evidence; the sweeps
are needed only to recompute it.

## Open before submission

- CRediT roles and ORCID of every author.
- Suggested reviewers confirmed by the PI.
- Make the code repository public and check the URL; Zenodo DOI of the
  release.
- A prospective test of the declared-accuracy rules (standards measured at the
  start and end of each session, new networks) remains future work.
