# Per-model identifiability states

**Campaign:** `top5-identifiability-states`. **Spectra:** 150. **Models:** 750.
**Parameters:** 5 702. **Starts:** 128. **Bootstrap:** 20 samples per parameter.
**Profile points:** 11. **Refit:** no; the campaign reads the stored Top-5
reports of the confirmation sample.

The campaign covers the production Top-5 set (the frozen window-8 policy), not
the raw AICc order. This is a screening budget; the paper reports the 128-start
setting explicitly and does not present the state counts as a 1,024-start
result. The per-model profile/bootstrap campaign is
`paper/evidence/top5_uncertainty_150/`.

`bound_limited` means the local fit reports an active bound. `not_identifiable`
means the local flag is false, the profile is open, or the bootstrap has no
parameter estimate.
