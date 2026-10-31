# Re-evaluation without refit

This folder is the C layer of the roadmap.

| file | content | operation |
| --- | --- | --- |
| `outcomes.csv` | one row per stored report, C1 schema (regenerable, untracked) | read |
| `summary.json` | counts and rates by bank and split | recompute |
| `certified_references.json` | A/B/C certified-reference sensitivity | recompute |
| `thresholds/` | RMSE floor, AICc window, indistinguishability | recompute/rerank |
| `fit_diagnostics/` | one sidecar per selected fit (regenerable) | read |

The script is `scripts/evaluation/run.py`; the schema is tested by
`scripts/tests/test_evaluation.py` (11 minimum cases). No stored decision is
changed.

## The key denominators

- Development: 2 969 reports, 2 928 answered, 1 308 label-eligible answered.
- Held-out: 80 reports, 80 answered, 80 label-eligible answered.
- External unlabeled: 636 reports, 626 answered, 0 label-eligible.
- Pooled outcomes: 3 685 reports, 3 634 answered.

The full counts and the Wilson intervals are in `summary.json`. The
certified-reference breakdown for the held-out BatteryDEV case is
`batterydev-all`: 80 total, 12 certified references, 68 uncertified,
16 positive certified relations, 62 inconclusive.

## Why a certified reference changes the headline

The historical rule counts any stored dominance flag, even when the reference
fit is `converged: false`. On the held-out front 66 of 71 dominance rows are
in that state. The certified analysis removes them from the numerator and
classifies them as inconclusive. The engine's answers do not change; the
evidence claim does.
