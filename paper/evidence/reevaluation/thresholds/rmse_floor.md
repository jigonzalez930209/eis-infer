# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 80.2 % (2348/2928) | 67.3 % (1970/2928) |
| 0.005 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.01 | development | 88.4 % (2587/2928) | 73.0 % (2137/2928) |
| 0.01 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.02 | development | 89.8 % (2628/2928) | 73.6 % (2154/2928) |
| 0.02 | internal_held_out | 96.2 % (77/80) | 20.0 % (16/80) |
| 0.03 | development | 93.3 % (2732/2928) | 76.1 % (2227/2928) |
| 0.03 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.05 | development | 95.7 % (2803/2928) | 76.9 % (2253/2928) |
| 0.05 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.075 | development | 96.3 % (2821/2928) | 77.2 % (2261/2928) |
| 0.075 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.1 | development | 97.2 % (2847/2928) | 77.3 % (2264/2928) |
| 0.1 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.15 | development | 97.3 % (2849/2928) | 77.3 % (2264/2928) |
| 0.15 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |
| 0.2 | development | 97.3 % (2849/2928) | 77.3 % (2264/2928) |
| 0.2 | internal_held_out | 97.5 % (78/80) | 20.0 % (16/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.
