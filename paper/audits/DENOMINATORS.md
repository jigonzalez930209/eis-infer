# Denominator audit

| check | result | detail |
| --- | --- | --- |
| held-out total | PASS | 80 |
| held-out 16 + 62 + 2 | PASS | 16 positive + 62 inconclusive + 2 negative |
| inconclusive causes | PASS | 60 uncertified references + 2 uncertified selections |
| development total | PASS | 2 969 |
| development answered | PASS | 2 928 |
| development certified positive relation | PASS | 2 264/2 928 |
| development inconclusive | PASS | 585/2 928 |
| development parameter warning | PASS | 1 479/2 928 |
| pooled parameter warning | PASS | 1 702/3 634 |

The 1 479 count is the canonical `parameter_vector_flagged` field (engine
warning). The 1 400 count in the threshold recomputation is a different
estimand: a warning rebuilt from stored covariance at a 0.5 relative-error
threshold. They are not interchangeable.
