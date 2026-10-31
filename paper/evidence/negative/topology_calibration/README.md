# Topology-bootstrap calibration audit

**Sample:** 192 synthetic spectra; **calibration / confirmation:** 96 / 96

The map is isotonic regression from the stored top-1 winner fraction to
the probability that the stored top-1 is canonically correct. The
confirmation spectra are disjoint and never enter the fit.

| metric | raw fraction | isotonic map | linear map |
| --- | ---: | ---: | ---: |
| Brier | 0.1025 | 0.1033 | 0.0948 |
| log loss | 0.4514 | 0.4486 | 0.3216 |
| ECE | 0.0776 | 0.0614 | 0.0554 |
| observed rate | 0.844 | 0.844 | 0.844 |

Base-rate Brier on confirmation: **0.1319**.
Adopted: **False** (ECE ≤ 0.05 and Brier below the base rate).
Linear map: p = 0.3352 + 0.6301 × fraction.

## Reliability (isotonic)

| bin | n | predicted | observed |
| --- | ---: | ---: | ---: |
| 0.0-0.2 | 3 | 0.000 | 0.333 |
| 0.4-0.6 | 7 | 0.500 | 0.429 |
| 0.6-0.8 | 5 | 0.750 | 0.400 |
| 0.8-1.0 | 81 | 0.893 | 0.926 |

The bootstrap fractions remain conditioned on the stored Top-5 and do
not cover topologies outside it. If the map is not adopted, the
fraction stays a descriptive trust diagnostic.
