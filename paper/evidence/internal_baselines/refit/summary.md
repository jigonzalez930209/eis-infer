# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 20 | 100.0 % (20/20) | 45.5 % (5/11) | 65.0 % (13/20) | 338.5 | 23 | 15.0 % (3/20) |
| B1_single_start_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 151.5 | 21 | 25.0 % (5/20) |
| B1_single_start_no_structural | internal_held_out | 20 | 95.0 % (19/20) | 0.0 % (0/20) | 0.0 % (0/20) | 319.5 | 22 | 36.8 % (7/19) |
| B2_multistart_no_structural | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 75.0 % (15/20) | 2284 | 22.5 | 25.0 % (5/20) |
| B2_multistart_no_structural | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2042 | 21 | 25.0 % (5/20) |
| B2_multistart_no_structural | internal_held_out | 20 | 100.0 % (20/20) | 10.0 % (2/20) | 15.0 % (3/20) | 1991 | 21.5 | 35.0 % (7/20) |
| B3_no_drt | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3487 | 26 | 15.0 % (3/20) |
| B3_no_drt | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2687 | 29 | 25.0 % (5/20) |
| B3_no_drt | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3193 | 26.5 | 35.0 % (7/20) |
| B4_no_heuristics | development | 20 | 100.0 % (20/20) | 72.7 % (8/11) | 80.0 % (16/20) | 3642 | 25 | 25.0 % (5/20) |
| B4_no_heuristics | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2569 | 29 | 25.0 % (5/20) |
| B4_no_heuristics | internal_held_out | 20 | 100.0 % (20/20) | 30.0 % (6/20) | 30.0 % (6/20) | 3407 | 26 | 40.0 % (8/20) |
| B5_full_pipeline | development | 20 | 100.0 % (20/20) | 63.6 % (7/11) | 80.0 % (16/20) | 3396 | 26 | 25.0 % (5/20) |
| B5_full_pipeline | external_unlabeled | 20 | 100.0 % (20/20) | NA (0/0) | NA (0/0) | 2572 | 29 | 25.0 % (5/20) |
| B5_full_pipeline | internal_held_out | 20 | 100.0 % (20/20) | 25.0 % (5/20) | 25.0 % (5/20) | 3270 | 26.5 | 35.0 % (7/20) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
