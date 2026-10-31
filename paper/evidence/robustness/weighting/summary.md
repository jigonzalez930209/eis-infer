# D1 — modulus vs unit weighting

Spectra: 30.

- same top-1: 19/30
- same class: 19/30
- median relative RMSE shift (unit − modulus): 0.017672590744242746
- median AICc shift: -170.5970442192032
- CPR modulus: 8/20
- CPR unit: 5/20

## Decision transition matrix

| rows: modulus → columns: unit | count |
| --- | ---: |
| Qualified->Qualified | 9 |
| Qualified->Rejected | 2 |
| Qualified->Valid | 6 |
| Valid->Qualified | 4 |
| Valid->Valid | 9 |

The unit weighting is the closest available alternative to a
component-wise relative weighting; the engine has no per-component
floor variant. A change of top-1 is a scientific sensitivity, not a
bug: the two objectives answer different error models.
