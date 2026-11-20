//! The result of one circuit fit: estimates, residuals and fit statistics.

use super::*;

/// Estimate of one circuit parameter.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ParameterEstimate {
    pub name: String,
    pub value: f64,
    /// Standard error from the local covariance, when computable.
    pub std_error: Option<f64>,
    /// 95 % confidence interval from the local covariance, when computable.
    pub ci95: Option<(f64, f64)>,
    /// Relative standard error below the threshold and away from the bounds.
    pub identifiable: bool,
    /// Value within 0.1 % of a bound.
    pub at_bound: bool,
    /// Names of parameters with absolute correlation above the threshold.
    pub correlated_with: Vec<String>,
}

/// Residuals of one measured point.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ResidualPoint {
    pub frequency_hz: f64,
    pub residual_re: f64,
    pub residual_im: f64,
    /// `|Z - Ẑ| / |Z|`.
    pub relative: f64,
}

/// Result of fitting one circuit candidate.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitResult {
    pub circuit: String,
    pub parameters: Vec<ParameterEstimate>,
    pub converged: bool,
    /// The optimizer reached a **stationary point it could not certify**:
    /// no step improved the cost at any damping level.
    ///
    /// It is not an incomplete fit — the objective could not be reduced
    /// further from there — but it is also not a certified convergence, so
    /// the distinction is reported.
    #[serde(default)]
    pub stalled: bool,
    /// Objective evaluations consumed by the whole multistart (the
    /// screening phase and the refinement phase share the budget).
    pub evaluations: usize,
    /// Levenberg-Marquardt iterations of the refinement phase's best
    /// multistart.
    pub iterations: usize,
    /// Weighted residual sum of squares over the `2n` scalar residuals.
    pub rss: f64,
    /// `sqrt(rss / 2n)`.
    pub rmse: f64,
    /// RMS of the relative complex residuals.
    pub relative_rmse: f64,
    pub residuals: Vec<ResidualPoint>,
    /// Approximate condition number of `JᵀJ` at the optimum.
    pub condition_estimate: Option<f64>,
    /// Parameter covariance in natural units at the optimum: entry `[i][j]` is
    /// `Cov(θ_i, θ_j)` in the units of the DSL parameters.
    ///
    /// The matrix is `k × k`, symmetric, and has a zero row and column for
    /// every fixed parameter. It is the covariance behind each
    /// [`ParameterEstimate::std_error`] and the only input the uncertainty
    /// propagation needs. `None` when the normal matrix was singular or there
    /// were not enough residual degrees of freedom.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub covariance: Option<Vec<Vec<f64>>>,
    pub warnings: Vec<String>,
    /// [`FitConfig::ranking_floor_relative`] of the fit.
    #[serde(default)]
    pub ranking_floor_relative: f64,
    /// [`FitConfig::effective_fraction`] of the fit.
    #[serde(
        default = "config::unit_fraction",
        skip_serializing_if = "config::is_unit"
    )]
    pub effective_fraction: f64,
    /// [`FitConfig::nominal_small_sample`] of the fit.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub nominal_small_sample: bool,
    /// [`FitConfig::known_variance`] of the fit.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub known_variance: bool,
    /// Mean of `1 / sigma(f)²` over the points ([`FitConfig::point_sigma`]):
    /// the ranking floor, relative to `|Z|`, in the units of the weighted
    /// residuals. One without a sigma table.
    #[serde(
        default = "config::unit_fraction",
        skip_serializing_if = "config::is_unit"
    )]
    pub floor_weight: f64,
}

impl FitResult {
    /// The RSS the information criteria rank on: the fit's RSS plus the
    /// ranking floor over its `2n` scalar residuals.
    pub fn ranking_rss(&self) -> f64 {
        self.rss
            + 2.0
                * self.residuals.len() as f64
                * self.ranking_floor_relative.powi(2)
                * self.floor_weight
    }

    /// The information criteria the ranking uses: those of the ranking RSS,
    /// counting [`Self::effective_fraction`] of the observations.
    pub fn ranking_statistics(&self) -> crate::stats::ModelStatistics {
        if self.known_variance {
            return crate::stats::statistics_known_variance(
                self.residuals.len(),
                self.parameters.len(),
                self.ranking_rss(),
                self.effective_fraction,
                self.nominal_small_sample,
            );
        }
        crate::stats::statistics_effective(
            self.residuals.len(),
            self.parameters.len(),
            self.ranking_rss(),
            self.effective_fraction,
            self.nominal_small_sample,
        )
    }
}
