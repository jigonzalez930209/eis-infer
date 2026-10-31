# Integrated V2 decision matrix

**Campaign:** `dev-20261027-integrated-matrix-001`  
**Sample:** 300 design spectra; 112 labelled;
300 with train-only prediction; 100 with DRT.

## Policy comparison (11 seeds)

| policy | canonical stable | changes | median complexity | diffusion | identifiable |
| --- | ---: | ---: | ---: | ---: | ---: |
| production AICc w8 | 159/300 | 0.000 | 9.0 | 0.313 | 0.491 |
| BIC w8 | 172/300 | 0.096 | 9.0 | 0.298 | 0.515 |

The change rate is the fraction of runs whose selected circuit differs from
the stored production selection.

## Stability–prediction

- Top-1 accuracy: 0.536; Top-5 recall: 0.786.
- Quadrants: stable top-1/stable Top-5 32;
  stable top-1/unstable Top-5 127;
  unstable top-1/stable Top-5 8;
  unstable both 133.
- Spearman canonical stability vs prediction error: 0.17819332411154049.
- Spearman Top-5 Jaccard vs prediction spread: 0.2062221308027751.

## Diffusion and low-frequency prediction

| diffusion in selected model | spectra | median low-tail error |
| --- | ---: | ---: |
| False | 257 | 1.807e-02 |
| True | 43 | 1.514e-02 |

## Answers supported by the data

1. Top-5 stability does not imply prediction stability; the rank correlation
   is weak (0.18) and the unstable-both group has the **lowest** median
   prediction error (2.38e-3 vs 6.70e-3 for stable-stable). Stability is not a
   proxy for prediction quality.
2. BIC improves canonical stability by 4.3 points on this design sample
   (57.3 % vs 53.0 %), with the same median complexity, slightly lower
   diffusion and higher identifiability. The external confirmation still ties
   on held-out and prediction, so this is not a replacement gate.
3. Diffusion-containing models show a small low-tail advantage
   (1.51e-2 vs 1.81e-2), not a penalty; the group has 43 spectra and the
   comparison is descriptive.
4. The peak count/DRT and the external topology questions need the external
   and held-out tracks; they are not answered here.
5. Risk–coverage (separate campaign) shows no single stability score
   calibrates both topology and prediction.

## Limits

The matrix is design evidence. Identifiability is not joined because the
150-spectrum campaign uses the external sample, disjoint from the design
sample. The external comparison is not joined for the same reason.
