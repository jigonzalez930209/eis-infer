# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 13/14 | 0/14 |
| canonical truth | 11/14 | 0/14 |
| median CPU seconds | 52.58 | 60.25 |
| CPU timeouts | 1 | 14 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.
