# Deterministic Multiseed Consensus Fit (DMCF)

**Protocol:** `dmcf`  
**Status:** implemented and frozen for the public release  
**Scope:** scientific analysis of one spectrum with a fixed seed panel.

## 1. Purpose

The protocol replaces the single-seed fit as the inferential unit with a
frozen panel of seeds. Each seed remains deterministic. The panel makes
optimization uncertainty, ranking uncertainty and candidate-set uncertainty
explicit without selecting a winning seed after looking at the data.

Seed frequency is a descriptive vote. It is **not** a posterior probability and
it does not measure the probability that a circuit is physically true.

## 2. Frozen panels

| panel | seeds | use |
| --- | --- | --- |
| standard | `42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10` | scientific consensus |
| critical | `42, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19` | critical audit |

The lists are frozen. Seeds are never replaced after inspecting results. The
scientific budget is **1 024 multistarts per seed**; 32 starts is screening
only; 512 starts does not replace the final analysis; adaptive stopping is not
adopted.

## 3. Command

```bash
eis multiseed \
  --input spectrum.csv \
  --output runs/multiseed \
  --panel standard \
  --starts 1024 \
  --mode full
```

Useful options:

| option | meaning |
| --- | --- |
| `--panel standard\|critical` | frozen seed list |
| `--seeds 42,1,2` | explicit panel; overrides the preset |
| `--starts N` | multistart budget per seed |
| `--split-scheme ...` | train-only prediction evidence |
| `--top-k N` | Top-K cutoff (default 5) |
| `--no-uncertainty` | skip the selected-candidate uncertainty block |

The command writes `seed-<n>/report.json` for each successful seed and
`multiseed_consensus.json` plus `multiseed_consensus.md` at the output root.
A failed seed is recorded, not dropped from the operational denominator.

## 4. Aggregation by canonical topology

For a panel of `S` requested seeds and canonical model `m`:

- **top-1 frequency**: `p_m = count(m is raw top-1) / S`;
- **Top-5 frequency**: `f_m = count(m in raw Top-5) / S`;
- **median rank** and **median AICc** over the seeds where `m` appears;
- **AICc IQR** over the same seeds;
- **certification rate**: certified appearances / appearances;
- **held-out test RMSE median**, when a split exists;
- **parameter interpretation**: within-model stable, topology-dependent,
  bound-limited or not identifiable.

Aliases collapse to the canonical signature. The raw ranking is never rewritten.

## 5. Stability metrics

| metric | definition |
| --- | --- |
| modal frequency | `max_m p_m` |
| modal margin | first minus second `p_m` |
| top-1 entropy | `H = -sum_m p_m ln p_m` |
| normalized entropy | `H / ln(M)`, `M` = distinct top-1 models |
| Top-5 Jaccard median | median pairwise Jaccard of the raw Top-5 sets |
| candidate-set stability | pairwise equality of candidate-set fingerprints |
| AICc-order stability | median pairwise Kendall tau among common candidates |
| transition causes | stable, AICc-order change, candidate-set change, unresolved |

The frequency is computed over the requested panel; failures are visible in
`runs_failed` and in the operational denominator.

## 6. Decision states

The thresholds are descriptive and frozen. They are not calibrated abstention.

| state | rule |
| --- | --- |
| `StableSelection` | modal frequency ≥ 0.80, Top-5 Jaccard ≥ 0.80, modal certification ≥ 0.90 |
| `AmbiguousSelection` | modal frequency ≥ 0.50 but a stable rule is not met |
| `NoConsensus` | modal frequency < 0.50 |
| `PredictivelyEquivalent` | competitive models and held-out disagreement ≤ 0.20 |
| `PredictionUnstable` | competitive models and held-out disagreement > 0.20 |
| `OptimizationUnresolved` | at least one seed run failed, or the fit evidence is not auditable |

`PredictivelyEquivalent` and `PredictionUnstable` are reported as the
`prediction_class` next to the structural state; they do not overrule a failed
seed run. `primary_is_unique_claim` is always false and
`calibrated_probability` is always false.

## 7. Output contract

`multiseed_consensus.json` contains:

- `protocol`, `panel`, `seeds`, `starts_per_seed`;
- `runs_requested`, `runs_successful`, `runs_failed`, `failures`;
- `primary_model`, `primary_is_unique_claim`;
- `modal_frequency`, `modal_margin`, `entropy`, `normalized_entropy`;
- `top5_jaccard_median`, `candidate_set_stability`, `aicc_order_stability`;
- `causes`;
- `prediction_class`;
- `models` with the per-model fields of section 4;
- `decision` with `state`, `reason_codes`, `primary_model`,
  `calibrated_probability` and `note`.

The schema is `schemas/multiseed-consensus.schema.json`.

## 8. Tests

The implementation is covered by unit tests for:

- stable, ambiguous and no-consensus panels;
- failure accounting;
- order independence;
- candidate-set pairwise stability;
- the exact 0.80 boundary;
- canonical collapse through the existing aggregate.

The workspace tests and the paper checks are run by `scripts/verify.sh`.

## 9. What the protocol does not claim

- It does not find a winning seed.
- It does not guarantee the correct circuit.
- It does not turn seed frequency into a probability.
- It does not average parameters across non-homologous topologies.
- It does not replace a prospective confirmation of the software default.
- It does not make a model set unnecessary when the data support several
  circuits.

The correct statement is: the panel measures the dependence on the
initialization and reports a model set when the data do not support a unique
top-1.
