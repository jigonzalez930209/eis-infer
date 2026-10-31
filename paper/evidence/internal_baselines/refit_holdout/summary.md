# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 92.5 % (74/80) | 3.8 % (3/80) | 3.8 % (3/80) | 68.5 | 20 | 41.9 % (31/74) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 7.5 % (6/80) | 12.5 % (10/80) | 1992 | 20 | 41.2 % (33/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 16.2 % (13/80) | 20.0 % (16/80) | 2680 | 24 | 38.8 % (31/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
