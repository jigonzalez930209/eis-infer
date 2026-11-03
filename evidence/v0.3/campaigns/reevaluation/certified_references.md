# Certified-reference reanalysis (C2)

| bank | answered | certified refs | positive CPR | A historical | B uncertified=failure | C conclusive-only | inconclusive |
| --- | ---: | ---: | ---: | --- | --- | --- | ---: |
| `batterydev-all` | 80 | 12 | 26 | 98.8 % (79/80) | 32.5 % (26/80) | 96.3 % (26/27) | 53 |
| `batterydev500` | 499 | 242 | 274 | 96.6 % (487/504) | 54.9 % (274/499) | 95.8 % (274/286) | 213 |
| `corrosion-bayesian-sets` | 298 | 259 | 258 | 96.0 % (287/299) | 86.6 % (258/298) | 95.6 % (258/270) | 28 |
| `frozen500` | 512 | 506 | 507 | 99.0 % (507/512) | 99.0 % (507/512) | 99.0 % (507/512) | 0 |
| `galeotti-lipo` | 549 | 548 | 526 | 99.8 % (548/549) | 95.8 % (526/549) | 99.8 % (526/527) | 22 |
| `leonardi-18650q` | 500 | 449 | 453 | 99.6 % (498/500) | 90.6 % (453/500) | 99.6 % (453/455) | 45 |
| `nrel-capacity-eis` | 398 | 242 | 317 | 98.5 % (396/402) | 79.6 % (317/398) | 98.4 % (317/322) | 76 |
| `single-dispersion` | 172 | 159 | 139 | 92.3 % (181/196) | 80.8 % (139/172) | 100.0 % (139/139) | 33 |

A is the historical rule and reproduces the published per-bank
number. B is the primary analysis: an uncertified reference is not
evidence and counts as a failure. C is conditional on the comparison
being conclusive; it must never be quoted without the inconclusive
count. The certified classes are the exclusive partition inside the
certified subset.
