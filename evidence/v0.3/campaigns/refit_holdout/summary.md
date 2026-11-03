# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 97.5 % (78/80) | 6.2 % (5/80) | 6.2 % (5/80) | 261 | 22 | 24.4 % (19/78) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 22.5 % (18/80) | 25.0 % (20/80) | 2578 | 22 | 23.8 % (19/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 30.0 % (24/80) | 32.5 % (26/80) | 3562 | 26 | 23.8 % (19/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
