# H3 — Jacobian verification

The audit compares the analytic Jacobian used by the optimizer with a
central-difference approximation. It is a diagnostic test, not a new
optimizer.

## Design

| item | value |
| --- | --- |
| circuits | `R0-p(R1,CPE1)`, two-arc, `...-W1`, inductive two-arc, nested corrosion ECM |
| parameter scales | 0.05, 0.5 and 0.95 of each log-range |
| steps | 1e-4, 1e-5, 1e-6, 1e-7 (relative) |
| entries | 32 472 |
| meaningful entries (`|J| >= 1e-2`) | 9 248 |
| near-zero entries | 23 224 |

Complex-step differentiation is **not applicable**: the residual is a
function of `|Z|` and the real/imaginary decomposition, so it is not an
analytic complex function of the parameter vector. The central difference is
the appropriate reference.

## Result

| statistic | relative error |
| --- | ---: |
| median | 1.60e-9 |
| p95 | 1.55e-7 |
| maximum | 4.86e-4 |

The maximum occurs on the nested corrosion circuit at the middle of its
parameter range and the smallest step; the analytic and numerical entries
agree to four significant figures. The near-zero entries are dominated by
finite-difference round-off and are counted separately, not scored as
relative failures.

## Command

```bash
scripts/mem-guard.sh cargo test -p eis-fit --lib \
    fitting::tests::jacobian_error_distribution -- --nocapture
```

The test asserts `max_rel < 5e-2` on the meaningful entries. The original
single-circuit test (`the_analytic_jacobian_matches_the_finite_difference`)
remains in the suite as the fast regression.

## Why the old test was not enough

The original test used one circuit, one parameter point and one step, and
asserted a maximum relative error below 1e-2. That passes, but it does not
show the distribution over elements, scales or steps. The new test does. It
also makes the near-zero issue explicit instead of hiding it behind a
one-number maximum.
