# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 70.0 % (14/20) | 540 | 24 | 20.0 % (4/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 189 | 22.5 | 45.0 % (9/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 95.0 % (19/20) | 0.0 % (0/20) | 0.0 % (0/20) | 257.5 | 22.5 | 42.1 % (8/19) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 75.0 % (15/20) | 2458 | 23.5 | 40.0 % (8/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2141 | 22 | 55.0 % (11/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 15.0 % (3/20) | 2348 | 22.5 | 40.0 % (8/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3526 | 27 | 30.0 % (6/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2696 | 30 | 50.0 % (10/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3446 | 27.5 | 55.0 % (11/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3598 | 26 | 35.0 % (7/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2649 | 30 | 50.0 % (10/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 30.0 % (6/20) | 3252 | 27 | 55.0 % (11/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3244 | 27 | 40.0 % (8/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2783 | 30 | 50.0 % (10/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3287 | 27.5 | 55.0 % (11/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
