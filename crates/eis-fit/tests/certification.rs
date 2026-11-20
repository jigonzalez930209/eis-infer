//! Synthetic cases of the result contract fit certification.

use eis_fit::fitting::{
    certify_fit, CertificationConfig, CertificationStatus, FitResult, ParameterEstimate,
    ResidualPoint,
};

fn fit(
    converged: bool,
    stalled: bool,
    rss: f64,
    relative_rmse: f64,
    at_bound: bool,
    covariance: Option<Vec<Vec<f64>>>,
) -> FitResult {
    FitResult {
        circuit: "R0-p(R1,C1)".to_string(),
        parameters: vec![ParameterEstimate {
            name: "R0".to_string(),
            value: 10.0,
            std_error: Some(0.1),
            ci95: Some((9.8, 10.2)),
            identifiable: !at_bound,
            at_bound,
            correlated_with: Vec::new(),
        }],
        converged,
        stalled,
        evaluations: 10,
        iterations: 3,
        rss,
        rmse: rss.sqrt(),
        relative_rmse,
        residuals: vec![ResidualPoint {
            frequency_hz: 1.0,
            residual_re: 0.0,
            residual_im: 0.0,
            relative: relative_rmse,
        }],
        condition_estimate: Some(10.0),
        covariance,
        warnings: Vec::new(),
        ranking_floor_relative: 0.0,
        effective_fraction: 1.0,
        nominal_small_sample: false,
        known_variance: false,
        floor_weight: 1.0,
    }
}

#[test]
fn a_clean_converged_fit_is_certified() {
    let result = certify_fit(
        &fit(true, false, 1e-6, 1e-3, false, Some(vec![vec![0.01]])),
        &CertificationConfig::default(),
    );
    assert_eq!(result.status, CertificationStatus::Certified);
    assert!(result.reasons.is_empty());
}

#[test]
fn an_iteration_cap_with_a_good_objective_is_uncertified() {
    let result = certify_fit(
        &fit(false, false, 1e-6, 1e-3, false, None),
        &CertificationConfig::default(),
    );
    assert_eq!(result.status, CertificationStatus::Uncertified);
    assert!(result
        .reasons
        .iter()
        .any(|reason| reason.contains("did not converge")));
}

#[test]
fn a_bound_stuck_fit_is_uncertified() {
    let result = certify_fit(
        &fit(true, false, 1e-6, 1e-3, true, None),
        &CertificationConfig::default(),
    );
    assert_eq!(result.status, CertificationStatus::Uncertified);
    assert!(result
        .reasons
        .iter()
        .any(|reason| reason.contains("at a bound")));
}

#[test]
fn a_non_finite_objective_fails() {
    let result = certify_fit(
        &fit(true, false, f64::NAN, 1e-3, false, None),
        &CertificationConfig::default(),
    );
    assert_eq!(result.status, CertificationStatus::Failed);
    assert!(!result.finite_objective);
}

#[test]
fn a_missing_covariance_is_uncertified_only_when_required() {
    let config = CertificationConfig {
        require_covariance: true,
        ..CertificationConfig::default()
    };
    let result = certify_fit(&fit(true, false, 1e-6, 1e-3, false, None), &config);
    assert_eq!(result.status, CertificationStatus::Uncertified);
    assert!(result
        .reasons
        .iter()
        .any(|reason| reason.contains("covariance")));
}

#[test]
fn a_poor_fit_is_uncertified() {
    let result = certify_fit(
        &fit(true, false, 1.0, 0.5, false, None),
        &CertificationConfig::default(),
    );
    assert_eq!(result.status, CertificationStatus::Uncertified);
    assert!(result
        .reasons
        .iter()
        .any(|reason| reason.contains("relative RMSE")));
}
