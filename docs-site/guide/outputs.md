# Reading the report

## The run directory

`eis analyze --output DIR` writes, with the default `--artifacts full`:

| file                      | content                                                                               |
| ------------------------- | ------------------------------------------------------------------------------------- |
| `report.json`             | **the result contract**: ranking, Top-5, decision state (schema `result.schema.json`) |
| `final_report.json`       | the full analysis report, every stage                                                 |
| `final_report.md`         | the human summary, researcher hints and ranked candidates                             |
| `normalized_spectrum.csv` | the spectrum as the engine used it (sorted, sign-corrected)                           |
| `quality_report.json`     | measurement quality on the full spectrum                                              |
| `kk_residuals.csv`        | Lin-KK residual per frequency                                                         |
| `drt.json`                | the distribution of relaxation times and its peaks                                    |
| `candidates.json`         | every fitted candidate with its statistics                                            |
| `fits/`                   | the fit of each candidate (parameters, residuals, diagnostics)                        |
| `ml_predictions.json`     | proposals of the optional trained model                                               |
| `uncertainty/report.json` | bootstrap, profile, sensitivity and stability (full mode)                             |
| `run_config.yaml`         | the exact configuration                                                               |
| `run_manifest.json`       | identity of the run: engine commit, seeds, hashes, timing                             |
| `trace.json`              | the decision trace (only with `--trace`)                                              |

`--artifacts report` keeps only `final_report.json`, `final_report.md` and
`report.json`.

## The result contract: `report.json`

```text
schema_version, engine_commit, library_version, config_hash, dataset_hash,
run_id, spectrum_id, seed,
candidate        the candidate definitions and their sources
fit              every fit attempt and the fitted candidates
ranking          raw_top5, policy_top5, the winners of each stage, all entries
decision         status, abstain, selected circuit, data_valid, warnings
multistarts      starts requested / observed / converged, basins
stability        seed stability (multiseed runs)
split            train/test plan, held-out error, Top-5 prediction envelope
confidence_set   certified models inside the ΔAICc window
model_set_decision   state, reason_codes, primary_model, alternatives
```

### Ranking entries

Each model of `ranking.raw_top5.models` carries:

| field                                                       | meaning                                                                         |
| ----------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `rank_raw`, `rank_policy`                                   | position in the AICc order and in the production order                          |
| `circuit`, `canonical`, `class`                             | code, canonical signature, structural class                                     |
| `parameters`, `rss`, `relative_rmse`                        | size and fit                                                                    |
| `aic`, `aicc`, `bic`, `delta_aicc`, `weight`                | information criteria and Akaike weight                                          |
| `certified`                                                 | passed the [certification](/algorithms/ranking) checks                          |
| `identifiable`                                              | every parameter passed the [identifiability](/algorithms/identifiability) check |
| `sources`                                                   | which tier proposed it (literature, heuristic, drt, neighbour, …)               |
| `diffusion_elements`, `inductance_elements`, `cpe_elements` | composition                                                                     |

### Raw, policy and production

- **Raw Top-5**: certified, canonically unique models in AICc order.
- **Policy Top-5**: the production selection moved first, the rest in raw order.
- The **production** choice is the simplest model inside the parsimony window
  (ΔAICc ≤ 8), never across an evidenced diffusion drop.

Both orders are reported because they answer different questions.

## The decision

`decision.status` is the report status of the selected circuit:

| status      | meaning                                                                      |
| ----------- | ---------------------------------------------------------------------------- |
| `valid`     | the selection stands with no metrological warning                            |
| `qualified` | the topology stands, with warnings (for example non-identifiable parameters) |
| `rejected`  | no selection: the engine abstains (`abstain: true`)                          |

`model_set_decision.state` is the [decision state](./decision-states) of the
whole model set, with `reason_codes`.

## Researcher hints

`final_report.md` ends each analysis with prioritised hints: what limits the
evidence (coverage, drift, outliers, correlation) and the next measurement
that would help most. They are read from the evidence, not from a template.
