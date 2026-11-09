# F2 — refit baselines (screening sample)

| variant | split | n | coverage | canonical label | CPR | median runtime (ms) | median candidates | non-identifiable |
| --- | --- | ---: | --- | --- | --- | ---: | ---: | --- |
| B1_single_start_no_structural | development | 140 | 100.0 % (140/140) | 53.3 % (32/60) | 92.9 % (130/140) | 1038 | 26 | 36.4 % (51/140) |
| B2_multistart_no_structural | development | 140 | 100.0 % (140/140) | 56.7 % (34/60) | 90.7 % (127/140) | 1.635e+04 | 26 | 45.0 % (63/140) |
| B5_full_pipeline | development | 140 | 100.0 % (140/140) | 45.0 % (27/60) | 87.1 % (122/140) | 1.827e+04 | 30 | 45.0 % (63/140) |

The 20-per-split sample is a screen; the held-out front is confirmed
on all 80 spectra and development on 140 spectra. B1/B2 disable the
structural enumeration; B3/B4 use the evaluation-only source switches;
B5 is the full pipeline.
