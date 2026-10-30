//! JSON persistence and load-time validation of datasets.

use super::{Dataset, DATASET_SCHEMA_VERSION};
use crate::features;
use std::fs::File;
use std::path::Path;

impl Dataset {
    /// Saves the dataset as JSON.
    pub fn save(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(File::create(path)?, self)?;
        Ok(())
    }

    /// Loads a dataset from JSON and validates its header and examples.
    ///
    /// # Errors
    ///
    /// Fails on I/O or JSON errors, on a schema/feature-version mismatch or
    /// on an example whose dimension, label or soft target is inconsistent
    /// with the header.
    pub fn load(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        let dataset: Self = serde_json::from_reader(File::open(path)?)?;
        dataset.validate()?;
        Ok(dataset)
    }

    /// Validates the header and every example against it.
    ///
    /// # Errors
    ///
    /// Fails on a schema/feature-version mismatch, an empty taxonomy or an
    /// example with an unexpected dimension, label or soft-target length.
    fn validate(&self) -> anyhow::Result<()> {
        anyhow::ensure!(
            self.schema_version == DATASET_SCHEMA_VERSION,
            "unsupported dataset schema '{}' (expected '{DATASET_SCHEMA_VERSION}')",
            self.schema_version
        );
        anyhow::ensure!(
            self.feature_version == features::FEATURE_VERSION,
            "unsupported feature version '{}' (expected '{}')",
            self.feature_version,
            features::FEATURE_VERSION
        );
        anyhow::ensure!(!self.taxonomy.classes.is_empty(), "empty taxonomy");
        let dimension = features::dimension(self.bins);
        let classes = self.taxonomy.classes.len();
        for (index, example) in self.data.iter().enumerate() {
            anyhow::ensure!(
                example.x.len() == dimension,
                "example {index} has dimension {} but bins {} expects {dimension}",
                example.x.len(),
                self.bins
            );
            anyhow::ensure!(
                example.y < classes,
                "example {index} labels class {} outside the taxonomy ({classes} classes)",
                example.y
            );
            if let Some(soft) = &example.soft {
                anyhow::ensure!(
                    soft.len() == classes,
                    "example {index} has a soft target of length {} but the taxonomy has {classes} classes",
                    soft.len()
                );
            }
        }
        Ok(())
    }
}
