# F2 — internal baselines (stored)

B0 fixed model: `R0-p(R1,CPE1)`

| baseline | split | coverage | canonical label | class | CPR |
| --- | --- | --- | --- | --- | --- |
| B0_fixed_model | development | 100.0 % | 10.0 % (132/1315) | - | - |
| B0_fixed_model | internal_held_out | 100.0 % | 0.0 % (0/80) | - | - |
| B6_pure_aicc | development | 98.9 % (2928/2962) | 49.2 % (647/1315) | 49.2 % (647/1315) | - |
| B6_pure_aicc | internal_held_out | 100.0 % (80/80) | 31.2 % (25/80) | 31.2 % (25/80) | - |
| B7_no_abstention | development | 100.0 % | 60.7 % (798/1315) | 60.7 % (798/1315) | 84.0 % (2487/2962) |
| B7_no_abstention | internal_held_out | 100.0 % | 30.0 % (24/80) | 30.0 % (24/80) | 32.5 % (26/80) |
| B8_production | development | 98.9 % (2928/2962) | 60.7 % (794/1309) | 60.7 % (794/1309) | 84.5 % (2474/2928) |
| B8_production | internal_held_out | 100.0 % (80/80) | 30.0 % (24/80) | 30.0 % (24/80) | 32.5 % (26/80) |

B0 is a context baseline, not a method. B6 re-ranks stored candidates
with a zero parsimony window. B7 answers every spectrum with the stored
selection or, on an abstention, the AICc winner; its coverage is 100 %
by construction and its risk is the point. B8 is the stored production
answer. B1/B2/B5 need refits and are in `baseline_runner.py`; B3/B4
have no engine switch and are reported as blocked.
