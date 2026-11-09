# D3 — RMSE-floor sensitivity

| floor | split | historical | certified |
| ---: | --- | --- | --- |
| 0.005 | development | 77.5 % (2287/2950) | 74.7 % (2203/2950) |
| 0.005 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.01 | development | 80.6 % (2378/2950) | 77.8 % (2294/2950) |
| 0.01 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.02 | development | 81.8 % (2414/2950) | 79.0 % (2330/2950) |
| 0.02 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.03 | development | 84.5 % (2494/2950) | 81.7 % (2410/2950) |
| 0.03 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.05 | development | 87.5 % (2582/2950) | 84.6 % (2495/2950) |
| 0.05 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.075 | development | 89.0 % (2626/2950) | 85.7 % (2528/2950) |
| 0.075 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.1 | development | 89.9 % (2651/2950) | 86.4 % (2550/2950) |
| 0.1 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.15 | development | 89.9 % (2652/2950) | 86.5 % (2551/2950) |
| 0.15 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |
| 0.2 | development | 89.9 % (2652/2950) | 86.5 % (2551/2950) |
| 0.2 | internal_held_out | 67.5 % (54/80) | 56.2 % (45/80) |

The dominance clause is re-evaluated from the stored relative RMSE and
ΔAICc with the noise allowance set to zero; the stored decision is not
changed. The identity and equivalence clauses do not depend on the
floor.
