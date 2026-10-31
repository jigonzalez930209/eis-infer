# Held-frequency prediction envelope

**Campaign:** `native-top5-envelope`. **Sample:** 300 design spectra, 6 split
schemes, 1,800 runs. **Starts:** 1,024. **Mode:** full.

The envelope is the minimum-to-maximum complex prediction of the
**production Top-5** models at each held-out frequency. It is a disagreement
envelope, not a calibrated predictive interval. The selected model is fitted on
the training indices only; the test indices never enter candidate generation,
fitting or selection.

`results.csv` is the per-run record; `summary.json` is the aggregate used by
Fig. 4 and Table 6.
