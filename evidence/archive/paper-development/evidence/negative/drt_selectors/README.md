# DRT regularization selectors

**Sample:** 100 design spectra; **successful:** 100

The grid solver is shared; only the Tikhonov-strength selector changes.
L-curve is the production reference and the comparison is descriptive.

| selector | median peaks | median Jaccard | dominant ≤0.5 decades | median residual | median λ |
| --- | ---: | ---: | ---: | ---: | ---: |
| `lcurve` | 3.0 | 1.000 | 91/91 | 2.206e-02 | 1.000e-03 |
| `gcv` | 5.0 | 0.600 | 78/90 | 9.787e-03 | 1.000e-06 |
| `mgcv` | 5.0 | 0.600 | 77/90 | 9.787e-03 | 1.000e-06 |
| `loo` | 4.0 | 0.625 | 78/90 | 1.123e-02 | 1.000e-06 |

`mgcv` uses the modified-GCV denominator `(n - 1.5·df)²`.
`loo` is the exact leave-one-out score of the linear smoother.
No selector is promoted: the production path remains L-curve.
