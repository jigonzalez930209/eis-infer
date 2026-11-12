# Top-5 per-model profile/bootstrap

**Campaign:** top5-per-model-uncertainty  
**Spectra:** 150; **models:** 750; **bootstrap:** 15000 requested; **profiles:** 6439 points.

| rank | models | with report | bootstrap success | profile finite |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 150 | 150 | 97.7 % | 99.1 % |
| 2 | 150 | 150 | 95.1 % | 99.1 % |
| 3 | 150 | 150 | 94.9 % | 99.2 % |
| 4 | 150 | 150 | 93.8 % | 99.0 % |
| 5 | 150 | 150 | 93.6 % | 97.2 % |

`rank` is `rank_raw` of the engine (`crates/eis-pipeline/src/pipeline/top5_uncertainty.rs`):
the position in the effective-AICc order of the admissible (not discarded) models, counting
each topology once (commutative signature); 1 is the best model. Figure 6B plots it.

The per-model block is available behind `--top5-uncertainty` and is
not enabled by default. The production selector remains the AICc path.
