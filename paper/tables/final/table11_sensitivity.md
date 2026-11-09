# Table 11 — sensitivity of the answer to the engine's choices

| choice | sample | change | effect |
| --- | --- | --- | --- |
| start budget | 50 spectra x 20 seeds | 512 / 128 / 32 starts against 1 024 | same Top-1 in 93.5 % / 84.0 % / 77.0 % of 1 000 pairs |
| error weighting | 30 spectra | unit instead of modulus weighting | same Top-1 in 14/30 |
| candidate source | 304 synthetic spectra | DRT candidates removed | Top-1 truth 215 -> 186 |
| ranking rule | 147 synthetic spectra, same fits | minimum RMSE / AICc (shared candidates) / AICc (full pool) / production | truth 28 / 117 / 99 / 129 |
| parsimony window | labelled development spectra | window off -> on | canonical truth 49.9 % (654/1 310) -> 48.4 % (634/1 310) |

Every row comes from the released engine. The report offers no calibrated interval,
no universal abstention threshold and no calibrated topology probability.
