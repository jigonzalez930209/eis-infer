# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 140 | 100.0 % (140/140) | 45.0 % (27/60) | 45.0 % (63/140) | 370.5 | 23 | 41.4 % (58/140) |
| B2_multistart_no_structural | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 2434 | 24 | 24.3 % (34/140) |
| B5_full_pipeline | development | 140 | 100.0 % (140/140) | 48.3 % (29/60) | 82.9 % (116/140) | 3144 | 27 | 28.6 % (40/140) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
