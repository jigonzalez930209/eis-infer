//! Uncertainty analysis: bootstrap, profile likelihood, sensitivity to
//! weighting/truncation and stability across initializations.

use crate::fitting::{FitResult, RobustLoss};
use crate::weighting::Weighting;
use eis_core::{Circuit, Spectrum};
use serde::{Deserialize, Serialize};

/// Serde default for [`UncertaintyConfig::weighting`], so JSON written before
/// the field existed keeps loading.
fn default_weighting() -> Weighting {
    Weighting::Modulus
}

/// Serde default for [`UncertaintyConfig::robust`], so JSON written before the
/// field existed keeps loading.
fn default_robust() -> RobustLoss {
    RobustLoss::LeastSquares
}

/// Uncertainty configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct UncertaintyConfig {
    /// Residual-bootstrap samples (0 disables it).
    pub bootstrap_samples: usize,
    /// Profile-likelihood points per parameter (0 disables it).
    pub profile_points: usize,
    /// Run weighting, truncation and robust-loss sensitivity variants.
    pub sensitivities: bool,
    /// Number of independent multistart runs for stability (0 disables it).
    pub stability_seeds: usize,
    pub seed: u64,
    /// Weighting used by every refit in the uncertainty analyses.
    #[serde(default = "default_weighting")]
    pub weighting: Weighting,
    /// Robust loss used by every refit in the uncertainty analyses.
    #[serde(default = "default_robust")]
    pub robust: RobustLoss,
    /// Additive noise floor of the modulus weighting (see
    /// `FitConfig::modulus_floor_ohm`), shared with the nominal fit.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub modulus_floor_ohm: Option<f64>,
}

impl Default for UncertaintyConfig {
    fn default() -> Self {
        Self {
            bootstrap_samples: 50,
            profile_points: 21,
            sensitivities: true,
            stability_seeds: 8,
            seed: 42,
            weighting: Weighting::Modulus,
            modulus_floor_ohm: None,
            robust: RobustLoss::LeastSquares,
        }
    }
}

/// Distribution of one parameter from bootstrap.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ParameterDistribution {
    pub name: String,
    pub nominal: f64,
    pub mean: f64,
    pub std_error: f64,
    /// Percentile interval (2.5 %, 97.5 %); `None` with too few samples.
    pub ci95: Option<(f64, f64)>,
    pub samples: usize,
}

/// Residual-bootstrap report.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BootstrapReport {
    pub requested: usize,
    pub successful: usize,
    pub parameters: Vec<ParameterDistribution>,
    pub warnings: Vec<String>,
}

/// One point of a profile-likelihood curve.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ProfilePoint {
    pub value: f64,
    pub rss: f64,
}

/// Profile likelihood of one parameter.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ProfileReport {
    pub name: String,
    pub nominal: f64,
    pub points: Vec<ProfilePoint>,
    /// RSS threshold used for the 95 % interval.
    pub threshold: f64,
    /// Interval bracketed by points below the threshold (`None` if unbounded).
    pub ci95: Option<(f64, f64)>,
}

/// One sensitivity variant.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SensitivityVariant {
    pub name: String,
    pub parameters: Vec<f64>,
    /// `|p - p_nominal| / p_nominal` per parameter.
    pub relative_change: Vec<f64>,
    pub max_relative_change: f64,
}

/// Sensitivity of the parameters to the analysis choices.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SensitivityReport {
    pub baseline: Vec<f64>,
    pub variants: Vec<SensitivityVariant>,
}

/// Stability across independent initializations.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct StabilityReport {
    pub runs: usize,
    pub converged: usize,
    /// Fraction of runs whose RSS is within 1 % of the best run.
    pub near_best_fraction: f64,
    /// Relative parameter spread among near-best runs.
    pub parameter_spread: Vec<f64>,
}

/// Complete uncertainty report.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct UncertaintyReport {
    pub bootstrap: Option<BootstrapReport>,
    pub profiles: Vec<ProfileReport>,
    pub sensitivity: Option<SensitivityReport>,
    pub stability: Option<StabilityReport>,
    pub warnings: Vec<String>,
}

/// Runs the configured uncertainty analyses on a fitted circuit.
///
/// The refits inherit `config.weighting` and `config.robust`, so the
/// uncertainty objective matches the objective used for the nominal fit.
///
/// # Errors
///
/// Fails when the nominal fit has no parameters, when `ranges` or the nominal
/// parameters do not match `circuit.param_count()`, or when a configuration
/// is inconsistent. Individual sub-analyses degrade gracefully and record
/// warnings.
pub fn analyze_uncertainty(
    spectrum: &Spectrum,
    circuit: &Circuit,
    ranges: &[(f64, f64)],
    nominal: &FitResult,
    config: &UncertaintyConfig,
) -> anyhow::Result<UncertaintyReport> {
    anyhow::ensure!(
        !nominal.parameters.is_empty(),
        "nominal fit has no parameters"
    );
    // Validate lengths before any sub-analysis indexes them.
    anyhow::ensure!(
        ranges.len() == circuit.param_count(),
        "ranges length {} does not match circuit {} parameter count {}",
        ranges.len(),
        circuit.code,
        circuit.param_count()
    );
    anyhow::ensure!(
        nominal.parameters.len() == circuit.param_count(),
        "nominal fit has {} parameters but circuit {} has {}",
        nominal.parameters.len(),
        circuit.code,
        circuit.param_count()
    );
    let mut warnings = Vec::new();
    let bootstrap = if config.bootstrap_samples > 0 {
        let report = bootstrap(spectrum, circuit, ranges, nominal, config)?;
        warnings.extend(report.warnings.iter().cloned());
        Some(report)
    } else {
        None
    };
    let profiles = if config.profile_points > 0 {
        profile_likelihood(spectrum, circuit, ranges, nominal, config)?
    } else {
        Vec::new()
    };
    let sensitivity = if config.sensitivities {
        Some(sensitivity(spectrum, circuit, ranges, nominal, config)?)
    } else {
        None
    };
    let stability = if config.stability_seeds > 0 {
        Some(stability(spectrum, circuit, ranges, nominal, config)?)
    } else {
        None
    };
    Ok(UncertaintyReport {
        bootstrap,
        profiles,
        sensitivity,
        stability,
        warnings,
    })
}

mod methods;
mod topology;

pub use methods::{bootstrap, profile_identifiability, profile_likelihood, sensitivity, stability};
pub use topology::{topology_bootstrap, TopologyBootstrapReport, TopologyCandidate};
