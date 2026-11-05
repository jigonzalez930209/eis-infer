# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 140/300 (46.7 %) |
| canonical Top-1 stable | 158/300 (52.7 %) |
| class stable | 158/300 (52.7 %) |
| raw Top-5 set stable | 71/300 (23.7 %) |
| median Top-5 Jaccard | 0.667 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.
