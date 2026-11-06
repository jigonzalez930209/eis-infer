//! Unit tests that need access to the private Lin-KK model internals.

use super::model::{drift_test, fit, relative_residuals, rms, runs_z, tau_grid};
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

/// A Randles-like spectrum, `R0 + R1 / (1 + jωR1C1)`, measured over 50 points
/// from 100 kHz down to 0.1 Hz while every resistance changes by `drift`
/// (linearly in the sweep), with a deterministic ±`noise` alternating error.
fn drifting_rc(drift: f64, noise: f64) -> (Vec<f64>, Vec<Complex64>) {
    let n = 50;
    let frequencies = (0..n)
        .map(|k| 10f64.powf(5.0 - 6.0 * k as f64 / (n - 1) as f64))
        .collect::<Vec<_>>();
    let impedances = frequencies
        .iter()
        .enumerate()
        .map(|(k, &f)| {
            let scale = 1.0 + drift * k as f64 / (n - 1) as f64;
            let (r0, r1, c1) = (10.0 * scale, 100.0 * scale, 1e-5);
            let w = std::f64::consts::TAU * f;
            let z = r0 + r1 / (1.0 + Complex64::new(0.0, w * r1 * c1));
            z * (1.0 + noise * if k % 2 == 0 { 1.0 } else { -1.0 })
        })
        .collect::<Vec<_>>();
    (frequencies, impedances)
}

#[test]
fn drift_test_flags_a_measurement_that_changes_during_the_sweep() {
    let (frequencies, impedances) = drifting_rc(0.08, 1e-3);
    let (f, beta) = drift_test(&frequencies, &impedances, 25, &KkConfig::default()).unwrap();
    assert!(f > super::SWEEP_DRIFT_F, "F = {f}");
    assert!(beta.abs() >= super::SWEEP_DRIFT_FRACTION, "beta = {beta}");
}

#[test]
fn drift_test_leaves_a_stationary_measurement_alone() {
    let (frequencies, impedances) = drifting_rc(0.0, 1e-3);
    let (f, beta) = drift_test(&frequencies, &impedances, 25, &KkConfig::default()).unwrap();
    assert!(
        !(f > super::SWEEP_DRIFT_F && beta.abs() >= super::SWEEP_DRIFT_FRACTION),
        "F = {f}, beta = {beta}"
    );
}

#[test]
fn drift_test_does_not_depend_on_the_sweep_direction() {
    let (mut frequencies, mut impedances) = drifting_rc(0.08, 1e-3);
    let config = KkConfig::default();
    let (forward, beta) = drift_test(&frequencies, &impedances, 25, &config).unwrap();
    frequencies.reverse();
    impedances.reverse();
    let (backward, beta_back) = drift_test(&frequencies, &impedances, 25, &config).unwrap();
    assert!(
        (forward - backward).abs() < 1e-6 * forward,
        "{forward} vs {backward}"
    );
    assert!(
        (beta + beta_back).abs() < 0.2 * beta.abs(),
        "{beta} vs {beta_back}"
    );
}
