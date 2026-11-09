# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 17.5 % (14/80) | 52.5 % (42/80) | 851 | 25 | 43.8 % (35/80) |
| B2_multistart_no_structural | internal_held_out | 80 | 100.0 % (80/80) | 17.5 % (14/80) | 56.2 % (45/80) | 1.644e+04 | 25 | 36.2 % (29/80) |
| B5_full_pipeline | internal_held_out | 80 | 100.0 % (80/80) | 20.0 % (16/80) | 56.2 % (45/80) | 1.911e+04 | 29 | 25.0 % (20/80) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
