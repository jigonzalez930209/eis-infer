# Prediction envelope

Two circuits can fit the same points and still predict different impedances
elsewhere. With a [frequency split](/guide/splits), the Top-5 models are
fitted on the training frequencies only and compared on the held-out ones.

<AnimFrame caption="In band the competitors agree; held out at the low-frequency tail — an extrapolation — they fan out.">
  <AnimPrediction />
</AnimFrame>

## The envelope

At each held-out frequency, over the five models:

```text
ΔRe = max Re Ẑ − min Re Ẑ,   ΔIm = max Im Ẑ − min Im Ẑ
spread = √(ΔRe² + ΔIm²) / |Z_median|
```

`Z_median` is the component-wise median prediction. The decision quantity is
the largest spread over the held-out points.

| max spread | state |
| --- | --- |
| > 0.20 | `PredictionUnstable`: the competitors disagree |
| ≤ 0.20 with several structural classes | `PredictivelyEquivalent`: they predict alike |

The envelope also stores the per-component ratios (spread / |median| of each
part) as descriptive fields. They are not used for the decision: where the
imaginary part crosses zero they diverge even when the models agree to a
fraction of a percent of |Z|.

## What it is not

The envelope measures **disagreement among competitive models**. It is not a
calibrated predictive interval: split-conformal, combined and parametric
intervals were tested and none held its nominal coverage on both split
schemes.

## Reading it

Report in-band schemes and tails separately: a tail is an extrapolation, and
disagreement there says that the measured band cannot arbitrate between the
circuits beyond its edge.

`eis_pipeline::report::model::analysis::Top5PredictionEnvelope`
