# DRT alternatives — audit

**Sample:** 100 design spectra; **successful:** 100; **DRT-resolvable reference:** 80

The production solvers remain TR-NNLS (primary) and TR-RBF (audit).
The three methods below are independent audit implementations; they are
not production selectors and no threshold is calibrated on them. The
table uses the DRT-resolvable subset: at least one reference peak and
reference residual ≤ 0.05.

| method | spectra | median peaks | median Jaccard vs TR-NNLS | dominant ≤0.5 decades | median residual |
| --- | ---: | ---: | ---: | ---: | ---: |
| `bht` | 80 | 3.0 | 0.400 | 30/69 | 5.289e-03 |
| `loewner` | 80 | 1.0 | 0.333 | 47/71 | 1.274e-01 |
| `mrq` | 80 | 1.0 | 0.500 | 37/77 | 4.846e-02 |

## Reading

- `bht` selects the Tikhonov strength with a BIC evidence
  approximation; it shares the grid with TR-NNLS.
- `loewner` removes the high-frequency resistance, builds the
  Loewner matrix from interleaved samples and turns its stable poles
  into Gaussian relaxation peaks.
- `mrq` fits 1–3 series RQ elements with a deterministic
  Levenberg-Marquardt loop and evaluates their analytic DRT.
- Agreement with TR-NNLS is descriptive. The audit does not claim
  that any method is the physical truth.
