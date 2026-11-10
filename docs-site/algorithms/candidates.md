# Candidate generation

The engine does not search every circuit. It fits a **declared library**,
gated and sized by the data, and then explores the one-edit neighbourhood of
the best fits.

<AnimFrame caption="Each tier contributes circuits to one pool; canonical duplicates are merged and every survivor gets data-derived boxes.">
  <AnimCandidates />
</AnimFrame>

## Tiers

| tier | proposes | when |
| --- | --- | --- |
| literature | the published circuits of the development banks: Randles with W, Wo, Ws; series Ws, G; two Gerischers; corrosion coatings; the two-arc finite-diffusion cell circuit | always |
| heuristic | one- and two-arc ZARC families, mixed CPE/C | always |
| heuristic | the ideal-capacitor two-arc network of dummy cells and coatings (`R0-p(R1,C1)-p(R2,C2)`, response-equivalent to the coating ladder `R0-p(C1,R1-p(R2,C2))`), with a reserved slot | with `--instrument-accuracy` |
| accuracy | the submodels of the AICc winner ([Instrument accuracy](./instrument-accuracy)) | with `--instrument-accuracy`, on measured spectra far cleaner than the instrument accuracy |
| inductive | `L0-R0` with one, two or three ZARCs | always; diffusion-tailed variants when the DRT sees an inductance |
| data-gated | blocking electrode (`R0-C1`, `R0-CPE1`), parallel-first ladders, the low-frequency adsorption loop `R0-p(CPE1,R1-p(R2,L1))` | when the spectrum shows the signature |
| DRT structural | one arc per persistent in-band peak, up to `--max-elements` | full mode |
| diffusion tier | Randles with a Gerischer; with `--extended-diffusion` the generalised elements | always / opt-in |
| ML | the top-k classes of a trained model | with `--model` |

The pool is deduplicated by `commutative_signature` and capped by
`--max-candidates` (16 in full mode); the literature and data-gated shapes
have reserved slots, so a tight budget never drops them.

## Parameter boxes

Every candidate gets one box per parameter (`eis_fit::fitting::data_ranges`),
derived from the spectrum's scales (`DataScale`) and the relaxation blocks the
DRT resolved inside the band; unresolved blocks get a seed from the scale. The
multistart draws its starts inside these boxes. The WebAssembly `fit` uses the
same function, so the browser and the engine fit with the same boxes.

When a fit ends with a free parameter on a bound and a relative RMSE above
the widening gate, only the active edge opens (scale parameters by three
decades, CPE exponents to [0.05, 1]) and the fit is polished again.

## Data signatures

| signature | test |
| --- | --- |
| inductive (high frequency) | the DRT fits a positive series inductance |
| low-frequency loop | a capacitive arc and ≥ 2 of the lowest-frequency fifth with Z'' > 1 % of the largest capacitive \|Z''\| |
| blocking | low-frequency phase below −60° and \|Z\| still rising |
| diffusion | low-frequency phase below −40° with a growing \|Z''\| |
| parallel-first | min Z' ≤ 3 % of max \|Z\| |

`eis_pipeline::candidates::generate_candidates` · `CandidateOptions` ·
`--candidates` replaces the library with an explicit list.
