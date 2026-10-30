//! Robust ingestion of EIS tables: column aliases, unit conversion, sign
//! detection, ordering, duplicate consolidation and provenance.
//!
//! The scanner accepts instrument exports with preamble lines, quoted headers,
//! tab/comma/semicolon/whitespace delimiters, headerless numeric tables and
//! columns such as `-Im(Z)/Ohm`. Rows with non-positive or non-finite
//! frequencies are skipped and recorded in the provenance.

mod columns;
mod metadata;
mod table;

#[cfg(test)]
mod tests;

pub use metadata::{Provenance, SpectrumMetadata, Transformation};

use crate::spectrum::{Point, Spectrum};
use anyhow::Context;
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use std::{fs, fs::File, path::Path};
use table::parse_table;

/// Parser identifier recorded in the provenance.
pub const PARSER_VERSION: &str = "eis-ingest-v2";
/// Internal schema version recorded in the provenance.
pub const SCHEMA_VERSION: &str = "eis-schema-v1";

/// How to interpret the sign of the imaginary part.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum SignConvention {
    /// Detect the convention from the data (default).
    Auto,
    /// Capacitive arcs stored with `Z'' < 0`; kept as-is.
    CapacitiveNegative,
    /// Capacitive arcs stored with `Z'' > 0`; flipped on import.
    CapacitivePositive,
}

/// Policy for duplicated frequencies.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum DuplicatePolicy {
    /// Keep the first occurrence.
    KeepFirst,
    /// Average all occurrences (default).
    Average,
    /// Reject the file.
    Error,
}

/// Ingestion configuration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct IngestConfig {
    /// Imaginary-part sign convention.
    pub sign: SignConvention,
    /// Duplicate-frequency policy.
    pub duplicates: DuplicatePolicy,
    /// Relative tolerance to consider two frequencies equal.
    pub duplicate_relative_tolerance: f64,
    /// Sort points by frequency.
    pub sort: bool,
    /// Maximum number of data rows.
    pub max_rows: usize,
    /// Maximum input size in bytes.
    pub max_file_bytes: u64,
    /// Explicit frequency unit scale; replaces the header-detected scale when
    /// set (and applies to headerless tables).
    pub frequency_unit_override: Option<f64>,
    /// Explicit impedance unit scale; replaces the header-detected scale when
    /// set (and applies to headerless tables).
    pub impedance_unit_override: Option<f64>,
    /// Metadata attached to the imported spectrum.
    pub metadata: SpectrumMetadata,
}

impl Default for IngestConfig {
    fn default() -> Self {
        Self {
            sign: SignConvention::Auto,
            duplicates: DuplicatePolicy::Average,
            duplicate_relative_tolerance: 1e-6,
            sort: true,
            max_rows: 100_000,
            max_file_bytes: 50 * 1024 * 1024,
            frequency_unit_override: None,
            impedance_unit_override: None,
            metadata: SpectrumMetadata::default(),
        }
    }
}

/// Spectrum plus its metadata and provenance.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ImportedSpectrum {
    pub spectrum: Spectrum,
    pub metadata: SpectrumMetadata,
    pub provenance: Provenance,
}

impl ImportedSpectrum {
    /// Reads, validates and normalizes an instrument export.
    ///
    /// Non-UTF-8 bytes are replaced and recorded in the provenance.
    ///
    /// # Errors
    ///
    /// Fails on unreadable or oversized input, missing frequency or impedance
    /// columns, non-numeric data, row-limit violations and (with
    /// [`DuplicatePolicy::Error`]) duplicated frequencies.
    pub fn from_csv_path(path: impl AsRef<Path>, config: &IngestConfig) -> anyhow::Result<Self> {
        let path = path.as_ref();
        let metadata =
            fs::metadata(path).with_context(|| format!("could not read {}", path.display()))?;
        anyhow::ensure!(
            metadata.len() <= config.max_file_bytes,
            "input exceeds max_file_bytes ({})",
            config.max_file_bytes
        );
        let bytes = fs::read(path).with_context(|| format!("could not read {}", path.display()))?;
        let name = path
            .file_name()
            .map(|name| name.to_string_lossy().to_string())
            .unwrap_or_else(|| path.display().to_string());
        Self::from_bytes(&bytes, &name, config)
    }

    /// Parses an instrument export from raw bytes.
    ///
    /// # Errors
    ///
    /// Same conditions as [`ImportedSpectrum::from_csv_path`].
    pub fn from_bytes(
        bytes: &[u8],
        file_name: &str,
        config: &IngestConfig,
    ) -> anyhow::Result<Self> {
        anyhow::ensure!(
            bytes.len() as u64 <= config.max_file_bytes,
            "input exceeds max_file_bytes ({})",
            config.max_file_bytes
        );
        let non_utf8 = std::str::from_utf8(bytes).is_err();
        let text = String::from_utf8_lossy(bytes);
        Self::parse_text(&text, file_name, config, bytes, non_utf8)
    }

    /// Parses an instrument export from text.
    ///
    /// # Errors
    ///
    /// Same conditions as [`ImportedSpectrum::from_csv_path`].
    pub fn from_csv_str(
        text: &str,
        file_name: &str,
        config: &IngestConfig,
    ) -> anyhow::Result<Self> {
        anyhow::ensure!(
            text.len() as u64 <= config.max_file_bytes,
            "input exceeds max_file_bytes ({})",
            config.max_file_bytes
        );
        Self::parse_text(text, file_name, config, text.as_bytes(), false)
    }

    fn parse_text(
        text: &str,
        file_name: &str,
        config: &IngestConfig,
        raw: &[u8],
        non_utf8: bool,
    ) -> anyhow::Result<Self> {
        let text = text.trim_start_matches('\u{feff}');
        let parsed = parse_table(
            text,
            config.max_rows,
            config.frequency_unit_override,
            config.impedance_unit_override,
        )?;
        let mut transformations = parsed.transformations;
        if non_utf8 {
            transformations.push(Transformation {
                operation: "non_utf8_bytes_replaced".to_string(),
                original_index: None,
                frequency_hz: None,
                reason: "input was not valid UTF-8; invalid bytes were replaced".to_string(),
            });
        }
        let mut points = parsed.points;

        let flipped = match config.sign {
            SignConvention::CapacitiveNegative => false,
            SignConvention::CapacitivePositive => true,
            SignConvention::Auto => detect_capacitive_positive(&points),
        };
        if flipped {
            for point in &mut points {
                point.z_im = -point.z_im;
            }
            let reason = if config.sign == SignConvention::Auto {
                "auto-detected positive-capacitive convention"
            } else {
                "configured positive-capacitive convention"
            };
            transformations.push(Transformation {
                operation: "imaginary_sign_flipped".to_string(),
                original_index: None,
                frequency_hz: None,
                reason: reason.to_string(),
            });
        }

        if config.sort {
            let sorted = points
                .windows(2)
                .all(|pair| pair[0].frequency_hz <= pair[1].frequency_hz);
            if !sorted {
                points.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
                transformations.push(Transformation {
                    operation: "sorted_by_frequency".to_string(),
                    original_index: None,
                    frequency_hz: None,
                    reason: "input was not ordered by frequency".to_string(),
                });
            }
        }

        let (points, duplicate_transformations) = consolidate_duplicates(points, config)?;
        transformations.extend(duplicate_transformations);

        let spectrum = Spectrum::new(points)?;
        Ok(Self {
            spectrum,
            metadata: config.metadata.clone(),
            provenance: Provenance {
                file_name: file_name.to_string(),
                imported_at: now_iso8601(),
                parser: PARSER_VERSION.to_string(),
                schema_version: SCHEMA_VERSION.to_string(),
                source_hash: sha256_hex(raw),
                transformations,
            },
        })
    }

    /// Writes the normalized spectrum as CSV.
    pub fn save_normalized_csv(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        self.spectrum.to_csv(path)
    }

    /// Writes the full import (spectrum, metadata and provenance) as JSON.
    pub fn save_json(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(File::create(path)?, self)?;
        Ok(())
    }

    /// Loads a previously saved import from JSON.
    pub fn load_json(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        Ok(serde_json::from_reader(File::open(path)?)?)
    }

    /// Number of duplicated frequencies consolidated during ingestion.
    pub fn duplicate_count(&self) -> usize {
        self.provenance
            .transformations
            .iter()
            .filter(|entry| entry.operation.starts_with("duplicate_frequency"))
            .count()
    }

    /// SHA-256 of the raw input bytes.
    pub fn source_hash(&self) -> &str {
        &self.provenance.source_hash
    }
}

/// True when the data looks like a capacitive arc stored with `Z'' > 0`.
fn detect_capacitive_positive(points: &[Point]) -> bool {
    let positive =
        points.iter().filter(|point| point.z_im > 0.0).count() as f64 / points.len() as f64;
    if positive < 0.9 {
        return false;
    }
    // Capacitive arcs have larger |Z''| at low frequency than at high frequency.
    let mut sorted = points.to_vec();
    sorted.sort_by(|a, b| a.frequency_hz.total_cmp(&b.frequency_hz));
    let quarter = (sorted.len() / 4).max(1);
    let low = median_abs_im(&sorted[..quarter]);
    let high = median_abs_im(&sorted[sorted.len() - quarter..]);
    low > high
}

fn median_abs_im(points: &[Point]) -> f64 {
    let mut values = points
        .iter()
        .map(|point| point.z_im.abs())
        .collect::<Vec<_>>();
    values.sort_by(f64::total_cmp);
    values[values.len() / 2]
}

/// Consolidates adjacent duplicated frequencies according to the policy.
fn consolidate_duplicates(
    points: Vec<Point>,
    config: &IngestConfig,
) -> anyhow::Result<(Vec<Point>, Vec<Transformation>)> {
    let tolerance = config.duplicate_relative_tolerance.max(0.0);
    let mut groups: Vec<Vec<(usize, Point)>> = Vec::new();
    for (index, point) in points.into_iter().enumerate() {
        let merge = groups.last().is_some_and(|group| {
            let last = group.last().expect("non-empty group").1.frequency_hz;
            (point.frequency_hz - last).abs() <= tolerance * last.abs().max(f64::MIN_POSITIVE)
        });
        if merge {
            groups
                .last_mut()
                .expect("checked above")
                .push((index, point));
        } else {
            groups.push(vec![(index, point)]);
        }
    }

    let mut out = Vec::with_capacity(groups.len());
    let mut transformations = Vec::new();
    for group in groups {
        if group.len() == 1 {
            out.push(group[0].1);
            continue;
        }
        if config.duplicates == DuplicatePolicy::Error {
            anyhow::bail!(
                "duplicate frequency {} Hz (indices {}..)",
                group[0].1.frequency_hz,
                group[0].0
            );
        }
        let frequency_hz = group[0].1.frequency_hz;
        match config.duplicates {
            DuplicatePolicy::KeepFirst => out.push(group[0].1),
            DuplicatePolicy::Average => {
                let count = group.len() as f64;
                let z_re = group.iter().map(|(_, point)| point.z_re).sum::<f64>() / count;
                let z_im = group.iter().map(|(_, point)| point.z_im).sum::<f64>() / count;
                out.push(Point {
                    frequency_hz,
                    z_re,
                    z_im,
                });
            }
            DuplicatePolicy::Error => unreachable!("handled above"),
        }
        for (index, point) in &group[1..] {
            transformations.push(Transformation {
                operation: match config.duplicates {
                    DuplicatePolicy::Average => "duplicate_frequency_averaged",
                    _ => "duplicate_frequency_removed",
                }
                .to_string(),
                original_index: Some(*index),
                frequency_hz: Some(point.frequency_hz),
                reason: format!("relative difference below {tolerance}"),
            });
        }
    }
    Ok((out, transformations))
}

/// SHA-256 of `bytes` in lowercase hexadecimal.
pub fn sha256_hex(bytes: &[u8]) -> String {
    let digest = Sha256::digest(bytes);
    let mut out = String::with_capacity(64);
    for byte in digest {
        out.push_str(&format!("{byte:02x}"));
    }
    out
}

/// Current UTC time in ISO 8601 (`YYYY-MM-DDTHH:MM:SSZ`).
pub fn now_iso8601() -> String {
    let seconds = std::time::SystemTime::now()
        .duration_since(std::time::UNIX_EPOCH)
        .map_or(0, |duration| duration.as_secs());
    let days = (seconds / 86_400) as i64;
    let remainder = seconds % 86_400;
    let (year, month, day) = civil_from_days(days);
    format!(
        "{year:04}-{month:02}-{day:02}T{:02}:{:02}:{:02}Z",
        remainder / 3600,
        (remainder % 3600) / 60,
        remainder % 60
    )
}

/// Days since the Unix epoch to a civil date (Howard Hinnant's algorithm).
fn civil_from_days(days: i64) -> (i64, u32, u32) {
    let z = days + 719_468;
    let era = if z >= 0 { z } else { z - 146_096 } / 146_097;
    let day_of_era = (z - era * 146_097) as u64;
    let year_of_era =
        (day_of_era - day_of_era / 1460 + day_of_era / 36_524 - day_of_era / 146_096) / 365;
    let year = year_of_era as i64 + era * 400;
    let day_of_year = day_of_era - (365 * year_of_era + year_of_era / 4 - year_of_era / 100);
    let month_prime = (5 * day_of_year + 2) / 153;
    let day = (day_of_year - (153 * month_prime + 2) / 5 + 1) as u32;
    let month = if month_prime < 10 {
        month_prime + 3
    } else {
        month_prime - 9
    } as u32;
    (if month <= 2 { year + 1 } else { year }, month, day)
}
