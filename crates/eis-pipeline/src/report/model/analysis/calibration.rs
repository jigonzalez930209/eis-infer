//! Split-conformal calibration and interval metrics.
//!
//! The calibration is a pure numerical layer: it takes absolute residuals of a
//! calibration split and returns a finite-sample quantile. It never refits,
//! never reads the confirmation split and never claims coverage on data that
//! was used to choose the threshold.

use anyhow::{ensure, Result};
use serde::{Deserialize, Serialize};

/// One two-sided prediction interval.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct PredictionInterval {
    pub lower: f64,
    pub upper: f64,
}

impl PredictionInterval {
    /// Width `upper - lower`.
    pub fn width(&self) -> f64 {
        self.upper - self.lower
    }

    /// Whether `value` lies inside the closed interval.
    pub fn contains(&self, value: f64) -> bool {
        self.lower <= value && value <= self.upper
    }
}

/// Split-conformal calibration of a two-sided interval.
///
/// `quantile` is the `ceil((n + 1)(1 - alpha))`-th smallest absolute residual
/// (1-based), the standard split-conformal choice. `calibrated` stays false:
/// no operating point has been frozen against a confirmation campaign.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ConformalCalibration {
    /// Miscoverage level; the nominal coverage is `1 - alpha`.
    pub alpha: f64,
    /// Absolute residuals of the calibration split.
    pub sample_size: usize,
    /// Absolute-residual quantile used as the half-width.
    pub quantile: f64,
    /// Always false until a frozen operating point is registered.
    pub calibrated: bool,
    pub note: String,
}

impl ConformalCalibration {
    /// Computes the split-conformal quantile from calibration residuals.
    ///
    /// # Errors
    ///
    /// Fails when `alpha` is not in `(0, 1)`, when the residuals are empty,
    /// contain a non-finite value, or when the sample is too small to reach
    /// the requested coverage without an infinite interval.
    pub fn from_residuals(residuals: &[f64], alpha: f64) -> Result<Self> {
        ensure!(
            alpha.is_finite() && alpha > 0.0 && alpha < 1.0,
            "alpha must be in (0, 1)"
        );
        ensure!(!residuals.is_empty(), "calibration needs residuals");
        let mut absolute = residuals
            .iter()
            .map(|value| value.abs())
            .collect::<Vec<_>>();
        ensure!(
            absolute.iter().all(|value| value.is_finite()),
            "calibration residuals must be finite"
        );
        absolute.sort_by(f64::total_cmp);
        let rank = ((absolute.len() + 1) as f64 * (1.0 - alpha)).ceil() as usize;
        ensure!(
            rank <= absolute.len(),
            "not enough calibration samples for alpha = {alpha}: {} residuals need a larger alpha",
            absolute.len()
        );
        Ok(Self {
            alpha,
            sample_size: absolute.len(),
            quantile: absolute[rank - 1],
            calibrated: false,
            note: "Split-conformal quantile; the operating point is not frozen and no confirmation coverage is claimed.".to_string(),
        })
    }

    /// Nominal coverage `1 - alpha`.
    pub fn nominal_coverage(&self) -> f64 {
        1.0 - self.alpha
    }

    /// Two-sided interval around a point prediction.
    pub fn interval(&self, prediction: f64) -> PredictionInterval {
        PredictionInterval {
            lower: prediction - self.quantile,
            upper: prediction + self.quantile,
        }
    }
}

/// Empirical quality of a set of intervals against observed values.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct IntervalMetrics {
    pub nominal_coverage: f64,
    pub samples: usize,
    /// Fraction of observations inside the interval.
    pub observed_coverage: f64,
    pub mean_width: f64,
    /// Mean interval score (Gneiting–Raftery) for the two-sided interval.
    pub interval_score: f64,
    /// `|observed_coverage - nominal_coverage|`.
    pub calibration_error: f64,
}

impl IntervalMetrics {
    /// Evaluates intervals against observations.
    ///
    /// The interval score is `width + (2/alpha)(lower - y)` below the lower
    /// bound and `width + (2/alpha)(y - upper)` above the upper bound, with
    /// `alpha = 1 - nominal_coverage`.
    ///
    /// # Errors
    ///
    /// Fails when the inputs are empty, have different lengths, contain a
    /// non-finite value, when an interval is reversed, or when the nominal
    /// coverage is not in `(0, 1)`.
    pub fn from_intervals(
        intervals: &[PredictionInterval],
        observed: &[f64],
        nominal_coverage: f64,
    ) -> Result<Self> {
        ensure!(
            nominal_coverage.is_finite() && nominal_coverage > 0.0 && nominal_coverage < 1.0,
            "nominal coverage must be in (0, 1)"
        );
        ensure!(!intervals.is_empty(), "interval metrics need intervals");
        ensure!(
            intervals.len() == observed.len(),
            "intervals and observations have different lengths"
        );
        let alpha = 1.0 - nominal_coverage;
        let mut covered = 0usize;
        let mut width_sum = 0.0;
        let mut score_sum = 0.0;
        for (interval, value) in intervals.iter().zip(observed) {
            ensure!(
                interval.lower.is_finite() && interval.upper.is_finite() && value.is_finite(),
                "interval metrics need finite values"
            );
            ensure!(
                interval.lower <= interval.upper,
                "interval bounds are reversed"
            );
            let width = interval.width();
            let mut score = width;
            if *value < interval.lower {
                score += 2.0 / alpha * (interval.lower - value);
            } else if *value > interval.upper {
                score += 2.0 / alpha * (value - interval.upper);
            }
            if interval.contains(*value) {
                covered += 1;
            }
            width_sum += width;
            score_sum += score;
        }
        let samples = intervals.len();
        let observed_coverage = covered as f64 / samples as f64;
        Ok(Self {
            nominal_coverage,
            samples,
            observed_coverage,
            mean_width: width_sum / samples as f64,
            interval_score: score_sum / samples as f64,
            calibration_error: (observed_coverage - nominal_coverage).abs(),
        })
    }
}
