# Configuration

## Modes

| mode       | multistarts per candidate |            candidates | uncertainty | use                          |
| ---------- | ------------------------: | --------------------: | ----------- | ---------------------------- |
| `diagnose` |                         — |                     — | —           | quality, Lin-KK and DRT only |
| `quick`    |                        32 |               up to 4 | off         | a first look                 |
| `full`     |                     1 024 | up to 16 + neighbours | on          | results you report           |

The CLI defaults to `full`; Python defaults to `quick`.

## Frozen defaults

These values define the scientific configuration. Changing one is a new
analysis protocol, not a tuning detail.

| component               | default                                                         |
| ----------------------- | --------------------------------------------------------------- |
| optimiser               | Levenberg–Marquardt multistart                                  |
| starts                  | 1 024, log-uniform inside data-derived boxes, root seed 42      |
| screening | 32 iterations per start |
| refinement              | the 16 best basins, up to 100 iterations                        |
| evaluation budget | 100 000 per candidate, shared by both phases |
| weighting               | modulus (`1/\|Z\|`, proportional noise)                         |
| ranking                 | AICc; raw order and production policy reported separately       |
| parsimony window        | ΔAICc 8 (simplest model, never across a diffusion drop)         |
| neighbour admission     | ΔAICc ≥ 2 over the parent and the best library model            |
| certification           | finite, in bounds, converged, relative RMSE ≤ 0.10              |
| identifiability         | profile likelihood, factor 2, 95 %, models within ΔAICc 8       |
| prediction spread limit | 0.20 of \|Z\|                                                   |
| Lin-KK                  | pass < 0.02, conditional < 0.05, runs test at z = −1.96         |
| distributed elements    | `W`, `Wo`, `Ws`, `G`; `Wog`, `Wsg`, `Gf`, `Gs`, `Wsph` opt-in   |

## Common options

| need              | CLI                           | Python                    | WASM                         |
| ----------------- | ----------------------------- | ------------------------- | ---------------------------- |
| mode              | `--mode full`                 | `mode="full"`             | — (always the fit only)      |
| starts            | `--multistarts 256`           | `multistarts=256`         | `"multistarts": 256`         |
| seed              | `--seed 7`                    | `seed=7`                  | `"seed": 7`                  |
| extended elements | `--extended-diffusion`        | `extended_diffusion=True` | `"extended_diffusion": true` |
| skip uncertainty  | `--no-uncertainty`            | —                         | —                            |
| fixed candidates  | `--candidates "A;B"`          | `extra_args=[...]`        | the `circuit` field          |
| reference circuit | `--reference-expression CODE` | `extra_args=[...]`        | —                            |
| predictive split  | `--split-scheme low-tail`     | `extra_args=[...]`        | —                            |

`extra_args` passes CLI flags through the binary backend of the Python
package; it is not available with the native extension.

## Groups of CLI options

- **Fitting:** `--multistarts`, `--start-strategy`, `--seed`,
  `--derived-seeds`, `--weighting`, `--identifiability-ratio`.
- **Candidates:** `--candidates`, `--extended-diffusion`, `--no-structural`,
  `--no-neighbours`, `--no-nesting-repair`, `--max-elements`,
  `--max-candidates`, `--top-k`, `--model`.
- **Decision:** `--parsimony-delta-aicc`, `--reference-expression`.
- **DRT:** `--drt-method`, `--drt-terms-per-decade`, `--drt-peak-threshold`,
  `--drt-min-persistence`, `--drt-regularization`, `--drt-tau-extension`,
  `--drt-no-inductance`.
- **Uncertainty:** `--no-uncertainty`, `--top5-uncertainty`,
  `--bootstrap-samples`, `--profile-points`, `--stability-seeds`,
  `--no-sensitivity`.
- **Validation:** `--split-scheme`, `--split-fraction`, `--split-seed`,
  `--kk-robust`.
- **Output:** `--artifacts`, `--trace`, `--manifest`.

Every flag is listed in the [CLI reference](/api/cli-reference).

## Research options

The start strategies `latin-hypercube`, `halton`, `sobol`,
`differential-evolution`, `basin-hopping` and `cma-es`, the `tr-rbf` DRT
solver, and the ablation switches (`--no-drt-source`,
`--no-heuristic-source`) exist for experiments. They were evaluated and not
adopted; the defaults above are the production configuration.
