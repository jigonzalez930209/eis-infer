# Identifiability

A well-fitting circuit can still have parameters that the data do not
determine. EIS-Infer decides identifiability with the **profile likelihood**
for every model that competes (ΔAICc ≤ 8, at most five), and reads every
parameter inside its own circuit.

<AnimFrame caption="Left: the profile rises above the 95 % threshold within a factor of two on both sides. Right: a one-sided valley — the local standard error can miss it, the profile does not.">
  <AnimIdentifiability />
</AnimFrame>

## The profile check

For each parameter θⱼ of a fit with residual sum of squares RSS:

1. fix θⱼ at θ̂ⱼ / 2 and refit the other parameters (warm start plus three
   random starts);
2. fix θⱼ at 2 θ̂ⱼ and refit likewise;
3. θⱼ is identifiable when both refits exceed

```text
RSS + 3.84 · σ²,   σ² = RSS / (2N − k)
```

— the 95 % likelihood-ratio threshold for one parameter: the data determine
θⱼ within a factor of two. A side that the box clamps onto θ̂ⱼ, or a refit that
fails, counts as not determined; a parameter at a bound is never identifiable.
A model is identifiable when all its parameters are.

## Why not the local standard error

The local criterion (relative standard error from the covariance below 0.5)
is a quadratic approximation at the optimum. A flat or one-sided valley — a
resistance that can grow without bound, an exponent pinned near 1 — defeats
it. The local value is still reported (and used by single fits, such as the
WebAssembly `fit`); the decision uses the profile.

## Parameters across circuits

| state | meaning |
| --- | --- |
| `within_model_stable` | determined, and the same physical quantity in competing circuits |
| `topology_dependent` | determined inside its circuit, but a competing circuit gives it another value |
| `bound_limited` | at a box bound |
| `not_identifiable` | not determined by the data |

Positional names (`R1`, `CPE1`) do not guarantee that two circuits describe
the same process. Parameters are never averaged across non-homologous models.

## Effect on the decision

- the primary model not identifiable → `ParametersNotIdentifiable`;
- identifiable and non-identifiable models within ΔAICc ≤ 8 →
  `TopologyDependent`.

The bootstrap, the full profile curves (`--profile-points`) and the
sensitivity variants (weighting, truncation, robust loss) are reported in
`uncertainty/report.json` in full mode.

`eis_fit::uncertainty::{profile_identifiability, profile_likelihood, bootstrap}`
