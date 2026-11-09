# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6439

| state | parameters |
| --- | ---: |
| `within_model_stable` | 3066 |
| `topology_dependent` | 2070 |
| `bound_limited` | 432 |
| `not_identifiable` | 871 |

Spectra with at least one topology-dependent parameter: **136/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.
