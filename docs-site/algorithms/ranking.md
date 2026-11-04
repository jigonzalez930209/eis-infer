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
the weighted RSS:

```text
AIC  = n ln(RSS / n) + 2k
AICc = AIC + 2k(k + 1) / (n − k − 1)
ΔAICcᵢ = AICcᵢ − min AICc
wᵢ = exp(−ΔAICcᵢ / 2) / Σⱼ exp(−ΔAICcⱼ / 2)      (Akaike weight)
```

BIC is reported beside them. Fits with too many parameters for AICc
(n − k − 1 ≤ 0), non-finite RSS, or clearly worse non-converged fits are
discarded with a reason.

## Orders

| view | rule |
| --- | --- |
| raw Top-5 | certified, canonically unique models by AICc |
| production choice | the simplest model with ΔAICc ≤ 8 (`DecisionConfig::parsimony_delta_aicc`) |
| policy Top-5 | the production choice first, then the raw order |
| confidence set | certified models within ΔAICc 8, with identifiability warnings |

The parsimony policy never promotes a simpler model across an **evidenced
diffusion drop** (it keeps at least as many diffusion elements, unless the
two fits are indistinguishable): without that guard, no-diffusion models
displaced published two-arc-plus-diffusion truths.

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
