# Predictive splits

A fit is evaluated where it was fitted. A **frequency split** holds part of
the spectrum out, fits on the rest, and measures how well the selected model
and its competitors predict the held-out frequencies.

```bash
eis analyze --input data.csv --output runs/split \
  --split-scheme random-log-frequency --split-fraction 0.2 --split-seed 7
```

<AnimFrame caption="The six schemes on a 30-point sweep. Filled points are fitted; hollow points are held out.">
  <AnimSplit />
</AnimFrame>

| scheme | holds out | measures |
| --- | --- | --- |
| `interleaved` | every 1/fraction-th point | in-band interpolation |
| `block` | a contiguous block in the middle | interpolation across a gap |
| `random-log-frequency` | a seeded random draw on the log grid | in-band interpolation |
| `leave-one-decade-out` | every point of one decade | interpolation across a decade |
| `low-tail` | the lowest frequencies | **extrapolation** |
| `high-tail` | the highest frequencies | **extrapolation** |

## What the split never touches

The held-out points never enter candidate generation, fitting or selection.
Quality control and Lin-KK still judge the **full** measurement; the
training subset gets its own sufficiency report (points, density, span,
fraction), and a subset that cannot support a fit stops the analysis with
`TrainSubsetInsufficient`.

## Reading the result

`report.json → split` carries the plan, the held-out relative RMSE of the
selection and the [prediction envelope](/algorithms/prediction) of the Top-5.
Tails are extrapolations: report them separately from in-band schemes.
