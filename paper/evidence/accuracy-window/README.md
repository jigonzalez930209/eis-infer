# Declared-accuracy sweep

- `summary.json` (`scripts/paper/accuracy_window.py`): every dummy-cell sweep
  (laboratory N1–N9 with and without the fixture of `paper/evidence/calibration/`,
  laboratory L1–L5, public D1–D2) at eleven declared accuracies from 0.3 % to
  30 %, the chain-floor rule (calibrated cells), the noise-floor rule
  `a = max(1 %, 3 × Lin-KK relative residual)` and, at the chain floor, the
  declared accuracy in the error model alone. Per spectrum: Lin-KK residual,
  selected circuit, class and canonical match, five best, model-set state and
  the residual of the best fit of the built class.
- `m9-noise-rule.json` (`scripts/paper/accuracy_noise_m9.py`): the noise-floor
  rule on the 480 independent-simulator spectra.

Engine `be536a4`, full mode, seed 42, no uncertainty analysis. Exploratory:
the rules were set after the prospective laboratory run.
