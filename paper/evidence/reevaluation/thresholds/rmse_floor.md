# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 81.5 % (2388/2931) | 72.7 % (2131/2931) |
| 0.005 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.01 | development | 89.2 % (2613/2931) | 79.1 % (2317/2931) |
| 0.01 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.02 | development | 90.6 % (2656/2931) | 79.8 % (2340/2931) |
| 0.02 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.03 | development | 94.3 % (2763/2931) | 82.7 % (2423/2931) |
| 0.03 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.05 | development | 96.6 % (2831/2931) | 83.8 % (2456/2931) |
| 0.05 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.075 | development | 97.5 % (2857/2931) | 84.3 % (2472/2931) |
| 0.075 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.1 | development | 98.6 % (2890/2931) | 84.5 % (2477/2931) |
| 0.1 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.15 | development | 98.7 % (2894/2931) | 84.5 % (2477/2931) |
| 0.15 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |
| 0.2 | development | 98.7 % (2894/2931) | 84.5 % (2477/2931) |
| 0.2 | internal_held_out | 98.8 % (79/80) | 32.5 % (26/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.
