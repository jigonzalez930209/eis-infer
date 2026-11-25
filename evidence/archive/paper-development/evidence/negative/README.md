# Negative and sensitivity evidence

This directory holds the aggregate summaries behind the negative decisions in
Table 5 of the manuscript. The per-spectrum trees are regenerated from
`datasets/`; these files are the frozen aggregate record.

| directory | proposal | key result |
| --- | --- | --- |
| `calibration/` | calibrated probabilistic intervals | no level stayed inside the ±5-point band on both split schemes |
| `abstention/` | universal abstention | cross-bank transfer failed |
| `topology_calibration/` | calibrated topology probability | ECE 0.055-0.078 > 0.05 |
| `adaptive_budget/` | adaptive start budget | best post-hoc policy 88.5 % at 0.86x cost; rejected |
| `drt_alternatives/` | alternative DRT solvers | none promoted |
| `drt_methods/` | DRT solver family | none promoted |
| `drt_selectors/` | DRT regularization selector | none promoted |
| `risk_coverage/` | risk-coverage scores | no score dominates the baseline |
| `integrated/` | integrated 300-spectrum matrix | no candidate dominates the baseline |
| `policy/` | predictive tie-break | no policy dominates |
| `topology_bootstrap/` | topology bootstrap | descriptive, not a selector |

The optimizer pilot is in `paper/evidence/optimizer_pilot/`. The external
controls are in `paper/evidence/autoeis_native_147/`,
`paper/evidence/harmonized_150/`, `paper/evidence/pyimpspec_same_topology/` and
`paper/evidence/equation_equivalence/`.
