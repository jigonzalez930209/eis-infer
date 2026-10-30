//! Out-of-distribution scoring in the standardized feature space.

use serde::{Deserialize, Serialize};

/// Reference distance distribution of the training set.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct OodConfig {
    /// Mean squared standardized distance on the training features.
    pub mean_distance: f32,
    /// Standard deviation of that distance on the training features.
    pub std_distance: f32,
    /// Score above which the sample is `borderline`.
    pub borderline_z: f32,
    /// Score above which the sample is `out_of_distribution`.
    pub out_z: f32,
}

/// Fits the reference distance distribution from standardized features.
pub fn fit_ood(standardized_features: &[Vec<f32>]) -> OodConfig {
    let distances = standardized_features
        .iter()
        .map(|row| squared_distance(row))
        .collect::<Vec<_>>();
    let count = distances.len().max(1) as f32;
    let mean_distance = distances.iter().sum::<f32>() / count;
    let variance = distances
        .iter()
        .map(|distance| (distance - mean_distance).powi(2))
        .sum::<f32>()
        / count;
    OodConfig {
        mean_distance,
        std_distance: variance.sqrt().max(1e-6),
        borderline_z: 3.0,
        out_z: 6.0,
    }
}

/// Standardized squared distance of a sample to the training centroid.
pub fn squared_distance(standardized: &[f32]) -> f32 {
    if standardized.is_empty() {
        return 0.0;
    }
    standardized.iter().map(|value| value * value).sum::<f32>() / standardized.len() as f32
}

/// Z-score of the distance against the training distribution.
pub fn ood_score(config: &OodConfig, standardized: &[f32]) -> f32 {
    (squared_distance(standardized) - config.mean_distance) / config.std_distance.max(1e-6)
}

/// State label for a score.
pub fn ood_state(config: &OodConfig, score: f32) -> String {
    if score <= config.borderline_z {
        "in_distribution"
    } else if score <= config.out_z {
        "borderline"
    } else {
        "out_of_distribution"
    }
    .to_string()
}
