//! Synthetic dataset generation with augmentations, negative classes and
//! group-aware splitting.

use crate::features::{self, features};
use crate::taxonomy::{Class, Taxonomy};
use anyhow::Context;
use eis_core::{Circuit, Point, Spectrum};
use rand::{seq::SliceRandom, Rng, SeedableRng};
use rand_chacha::ChaCha8Rng;
use rayon::prelude::*;
use serde::{Deserialize, Serialize};

mod persistence;

/// Dataset schema version.
pub const DATASET_SCHEMA_VERSION: &str = "eis-dataset-v2";

/// Name of the negative class appended when `negatives > 0`.
pub const ARTIFACT_CLASS: &str = "artifact";

/// Generation configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct GenerationConfig {
    /// Examples per taxonomy class.
    pub per_class: usize,
    /// Examples of the negative `artifact` class (0 disables it).
    pub negatives: usize,
    /// Points per feature channel.
    pub bins: usize,
    pub seed: u64,
    pub min_points: usize,
    pub max_points: usize,
    /// Maximum relative noise per point.
    pub noise_max: f64,
    /// Range of frequency-window lengths (decades).
    pub window_decades: (f64, f64),
    /// Probability of a single-point outlier.
    pub outlier_rate: f64,
    /// Probability of dropping a frequency band.
    pub missing_band_rate: f64,
    /// Probability of a low-frequency drift.
    pub drift_rate: f64,
}

impl Default for GenerationConfig {
    fn default() -> Self {
        Self {
            per_class: 100,
            negatives: 0,
            bins: 64,
            seed: 42,
            min_points: 40,
            max_points: 90,
            noise_max: 0.02,
            window_decades: (4.0, 9.0),
            outlier_rate: 0.05,
            missing_band_rate: 0.1,
            drift_rate: 0.1,
        }
    }
}

/// Example already encoded as a feature vector.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Example {
    pub x: Vec<f32>,
    pub y: usize,
    /// Group used to keep related spectra in the same split.
    pub group: u64,
    /// Optional soft target distribution (length equal to the class count,
    /// summing to one). `y` holds its argmax for evaluation.
    #[serde(default)]
    pub soft: Option<Vec<f32>>,
}

impl Example {
    /// Builds an example with a hard label.
    pub fn new(x: Vec<f32>, y: usize, group: u64) -> Self {
        Self {
            x,
            y,
            group,
            soft: None,
        }
    }

    /// Builds an example with a soft target; `y` is its argmax.
    pub fn with_soft(x: Vec<f32>, soft: Vec<f32>, group: u64) -> Self {
        let y = soft
            .iter()
            .enumerate()
            .max_by(|a, b| a.1.total_cmp(b.1))
            .map(|(index, _)| index)
            .unwrap_or(0);
        Self {
            x,
            y,
            group,
            soft: Some(soft),
        }
    }
}

/// Dataset with the metadata needed to reproduce the model.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Dataset {
    pub schema_version: String,
    pub feature_version: String,
    pub bins: usize,
    pub taxonomy: Taxonomy,
    pub data: Vec<Example>,
}

impl Dataset {
    /// Generates a balanced dataset with the legacy defaults (no negatives).
    ///
    /// # Errors
    ///
    /// Same conditions as [`Dataset::generate_with`].
    pub fn generate(
        taxonomy: &Taxonomy,
        per_class: usize,
        bins: usize,
        seed: u64,
    ) -> anyhow::Result<Self> {
        Self::generate_with(
            taxonomy,
            &GenerationConfig {
                per_class,
                bins,
                seed,
                ..GenerationConfig::default()
            },
        )
    }

    /// Generates a balanced dataset with augmentations and negative examples.
    ///
    /// When `negatives > 0` an `artifact` class (empty circuit) is appended to
    /// the taxonomy so the model can learn to reject corrupted measurements.
    ///
    /// # Errors
    ///
    /// Fails if `per_class == 0`, `bins < 2`, the point-count range is not
    /// `4 <= min_points <= max_points`, `noise_max` is non-finite or negative,
    /// the window decades or augmentation rates are invalid, the taxonomy is
    /// empty, a class circuit cannot be parsed, a class range is not finite
    /// with `0 < lo < hi`, or the declared ranges do not match the circuit
    /// parameter count.
    pub fn generate_with(taxonomy: &Taxonomy, config: &GenerationConfig) -> anyhow::Result<Self> {
        anyhow::ensure!(config.per_class > 0, "per_class must be greater than zero");
        anyhow::ensure!(config.bins >= 2, "bins must be at least 2");
        anyhow::ensure!(
            config.min_points >= 4 && config.max_points >= config.min_points,
            "invalid point-count range"
        );
        // These values flow straight into `rand::gen_range`/`gen_bool`, which
        // panic on non-finite or empty ranges, so they are rejected here.
        anyhow::ensure!(
            config.noise_max.is_finite() && config.noise_max >= 0.0,
            "noise_max must be finite and non-negative"
        );
        anyhow::ensure!(
            config.window_decades.0.is_finite()
                && config.window_decades.1.is_finite()
                && config.window_decades.0 > 0.0
                && config.window_decades.0 <= config.window_decades.1,
            "window_decades must be finite, positive and ordered"
        );
        for (name, rate) in [
            ("outlier_rate", config.outlier_rate),
            ("missing_band_rate", config.missing_band_rate),
            ("drift_rate", config.drift_rate),
        ] {
            anyhow::ensure!(
                rate.is_finite() && rate >= 0.0,
                "{name} must be finite and non-negative"
            );
        }
        anyhow::ensure!(!taxonomy.classes.is_empty(), "empty taxonomy");
        let mut taxonomy = taxonomy.clone();
        if config.negatives > 0 {
            taxonomy.classes.push(Class {
                name: ARTIFACT_CLASS.to_string(),
                circuit: String::new(),
                ranges: Vec::new(),
            });
        }
        let class_count = taxonomy.classes.len();
        let artifact_index = class_count.saturating_sub(1);

        let jobs = (0..class_count.saturating_sub(usize::from(config.negatives > 0)))
            .flat_map(|class| (0..config.per_class).map(move |i| (class, i)))
            .collect::<Vec<_>>();
        let mut data = jobs
            .into_par_iter()
            .map(|(class, i)| {
                let key = ((class as u64) << 32) | i as u64;
                let mut rng = ChaCha8Rng::seed_from_u64(
                    config.seed ^ key.wrapping_mul(0x9e37_79b9_7f4a_7c15),
                );
                let (spectrum, _) =
                    sample_spectrum(&taxonomy.classes[class], config, &mut rng, false)?;
                Ok(Example {
                    x: features(&spectrum, config.bins),
                    y: class,
                    group: i as u64,
                    soft: None,
                })
            })
            .collect::<anyhow::Result<Vec<_>>>()?;

        if config.negatives > 0 {
            let source_count = artifact_index;
            let negatives = (0..config.negatives)
                .into_par_iter()
                .map(|j| {
                    let key = 0x8000_0000_0000_0000u64 | j as u64;
                    let mut rng = ChaCha8Rng::seed_from_u64(
                        config.seed ^ key.wrapping_mul(0x9e37_79b9_7f4a_7c15),
                    );
                    let class = rng.gen_range(0..source_count);
                    let (spectrum, _) =
                        sample_spectrum(&taxonomy.classes[class], config, &mut rng, true)?;
                    Ok(Example {
                        x: features(&spectrum, config.bins),
                        y: artifact_index,
                        group: config.per_class as u64 + j as u64,
                        soft: None,
                    })
                })
                .collect::<anyhow::Result<Vec<_>>>()?;
            data.extend(negatives);
        }

        Ok(Self {
            schema_version: DATASET_SCHEMA_VERSION.to_string(),
            feature_version: features::FEATURE_VERSION.to_string(),
            bins: config.bins,
            taxonomy,
            data,
        })
    }

    /// Splits by `group`: 80 % train, 10 % validation and 10 % test.
    ///
    /// No group can appear in two partitions.
    pub fn split(&self) -> (Self, Self, Self) {
        let mut train = Vec::new();
        let mut validation = Vec::new();
        let mut test = Vec::new();
        for example in &self.data {
            match example.group % 10 {
                0 => test.push(example.clone()),
                1 => validation.push(example.clone()),
                _ => train.push(example.clone()),
            }
        }
        (self.make(train), self.make(validation), self.make(test))
    }

    /// Leave-one-group-out folds: one `(train, test)` pair per group value.
    ///
    /// Use real sample/laboratory/device identifiers as groups to obtain
    /// leakage-free cross-validation.
    pub fn leave_one_group_out(&self) -> Vec<(Self, Self)> {
        let mut groups = self
            .data
            .iter()
            .map(|example| example.group)
            .collect::<Vec<_>>();
        groups.sort_unstable();
        groups.dedup();
        groups
            .into_iter()
            .map(|group| {
                let train = self
                    .data
                    .iter()
                    .filter(|example| example.group != group)
                    .cloned()
                    .collect();
                let test = self
                    .data
                    .iter()
                    .filter(|example| example.group == group)
                    .cloned()
                    .collect();
                (self.make(train), self.make(test))
            })
            .collect()
    }

    /// Deterministic sample of `folds` leave-one-group-out folds.
    pub fn leave_one_group_out_sample(&self, folds: usize, seed: u64) -> Vec<(Self, Self)> {
        let all = self.leave_one_group_out();
        if folds == 0 || folds >= all.len() {
            return all;
        }
        let mut rng = ChaCha8Rng::seed_from_u64(seed);
        let mut indices = (0..all.len()).collect::<Vec<_>>();
        indices.shuffle(&mut rng);
        indices.truncate(folds);
        indices.sort_unstable();
        indices
            .into_iter()
            .map(|index| all[index].clone())
            .collect()
    }

    fn make(&self, data: Vec<Example>) -> Self {
        Self {
            schema_version: self.schema_version.clone(),
            feature_version: self.feature_version.clone(),
            bins: self.bins,
            taxonomy: self.taxonomy.clone(),
            data,
        }
    }

    /// Class names in label order.
    pub fn class_names(&self) -> Vec<String> {
        self.taxonomy
            .classes
            .iter()
            .map(|class| class.name.clone())
            .collect()
    }
}

/// Samples one synthetic spectrum from a class, optionally corrupted with an
/// artifact, together with the parameters used to generate it (`None` when the
/// spectrum was corrupted).
///
/// The caller owns the RNG so that dataset generation is reproducible and
/// parallelizable; `config` controls the point count, window, noise and the
/// augmentation rates.
///
/// # Errors
///
/// Fails if the class circuit cannot be parsed, the declared ranges do not
/// match the circuit parameter count, or a class range is not finite with
/// `0 < lo < hi`.
pub fn sample_spectrum(
    class: &Class,
    config: &GenerationConfig,
    rng: &mut ChaCha8Rng,
    corrupt: bool,
) -> anyhow::Result<(Spectrum, Option<Vec<f64>>)> {
    let (points, parameters) = sample_points(class, config, rng, corrupt)?;
    let spectrum = Spectrum::new(points)?;
    Ok((spectrum, if corrupt { None } else { Some(parameters) }))
}

/// Samples one spectrum from a class, optionally corrupted with an artifact.
///
/// # Errors
///
/// Fails if the class circuit cannot be parsed, the declared ranges do not
/// match the circuit parameter count, or a class range is not finite with
/// `0 < lo < hi` (the log-uniform branch needs `lo > 0`).
fn sample_points(
    class: &Class,
    config: &GenerationConfig,
    rng: &mut ChaCha8Rng,
    corrupt: bool,
) -> anyhow::Result<(Vec<Point>, Vec<f64>)> {
    let circuit = class
        .circuit
        .parse::<Circuit>()
        .with_context(|| format!("invalid circuit: {}", class.circuit))?;
    anyhow::ensure!(
        circuit.param_count() == class.ranges.len(),
        "class {} declares {} ranges for {} parameters",
        class.name,
        class.ranges.len(),
        circuit.param_count()
    );
    let params = class
        .ranges
        .iter()
        .enumerate()
        .map(|(index, &(lo, hi))| {
            // `gen_range` panics on empty ranges, so an inverted or
            // non-positive custom range becomes an explicit error.
            anyhow::ensure!(
                lo.is_finite() && hi.is_finite() && lo > 0.0 && lo < hi,
                "class {} range {index} must satisfy 0 < lo < hi (got {lo}..{hi})",
                class.name
            );
            Ok(if hi / lo > 20.0 {
                10f64.powf(rng.gen_range(lo.log10()..hi.log10()))
            } else {
                rng.gen_range(lo..hi)
            })
        })
        .collect::<anyhow::Result<Vec<_>>>()?;
    let n = rng.gen_range(config.min_points..=config.max_points);
    let decades = rng.gen_range(config.window_decades.0..=config.window_decades.1);
    let start = rng.gen_range(-3.0..=2.0);
    let mut points = (0..n)
        .map(|k| {
            let f = 10f64.powf(start + decades * k as f64 / (n - 1) as f64);
            let noise = rng.gen_range(-config.noise_max..=config.noise_max);
            let z = circuit.impedance(f, &params) * (1.0 + noise);
            Point {
                frequency_hz: f,
                z_re: z.re,
                z_im: z.im,
            }
        })
        .collect::<Vec<_>>();
    if rng.gen_bool(config.outlier_rate.clamp(0.0, 1.0)) && points.len() > 8 {
        let index = rng.gen_range(1..points.len() - 1);
        let factor = if rng.gen_bool(0.5) { 1.6 } else { 0.4 };
        points[index].z_re *= factor;
        points[index].z_im *= factor;
    }
    if rng.gen_bool(config.missing_band_rate.clamp(0.0, 1.0)) {
        let center = start + decades * rng.gen_range(0.3..0.7);
        let width = rng.gen_range(0.3..0.8);
        let filtered = points
            .iter()
            .copied()
            .filter(|point| (point.frequency_hz.log10() - center).abs() > width * 0.5)
            .collect::<Vec<_>>();
        if filtered.len() >= 4 {
            points = filtered;
        }
    }
    if rng.gen_bool(config.drift_rate.clamp(0.0, 1.0)) {
        let scale = points
            .iter()
            .map(|point| point.z().norm())
            .fold(0.0, f64::max)
            .max(1e-30);
        let lo = points[0].frequency_hz.log10();
        let hi = points[points.len() - 1].frequency_hz.log10();
        let amplitude = rng.gen_range(0.02..0.1) * scale;
        for point in &mut points {
            let position = (point.frequency_hz.log10() - lo) / (hi - lo).max(1e-12);
            point.z_im += amplitude * (1.0 - position);
        }
    }
    if corrupt {
        match rng.gen_range(0..4) {
            0 => {
                // Strong drift.
                let scale = points
                    .iter()
                    .map(|point| point.z().norm())
                    .fold(0.0, f64::max)
                    .max(1e-30);
                let lo = points[0].frequency_hz.log10();
                let hi = points[points.len() - 1].frequency_hz.log10();
                for point in &mut points {
                    let position = (point.frequency_hz.log10() - lo) / (hi - lo).max(1e-12);
                    point.z_im += 0.25 * scale * (1.0 - position);
                }
            }
            1 => {
                // Saturation: repeated identical values.
                let index = rng.gen_range(0..points.len().saturating_sub(3).max(1));
                let (re, im) = (points[index].z_re, points[index].z_im);
                for point in points.iter_mut().skip(index).take(3) {
                    point.z_re = re;
                    point.z_im = im;
                }
            }
            2 => {
                // Missing band.
                let center = points[points.len() / 2].frequency_hz.log10();
                points.retain(|point| (point.frequency_hz.log10() - center).abs() > 0.4);
            }
            _ => {
                // Strong outlier.
                let index = points.len() / 2;
                points[index].z_re *= 2.0;
                points[index].z_im *= 2.0;
            }
        }
    }
    Ok((points, params))
}
