//! Synthetic generation, feature extraction, MLP training and top-K inference.
#![forbid(unsafe_code)]

pub mod calibration;
pub mod dataset;
pub mod features;
pub mod metrics;
pub mod model;
pub mod ood;
pub mod taxonomy;
pub mod train;

#[cfg(feature = "gpu")]
pub mod gpu;

pub use calibration::{fit_temperature, softmax_with_temperature, TemperatureCalibration};
pub use dataset::{
    sample_spectrum, Dataset, Example, GenerationConfig, ARTIFACT_CLASS, DATASET_SCHEMA_VERSION,
};
pub use features::{dimension, features, FEATURE_VERSION};
pub use metrics::{evaluate, ClassMetrics, EvaluationReport};
pub use model::{compare_models, Dense, DetailedPrediction, Model, ModelComparison};
pub use ood::{fit_ood, ood_score, ood_state, OodConfig};
pub use taxonomy::{Class, Taxonomy};
pub use train::{Checkpoint, Train};
