//! Unit tests that need access to the private Lin-KK model internals.

use super::model::{fit, relative_residuals, rms, runs_z, tau_grid};
use super::{
    classify_status, noise_floor, still_improving_with_terms, without_measurement_noise, KkConfig,
    Weighting,
};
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
    assert_eq!(
        classify_status(0.01, 0.01, 0.01, false, false, &config),
        "pass"
    );
    assert_eq!(
        classify_status(0.03, 0.01, 0.01, false, false, &config),
        "conditional_pass"
    );
    assert_eq!(
        classify_status(0.08, 0.01, 0.01, false, false, &config),
        "fail"
    );
    // An approximation-limited residual above the conditional threshold
    // downgrades to `conditional_pass` (docs/DATA.md).
    assert_eq!(
        classify_status(0.08, 0.01, 0.01, true, false, &config),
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

#[test]
fn noise_dominated_residuals_downgrade_fail_to_conditional() {
    let config = KkConfig::default();
    assert_eq!(
        classify_status(0.08, 0.01, 0.01, false, true, &config),
        "conditional_pass"
    );
}

#[test]
fn runs_test_separates_noise_from_systematic_residuals() {
    // Alternating signs: random-like (more runs than expected, z > 0).
    let alternating = (0..20)
        .map(|index| if index % 2 == 0 { 0.1 } else { -0.1 })
        .collect::<Vec<_>>();
    assert!(runs_z(&alternating).unwrap() > 0.0);
    // One sign change in 20 points: a systematic trend (z << -1.96).
    let trend = (0..20)
        .map(|index| if index < 10 { 0.1 } else { -0.1 })
        .collect::<Vec<_>>();
    assert!(runs_z(&trend).unwrap() < -3.0);
    // Too few points or a single sign: undefined.
    assert!(runs_z(&[0.1, -0.1, 0.1]).is_none());
    assert!(runs_z(&[0.1; 12]).is_none());
}

#[test]
fn noise_floor_recovers_the_additive_component() {
    // sigma^2 = a^2 |Z|^2 + b^2 with a = 0.01 and b = 0.5 ohm: floor = 50 ohm.
    let moduli = (0..20)
        .map(|index| 10f64.powf(1.0 + 0.15 * f64::from(index)))
        .collect::<Vec<_>>();
    let relative = moduli
        .iter()
        .map(|m| (0.01f64 * 0.01 * m * m + 0.25).sqrt() / m)
        .collect::<Vec<_>>();
    let floor = noise_floor(&moduli, &relative).unwrap();
    assert!((floor - 50.0).abs() < 1e-6, "{floor}");
    // Purely proportional noise has no floor.
    let proportional = vec![0.01; moduli.len()];
    assert!(noise_floor(&moduli, &proportional).is_none());
}

#[test]
fn exact_and_noisy_residuals_separate_by_level_and_decay() {
    // Exact to the ladder.
    assert!(without_measurement_noise(4e-8, Some(5e-8), 40));
    // Approximation residual still falling five-fold with the ladder (CPE, 29 points).
    assert!(without_measurement_noise(4.9e-4, Some(2.6e-3), 29));
    // A noise floor plateaus: a measured LiPo spectrum.
    assert!(!without_measurement_noise(3.7e-4, Some(4.2e-4), 45));
    // Too few points: a doubled ladder interpolates noise.
    assert!(!without_measurement_noise(4.5e-4, Some(1.4e-3), 14));
    // A falling residual at a measurement level is not exact.
    assert!(!without_measurement_noise(2e-3, Some(1e-2), 60));
}
