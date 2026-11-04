# Levenberg–Marquardt

Each start is refined by a damped Gauss–Newton method in a transformed,
unbounded parameter space.

<AnimFrame caption="Accepted steps shrink the damping (÷ 3); rejected trials grow it (× 5) and shrink the trust region.">
  <AnimLevenbergMarquardt />
</AnimFrame>

## Bounded transform

Every parameter is positive and lives in a box [lo, hi]. The optimiser works
on an unbounded u:

```text
p = exp( ln lo + (ln hi − ln lo) · σ(u) ),   σ(u) = 1 / (1 + e⁻ᵘ)
```

Every evaluation stays strictly inside the box, and the steps are taken in
log-scale, where impedance parameters spanning decades behave evenly.

## Iteration

```text
(JᵀJ + λ · diag(JᵀJ)) δ = −Jᵀr
```

- **Jacobian.** Analytic: the circuit returns its value and its derivatives
  in one traversal, so a Jacobian costs one evaluation.
- **Damping.** Marquardt scaling by the diagonal of JᵀJ; λ starts at 10⁻³.
- **Solve.** By QR (`lstsq_qr`), not normal equations.
- **Trust region.** The step is bounded by a radius that follows the iterate.
- **Accept** if the cost decreases: λ ← max(λ / 3, 10⁻¹²).
- **Reject** otherwise: λ ← 5 λ and the trust radius shrinks; up to 12
  trials per iteration.

## Termination

| outcome | condition |
| --- | --- |
| converged | an accepted step below the step tolerance, or a relative cost change below 10⁻¹² |
| converged (stationary) | a negligible step that does not improve the cost |
| stalled | no improving step at any damping: a stationary point that cannot be certified |
| cut | the iteration cap or the evaluation budget |

A stalled fit competes in the ranking like a converged one; a fit cut by the
cap is kept only if no converged fit matches it.

## Robust losses

`RobustLoss` supports least squares (production) and Huber/IRLS variants for
the sensitivity analysis; the weights are recomputed at each accepted step.

`eis_fit::fitting` (`lm.rs`, `trust.rs`, `jacobian.rs`)
