# Denominator audit

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 26 + 53 + 1 | PASS | 26 positive + 53 inconclusive + 1 negative |
| inconclusive causes | PASS | 49 uncertified references + 4 uncertified selections |
| development total | PASS | 2 962 |
| development answered | PASS | 2 928 |
| development certified positive relation | PASS | 2 474/2 928 |
| development inconclusive | PASS | 417/2 928 |
| development parameter warning | PASS | 792/2 928 |
| pooled parameter warning | PASS | 998/3 634 |

The 792 count is the canonical `parameter_vector_flagged` field (engine
warning). The threshold recomputation rebuilds a warning from the stored
covariance at a 0.5 relative-error threshold; it is a different estimand and the
two are not interchangeable.
