# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 80.0 % (16/20) | 1284 | 26 | 30.0 % (6/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 889 | 25 | 65.0 % (13/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 70.0 % (14/20) | 854.5 | 25 | 45.0 % (9/20) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 90.0 % (18/20) | 1.522e+04 | 25.5 | 30.0 % (6/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 9198 | 25 | 55.0 % (11/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 20.0 % (4/20) | 75.0 % (15/20) | 1.675e+04 | 24.5 | 50.0 % (10/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 85.0 % (17/20) | 1.89e+04 | 29 | 35.0 % (7/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.123e+04 | 33 | 50.0 % (10/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 75.0 % (15/20) | 1.886e+04 | 29.5 | 30.0 % (6/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 80.0 % (16/20) | 1.86e+04 | 28 | 35.0 % (7/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.084e+04 | 33 | 50.0 % (10/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 70.0 % (14/20) | 1.921e+04 | 29 | 35.0 % (7/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 85.0 % (17/20) | 1.932e+04 | 29 | 35.0 % (7/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1.082e+04 | 33 | 50.0 % (10/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 75.0 % (15/20) | 1.781e+04 | 29.5 | 30.0 % (6/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
