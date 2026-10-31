# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 144/300 (48.0 %) |
| canonical Top-1 stable | 159/300 (53.0 %) |
| class stable | 156/300 (52.0 %) |
| raw Top-5 set stable | 40/300 (13.3 %) |
| median Top-5 Jaccard | 0.667 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.
