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
  domains.

## Error model

The ranking assumes proportional Gaussian noise (modulus weighting) and
independent real and imaginary residuals; AICc counts the real and imaginary
parts as 2N observations. Under a different noise structure the ranking can
change. An additive noise floor can be applied explicitly
(`FitConfig::modulus_floor_ohm`); it is not the default because it lowered
the synthetic top-1 truth in validation.
