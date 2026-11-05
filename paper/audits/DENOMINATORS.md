# Denominator audit

Final engine; source `paper/evidence/reevaluation/summary.json`.

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 26 + 53 + 1 | PASS | 26 positive + 53 inconclusive + 1 negative |
| inconclusive causes | PASS | 49 uncertified references + 4 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 931 |
| development certified positive relation | PASS | 2 477/2 931 |
| development inconclusive | PASS | 417/2 931 (311 uncertified references + 106 uncertified selections) |
| development parameter warning | PASS | 1 208/2 931 |
| pooled parameter warning | PASS | 1 615/3 637 |

The parameter-warning counts are the `non_identifiable_answered` field (answered
reports whose selected model carries a non-identifiable parameter; registry
`R-DEV-NONID` and `R-POOLED-NONID`). The threshold recomputation rebuilds a
warning from the stored covariance at a 0.5 relative-error threshold; it is a
different estimand and the two are not interchangeable.
