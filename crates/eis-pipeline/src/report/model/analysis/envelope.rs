//! Prediction envelope across the competitive models.

use anyhow::{ensure, Result};
use serde::{Deserialize, Serialize};

/// One predicted impedance point of one model.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct PredictionSample {
    pub frequency_hz: f64,
    pub real_ohm: f64,
    pub imag_ohm: f64,
}

/// Predictions of one model on the shared frequency grid.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct PredictionSeries {
    pub model: String,
    pub points: Vec<PredictionSample>,
}

/// Envelope of the model predictions at one frequency.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct PredictionPoint {
    pub frequency_hz: f64,
    pub real_min: f64,
    pub real_median: f64,
    pub real_max: f64,
    pub imag_min: f64,
    pub imag_median: f64,
    pub imag_max: f64,
    /// `real_max - real_min`.
    pub real_spread: f64,
    /// `imag_max - imag_min`.
    pub imag_spread: f64,
    /// Spread divided by `max(|median|, 1e-12)`.
    pub real_relative_spread: f64,
    /// Spread divided by `max(|median|, 1e-12)`.
    pub imag_relative_spread: f64,
}

/// Pointwise envelope of several model predictions on one frequency grid.
///
/// The envelope describes model disagreement; it is not a calibrated
/// confidence interval. Parameter and residual uncertainty are separate
/// evidence blocks.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5PredictionEnvelope {
    pub models: usize,
    pub points: Vec<PredictionPoint>,
}

impl Top5PredictionEnvelope {
    /// Builds the envelope from one prediction series per model.
    ///
    /// # Errors
    ///
    /// Fails when there are no series, a series is empty, the series have
    /// different lengths, the frequency grids differ beyond
    /// `1e-9 * max(|f|, 1)`, or a value is not finite.
    pub fn from_series(series: &[PredictionSeries]) -> Result<Self> {
        let first = series
            .first()
            .ok_or_else(|| anyhow::anyhow!("prediction envelope needs at least one model"))?;
        ensure!(!first.points.is_empty(), "prediction series is empty");
        let length = first.points.len();
        for model in series {
            ensure!(
                model.points.len() == length,
                "prediction series '{}' has {} points, expected {length}",
                model.model,
                model.points.len()
            );
        }
        let mut points = Vec::with_capacity(length);
        for index in 0..length {
            let frequency = first.points[index].frequency_hz;
            ensure!(
                frequency.is_finite() && frequency > 0.0,
                "frequency must be finite and positive"
            );
            let mut real = Vec::with_capacity(series.len());
            let mut imag = Vec::with_capacity(series.len());
            for model in series {
                let point = &model.points[index];
                ensure!(
                    close_frequency(frequency, point.frequency_hz),
                    "prediction series '{}' has a different frequency grid at index {index}",
                    model.model
                );
                ensure!(
                    point.real_ohm.is_finite() && point.imag_ohm.is_finite(),
                    "prediction series '{}' has a non-finite value at index {index}",
                    model.model
                );
                real.push(point.real_ohm);
                imag.push(point.imag_ohm);
            }
            let real_min = real.iter().copied().fold(f64::INFINITY, f64::min);
            let real_max = real.iter().copied().fold(f64::NEG_INFINITY, f64::max);
            let imag_min = imag.iter().copied().fold(f64::INFINITY, f64::min);
            let imag_max = imag.iter().copied().fold(f64::NEG_INFINITY, f64::max);
            let real_median = median(&mut real);
            let imag_median = median(&mut imag);
            let real_spread = real_max - real_min;
            let imag_spread = imag_max - imag_min;
            points.push(PredictionPoint {
                frequency_hz: frequency,
                real_min,
                real_median,
                real_max,
                imag_min,
                imag_median,
                imag_max,
                real_spread,
                imag_spread,
                real_relative_spread: real_spread / real_median.abs().max(1e-12),
                imag_relative_spread: imag_spread / imag_median.abs().max(1e-12),
            });
        }
        Ok(Self {
            models: series.len(),
            points,
        })
    }

    /// Maximum relative spread across all points and both components.
    pub fn max_relative_spread(&self) -> Option<f64> {
        self.points
            .iter()
            .flat_map(|point| [point.real_relative_spread, point.imag_relative_spread])
            .reduce(f64::max)
    }

    /// Whether every point lies within `tolerance` relative spread.
    ///
    /// This is a descriptive disagreement flag, not a calibrated equivalence
    /// test: the tolerance is supplied by the caller and no confidence level
    /// is attached.
    pub fn equivalent_within(&self, tolerance: f64) -> bool {
        tolerance.is_finite()
            && tolerance >= 0.0
            && self
                .max_relative_spread()
                .is_some_and(|spread| spread <= tolerance)
    }
}

fn close_frequency(left: f64, right: f64) -> bool {
    (left - right).abs() <= 1e-9 * left.abs().max(right.abs()).max(1.0)
}

fn median(values: &mut [f64]) -> f64 {
    values.sort_by(|left, right| left.total_cmp(right));
    let middle = values.len() / 2;
    if values.len().is_multiple_of(2) && values.len() >= 2 {
        (values[middle - 1] + values[middle]) / 2.0
    } else {
        values[middle]
    }
}
