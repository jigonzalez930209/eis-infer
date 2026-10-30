//! Temperature scaling for probability calibration.

use serde::{Deserialize, Serialize};

/// Learned softmax temperature.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct TemperatureCalibration {
    /// Temperature applied to the logits before the softmax (`> 0`).
    pub temperature: f32,
}

/// Softmax of `logits / temperature`.
pub fn softmax_with_temperature(logits: &[f32], temperature: f32) -> Vec<f32> {
    let temperature = temperature.max(1e-3);
    let max = logits.iter().copied().fold(f32::NEG_INFINITY, f32::max);
    let mut out = logits
        .iter()
        .map(|logit| ((logit - max) / temperature).exp())
        .collect::<Vec<_>>();
    let sum = out.iter().sum::<f32>();
    for value in &mut out {
        *value /= sum;
    }
    out
}

/// Fits the temperature that minimizes the negative log-likelihood.
///
/// The search is a deterministic golden-section over `log10 T ∈ [-2, 1]`
/// (temperatures from 0.01 to 10).
pub fn fit_temperature(logits: &[Vec<f32>], labels: &[usize]) -> TemperatureCalibration {
    let objective = |log_temperature: f64| -> f64 {
        let temperature = 10f64.powf(log_temperature) as f32;
        let mut nll = 0.0f64;
        for (row, &label) in logits.iter().zip(labels) {
            let probabilities = softmax_with_temperature(row, temperature);
            let probability = probabilities.get(label).copied().unwrap_or(0.0) as f64;
            nll -= probability.max(1e-12).ln();
        }
        nll / logits.len().max(1) as f64
    };
    let (mut lo, mut hi) = (-2.0f64, 1.0f64);
    let phi = (5f64.sqrt() - 1.0) / 2.0;
    let mut x1 = hi - phi * (hi - lo);
    let mut x2 = lo + phi * (hi - lo);
    let mut f1 = objective(x1);
    let mut f2 = objective(x2);
    for _ in 0..80 {
        if f1 < f2 {
            hi = x2;
            x2 = x1;
            f2 = f1;
            x1 = hi - phi * (hi - lo);
            f1 = objective(x1);
        } else {
            lo = x1;
            x1 = x2;
            f1 = f2;
            x2 = lo + phi * (hi - lo);
            f2 = objective(x2);
        }
    }
    TemperatureCalibration {
        temperature: 10f64.powf(0.5 * (lo + hi)) as f32,
    }
}
