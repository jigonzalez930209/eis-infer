# Scale-free abstention scores across banks

| bank | spectra | accuracy | baseline risk | median RMSE |
| --- | ---: | ---: | ---: | ---: |
| batterydev500 | 279 | 28.7 % | 71.3 % | 9.045e-05 |
| frozen500 | 300 | 53.7 % | 46.3 % | 0.006098 |
| corrosion-bayesian-sets | 157 | 8.3 % | 91.7 % | 0.09757 |

## AURC by score

| bank | rmse | ratio_best | ratio_median | spread_rel | margin_rel | advantage_rel |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| batterydev500 | 0.4812 | 0.6021 | 0.4596 | 0.6882 | 0.4596 | 0.4596 |
| frozen500 | 0.4026 | 0.4594 | 0.5529 | 0.3000 | 0.5529 | 0.5533 |
| corrosion-bayesian-sets | 0.7912 | 0.7910 | 0.8044 | 0.8728 | 0.8044 | 0.8044 |

## BatteryDEV threshold transferred at 50 % target

| target bank | score | coverage | risk | baseline |
| --- | --- | ---: | ---: | ---: |
| frozen500 | rmse | 0.0 % | NA | 46.3 % |
| frozen500 | ratio_best | 49.0 % | 55.8 % | 46.3 % |
| frozen500 | ratio_median | 10.3 % | 64.5 % | 46.3 % |
| frozen500 | spread_rel | 68.0 % | 44.1 % | 46.3 % |
| frozen500 | margin_rel | 10.3 % | 64.5 % | 46.3 % |
| frozen500 | advantage_rel | 10.3 % | 64.5 % | 46.3 % |
| corrosion-bayesian-sets | rmse | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | ratio_best | 36.9 % | 87.9 % | 91.7 % |
| corrosion-bayesian-sets | ratio_median | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | spread_rel | 97.5 % | 91.5 % | 91.7 % |
| corrosion-bayesian-sets | margin_rel | 0.0 % | NA | 91.7 % |
| corrosion-bayesian-sets | advantage_rel | 0.0 % | NA | 91.7 % |

## Reading

- A transferable score must keep a useful risk–coverage curve on every
  bank with a single threshold rule.
- `ratio_*` and `margin_rel` remove the absolute RMSE scale but not the
  bank-specific relation between fit quality and topology correctness.
- No threshold is frozen; this is a diagnostic comparison.
