# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 97.5 % (78/80) | 6.2 % (5/80) | 6.2 % (5/80) | 330.5 | 23 | 43.6 % (34/78) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 22.5 % (18/80) | 25.0 % (20/80) | 2755 | 23 | 40.0 % (32/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 30.0 % (24/80) | 32.5 % (26/80) | 3532 | 27 | 53.8 % (43/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
