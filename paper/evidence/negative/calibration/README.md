# Domain abstention calibration registry

**Status:** candidate entries only; no operating point is active  
**Protocol:** `docs/DOMAIN_ABSTENTION_PROTOCOL.md`  
**Registry:** `registry.json`

This registry is an audit artifact. The engine does not read it and no
threshold is enabled in production.

## Candidates

| domain | score | coverage | risk | baseline | status |
| --- | --- | ---: | ---: | ---: | --- |
| batterydev500 | ratio_median | 56.1 % | 55.1 % | 70.5 % | candidate |
| batterydev-independent | ratio_median | 66.8 % | **27.0 %** | 46.6 % | candidate |
| frozen500 | spread_rel | 0.0 % | — | 46.3 % | rejected |
| corrosion-bayesian-sets | ratio_best | 36.9 % | 87.9 % | 91.7 % | rejected |

The independent BatteryDEV set is disjoint from the 504 `batterydev500` ids
(drawn from the remaining `batterydev-all` spectra; the 300 ids are the first
300 such rows). The risk reduction is 19.6 percentage points at two thirds
coverage **within the domain**; the cross-domain transfer remains negative.

## Activation rule

An entry becomes `active` only after an independent reproduction of the same
domain with the threshold frozen beforehand. Until then `calibrated = false`.
