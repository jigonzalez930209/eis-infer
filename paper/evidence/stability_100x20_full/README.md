# Critical stability campaign — 100 spectra × 20 seeds

**Sample:** 100 spectra from `lg3500-cathode-eis` (72) and
`zenodo-21700-eis` (28).  
**Seeds:** 20. **Starts per fit:** 1,024. **Runs:** 2,000 evaluated, 0 rejected.  
**Mode:** quick (1,024 starts), no uncertainty.

## Stability

| metric | value |
| --- | ---: |
| production Top-1 stable in all seeds | 47/100 (47.0 %) |
| raw AICc Top-5 stable in all seeds | 17/100 (17.0 %) |
| production Top-5 stable in all seeds | 17/100 (17.0 %) |
| median modal frequency | 0.950 |
| median entropy (nats) | 0.199 |
| mean raw pairwise Jaccard | 0.755 |
| median raw Jaccard | 0.774 |
| mean production pairwise Jaccard | 0.745 |
| median production Jaccard | 0.761 |

`production Top-1` is the selected circuit. `raw Top-5` is the AICc order after
certification and canonical deduplication, before the parsimony policy.
`production Top-5` applies the frozen window-8 parsimony policy.

## Reading

This is a two-source battery stress test, not a population estimate. The 300-spectrum,
11-seed, 15-bank design is the population estimate (52.7 % canonical Top-1,
23.7 % raw Top-5); the 100-spectrum `batterydev500` panel is a deliberately
hard-case sample (39/100 exact, 49/100 canonical, quadrants
39/0/57/4). The three samples are never pooled.

## Limits

- one battery source (two related datasets);
- quick mode (1,024 starts), no uncertainty;
- rejected spectra stay in the denominator.
