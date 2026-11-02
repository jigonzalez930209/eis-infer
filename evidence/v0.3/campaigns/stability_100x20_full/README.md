# Stability campaign — 100 spectra × 20 seeds (quick)

**Spectra:** 100  
**Seeds:** 20  
**Starts per fit:** 1024  
**Runs:** 2000 evaluated / 0 rejected  
**Complete spectra:** 100 / 100  
**Source:** `data/real/lg3500-cathode-eis` (72) + `data/real/zenodo-21700-eis` (28)  
**Mode:** quick (1024 starts), no uncertainty

## Stability

| metric | value |
| --- | ---: |
| Top-1 stable in all seeds | 46/100 (46.0 %) |
| Top-5 set stable in all seeds | 17/100 (17.0 %) |
| Median modal frequency | 0.950 |
| Median entropy (nats) | 0.199 |
| Mean pairwise Jaccard | 0.757 |

## Reading

At the 1 024-start budget the 20-seed surface is more stable than
the 32-start quick campaign (10.0 % Top-1 / 0.0 % Top-5), but it
remains below the 300 × 11 design (53.0 % Top-1). Eleven seeds
still overstate stability on this bank; the 20-seed full-budget
surface is the honest one for the next policy design.

## Basin sweep

| threshold | median clusters | median supported |
| ---: | ---: | ---: |
| 0.001 | 256 | 0 |
| 0.005 | 256 | 0 |
| 0.01 | 256 | 0 |
| 0.05 | 256 | 0 |
| 0.1 | 254 | 0 |

## Limits

- quick mode (1024 starts), no uncertainty.
- One bank; the campaign is a stability design, not a confirmation.
- Rejected spectra stay in the denominator.
