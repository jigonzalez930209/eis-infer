# Critical stability campaign — 100 spectra × 20 seeds

**Sample:** 100 spectra from `lg3500-cathode-eis` (72) and
`zenodo-21700-eis` (28).  
**Seeds:** 20. **Starts per fit:** 1,024. **Runs:** 2,000 evaluated, 0 rejected.  
**Mode:** quick (1,024 starts), no uncertainty.

## Stability

| metric | value |
| --- | ---: |
| production Top-1 stable in all seeds | 35/100 (35.0 %) |
| raw AICc Top-5 stable in all seeds | 14/100 (14.0 %) |
| production Top-5 stable in all seeds | 22/100 (22.0 %) |
| median modal frequency | 0.900 |
| median entropy (nats) | 0.325 |
| mean raw pairwise Jaccard | 0.834 |
| median raw Jaccard | 0.846 |
| mean production pairwise Jaccard | 0.892 |
| median production Jaccard | 0.907 |

`production Top-1` is the selected circuit. `raw Top-5` is the AICc order after
certification and canonical deduplication, before the parsimony policy.
`production Top-5` applies the frozen window-8 parsimony policy.

## Reading

This is a two-source battery stress test, not a population estimate. The 300-spectrum,
11-seed, 15-bank design is the population estimate (53.0 % canonical Top-1,
13.3 % raw Top-5); the 100-spectrum `batterydev500` panel is a deliberately
hard-case sample (25/100 exact, 32/100 canonical, 29/100 class, quadrants
22/3/64/11). The three samples are never pooled.

## Limits

- one battery source (two related datasets);
- quick mode (1,024 starts), no uncertainty;
- rejected spectra stay in the denominator.
