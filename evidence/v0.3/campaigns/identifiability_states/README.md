# Top-5 per-parameter interpretability states

**Spectra:** 150  
**Models:** 750  
**Parameters:** 6096

| state | parameters |
| --- | ---: |
| `within_model_stable` | 2906 |
| `topology_dependent` | 2113 |
| `bound_limited` | 300 |
| `not_identifiable` | 777 |

Spectra with at least one topology-dependent parameter: **140/150**.

`bound_limited` means the local fit reports an active bound.
`not_identifiable` means the local flag is false, the profile is
open, or the bootstrap has no parameter estimate.
Seed sensitivity is a model-level diagnostic in the 20-seed
campaign; it is `not_measured` per parameter here.
