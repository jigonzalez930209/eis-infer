//! Helpers shared by the decision integration tests.

use eis_fit::fitting::{FitResult, ParameterEstimate, ResidualPoint};

/// Minimal synthetic fit with explicit parameters and relative error.
pub fn fit(circuit: &str, values: &[f64], relative_rmse: f64, converged: bool) -> FitResult {
    FitResult {
        circuit: circuit.to_string(),
        parameters: values
            .iter()
            .enumerate()
            .map(|(index, value)| ParameterEstimate {
                name: format!("P{index}"),
                value: *value,
                std_error: Some(0.01),
                ci95: Some((value * 0.98, value * 1.02)),
                identifiable: true,
                at_bound: false,
                correlated_with: Vec::new(),
            })
            .collect(),
        converged,
        stalled: false,
        evaluations: 0,
        iterations: 0,
        rss: 1e-6,
        rmse: 1e-3,
        relative_rmse,
        residuals: (0..20)
            .map(|index| ResidualPoint {
                frequency_hz: (index + 1) as f64,
                residual_re: 0.0,
                residual_im: 0.0,
                relative: relative_rmse,
            })
            .collect(),
        condition_estimate: Some(10.0),
        covariance: None,
        warnings: Vec::new(),
        ranking_floor_relative: 0.0,
        effective_fraction: 1.0,
        nominal_small_sample: false,
        known_variance: false,
        floor_weight: 1.0,
    }
}
