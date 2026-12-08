//! Fitting configuration and robust-loss selection.

use crate::rng_policy::SeedPolicy;
use crate::weighting::Weighting;
use eis_core::ParameterOrder;
use serde::{Deserialize, Serialize};

/// Robust loss applied to the weighted residuals.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub enum RobustLoss {
    /// Plain least squares.
    LeastSquares,
    /// Huber loss with threshold `delta` on the weighted residual.
    Huber(f64),
}

/// Strategy used to generate the deterministic multistarts.
///
/// `LogUniform` is the frozen production stream. The quasi-random strategies
/// are research alternatives; they do not change the default or the paper
/// evaluation.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
pub enum StartStrategy {
    /// Independent log-uniform draws from the root stream.
    #[default]
    LogUniform,
    /// Stratified unit-hypercube draws (Latin hypercube).
    LatinHypercube,
    /// Low-discrepancy Halton sequence in log space.
    Halton,
    /// Low-discrepancy Sobol sequence in log space, with a seeded digital
    /// shift. Dimensions above 32 fall back to Halton.
    Sobol,
    /// Deterministic differential evolution, followed by the same screening
    /// and Levenberg-Marquardt refinement as the other strategies.
    DifferentialEvolution,
    /// Basin-hopping style perturb-and-accept proposals around the current
    /// point. Every proposal is screened and refined by the normal
    /// Levenberg-Marquardt phases, so the local descent is the same as in the
    /// production path.
    BasinHopping,
    /// Deterministic diagonal-covariance CMA-ES, followed by the same
    /// screening and Levenberg-Marquardt refinement.
    CmaEs,
}

fn is_log_uniform(strategy: &StartStrategy) -> bool {
    *strategy == StartStrategy::LogUniform
}

/// Fitting configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitConfig {
    /// Number of multistarts, including the explicit initial guesses.
    pub multistarts: usize,
    /// Seed for the log-uniform multistart sampling.
    pub seed: u64,
    /// Stable spectrum identifier used by the per-start seed derivation.
    #[serde(default)]
    pub spectrum_id: String,
    /// Stable candidate identifier used by the per-start seed derivation.
    #[serde(default)]
    pub candidate_id: String,
    /// Root-stream (frozen behaviour) or per-start derived streams.
    #[serde(default)]
    pub seed_policy: SeedPolicy,
    /// Global evaluation budget shared by all multistarts.
    pub max_evaluations: usize,
    /// Maximum Levenberg-Marquardt iterations per multistart.
    pub max_iterations: usize,
    /// Iterations of the **screening phase**: every multistart is refined
    /// this far, cheaply, before the basins are ranked.
    #[serde(default = "default_screening_iterations")]
    pub screening_iterations: usize,
    /// Number of starts the **refinement phase** deepens.
    #[serde(default = "default_refine_starts")]
    pub refine_starts: usize,
    /// Multistart generation strategy. The default is omitted from the
    /// serialized config so the frozen config hash is preserved.
    #[serde(default, skip_serializing_if = "is_log_uniform")]
    pub start_strategy: StartStrategy,
    /// Residual weighting.
    pub weighting: Weighting,
    /// Additive noise floor (ohm) for `Weighting::Modulus`: each point weighs
    /// `1 / sqrt(|Z|^2 + floor^2)`, the error model
    /// `sigma^2 = a^2 |Z|^2 + b^2` with `floor = b / a`. `None` (or zero)
    /// keeps the purely proportional model, the default; the Lin-KK report
    /// carries an estimate of the floor.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub modulus_floor_ohm: Option<f64>,
    /// Relative residual below which the information criteria stop telling
    /// fits apart: every criterion uses `rss + 2n * floor^2`. Zero, the
    /// default, keeps the plain RSS. It is set on a spectrum without
    /// measurement noise, where the RSS of an exact fit reflects how far the
    /// optimiser converged, not an error model.
    #[serde(default, skip_serializing_if = "is_zero")]
    pub ranking_floor_relative: f64,
    /// Share of the scalar residuals the information criteria count as
    /// independent observations (`n_eff / n`, in `(0, 1]`). One, the default,
    /// is the classical criterion. It is set from the serial correlation of
    /// the Lin-KK residuals (`KkReport::effective_sample_fraction`): with
    /// correlated errors `n` independent-error observations overstate the
    /// evidence, and the criteria reward parameters that fit the noise.
    #[serde(default = "unit_fraction", skip_serializing_if = "is_unit")]
    pub effective_fraction: f64,
    /// Small-sample correction of AICc on the nominal `n` instead of
    /// `n_eff`: the QAICc of Burnham and Anderson, which scales only the
    /// likelihood term by `n_eff / n`. With the correction on `n_eff`, a
    /// short spectrum with a low fraction gives an infinite AICc to every
    /// model with `k ≥ n_eff − 1`, and the ranking discards them.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub nominal_small_sample: bool,
    /// Scale the profile-likelihood identifiability threshold by the
    /// overdispersion factor of the ranking, `ĉ = 1 / effective_fraction`
    /// (`uncertainty::profile_identifiability`). Off by default: the
    /// threshold is then `RSS + 3.84 · RSS / (2N − k)`.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub profile_overdispersion: bool,
    /// Relative standard deviation of each scalar residual component as a
    /// function of frequency, an ascending `(frequency_hz, sigma)` table
    /// (`eis_fit::kk::ErrorProfile`). Empty, the default, keeps the
    /// proportional model with one unknown scale. With a table, each point
    /// of `Weighting::Modulus` weighs `1 / (sigma(f) |Z|)`.
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub point_sigma: Vec<(f64, f64)>,
    /// The weights are the inverse standard deviations of the errors, not a
    /// shape with an unknown scale: the information criteria use the
    /// chi-square (`AIC = chi2 + 2k`) instead of `n ln(RSS / n)`.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub known_variance: bool,
    /// Robust loss.
    pub robust: RobustLoss,
    /// Extra initial guesses in depth-first [`ParameterOrder`].
    pub initial_guesses: Vec<ParameterOrder<f64>>,
    /// Optional fixed values per parameter (`None` = free).
    #[serde(default)]
    pub fixed: ParameterOrder<Option<f64>>,
    /// Relative step tolerance for convergence.
    pub tolerance: f64,
    /// Relative cost improvement below which an accepted step counts as
    /// convergence.
    #[serde(default = "default_cost_tolerance")]
    pub cost_tolerance: f64,
    /// Maximum relative standard error for a parameter to be identifiable.
    pub identifiability_ratio: f64,
    /// Absolute correlation above which two parameters are reported as correlated.
    pub correlation_threshold: f64,
}

fn default_cost_tolerance() -> f64 {
    1e-12
}

fn default_screening_iterations() -> usize {
    32
}

fn default_refine_starts() -> usize {
    16
}

impl Default for FitConfig {
    fn default() -> Self {
        Self {
            multistarts: 32,
            seed: 42,
            spectrum_id: String::new(),
            candidate_id: String::new(),
            seed_policy: SeedPolicy::RootStream,
            max_evaluations: 50_000,
            max_iterations: 100,
            screening_iterations: default_screening_iterations(),
            refine_starts: default_refine_starts(),
            weighting: Weighting::Modulus,
            modulus_floor_ohm: None,
            ranking_floor_relative: 0.0,
            effective_fraction: 1.0,
            nominal_small_sample: false,
            profile_overdispersion: false,
            point_sigma: Vec::new(),
            known_variance: false,
            robust: RobustLoss::LeastSquares,
            initial_guesses: Vec::new(),
            start_strategy: StartStrategy::LogUniform,
            fixed: ParameterOrder::empty(),
            tolerance: 1e-8,
            cost_tolerance: default_cost_tolerance(),
            identifiability_ratio: 0.5,
            correlation_threshold: 0.95,
        }
    }
}

pub(crate) fn unit_fraction() -> f64 {
    1.0
}

pub(crate) fn is_unit(value: &f64) -> bool {
    *value == 1.0
}

fn is_zero(value: &f64) -> bool {
    *value == 0.0
}
