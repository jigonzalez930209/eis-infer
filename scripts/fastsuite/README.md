# Fast suite

One command decides whether an engine change is kept: every endpoint of the
sealed tests plus the physical-circuit sets, for one build, paired against a
stored reference run, in under two hours on 28 threads.

```bash
cargo build --release -p eis-pipeline
make fast-suite BIN=target/release/eis NAME=<tag> REF=<reference tag>
# or: python3 scripts/fastsuite/suite.py run --binary <eis> --name <tag> --ref <ref> --workers 14 [-- <flags>]
```

The reference is the run of the current engine with the same command (a tag
under `~/eis-dev-work/score`); it is never re-run. Outputs:
`~/eis-dev-work/score/<tag>/suite-<ref>.json` and `~/eis-dev-work/phys/<tag>`.

## Steps

| step | set | runs | endpoints | time |
| --- | --- | --- | --- | --- |
| PH | measured dummy cells (12, `datasets/banks/dummy-*`) + synthetic physical bank PS (40, `physical_synth.py`, seed 20261109) | 52 | Top-1 (strict / equivalent / class), Top-5, false certainty, noise-free flag | 4.5 min |
| S3 | labelled synthetic draw of test 3 (330) | 330 | E1, Top-5, E3, E4, E5, E8 | 12.6 min |
| M3, U3 | measured spectra of test 3 (150 + 150) | 300 | E6, E7, held-out RMSE, Resolved | 15.3 + 10.3 min |
| ST3 | stability subset of test 3 (60 × 6 seeds) | 360 | E2 | 37.6 min |

Measured with the released build on an otherwise idle 28-thread machine
(14 workers × 2 threads): **80 minutes** in all. A machine shared with
another campaign takes two to three times longer.

The stability step uses the first six of the sealed tests' eleven seeds. On
the stored ST3 runs of three engines, 569 of 600 random six-seed subsets gave
the eleven-seed verdict; the other 31 lost significance on a real
improvement, and none produced a spurious loss.

A step that is significantly worse than the reference stops the suite and
the change is reverted (`--keep-going` runs every step anyway):

* a paired one-sided exact McNemar p < 0.05 against the candidate on E1, on
  answered spectra, on seed stability or on the physical Top-1 (class);
* a failed absolute gate (E3, E4, E5, E8);
* a raw Top-5 truth count 6 or more below the reference;
* a median paired held-out RMSE ratio above 1.05;
* more false certainty (class) or noise-free flags on the physical sets.

## Why these sets are enough

They are the sets of the sealed tests' design: the same sizes, the same
endpoint code (`scripts/test3/endpoints.py`) and the same paired tests, so a
decision has the statistical power of a sealed-test opening. The larger
development tiers (V1, V2, dev-A, dev-B; about three more hours) add nothing
the suite misses: `python3 scripts/fastsuite/suite.py concordance` reads the
23 stored scorecards and finds no comparison in which those tiers found a
significant loss that S3, M3, U3 and ST3 did not.

The physical step covers what no other set does: a measurement whose noise is
an order of magnitude below the instrument's accuracy.

## Physical scoring

`physical_set.py` scores a run against the constructed network:

* `top1`: canonical equality (the sealed test 5 rule);
* `top1_equiv`: also a response-equivalent form (`EQUIVALENT_CLASSES`: the
  Foster and Cauer realisations of one RC network, equal to 1e-15 for every
  parameter set) and a top-level series inductance (leads);
* `top1_class`: `top1_equiv` with every CPE read as a capacitor (a capacitor
  with dielectric loss is a CPE with n close to 1);
* `false_certainty[_class]`: a `Resolved` run whose Top-1 does not match.
