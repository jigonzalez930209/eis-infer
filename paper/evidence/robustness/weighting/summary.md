# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 13/30
- same class: 15/30
- median relative RMSE shift (unit − modulus): 0.034647520017522374
- median AICc shift: -169.84284004288753
- CPR modulus: 10/20
- CPR unit: 9/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 12 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 4 |
| Valid->Qualified | 3 |
| Valid->Valid | 9 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.
