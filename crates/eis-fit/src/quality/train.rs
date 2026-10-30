//! Training-subset sufficiency for predictive (split) runs.
//!
//! the current contract separates two questions that the earlier release answered with a single report:
//!
//! * **measurement quality** — is the ingested spectrum a valid measurement?
//!   ([`super::QualityReport`], always computed on the full spectrum);
//! * **train sufficiency** — is the training subset left by a frequency split
//!   large and wide enough to fit a circuit?
//!
//! The split removes points on purpose, so it can leave a training subset that
//! is too sparse, too narrow or simply too small. That is a property of the
//! experiment, not a defect of the measurement, and it must never be reported
//! as `DataInvalid`.

use eis_core::split::FrequencySplitPlan;
use eis_core::Spectrum;
use serde::{Deserialize, Serialize};

/// Coarse state of the training subset.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum TrainSufficiencyState {
    /// The subset supports fitting without caveats.
    Sufficient,
    /// The subset supports fitting with warnings (density or band).
    Marginal,
    /// The subset cannot support a reliable fit.
    Insufficient,
}

impl TrainSufficiencyState {
    /// Stable string used in reports and reason codes.
    pub fn as_str(self) -> &'static str {
        match self {
            Self::Sufficient => "sufficient",
            Self::Marginal => "marginal",
            Self::Insufficient => "insufficient",
        }
    }
}

/// Thresholds of the training-subset check.
///
/// The defaults are the the current contract frozen values: they mirror the measurement
/// thresholds of [`super::QualityConfig`] but apply to the train indices only.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TrainSufficiencyConfig {
    /// Minimum number of training points.
    pub min_points: usize,
    /// Minimum training density, in points per decade.
    pub min_points_per_decade: f64,
    /// Density below which the subset is only marginal, in points per decade.
    pub marginal_points_per_decade: f64,
    /// Minimum training frequency span, in decades.
    pub min_decades: f64,
    /// Span below which the subset is only marginal, in decades.
    pub marginal_decades: f64,
    /// Minimum fraction of the ingested points kept for training.
    pub min_train_fraction: f64,
    /// Minimum training points per fitted parameter.
    pub min_points_per_parameter: f64,
}

impl Default for TrainSufficiencyConfig {
    fn default() -> Self {
        Self {
            min_points: 10,
            min_points_per_decade: 3.0,
            marginal_points_per_decade: 5.0,
            min_decades: 1.0,
            marginal_decades: 2.0,
            min_train_fraction: 0.5,
            min_points_per_parameter: 4.0,
        }
    }
}

/// Result of the training-subset check.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TrainSufficiencyReport {
    pub state: TrainSufficiencyState,
    /// Number of training points.
    pub point_count: usize,
    /// Training frequency span, in decades.
    pub frequency_decades: f64,
    /// Training density, in points per decade.
    pub points_per_decade: f64,
    /// Lowest training frequency, in Hz.
    pub frequency_min_hz: f64,
    /// Highest training frequency, in Hz.
    pub frequency_max_hz: f64,
    /// Fraction of the ingested points kept for training.
    pub train_fraction: f64,
    /// Train and test index sets do not overlap and cover the spectrum.
    pub disjoint: bool,
    /// Stable reason codes; empty only for `Sufficient`.
    pub reason_codes: Vec<String>,
    /// Human-readable warnings, aligned with the reason codes.
    pub warnings: Vec<String>,
}

impl TrainSufficiencyReport {
    /// Whether the subset can support fitting.
    pub fn is_usable(&self) -> bool {
        self.state != TrainSufficiencyState::Insufficient
    }
}

/// Assesses the training subset left by `plan` on `spectrum`.
///
/// `spectrum` is the full ingested spectrum: the training points are selected
/// with `plan.train_indices`, so the caller cannot pass an already-decimated
/// series and lose the split provenance. Frequencies are in Hz and the
/// densities are points per decade.
///
/// The check is structural: it does not know the selected topology, so the
/// parameter-ratio clause (`train_parameter_ratio_insufficient`) is applied
/// later, once the model is known.
pub fn assess_train_sufficiency(
    spectrum: &Spectrum,
    plan: &FrequencySplitPlan,
    config: &TrainSufficiencyConfig,
) -> TrainSufficiencyReport {
    let points = plan
        .train_indices
        .iter()
        .filter_map(|index| spectrum.points.get(*index))
        .collect::<Vec<_>>();
    let point_count = points.len();
    let (frequency_min_hz, frequency_max_hz) = points
        .iter()
        .fold((f64::INFINITY, 0.0f64), |(min, max), point| {
            (min.min(point.frequency_hz), max.max(point.frequency_hz))
        });
    let frequency_decades = if point_count > 0 && frequency_min_hz > 0.0 {
        (frequency_max_hz / frequency_min_hz).log10()
    } else {
        0.0
    };
    let points_per_decade = if frequency_decades > 0.0 {
        point_count as f64 / frequency_decades
    } else {
        0.0
    };
    let train_fraction = if spectrum.points.is_empty() {
        0.0
    } else {
        point_count as f64 / spectrum.points.len() as f64
    };
    let disjoint = plan.is_disjoint()
        && plan.train_indices.len() + plan.test_indices.len() == spectrum.points.len();

    let mut reason_codes = Vec::new();
    let mut warnings = Vec::new();

    if !disjoint {
        reason_codes.push("split_not_disjoint".to_string());
        warnings.push("train and test indices do not partition the spectrum".to_string());
    }
    if point_count < config.min_points {
        reason_codes.push("train_too_few_points".to_string());
        warnings.push(format!(
            "the training subset has {point_count} points (minimum {})",
            config.min_points
        ));
    }
    if frequency_decades < config.min_decades {
        reason_codes.push("train_frequency_span_insufficient".to_string());
        warnings.push(format!(
            "the training subset spans {frequency_decades:.2} decades (minimum {:.1})",
            config.min_decades
        ));
    }
    if points_per_decade < config.min_points_per_decade {
        reason_codes.push("train_density_insufficient".to_string());
        warnings.push(format!(
            "the training subset has {points_per_decade:.1} points per decade (minimum {:.1})",
            config.min_points_per_decade
        ));
    }
    if train_fraction < config.min_train_fraction {
        reason_codes.push("train_fraction_insufficient".to_string());
        warnings.push(format!(
            "the split keeps {:.0} % of the points for training (minimum {:.0} %)",
            100.0 * train_fraction,
            100.0 * config.min_train_fraction
        ));
    }

    // Hard failures that make the subset unusable; everything else is
    // marginal and only downgrades the state to `Marginal`.
    let hard = !disjoint
        || point_count < config.min_points
        || frequency_decades < config.min_decades
        || points_per_decade < config.min_points_per_decade
        || train_fraction < config.min_train_fraction;
    let soft = frequency_decades < config.marginal_decades
        || points_per_decade < config.marginal_points_per_decade;
    let state = if hard {
        TrainSufficiencyState::Insufficient
    } else if soft {
        if frequency_decades < config.marginal_decades {
            warnings.push(format!(
                "the training subset spans only {frequency_decades:.2} decades"
            ));
        }
        if points_per_decade < config.marginal_points_per_decade {
            warnings.push(format!(
                "the training subset has only {points_per_decade:.1} points per decade"
            ));
        }
        TrainSufficiencyState::Marginal
    } else {
        TrainSufficiencyState::Sufficient
    };

    TrainSufficiencyReport {
        state,
        point_count,
        frequency_decades,
        points_per_decade,
        frequency_min_hz: if point_count > 0 {
            frequency_min_hz
        } else {
            0.0
        },
        frequency_max_hz,
        train_fraction,
        disjoint,
        reason_codes,
        warnings,
    }
}

/// Applies the parameter-ratio clause once the selected topology is known.
///
/// A fit with `parameter_count` parameters needs at least
/// `config.min_points_per_parameter` training points per parameter. The clause
/// is a **warning**, not an abstention: below the ratio the subset is downgraded
/// to [`TrainSufficiencyState::Marginal`] and the reason code is recorded, but
/// the fit and the selection continue. Parameter reliability is handled by the
/// identifiability layer, not by the coverage gate.
///
/// The clause only downgrades: it never upgrades a report and never turns a
/// marginal or insufficient subset into something else.
pub fn apply_parameter_ratio(
    report: &mut TrainSufficiencyReport,
    parameter_count: usize,
    config: &TrainSufficiencyConfig,
) {
    if parameter_count == 0 || report.state == TrainSufficiencyState::Insufficient {
        return;
    }
    let required = (config.min_points_per_parameter * parameter_count as f64).ceil() as usize;
    if report.point_count < required {
        report.state = TrainSufficiencyState::Marginal;
        report
            .reason_codes
            .push("train_parameter_ratio_insufficient".to_string());
        report.warnings.push(format!(
            "the training subset has {} points for {parameter_count} parameters (guideline {required}); the fit is reported as marginal",
            report.point_count
        ));
    }
}
