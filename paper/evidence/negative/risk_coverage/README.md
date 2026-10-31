# Risk–coverage curves

- Spectra: 300
- Labelled (topology target): 112
- With train-only prediction: 300

Baseline top-1 error: **46.4 %**; baseline bad-prediction rate: **24.7 %**.

| score | AURC top-1 | AURC prediction | risk top-1 @80 % | risk prediction @80 % |
| --- | ---: | ---: | ---: | ---: |
| modal_frequency | 0.347 | 0.268 | 0.400 | 0.246 |
| modal_margin | 0.349 | 0.267 | 0.400 | 0.246 |
| top5_jaccard | 0.544 | 0.253 | 0.467 | 0.208 |
| certified_fraction | 0.392 | 0.247 | 0.400 | 0.237 |
| neg_entropy | 0.605 | 0.213 | 0.456 | 0.204 |
| neg_class_diversity | 0.599 | 0.171 | 0.467 | 0.212 |
| neg_prediction_spread | 0.374 | 0.372 | 0.422 | 0.300 |

The curves are computed on the design sample only. No threshold was
selected on the external confirmation sample. Risk is the error rate
among the accepted spectra; prediction risk uses a 1e-2 relative-RMSE
threshold. AURC is the area under the risk–coverage curve; lower is
better. If a score's AURC is not below the baseline risk, the score
does not support selective prediction.
