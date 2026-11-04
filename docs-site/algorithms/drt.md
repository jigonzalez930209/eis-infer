# Distribution of relaxation times

The DRT writes the polarisation part of the impedance as a continuous sum of
RC elements, γ(ln τ). In EIS-Infer it is an **auxiliary**: its peaks propose
arcs and set the parameter boxes of the candidates. It is not evidence of a
mechanism.

<AnimFrame caption="The regularisation sweep: over-smoothed, the L-curve corner (two resolved peaks), over-fitted. The persistent in-band peaks become parameter boxes.">
  <AnimDrt />
</AnimFrame>

## Formulation

```text
Z(ω) ≈ R∞ + jωL + Σᵢ γᵢ / (1 + jωτᵢ),   γᵢ ≥ 0
min ‖W (A γ − Z)‖² + λ ‖γ‖²
```

The grid has 10 points per decade of τ (at most 200), weighted by 1/|Z|, with
an optional series inductance. The non-negative, Tikhonov-regularised problem
(TR-NNLS) is solved over a grid of λ, and the L-curve corner chooses λ.

## Peaks

A peak is kept when it

- reaches 5 % of the largest γ (`--drt-peak-threshold`);
- persists across the regularisation grid in at least 80 % of the solutions
  (`--drt-min-persistence`);
- lies **inside the measured band**: a peak beyond the band describes a
  process the measurement cannot see.

## What the DRT feeds

- the number of in-band peaks drives the structural enumeration (one arc per
  peak);
- the peak positions and areas set data-derived boxes for the time constants
  and resistances (`data_ranges`);
- the inductance flag gates the inductive library variants.

A 304-spectrum ablation found that removing the DRT source lowers the Top-1
truth on synthetic spectra from 73.4 % to 64.8 %: the gain is in candidate
generation.

## Alternatives

`--drt-method tr-rbf` (Gaussian radial basis functions) is an audit solver.
GCV, modified GCV and leave-one-out were evaluated as λ selectors and not
adopted.

`eis_fit::drt::drt` · `DrtConfig` · `DrtReport` · `DrtPeak`
