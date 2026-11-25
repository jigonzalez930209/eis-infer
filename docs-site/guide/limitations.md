# Limitations

The engine supports claims about **auditable, library-constrained,
topology-conditioned** analysis. It does not support:

- **a unique physical mechanism** from a single spectrum: several circuits
  can fit within the noise, and a better fit is not, by itself, a better
  mechanism;
- **exhaustive search**: the candidates are a declared library, data-gated
  shapes, DRT-derived structures and their one-edit neighbourhood;
- **calibrated probabilities**: decision states and seed frequencies are
  descriptive; split-conformal and parametric intervals were tested and not
  adopted;
- **a universal abstention threshold**: the thresholds are explicit and
  configurable, not calibrated across measurement domains;
- **structural identifiability**: identifiability is practical (profile
  likelihood on the measured band), conditioned on the circuit;
- **transfer guarantees**: coverage and error rates measured on battery,
  corrosion and synthetic data do not automatically transfer to other
  domains;
- **recovery of a physical schematic**: on public measurements of dummy cells
  built from discrete parts, the default ranking preferred larger circuits
  that contain the built elements plus small high-frequency structure
  (leads, capacitor loss, instrument response) and certified none of them.

## What the evidence shows

The paper's sealed test, whose protocol, sample, gates and analysis code were
committed before the engine was built, measured:

| question | result |
| --- | --- |
| does `Resolved` name the generating circuit? | 59 of 65 synthetic spectra where it was issued |
| how often is a measured spectrum `Resolved`? | 0 of 150 and 8 of 150 in the two measured parts |
| how often is a report issued for unseen measured spectra? | 97.3 % and 76.0 %, the second below a 90 % target |
| is the selected circuit stable across 11 seeds? | 43 of 60 spectra |

The measured parts come from banks known during development, so the test
measures transfer to unseen spectra of known measurement domains, not to a new
laboratory, instrument or chemistry. The complete claim boundary is
`docs/LIMITATIONS.md` in the repository.

## Error model

The ranking assumes proportional Gaussian noise (modulus weighting),
independent real and imaginary residuals, and an AR(1)-like correlation across
frequency estimated from the Lin-KK residual signs
([Certification and ranking](/algorithms/ranking)). By default its only
accuracy term is the 0.3 % submodel rule: structure smaller than the chain's
accuracy but larger than its noise is otherwise counted as signal. A declared
accuracy read from the measurement (its Lin-KK noise floor, or the chain floor
of reference standards) adds one, at the cost of small real arcs
([Instrument accuracy](/algorithms/instrument-accuracy)). Under a different
noise structure the ranking can change. An additive noise floor can be applied explicitly
(`FitConfig::modulus_floor_ohm`); it is not the default because it lowered
the synthetic top-1 truth in validation.
