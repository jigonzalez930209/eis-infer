//! Experimental metadata and provenance of an imported spectrum.

use serde::{Deserialize, Serialize};
use std::{fs::File, path::Path};

/// Experimental metadata; every field is optional.
#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct SpectrumMetadata {
    pub experiment_id: Option<String>,
    pub sample_id: Option<String>,
    pub laboratory_id: Option<String>,
    pub instrument_id: Option<String>,
    pub operator_id: Option<String>,
    pub campaign_id: Option<String>,
    pub technique: Option<String>,
    pub dc_bias_v: Option<f64>,
    pub ac_amplitude_v: Option<f64>,
    pub temperature_c: Option<f64>,
    pub frequency_start_hz: Option<f64>,
    pub frequency_end_hz: Option<f64>,
    pub points_per_decade: Option<f64>,
    pub sweep_direction: Option<String>,
    pub electrode_area_cm2: Option<f64>,
    pub cell_geometry: Option<String>,
    pub reference_electrode: Option<String>,
    pub electrolyte: Option<String>,
    pub material: Option<String>,
    pub state_of_charge: Option<f64>,
    pub timestamp_start: Option<String>,
    pub timestamp_end: Option<String>,
    pub replicate_id: Option<String>,
}

impl SpectrumMetadata {
    /// Loads metadata from a JSON file.
    pub fn from_json(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        Ok(serde_json::from_reader(File::open(path)?)?)
    }

    /// Saves the metadata as JSON.
    pub fn to_json(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(File::create(path)?, self)?;
        Ok(())
    }
}

/// A transformation recorded during ingestion.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Transformation {
    pub operation: String,
    pub original_index: Option<usize>,
    pub frequency_hz: Option<f64>,
    pub reason: String,
}

/// Origin and integrity information of an imported file.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Provenance {
    pub file_name: String,
    /// Import timestamp in ISO 8601 UTC.
    pub imported_at: String,
    /// Parser identifier and version.
    pub parser: String,
    /// Internal schema version.
    pub schema_version: String,
    /// SHA-256 of the raw input bytes.
    pub source_hash: String,
    pub transformations: Vec<Transformation>,
}
