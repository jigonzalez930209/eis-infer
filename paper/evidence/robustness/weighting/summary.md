# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 14/30
- same class: 17/30
- median relative RMSE shift (unit − modulus): 0.01708882361965331
- median AICc shift: -49.32338046445605
- CPR modulus: 16/20
- CPR unit: 14/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 13 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 1 |
| Valid->Qualified | 6 |
| Valid->Valid | 8 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.
