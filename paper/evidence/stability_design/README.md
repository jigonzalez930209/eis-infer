# Design stability — 300 spectra × 11 seeds

**Sample:** 300 spectra across 15 banks. **Seeds:** 11. **Runs:** 3,300.
**Role:** population estimate for the stability analysis.

| metric | value |
| --- | ---: |
| raw exact stable | 208/300 (69.3 %) |
| canonical Top-1 stable | 226/300 (75.3 %) |
| class stable | 219/300 (73.0 %) |
| raw Top-5 set stable | 160/300 (53.3 %) |
| median Top-5 Jaccard | 1.000 |

The design and replication samples are described in
`paper/evidence/development_large/README.md`. The replication sample is a fresh
draw of the same frame, not a confirmation of a frozen selector.
