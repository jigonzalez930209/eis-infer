# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6214

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2813 |
| `topology_dependent` | 2061 |
| `bound_limited` | 310 |
| `not_identifiable` | 1030 |

Spectra with at least one topology-dependent parameter: **139/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.
