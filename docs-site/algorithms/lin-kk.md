# Lin-KK validation

A causal, linear and stable system obeys the Kramers–Kronig relations. The
linear Kramers–Kronig test (Schönleber et al.) fits a model that satisfies
them by construction and reads the residuals.

<AnimFrame caption="Phase 1: residuals above the threshold but random in sign — noise, conditional pass. Phase 2: two long runs of one sign — a systematic inconsistency, fail.">
  <AnimLinKK />
</AnimFrame>

## The model

```text
Z_KK(ω) = R₀ + jωL + 1/(jωC) + Σₖ Rₖ / (1 + jωτₖ)
```

The time constants τₖ are fixed and log-spaced over the measured band, so the
fit is **linear** in R₀, L, 1/C and Rₖ. It is solved by weighted least squares
(weights 1/|Z|) with a light Tikhonov term (10⁻¹⁰). The number of terms
defaults to the number of points, capped at 200.

## Reading the residuals

```text
r(ω) = |Z − Z_KK| / |Z|
```

| quantity | meaning |
| --- | --- |
| relative RMS | overall size of r |
| low / mid / high band RMS | r in each third of the log-frequency window |
| suspected drift | low band > 2 × mid band and > 0.02 |
| sensitivity to terms | the fit repeated with M/2 and M/4 terms |
| Schönleber M, μ | the smallest ladder whose resistances carry enough negative mass (cutoff 0.85) |
| runs z | Wald–Wolfowitz runs test on the signs of Re r and Im r in frequency order |

## Status

| status | rule |
| --- | --- |
| `pass` | RMS ≤ 0.02, low band ≤ 0.03, high band ≤ 0.05 |
| `conditional_pass` | RMS ≤ 0.05; or above, but approximation-limited or noise-dominated |
| `fail` | otherwise |

**Approximation-limited**: the residual still falls clearly with more terms
(CPE-dominated spectra floor near 5 % even at 2 % noise). **Noise-dominated**:
the residual is large but its signs alternate like noise (runs z > −1.96).
Neither applies when drift is suspected.

A large random residual is a noisy measurement, which the fit's error model
handles; a structured residual is a violation of the assumptions every circuit
fit makes, and the spectrum is `DataInvalid`.

## Scope

Lin-KK, like quality control, judges the **full** measurement, also when a
predictive split restricts the modelling to the training frequencies.

## Noise-floor estimate

The report also carries `noise_floor_ohm`: the additive floor b/a of the error
model σ² = a²|Z|² + b², fitted to the squared absolute residuals. It is
informative; the fit uses it only when `FitConfig::modulus_floor_ohm` is set.

`eis_fit::kk::lin_kk` · `KkConfig` · `KkReport` · CLI `--kk-robust` (Huber IRLS)
