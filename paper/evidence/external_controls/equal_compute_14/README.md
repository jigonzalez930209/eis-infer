# Strict equal-CPU-budget comparison

**Sample:** 14 synthetic spectra; **CPU cap:** 60 s per spectrum

Both tools run under the same hard `RLIMIT_CPU`. This is the
equal-compute protocol; it is not an equal-wall-clock or
equal-sampler comparison.

| metric | workspace | AutoEIS |
| --- | ---: | ---: |
| answered | 14/14 | 2/14 |
| canonical truth | 10/14 | 0/14 |
| median CPU seconds | 11.49 | 60.09 |
| CPU timeouts | 0 | 9 |

Top-1 circuit agreement: 0/14.

The CPU cap is common; the internal search controls are not
interchangeable. No universal speed or accuracy claim is made.
