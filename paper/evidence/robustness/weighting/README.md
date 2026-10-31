# D1 — weighting sensitivity

The shipped weighting is modulus (`1/|Z|`). The screen reruns 30 spectra
(10 per split) with the unweighted complex residual (`--weighting unit`) and
compares the answers.

| quantity | modulus | unit |
| --- | ---: | ---: |
| same top-1 as modulus | 19/30 | - |
| same class as modulus | 19/30 | - |
| median relative RMSE shift | - | +1.77 % relative to modulus |
| median AICc shift | - | -170.6 (not comparable across error models) |
| CPR | 8/20 | 5/20 |

Decision transition matrix (rows modulus, columns unit):

| transition | count |
| --- | ---: |
| Qualified → Qualified | 9 |
| Qualified → Valid | 6 |
| Valid → Valid | 9 |
| Valid → Qualified | 4 |
| Qualified → Rejected | 2 |

The unit weighting is the closest available alternative to a
component-wise relative weighting with a numerical floor; the engine has no
per-component floor variant, and that limitation is stated. A change of
top-1 on 11/30 spectra is a scientific sensitivity, not a bug: the two
objectives answer different error models. The certified CPR moves from 8/20
to 5/20, so the choice of weighting is not neutral for the evidence claim.
The AICc shift is not a like-for-like comparison: the engine's AICc uses the
residual sum of squares of the active weighting, and the absolute RSS scale
changes with the weighting. It is reported only to show the scale change,
not to rank the two objectives.

The paper keeps modulus as the production weighting and reports this screen
as the sensitivity. It does not select the weighting that produces the
higher CPR.
