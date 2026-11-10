# Certification and ranking

<AnimFrame caption="Uncertified fits leave; the rest are sorted by AICc; the raw Top-5 and the production choice inside the parsimony window are both reported.">
  <AnimRanking />
</AnimFrame>

## Certification

A fit is **certified** when it has

- a finite objective, finite residuals and at least one evaluation;
- every parameter finite and away from its bounds (not within 0.1 %);
- a converged optimiser (a stalled fit is explicitly uncertified, not failed);
- a relative RMSE ≤ 0.10.

Certification is an internal acceptance check of the numerical fit. It is not
a physical validation of the circuit.

## Information criteria

With n = 2N real observations (real and imaginary parts), k parameters and
the modulus-weighted RSS, the ranking uses an **effective AICc**, the
quasi-likelihood (QAICc) form adjusted for serially correlated residuals:

```text
AICc_eff = f · n ln(RSS / n) + 2k + 2k(k + 1) / (n − k − 1)
f        = max((1 − ρ) / (1 + ρ), 0.2)        effective fraction of independent observations
ρ        = cos(π · min(p, 1/2))                lag-one correlation, AR(1) assumption
p        = fraction of sign changes of the Lin-KK residuals
ΔAICcᵢ   = AICc_effᵢ − min AICc_eff
wᵢ       = exp(−ΔAICcᵢ / 2) / Σⱼ exp(−ΔAICcⱼ / 2)      (Akaike weight)
```

- One factor serves every candidate: it is measured on the Lin-KK residuals,
  which do not depend on the candidate. A factor from each candidate's own
  residuals would reward the circuits that fit worst.
- Negative correlation is not credited, and the floor f ≥ 0.2 (ĉ ≤ 5) keeps a
  structural misfit from being read as correlated noise.
- A **noise-free** spectrum keeps f = 1 and its RSS is floored at a relative
  residual of 10⁻⁵ per observation, so near-exact fits tie on likelihood and
  the parameter count decides.
- The thresholds 2 and 8 are declared policy values on this adjusted scale,
  not re-calibrated for the correction. Akaike weights are conditional on the
  candidate set; they are not probabilities of a circuit.

BIC is reported beside them. Fits with too many parameters for AICc
(n − k − 1 ≤ 0), non-finite RSS, or clearly worse non-converged fits are
discarded with a reason.

### What the ranking assumes

Modulus weighting makes the RSS a maximum-likelihood objective for
**proportional** Gaussian noise with independent real and imaginary errors at
each frequency. Correlation across frequency is discounted through one lag
only; when it is significant (runs test z < −1.96 on a noisy spectrum) the
ranking is still reported but no single circuit is named
(`NoiseCorrelated`).

## Orders

| view | rule |
| --- | --- |
| raw Top-5 | certified, canonically unique models by effective AICc |
| production choice | the simplest model with ΔAICc ≤ 8 (`DecisionConfig::parsimony_delta_aicc`) |
| policy Top-5 | the production choice first, then the raw order |
| support set | certified models within ΔAICc 8 of the best, the primary always included; read by the decision cascade |

The parsimony policy never promotes a simpler model across an **evidenced
diffusion drop** (it keeps at least as many diffusion elements, unless the
two fits are indistinguishable): without that guard, no-diffusion models
displaced published two-arc-plus-diffusion truths.

**Adequacy comes before parsimony.** If the preferred candidate fits above
the acceptance limit, the first identifiable candidate that fits is selected
instead, and a warning records it.

The window of 8 is a policy choice, not a calibrated threshold: on the
development banks the recall rose from 41 % (window 0) to 43 % (2) and
48 % (8) without a plateau. The neighbourhood admission uses the Akaike
convention of 2, a different question (evidence resolution versus selection).

## Absolute fit gate

Before any information criterion, the decision requires a certified model
whose relative RMSE is within the absolute limit (0.10). Otherwise the state
is `LibraryInsufficient`: no circuit of the library describes the data.

`eis_fit::fitting::certify_fit` · `eis_fit::stats::rank_candidates` ·
`eis_fit::decision::DecisionConfig`
