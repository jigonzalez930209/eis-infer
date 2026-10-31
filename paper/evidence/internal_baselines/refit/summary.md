# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 36.4 % (4/11) | 50.0 % (10/20) | 75.5 | 21 | 20.0 % (4/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 56.5 | 18 | 50.0 % (10/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 85.0 % (17/20) | 0.0 % (0/20) | 0.0 % (0/20) | 72 | 19.5 | 52.9 % (9/17) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 70.0 % (14/20) | 1590 | 21 | 45.0 % (9/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1374 | 18 | 25.0 % (5/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 5.0 % (1/20) | 15.0 % (3/20) | 1712 | 19.5 | 55.0 % (11/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 65.0 % (13/20) | 2384 | 24 | 35.0 % (7/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1957 | 26 | 25.0 % (5/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2546 | 24.5 | 50.0 % (10/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 60.0 % (12/20) | 2553 | 23 | 45.0 % (9/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 1936 | 26 | 25.0 % (5/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2791 | 24 | 50.0 % (10/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 54.5 % (6/11) | 65.0 % (13/20) | 2406 | 24 | 35.0 % (7/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2026 | 26 | 25.0 % (5/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 20.0 % (4/20) | 2563 | 24.5 | 50.0 % (10/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
