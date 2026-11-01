//! Fit certification under the result contract.
//!
//! The the legacy report `converged` flag conflates a numerical stop with scientific
//! acceptability. the result contract keeps the termination taxonomy separate and applies an
//! explicit certification rule on top of the fit result.

use super::FitResult;
use serde::{Deserialize, Serialize};

/// Certification outcome.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum CertificationStatus {
    /// Every criterion passed.
    Certified,
    /// The fit is numerically usable but did not meet a scientific criterion.
    Uncertified,
    /// The objective or a residual is invalid.
    Failed,
    /// The input does not carry enough information to decide.
    Unknown,
}

/// Certification configuration.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct CertificationConfig {
    /// Maximum acceptable relative RMSE.
    pub max_relative_rmse: f64,
    /// Require a finite, exported covariance.
    pub require_covariance: bool,
}

impl Default for CertificationConfig {
    fn default() -> Self {
        Self {
            max_relative_rmse: 0.1,
            require_covariance: false,
        }
    }
}

/// Explicit certification result.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitCertification {
    pub status: CertificationStatus,
    pub reasons: Vec<String>,
    pub finite_objective: bool,
    pub residual_evaluable: bool,
    pub parameters_in_bounds: bool,
    pub no_numerical_failure: bool,
    pub optimizer_terminated: bool,
}

/// Certifies one fit under the result contract rules.
///
/// A certified fit must have a finite objective, finite residuals, parameters
/// inside their ranges, a converged optimizer and a relative RMSE within the
/// configured acceptance threshold. A stalled fit is explicitly uncertified,
/// not failed: it reached a stationary point but the optimizer could not
/// certify it.
pub fn certify_fit(fit: &FitResult, config: &CertificationConfig) -> FitCertification {
    let finite_objective = fit.rss.is_finite()
        && fit.rmse.is_finite()
        && fit.relative_rmse.is_finite()
        && fit.evaluations > 0;
    let residual_evaluable = fit
        .residuals
        .iter()
        .all(|point| point.residual_re.is_finite() && point.residual_im.is_finite());
    let parameters_in_bounds = fit
        .parameters
        .iter()
        .all(|parameter| parameter.value.is_finite() && !parameter.at_bound);
    let no_numerical_failure = finite_objective
        && residual_evaluable
        && fit
            .parameters
            .iter()
            .all(|parameter| parameter.value.is_finite());
    let mut reasons = Vec::new();
    if !finite_objective {
        reasons.push("objective or evaluation count is not finite".to_string());
    }
    if !residual_evaluable {
        reasons.push("a residual is not finite".to_string());
    }
    if !parameters_in_bounds {
        reasons.push("a parameter is at a bound or not finite".to_string());
    }
    if !fit.converged {
        reasons.push(if fit.stalled {
            "optimizer stalled at an uncertified stationary point".to_string()
        } else {
            "optimizer did not converge".to_string()
        });
    }
    if fit.relative_rmse > config.max_relative_rmse {
        reasons.push(format!(
            "relative RMSE {:.3e} exceeds {:.3e}",
            fit.relative_rmse, config.max_relative_rmse
        ));
    }
    if config.require_covariance && fit.covariance.is_none() {
        reasons.push("covariance is missing".to_string());
    }
    let status = if !finite_objective || !residual_evaluable {
        CertificationStatus::Failed
    } else if reasons.is_empty() {
        CertificationStatus::Certified
    } else {
        CertificationStatus::Uncertified
    };
    FitCertification {
        status,
        reasons,
        finite_objective,
        residual_evaluable,
        parameters_in_bounds,
        no_numerical_failure,
        optimizer_terminated: fit.converged || fit.stalled,
    }
}
