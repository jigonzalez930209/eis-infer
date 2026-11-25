# AutoEIS same-topology audit

Attempted 21, successful 21.

| metric | value |
| --- | ---: |
| median auto relative RSS (mean squared) | 3.129683354011425e-05 |
| median auto relative RMSE | 0.005594357294642008 |
| median our oracle relative RMSE | 0.005445552339944891 |
| median parameter recovery | 0.003835257227616963 |
| median seconds per inference | 2.643507647999286 |

The circuit is the published truth of each synthetic spectrum, translated
to AutoEIS CDC syntax. Both engines fit the same topology and the same
data; the comparison is a fitting-engine control, not an automated
model-selection comparison. AutoEIS is a Bayesian inference, so its
point estimate is the posterior mean, not a CNLS optimum.
