# Denominator audit

Released engine; source `paper/evidence/reevaluation/summary.json`.

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 45 + 9 + 26 | PASS | 45 positive + 9 inconclusive + 26 negative |
| inconclusive causes | PASS | 9 uncertified references + 0 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 950 |
| development certified positive relation | PASS | 2 551/2 950 |
| development inconclusive | PASS | 101/2 950 (33 uncertified references + 68 uncertified selections) |
| development parameter warning | PASS | 995/2 950 |
| pooled parameter warning | PASS | 1 298/3 661 |

The parameter-warning counts are the `non_identifiable_answered` field (answered
reports whose selected model carries a non-identifiable parameter; registry
`R-DEV-NONID` and `R-POOLED-NONID`). The threshold recomputation rebuilds a
warning from the stored covariance at a 0.5 relative-error threshold; it is a
different estimand and the two are not interchangeable.
