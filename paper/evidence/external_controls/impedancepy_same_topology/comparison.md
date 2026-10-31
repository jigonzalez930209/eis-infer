# External comparison on the frozen benchmark (512 spectra)

Spectra: 48. Every tool fits the **true** circuit from the
same initial guess (the exact parameters); the recovery is the worst
per-parameter relative error against the truth and the RSS is relative
(`mean |Z - Zhat|^2 / |Z|^2`). `eis-fit` (ours) uses its production
path (data-derived ranges and multistart), not the shared guess.

| family | n | recovery ours (oracle) | recovery impedance.py | recovery impedancefitter | rss ours (oracle) | rss imp.py | rss imp.fitter |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `blocking_c` | 3 | 0.0011 | 0.0011 | nan | 2.97e-05 | 2.97e-05 | nan |
| `blocking_cpe` | 3 | 0.0016 | 0.0016 | nan | 3.34e-05 | 3.34e-05 | nan |
| `debye` | 3 | 0.0009 | 0.0009 | nan | 3.08e-05 | 3.08e-05 | nan |
| `debye2` | 3 | 0.0172 | 0.0172 | nan | 2.72e-05 | 2.72e-05 | nan |
| `gerischer` | 3 | 0.0123 | 0.0123 | nan | 3.49e-05 | 3.49e-05 | nan |
| `inductive` | 3 | 0.0079 | 0.0079 | nan | 3.11e-05 | 3.11e-05 | nan |
| `inductive_rc` | 3 | 0.0025 | 0.0025 | nan | 3.25e-05 | 3.25e-05 | nan |
| `mixed` | 3 | 0.0187 | 0.0187 | nan | 2.88e-05 | 2.89e-05 | nan |
| `randles_no_c` | 3 | 0.0030 | 0.0030 | nan | 3.02e-05 | 3.02e-05 | nan |
| `randles_w` | 3 | 0.0037 | 0.0037 | nan | 3.09e-05 | 3.09e-05 | nan |
| `randles_wo` | 3 | 0.0196 | 0.0196 | nan | 2.93e-05 | 2.93e-05 | nan |
| `randles_ws` | 3 | 0.0163 | 0.0162 | nan | 3.12e-05 | 3.12e-05 | nan |
| `ws_series` | 3 | 0.0053 | 0.0053 | nan | 3.29e-05 | 3.29e-05 | nan |
| `zarc` | 3 | 0.0042 | 0.0042 | nan | 2.92e-05 | 2.92e-05 | nan |
| `zarc2` | 3 | 0.0383 | 0.0388 | nan | 3.12e-05 | 3.13e-05 | nan |
| `zarc2_w` | 3 | 0.1106 | 0.1106 | nan | 3.27e-05 | 3.27e-05 | nan |

| metric | ours | impedance.py | impedancefitter |
| --- | --- | --- | --- |
| median recovery (worst parameter) | 0.0055 | 0.0055 | nan |
| median recovery (identifiable parameters) | 0.0055 | - | - |
| median relative RSS | 3.111e-05 | 3.111e-05 | nan |
| median Lin-KK residual RMS | 0.0040 | 0.0040 | nan |
| median seconds per CNLS fit | - | 0.0335 | nan |

- Lin-KK protocol: the dense rows use the same ladder size as `eis-fit`
  (one RC per point, complex fit); the Schönleber criterion runs natively
  in ours too (median M = 9.5, median mu = 0.7781 against impedance.py's
  M = 9.5, mu = 0.7799);
  impedancefitter's Schönleber run uses median M = nan and mu = nan.
- DRT: pyDRTtools peaks vs the `eis-fit` peaks: median (over our peaks)
  relative distance to the nearest pyDRTtools peak nan decades over 0
  spectra with both peak sets non-empty; peak-count agreement (equal
  count) 0.0 %.
- Failures: {'impedance': 0, 'impedancefitter': 0, 'pydrttools': 0}.
