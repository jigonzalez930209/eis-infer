//! CPU training: normalization, SGD, best-checkpoint selection, calibration
//! and artifact assembly.

use crate::calibration::fit_temperature;
use crate::dataset::{Dataset, Example};
use crate::features;
use crate::model::{forward, softmax, Dense, Model};
use crate::ood::fit_ood;
use rand::{seq::SliceRandom, SeedableRng};
use rand_chacha::ChaCha8Rng;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::{
    fs::File,
    path::{Path, PathBuf},
};

/// Training hyperparameters.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Train {
    /// Hidden layer width.
    pub hidden: usize,
    /// Number of epochs.
    pub epochs: usize,
    /// Learning rate.
    pub lr: f32,
    /// Seed for weight initialization and per-epoch shuffling.
    pub seed: u64,
    /// Batch size of the GPU backend (the CPU backend trains sample by sample).
    pub batch: usize,
    /// Fit a softmax temperature on the validation split.
    pub calibrate: bool,
    /// Optional checkpoint path used to resume and to store the best model.
    pub checkpoint: Option<PathBuf>,
    /// Extra checkpoint interval in epochs (0 disables periodic saving).
    pub checkpoint_every: usize,
}

impl Default for Train {
    fn default() -> Self {
        Self {
            hidden: 128,
            epochs: 60,
            lr: 1e-3,
            seed: 42,
            batch: 64,
            calibrate: true,
            checkpoint: None,
            checkpoint_every: 0,
        }
    }
}

/// Resumable training state.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct Checkpoint {
    /// Checkpoint format version ([`Checkpoint::VERSION`]); files written
    /// without the field are treated as version 1.
    #[serde(default = "default_checkpoint_version")]
    pub format_version: u32,
    pub epoch: usize,
    pub best_accuracy: f32,
    pub mean: Vec<f32>,
    pub std: Vec<f32>,
    pub a: Dense,
    pub b: Dense,
}

/// Default [`Checkpoint::VERSION`] for files written before versioning.
fn default_checkpoint_version() -> u32 {
    Checkpoint::VERSION
}

impl Checkpoint {
    /// Checkpoint format version understood by this crate.
    pub const VERSION: u32 = 1;

    /// Loads a checkpoint from JSON.
    pub fn load(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        Ok(serde_json::from_reader(File::open(path)?)?)
    }

    /// Saves the checkpoint as JSON.
    pub fn save(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(File::create(path)?, self)?;
        Ok(())
    }

    /// Validates the checkpoint against the geometry of the resuming run.
    ///
    /// `d` is the feature dimension, `hidden` the hidden width and `classes`
    /// the number of output classes.
    ///
    /// # Errors
    ///
    /// Rejects unknown formats, layer shapes that do not match
    /// `(d, hidden, classes)`, malformed weight vectors and non-finite or
    /// non-positive normalization/weights.
    pub fn validate(&self, d: usize, hidden: usize, classes: usize) -> anyhow::Result<()> {
        anyhow::ensure!(
            self.format_version == Self::VERSION,
            "incompatible checkpoint format: {} (expected {})",
            self.format_version,
            Self::VERSION
        );
        anyhow::ensure!(
            self.a.ni == d && self.a.no == hidden && self.b.ni == hidden && self.b.no == classes,
            "checkpoint shape mismatch: a [{}x{}], b [{}x{}] for d={d}, hidden={hidden}, classes={classes}",
            self.a.ni,
            self.a.no,
            self.b.ni,
            self.b.no
        );
        anyhow::ensure!(
            self.a.w.len() == self.a.ni * self.a.no && self.a.b.len() == self.a.no,
            "inconsistent checkpoint input-layer weights"
        );
        anyhow::ensure!(
            self.b.w.len() == self.b.ni * self.b.no && self.b.b.len() == self.b.no,
            "inconsistent checkpoint output-layer weights"
        );
        anyhow::ensure!(
            self.mean.len() == d && self.std.len() == d,
            "checkpoint normalization inconsistent with dimension {d}"
        );
        anyhow::ensure!(
            self.mean.iter().all(|value| value.is_finite()),
            "non-finite checkpoint means"
        );
        anyhow::ensure!(
            self.std
                .iter()
                .all(|value| *value > 0.0 && value.is_finite()),
            "invalid checkpoint standard deviations"
        );
        anyhow::ensure!(
            self.a
                .w
                .iter()
                .chain(&self.b.w)
                .chain(&self.a.b)
                .chain(&self.b.b)
                .all(|value| value.is_finite()),
            "non-finite checkpoint weights"
        );
        Ok(())
    }
}

impl Train {
    /// Normalizes using the training split only, trains with SGD, keeps the
    /// best validation weights and assembles a format-v2 artifact with
    /// metrics, calibration and OOD reference.
    ///
    /// # Errors
    ///
    /// Fails on empty or inconsistent datasets (different feature dimensions,
    /// labels outside the taxonomy, empty taxonomy), on feature-version
    /// mismatches in the training or validation split, on soft targets with
    /// the wrong length or sum, and on an incompatible checkpoint.
    pub fn fit(&self, train: &Dataset, validation: &Dataset) -> anyhow::Result<Model> {
        anyhow::ensure!(!train.data.is_empty(), "empty training dataset");
        anyhow::ensure!(self.hidden > 0, "hidden must be greater than zero");
        let d = train.data[0].x.len();
        let classes = train.taxonomy.classes.len();
        anyhow::ensure!(classes > 0, "empty taxonomy");
        validate_dataset("train", train, d, classes, true)?;
        validate_dataset("validation", validation, d, classes, false)?;

        let (mut mean, mut std) = normalize(&train.data, d);
        let mut rng = ChaCha8Rng::seed_from_u64(self.seed);
        let mut input = Dense::new(d, self.hidden, &mut rng, 0.05);
        let mut output = Dense::new(self.hidden, classes, &mut rng, 0.05);
        let mut start_epoch = 0usize;
        let mut best_accuracy = 0.0f32;
        let mut best = None;

        // Resume from a checkpoint when available. The stored normalization is
        // restored because the saved weights were trained under it.
        if let Some(path) = &self.checkpoint {
            if path.exists() {
                let checkpoint = Checkpoint::load(path)?;
                checkpoint.validate(d, self.hidden, classes)?;
                mean = checkpoint.mean;
                std = checkpoint.std;
                input = checkpoint.a;
                output = checkpoint.b;
                start_epoch = checkpoint.epoch;
                best_accuracy = checkpoint.best_accuracy;
                best = Some((input.clone(), output.clone()));
                println!("resumed checkpoint at epoch {start_epoch}");
            }
        }

        let mut order = (0..train.data.len()).collect::<Vec<_>>();
        for epoch in start_epoch..self.epochs {
            order.shuffle(&mut rng);
            for &index in &order {
                sgd(
                    &train.data[index],
                    &mean,
                    &std,
                    &mut input,
                    &mut output,
                    self.lr,
                );
            }
            let accuracy = accuracy(&input, &output, &mean, &std, validation);
            if accuracy >= best_accuracy {
                best_accuracy = accuracy;
                best = Some((input.clone(), output.clone()));
                self.save_checkpoint(epoch + 1, best_accuracy, &mean, &std, &input, &output)?;
            } else if self.checkpoint_every > 0 && (epoch + 1) % self.checkpoint_every == 0 {
                self.save_checkpoint(epoch + 1, best_accuracy, &mean, &std, &input, &output)?;
            }
        }
        if let Some((best_input, best_output)) = best {
            input = best_input;
            output = best_output;
        }

        let mut model = Model {
            format_version: Model::VERSION,
            model_version: env!("CARGO_PKG_VERSION").to_string(),
            feature_version: features::FEATURE_VERSION.to_string(),
            bins: train.bins,
            taxonomy: train.taxonomy.clone(),
            taxonomy_hash: sha256(&serde_json::to_vec(&train.taxonomy)?),
            dataset_hash: sha256(&serde_json::to_vec(train)?),
            training_commit: std::env::var("EIS_GIT_COMMIT").ok(),
            seed: self.seed,
            mean,
            std,
            a: input,
            b: output,
            validation_accuracy: best_accuracy,
            metrics: None,
            calibration: None,
            ood: None,
            backend: "cpu".to_string(),
            created_at: eis_core::ingest::now_iso8601(),
        };
        if !validation.data.is_empty() {
            model.metrics = Some(model.evaluate(validation, 5));
            if self.calibrate {
                let logits = validation
                    .data
                    .iter()
                    .map(|example| model.logits_features(&example.x))
                    .collect::<Vec<_>>();
                let labels = validation
                    .data
                    .iter()
                    .map(|example| example.y)
                    .collect::<Vec<_>>();
                model.calibration = Some(fit_temperature(&logits, &labels));
            }
        }
        let standardized = train
            .data
            .iter()
            .map(|example| model.standardized(&example.x))
            .collect::<Vec<_>>();
        model.ood = Some(fit_ood(&standardized));
        Ok(model)
    }

    fn save_checkpoint(
        &self,
        epoch: usize,
        best_accuracy: f32,
        mean: &[f32],
        std: &[f32],
        a: &Dense,
        b: &Dense,
    ) -> anyhow::Result<()> {
        let Some(path) = &self.checkpoint else {
            return Ok(());
        };
        Checkpoint {
            format_version: Checkpoint::VERSION,
            epoch,
            best_accuracy,
            mean: mean.to_vec(),
            std: std.to_vec(),
            a: a.clone(),
            b: b.clone(),
        }
        .save(path)
    }
}

/// Validates that `dataset` matches a `d`-dimensional, `classes`-class model.
///
/// `role` names the dataset in error messages (`train` or `validation`).
/// `require_soft_sum` additionally checks that soft targets sum to one
/// (training only; validation soft targets are not used for the loss).
///
/// # Errors
///
/// Fails on a feature-version mismatch, a `bins`/dimension mismatch, examples
/// with a different dimension, labels outside the taxonomy, and soft targets
/// with the wrong length (or sum when `require_soft_sum`).
pub(crate) fn validate_dataset(
    role: &str,
    dataset: &Dataset,
    d: usize,
    classes: usize,
    require_soft_sum: bool,
) -> anyhow::Result<()> {
    anyhow::ensure!(
        dataset.feature_version == features::FEATURE_VERSION,
        "{role} dataset feature version '{}' does not match '{}'",
        dataset.feature_version,
        features::FEATURE_VERSION
    );
    anyhow::ensure!(
        features::dimension(dataset.bins) == d,
        "{role} dataset bins {} is inconsistent with dimension {d}",
        dataset.bins
    );
    for example in &dataset.data {
        anyhow::ensure!(
            example.x.len() == d,
            "{role} examples with different dimensions"
        );
        anyhow::ensure!(example.y < classes, "{role} label outside the taxonomy");
        if let Some(soft) = &example.soft {
            anyhow::ensure!(
                soft.len() == classes,
                "{role} soft target with {} entries for {classes} classes",
                soft.len()
            );
            if require_soft_sum {
                let sum = soft.iter().sum::<f32>();
                anyhow::ensure!(
                    (sum - 1.0).abs() < 1e-3,
                    "{role} soft target must sum to one (got {sum})"
                );
            }
        }
    }
    Ok(())
}

/// Validation accuracy of the current weights.
fn accuracy(a: &Dense, b: &Dense, mean: &[f32], std: &[f32], validation: &Dataset) -> f32 {
    if validation.data.is_empty() {
        return 0.0;
    }
    let ok = validation
        .data
        .iter()
        .filter(|example| {
            let (_, _, logits) = forward(&example.x, mean, std, a, b);
            let probabilities = softmax(logits);
            let mut best = 0;
            for (index, value) in probabilities.iter().enumerate() {
                if *value > probabilities[best] {
                    best = index;
                }
            }
            best == example.y
        })
        .count();
    ok as f32 / validation.data.len() as f32
}

/// Per-feature mean and standard deviation (floored at `1e-6`).
pub(crate) fn normalize(data: &[Example], d: usize) -> (Vec<f32>, Vec<f32>) {
    let count = data.len() as f32;
    let mut mean = vec![0.0f32; d];
    for example in data {
        for (m, x) in mean.iter_mut().zip(&example.x) {
            *m += x;
        }
    }
    for m in &mut mean {
        *m /= count;
    }
    let mut std = vec![0.0f32; d];
    for example in data {
        for ((s, x), m) in std.iter_mut().zip(&example.x).zip(&mean) {
            *s += (x - m).powi(2);
        }
    }
    for s in &mut std {
        *s = (*s / count).sqrt().max(1e-6);
    }
    (mean, std)
}

/// One SGD step of the ReLU-softmax MLP on a single example.
///
/// Soft targets (when present) are used directly; otherwise the hard label is
/// converted to a one-hot target.
fn sgd(example: &Example, mean: &[f32], std: &[f32], a: &mut Dense, b: &mut Dense, lr: f32) {
    let (z, h, logits) = forward(&example.x, mean, std, a, b);
    let mut probs = softmax(logits);
    match &example.soft {
        Some(target) if target.len() == probs.len() => {
            for (probability, value) in probs.iter_mut().zip(target) {
                *probability -= value;
            }
        }
        _ => probs[example.y] -= 1.0,
    }
    let mut delta = vec![0.0f32; a.no];
    for (j, d) in delta.iter_mut().enumerate() {
        if h[j] <= 0.0 {
            continue;
        }
        *d = (0..b.no).map(|o| b.w[o * b.ni + j] * probs[o]).sum::<f32>();
    }
    for (o, p) in probs.iter().enumerate() {
        for (j, hj) in h.iter().enumerate() {
            b.w[o * b.ni + j] -= lr * p * hj;
        }
        b.b[o] -= lr * p;
    }
    for (j, d) in delta.iter().enumerate() {
        for (i, zi) in z.iter().enumerate() {
            a.w[j * a.ni + i] -= lr * d * zi;
        }
        a.b[j] -= lr * d;
    }
}

/// SHA-256 of `bytes` in lowercase hexadecimal.
pub(crate) fn sha256(bytes: &[u8]) -> String {
    let digest = Sha256::digest(bytes);
    let mut out = String::with_capacity(64);
    for byte in digest {
        out.push_str(&format!("{byte:02x}"));
    }
    out
}
