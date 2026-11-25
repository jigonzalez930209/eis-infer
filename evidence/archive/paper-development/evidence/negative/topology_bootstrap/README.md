# Topology-switching bootstrap on the stored Top-5

**Spectra:** 100  
**Samples per spectrum:** 100  
**Reference:** stored top-1  
**Samples succeeded:** 9192/10000

| metric | value |
| --- | ---: |
| median top-1 winner fraction | 0.900 |
| mean top-1 winner fraction | 0.783 |
| top-1 is the modal winner | 89/100 |
| top-1 fraction ≥ 0.5 | 89/100 |
| top-1 fraction ≥ 0.8 | 67/100 |
| median top-1 fraction, 20-seed stable | 0.9 |
| median top-1 fraction, 20-seed unstable | 0.89 |

The bootstrap resamples the stored top-1 residuals and refits the
five stored candidates once per replica. The winner fractions are
descriptive: they are not a calibrated probability and do not cover
topologies outside the stored Top-5.
