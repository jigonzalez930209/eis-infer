//! Unit tests that need access to the private Lin-KK model internals.

use super::model::{fit, relative_residuals, rms, tau_grid};
use super::{classify_status, still_improving_with_terms, KkConfig, Weighting};
use num_complex::Complex64;

#[test]
fn fit_recovers_known_rc_sum() {
    let config = KkConfig {
        with_inductance: false,
        with_capacitance: false,
        weighting: Weighting::Unit,
        ..Default::default()
    };
    let frequencies = (0..40)
        .map(|k| 10f64.powf(-1.0 + 4.0 * k as f64 / 39.0))
        .collect::<Vec<_>>();
    let taus = tau_grid(&frequencies, 4);
    let coefficients = [3.0, 10.0, 20.0, 30.0, 40.0];
    let measured = frequencies
        .iter()
        .map(|&f| {
            let w = std::f64::consts::TAU * f;
            let mut z = Complex64::new(coefficients[0], 0.0);
            for (k, tau) in taus.iter().enumerate() {
                z +=
                    Complex64::new(coefficients[1 + k], 0.0) / (1.0 + Complex64::new(0.0, w * tau));
            }
            z
        })
        .collect::<Vec<_>>();
    let fitted = fit(&frequencies, &measured, 4, &config).unwrap();
    let residual_rms = rms(&relative_residuals(&measured, &fitted));
    assert!(residual_rms < 1e-8, "rms={residual_rms}");
}

#[test]
fn approximation_limited_residuals_downgrade_fail_to_conditional() {
    let config = KkConfig::default();
    assert_eq!(classify_status(0.01, 0.01, 0.01, false, &config), "pass");
    assert_eq!(
        classify_status(0.03, 0.01, 0.01, false, &config),
        "conditional_pass"
    );
    assert_eq!(classify_status(0.08, 0.01, 0.01, false, &config), "fail");
    // An approximation-limited residual above the conditional threshold
    // downgrades to `conditional_pass` (docs/DATA.md).
    assert_eq!(
        classify_status(0.08, 0.01, 0.01, true, &config),
        "conditional_pass"
    );
}

#[test]
fn still_improving_with_terms_needs_a_clear_decrease() {
    // 15 -> 60 terms: 0.0578 -> 0.0506 (14 % decrease) = approximation-limited.
    assert!(still_improving_with_terms(
        &[(15, 0.0578), (30, 0.0543), (60, 0.0506)],
        0.0506
    ));
    // A saturated residual (noise-limited or inconsistent) never downgrades.
    assert!(!still_improving_with_terms(
        &[(15, 0.0512), (30, 0.0510), (60, 0.0509)],
        0.0509
    ));
    assert!(!still_improving_with_terms(&[], 0.08));
}
