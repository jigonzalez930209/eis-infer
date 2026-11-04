# Multistart fitting

A circuit's fit is a non-convex least-squares problem: several arcs,
exponents and diffusion lengths create local minima. The engine fits every
candidate from many starting points, in two phases.

<AnimFrame caption="Starts inside the boxes; each start screened briefly; the best basins refined; the best refined fit kept.">
  <AnimMultistart />
</AnimFrame>

## Objective

```text
min_θ  Σᵢ wᵢ² |Zᵢ − Ẑ(ωᵢ; θ)|²,   wᵢ = 1 / |Zᵢ|
```

Real and imaginary parts are separate residuals (2N observations). The
modulus weighting makes the residual relative: the error model is
proportional noise.

## Phases

1. **Starts.** `multistarts` points (1 024 in production; 32 in quick mode),
   drawn log-uniformly inside the parameter boxes from a seeded stream
   (root seed 42), plus the explicit guesses (the boxes' geometric mean and
   any warm starts).
2. **Screening.** Each start runs up to 32 Levenberg–Marquardt iterations,
   so the basins can be ranked cheaply.
3. **Refinement.** The 16 lowest-cost basins are refined with up to 100
   iterations each. Both phases share one budget of 100 000 objective
   evaluations per candidate.
4. **Selection and polish.** The best refined solution is kept. If a free
   parameter ends on a bound with a poor fit, the active edge of its box is
   widened and the fit polished.
5. **Basins.** The screened solutions are clustered into basins, reported in
   `multistarts` (`starts_observed`, `basin_count`, `supported_basins`) as
   evidence of multimodality.

::: tip Reading `starts_observed`
`report.json → multistarts` describes the fit of the **selected** model. When
that model came from the nesting continuation (a few local starts) or from the
neighbourhood search (256 random starts plus the warm start), the counters
describe that refit, not the 1 024-start library fit.
:::

## Seeds

The default `RootStream` draws all starts from one stream. With
`--derived-seeds` (`SeedPolicy::PerStart`) each start has its own stream
derived from the root seed, the spectrum and the candidate, so adding or
removing a candidate does not change the starts of the others.

## Alternatives

`--start-strategy` offers Latin hypercube, Halton, Sobol, differential
evolution, basin hopping and CMA-ES. They were evaluated and not adopted;
log-uniform sampling is the production strategy.

`eis_fit::fitting::fit_circuit` · `FitConfig` · `FitResult` · `FitDiagnostics`
