# Engine-specific evidence (diffusion-complete engine)

Scored benchmark runs of the paper engine before (`*-v0.2.json`, commit
`2a33ba3`) and after the diffusion-complete, nesting-consistent revision
(`*-v0.3.json`), produced by `eis bench` and `eis bench-stability`
(`crates/eis-pipeline/src/bench`):

| file | content |
| --- | --- |
| `frozen500-*.json` | 512 synthetic spectra with exact generating circuits |
| `eisbench-d-*.json` | 384 synthetic spectra, every distributed element (`datasets/banks/eisbench-d`); `-extended` with the opt-in elements |
| `native147-*.json`, `harmonized147-v0.3.json` | the 147-spectrum AutoEIS comparison subset (`bank147_truth.csv`); harmonized = the 7 shared circuits ranked by the engine's own policy |
| `real-*-seed{42,1,2}.json`, `stability-real-*.json` | 172 development spectra (`real_truth.csv`: 108 synthetic or noise-free, 64 measured), three seeds; seed stability |
| `nesting-inversions-real.json` | nested library pairs fitted inverted on the real spectra |
| `timing.txt` | sequential wall time on 48 `frozen500` spectra |

The spectra of `real_truth.csv` were used while the revision was developed;
they are a development sample, not a confirmation.
