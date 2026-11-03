# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 81.6 % (2388/2928) | 72.8 % (2133/2928) |
| 0.005 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.01 | development | 89.2 % (2613/2928) | 79.2 % (2319/2928) |
| 0.01 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.02 | development | 90.6 % (2653/2928) | 79.9 % (2339/2928) |
| 0.02 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.03 | development | 94.4 % (2763/2928) | 82.7 % (2421/2928) |
| 0.03 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.05 | development | 96.6 % (2828/2928) | 83.8 % (2453/2928) |
| 0.05 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.075 | development | 97.5 % (2854/2928) | 84.3 % (2469/2928) |
| 0.075 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.1 | development | 98.6 % (2887/2928) | 84.5 % (2474/2928) |
| 0.1 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.15 | development | 98.7 % (2891/2928) | 84.5 % (2474/2928) |
| 0.15 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.2 | development | 98.7 % (2891/2928) | 84.5 % (2474/2928) |
| 0.2 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.
