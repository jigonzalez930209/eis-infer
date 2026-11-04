# Report schema

The JSON contracts live in `schemas/` (JSON Schema). Every interface returns
data that validates against them.

| schema | title | describes |
| --- | --- | --- |
| `result.schema.json` | Result contract | `report.json`: candidates, fits, ranking, decision, multistarts, split, confidence set, model-set decision |
| `top5.schema.json` | TopKModels | the raw and policy Top-K of the ranking |
| `decision-state.schema.json` | ModelSetDecision | the native decision state |
| `decision-state-extended.schema.json` | ModelSetDecision | the model-set states plus `TrainSubsetInsufficient` |
| `model-set-decision.schema.json` | ModelSetDecision | the research contract of a model-set answer (11 states) |
| `confidence-set.schema.json` | ConfidenceSet | the descriptive Top-5 confidence set |
| `frequency-split.schema.json` | FrequencySplitEvidence | the split plan, training sufficiency and data scopes |
| `quality-report.schema.json` | MeasurementQualityReport | the two quality layers: full measurement and training subset |
| `multiseed-consensus.schema.json` | DeterministicMultiseedConsensus | the consensus of a frozen seed panel |
| `top5-analysis.schema.json` | Top5AnalysisReport | the offline aggregation of stored runs |
| `top5-external-comparison.schema.json` | Top5ExternalComparison | overlap between the engine's Top-K and another tool's |

## Validating

```bash
pip install check-jsonschema
check-jsonschema --schemafile schemas/result.schema.json runs/example/report.json
```

## Stability of the contract

`report.json` carries `schema_version`. Fields may be added within a
version; a field never changes meaning. Descriptive objects (confidence set,
decision states, consensus) are explicitly **not calibrated**, and the
schemas say so.

The field-by-field reading of `report.json` is in
[Reading the report](/guide/outputs).
