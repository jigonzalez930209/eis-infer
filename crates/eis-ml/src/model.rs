//! MLP model artifact (format v2) and CPU inference.

use crate::calibration::{softmax_with_temperature, TemperatureCalibration};
use crate::dataset::Dataset;
use crate::features::{self, dimension, features};
use crate::metrics::{entropy, evaluate, EvaluationReport};
use crate::ood::{ood_score, ood_state, OodConfig};
use crate::taxonomy::Taxonomy;
use eis_core::Spectrum;
use rand::Rng;
use rand_chacha::ChaCha8Rng;
use serde::{Deserialize, Serialize};
use std::{fs::File, path::Path};

#[cfg(test)]
mod tests;

/// Dense layer with row-major weights.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Dense {
    /// Input dimension.
    pub ni: usize,
    /// Output dimension.
    pub no: usize,
    /// Row-major weights of shape `[no, ni]`.
    pub w: Vec<f32>,
    /// Biases of length `no`.
    pub b: Vec<f32>,
}

impl Dense {
    pub(crate) fn new(ni: usize, no: usize, rng: &mut ChaCha8Rng, scale: f32) -> Self {
        Self {
            ni,
            no,
            w: (0..ni * no).map(|_| rng.gen_range(-scale..scale)).collect(),
            b: vec![0.0; no],
        }
    }

    /// Applies the layer to `x` without activation.
    ///
    /// # Panics
    ///
    /// Panics if `x.len() != self.ni`.
    pub(crate) fn run(&self, x: &[f32]) -> Vec<f32> {
        assert_eq!(x.len(), self.ni, "wrong input dimension");
        (0..self.no)
            .map(|o| {
                self.b[o]
                    + (0..self.ni)
                        .map(|i| self.w[o * self.ni + i] * x[i])
                        .sum::<f32>()
            })
            .collect()
    }
}

/// MLP ReLU-softmax with frozen normalization, calibration and OOD reference.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Model {
    /// Artifact format version.
    pub format_version: u32,
    pub model_version: String,
    pub feature_version: String,
    pub bins: usize,
    pub taxonomy: Taxonomy,
    /// SHA-256 of the serialized taxonomy.
    pub taxonomy_hash: String,
    /// SHA-256 of the training dataset.
    pub dataset_hash: String,
    /// Optional Git commit recorded at training time.
    pub training_commit: Option<String>,
    pub seed: u64,
    /// Per-feature mean computed on the training split only.
    pub mean: Vec<f32>,
    /// Per-feature standard deviation computed on the training split only.
    pub std: Vec<f32>,
    pub a: Dense,
    pub b: Dense,
    pub validation_accuracy: f32,
    /// Full evaluation report on the validation split.
    pub metrics: Option<EvaluationReport>,
    pub calibration: Option<TemperatureCalibration>,
    pub ood: Option<OodConfig>,
    /// Backend the artifact was trained with (`cpu` or `libtorch`).
    #[serde(default = "default_backend")]
    pub backend: String,
    /// Creation timestamp in ISO 8601 UTC.
    pub created_at: String,
}

fn default_backend() -> String {
    "cpu".to_string()
}

/// Prediction with uncertainty and OOD information.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DetailedPrediction {
    pub probabilities: Vec<f32>,
    pub entropy: f32,
    pub ood_score: Option<f32>,
    pub ood_state: Option<String>,
}

impl Model {
    /// Artifact format version understood by this crate.
    pub const VERSION: u32 = 2;

    /// Class probabilities for a spectrum.
    pub fn predict(&self, spectrum: &Spectrum) -> Vec<f32> {
        self.predict_features(&features(spectrum, self.bins))
    }

    /// Class probabilities for an already encoded feature vector.
    ///
    /// # Panics
    ///
    /// Panics if the feature vector dimension does not match the model.
    pub fn predict_features(&self, x: &[f32]) -> Vec<f32> {
        let logits = self.logits_features(x);
        let temperature = self
            .calibration
            .map_or(1.0, |calibration| calibration.temperature);
        softmax_with_temperature(&logits, temperature)
    }

    /// Prediction with entropy and OOD diagnostics.
    pub fn predict_detailed(&self, spectrum: &Spectrum) -> DetailedPrediction {
        let x = features(spectrum, self.bins);
        let probabilities = self.predict_features(&x);
        let standardized = self.standardized(&x);
        let (score, state) = self.ood.as_ref().map_or((None, None), |config| {
            let score = ood_score(config, &standardized);
            (Some(score), Some(ood_state(config, score)))
        });
        DetailedPrediction {
            entropy: entropy(&probabilities),
            probabilities,
            ood_score: score,
            ood_state: state,
        }
    }

    /// Raw logits (pre-softmax) for an encoded feature vector.
    pub fn logits_features(&self, x: &[f32]) -> Vec<f32> {
        forward(x, &self.mean, &self.std, &self.a, &self.b).2
    }

    /// Standardized feature vector `(x - mean) / std`.
    pub fn standardized(&self, x: &[f32]) -> Vec<f32> {
        x.iter()
            .enumerate()
            .map(|(i, value)| (value - self.mean[i]) / self.std[i])
            .collect()
    }

    /// Accuracy over an already encoded dataset.
    pub fn accuracy(&self, dataset: &Dataset) -> f32 {
        if dataset.data.is_empty() {
            return 0.0;
        }
        let ok = dataset
            .data
            .iter()
            .filter(|example| argmax(&self.predict_features(&example.x)) == example.y)
            .count();
        ok as f32 / dataset.data.len() as f32
    }

    /// Full evaluation report over a labelled dataset.
    pub fn evaluate(&self, dataset: &Dataset, top_k: usize) -> EvaluationReport {
        let probabilities = dataset
            .data
            .iter()
            .map(|example| self.predict_features(&example.x))
            .collect::<Vec<_>>();
        let labels = dataset
            .data
            .iter()
            .map(|example| example.y)
            .collect::<Vec<_>>();
        evaluate(&probabilities, &labels, &dataset.class_names(), top_k)
    }

    /// Saves the artifact as JSON.
    pub fn save(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(File::create(path)?, self)?;
        Ok(())
    }

    /// Loads and validates an artifact.
    ///
    /// # Errors
    ///
    /// Rejects unsupported format versions, feature versions, degenerate
    /// `bins`, empty taxonomies, inconsistent dimensions, non-finite weights
    /// and invalid normalizations instead of using the model partially.
    pub fn load(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        let model: Self = serde_json::from_reader(File::open(path)?)?;
        model.validate()?;
        Ok(model)
    }

    pub(crate) fn validate(&self) -> anyhow::Result<()> {
        let expected = dimension(self.bins);
        anyhow::ensure!(
            self.format_version == Self::VERSION,
            "incompatible artifact format: {}",
            self.format_version
        );
        anyhow::ensure!(self.bins >= 2, "bins must be at least 2");
        anyhow::ensure!(
            self.feature_version == features::FEATURE_VERSION,
            "incompatible feature version: {}",
            self.feature_version
        );
        anyhow::ensure!(!self.taxonomy.classes.is_empty(), "empty taxonomy");
        anyhow::ensure!(
            self.mean.len() == expected && self.std.len() == expected,
            "normalization inconsistent with bins={}",
            self.bins
        );
        anyhow::ensure!(
            self.mean.iter().all(|value| value.is_finite()),
            "non-finite normalization means"
        );
        anyhow::ensure!(
            self.a.ni == expected && self.a.no == self.b.ni,
            "inconsistent hidden layers"
        );
        anyhow::ensure!(
            self.b.no == self.taxonomy.classes.len(),
            "output inconsistent with the taxonomy"
        );
        anyhow::ensure!(
            self.a.w.len() == self.a.ni * self.a.no && self.a.b.len() == self.a.no,
            "inconsistent input-layer weights"
        );
        anyhow::ensure!(
            self.b.w.len() == self.b.ni * self.b.no && self.b.b.len() == self.b.no,
            "inconsistent output-layer weights"
        );
        anyhow::ensure!(
            self.std
                .iter()
                .all(|value| *value > 0.0 && value.is_finite()),
            "invalid standard deviations"
        );
        anyhow::ensure!(
            self.a
                .w
                .iter()
                .chain(&self.b.w)
                .all(|value| value.is_finite())
                && self
                    .a
                    .b
                    .iter()
                    .chain(&self.b.b)
                    .all(|value| value.is_finite()),
            "non-finite weights"
        );
        if let Some(calibration) = &self.calibration {
            anyhow::ensure!(
                calibration.temperature > 0.0 && calibration.temperature.is_finite(),
                "invalid calibration temperature"
            );
        }
        Ok(())
    }
}

/// Comparison of two models on the same test dataset.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ModelComparison {
    pub current_accuracy: f64,
    pub current_top_k_accuracy: f64,
    pub candidate_accuracy: f64,
    pub candidate_top_k_accuracy: f64,
    /// `candidate_top_k - current_top_k`.
    pub top_k_improvement: f64,
    /// `candidate_accuracy - current_accuracy`.
    pub accuracy_improvement: f64,
}

/// Evaluates two models on the same dataset and compares them.
///
/// Used by the controlled-retraining command: a candidate is only accepted
/// when it does not regress on the frozen test split.
pub fn compare_models(
    current: &Model,
    candidate: &Model,
    test: &Dataset,
    top_k: usize,
) -> ModelComparison {
    let current_report = current.evaluate(test, top_k);
    let candidate_report = candidate.evaluate(test, top_k);
    ModelComparison {
        current_accuracy: current_report.accuracy,
        current_top_k_accuracy: current_report.top_k_accuracy,
        candidate_accuracy: candidate_report.accuracy,
        candidate_top_k_accuracy: candidate_report.top_k_accuracy,
        top_k_improvement: candidate_report.top_k_accuracy - current_report.top_k_accuracy,
        accuracy_improvement: candidate_report.accuracy - current_report.accuracy,
    }
}

/// Numerically stable softmax.
pub(crate) fn softmax(mut values: Vec<f32>) -> Vec<f32> {
    let max = values.iter().copied().fold(f32::NEG_INFINITY, f32::max);
    for value in &mut values {
        *value = (*value - max).exp();
    }
    let sum = values.iter().sum::<f32>();
    for value in &mut values {
        *value /= sum;
    }
    values
}

/// Index of the maximum value (first on ties).
pub(crate) fn argmax(values: &[f32]) -> usize {
    let mut best = 0;
    for (index, value) in values.iter().enumerate() {
        if *value > values[best] {
            best = index;
        }
    }
    best
}

/// Forward pass: returns `(normalized input, hidden activations, logits)`.
pub(crate) fn forward(
    x: &[f32],
    mean: &[f32],
    std: &[f32],
    a: &Dense,
    b: &Dense,
) -> (Vec<f32>, Vec<f32>, Vec<f32>) {
    let z = x
        .iter()
        .enumerate()
        .map(|(i, value)| (value - mean[i]) / std[i])
        .collect::<Vec<_>>();
    let h = a
        .run(&z)
        .into_iter()
        .map(|value| value.max(0.0))
        .collect::<Vec<_>>();
    let logits = b.run(&h);
    (z, h, logits)
}
