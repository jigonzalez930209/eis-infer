//! Pointwise prediction metrics on a held-out frequency grid.

use super::PredictionSample;
use anyhow::{ensure, Result};
use serde::{Deserialize, Serialize};

/// Prediction error summary of one model.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct PredictionMetrics {
    pub points: usize,
    /// `sqrt(mean(|Z_pred - Z_obs|^2 / |Z_obs|^2))`.
    pub relative_rmse: f64,
    /// RMSE of the real component, in ohms.
    pub real_rmse: f64,
    /// RMSE of the imaginary component, in ohms.
    pub imag_rmse: f64,
    /// `sqrt(mean((|Z_pred| - |Z_obs|)^2 / |Z_obs|^2))`.
    pub magnitude_relative_rmse: f64,
    /// RMSE of the phase difference, in radians.
    pub phase_rmse: f64,
    pub median_relative: f64,
    pub max_relative: f64,
    pub p90_relative: f64,
    pub p95_relative: f64,
    /// Relative RMSE in the low-frequency third; `None` with fewer than 3 points.
    pub low_relative_rmse: Option<f64>,
    pub mid_relative_rmse: Option<f64>,
    pub high_relative_rmse: Option<f64>,
}

impl PredictionMetrics {
    /// Computes the metrics from observed and predicted samples.
    ///
    /// # Errors
    ///
    /// Fails when the samples are empty, have different lengths or frequency
    /// grids, or contain non-finite values.
    pub fn from_samples(
        observed: &[PredictionSample],
        predicted: &[PredictionSample],
    ) -> Result<Self> {
        ensure!(!observed.is_empty(), "prediction metrics need observations");
        ensure!(
            observed.len() == predicted.len(),
            "observed and predicted lengths differ"
        );
        for (left, right) in observed.iter().zip(predicted) {
            ensure!(
                left.frequency_hz.is_finite()
                    && left.real_ohm.is_finite()
                    && left.imag_ohm.is_finite()
                    && right.frequency_hz.is_finite()
                    && right.real_ohm.is_finite()
                    && right.imag_ohm.is_finite(),
                "prediction metric input is not finite"
            );
            ensure!(
                (left.frequency_hz - right.frequency_hz).abs()
                    <= 1e-9 * left.frequency_hz.abs().max(1.0),
                "frequency grids differ"
            );
        }
        let count = observed.len() as f64;
        let mut squared_relative = Vec::with_capacity(observed.len());
        let mut squared_real = 0.0;
        let mut squared_imag = 0.0;
        let mut squared_magnitude = 0.0;
        let mut squared_phase = 0.0;
        for (left, right) in observed.iter().zip(predicted) {
            let observed_magnitude = left.real_ohm.hypot(left.imag_ohm).max(1e-300);
            let predicted_magnitude = right.real_ohm.hypot(right.imag_ohm);
            let error = (right.real_ohm - left.real_ohm).hypot(right.imag_ohm - left.imag_ohm);
            let relative = error / observed_magnitude;
            squared_relative.push(relative * relative);
            squared_real += (right.real_ohm - left.real_ohm).powi(2);
            squared_imag += (right.imag_ohm - left.imag_ohm).powi(2);
            squared_magnitude +=
                ((predicted_magnitude - observed_magnitude) / observed_magnitude).powi(2);
            let phase = (right.imag_ohm.atan2(right.real_ohm) - left.imag_ohm.atan2(left.real_ohm))
                .rem_euclid(std::f64::consts::TAU);
            let phase = if phase > std::f64::consts::PI {
                phase - std::f64::consts::TAU
            } else {
                phase
            };
            squared_phase += phase.powi(2);
        }
        let mut relative = squared_relative
            .iter()
            .map(|value| value.sqrt())
            .collect::<Vec<_>>();
        relative.sort_by(f64::total_cmp);
        let bands = bands(observed, predicted);
        Ok(Self {
            points: observed.len(),
            relative_rmse: (squared_relative.iter().sum::<f64>() / count).sqrt(),
            real_rmse: (squared_real / count).sqrt(),
            imag_rmse: (squared_imag / count).sqrt(),
            magnitude_relative_rmse: (squared_magnitude / count).sqrt(),
            phase_rmse: (squared_phase / count).sqrt(),
            median_relative: quantile(&relative, 0.5),
            max_relative: relative.last().copied().unwrap_or(0.0),
            p90_relative: quantile(&relative, 0.90),
            p95_relative: quantile(&relative, 0.95),
            low_relative_rmse: bands.0,
            mid_relative_rmse: bands.1,
            high_relative_rmse: bands.2,
        })
    }
}

fn quantile(sorted: &[f64], probability: f64) -> f64 {
    if sorted.is_empty() {
        return 0.0;
    }
    let position = probability * (sorted.len() - 1) as f64;
    let lower = position.floor() as usize;
    let upper = position.ceil() as usize;
    let weight = position - lower as f64;
    sorted[lower] * (1.0 - weight) + sorted[upper.min(sorted.len() - 1)] * weight
}

fn bands(
    observed: &[PredictionSample],
    predicted: &[PredictionSample],
) -> (Option<f64>, Option<f64>, Option<f64>) {
    if observed.len() < 3 {
        return (None, None, None);
    }
    let mut order = (0..observed.len()).collect::<Vec<_>>();
    order.sort_by(|left, right| {
        observed[*left]
            .frequency_hz
            .total_cmp(&observed[*right].frequency_hz)
    });
    let third = observed.len() / 3;
    let band = |slice: &[usize]| -> Option<f64> {
        if slice.is_empty() {
            return None;
        }
        let mut sum = 0.0;
        for index in slice {
            let left = &observed[*index];
            let right = &predicted[*index];
            let magnitude = left.real_ohm.hypot(left.imag_ohm).max(1e-300);
            let error = (right.real_ohm - left.real_ohm).hypot(right.imag_ohm - left.imag_ohm);
            sum += (error / magnitude).powi(2);
        }
        Some((sum / slice.len() as f64).sqrt())
    };
    (
        band(&order[..third]),
        band(&order[third..2 * third]),
        band(&order[2 * third..]),
    )
}
