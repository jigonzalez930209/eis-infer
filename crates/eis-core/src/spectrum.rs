//! Impedance spectra and their CSV input/output.

use num_complex::Complex64;
use serde::{Deserialize, Serialize};
use std::path::Path;

/// Experimental point of a spectrum: frequency and complex impedance.
///
/// Convention: frequencies in Hz and capacitive arcs with `z_im < 0`.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct Point {
    pub frequency_hz: f64,
    pub z_re: f64,
    pub z_im: f64,
}

impl Point {
    /// Complex impedance `Z = z_re + j·z_im`.
    pub fn z(&self) -> Complex64 {
        Complex64::new(self.z_re, self.z_im)
    }
}

/// Impedance spectrum with at least 4 valid points.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Spectrum {
    pub points: Vec<Point>,
}

impl Spectrum {
    /// Validates and builds a spectrum.
    ///
    /// # Errors
    ///
    /// Fails if there are fewer than 4 points, if any frequency is not finite
    /// or not strictly positive, or if `z_re`/`z_im` is not finite.
    pub fn new(points: Vec<Point>) -> anyhow::Result<Self> {
        if points.len() < 4 {
            anyhow::bail!("at least 4 points are required");
        }
        if points.iter().any(|p| {
            !p.frequency_hz.is_finite()
                || p.frequency_hz <= 0.0
                || !p.z_re.is_finite()
                || !p.z_im.is_finite()
        }) {
            anyhow::bail!("invalid data");
        }
        Ok(Self { points })
    }

    /// Reads a CSV with header `frequency_hz,z_re,z_im`.
    ///
    /// The file is validated with [`Spectrum::new`].
    pub fn from_csv(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        let mut reader = csv::Reader::from_path(path)?;
        let mut points = Vec::new();
        for row in reader.deserialize() {
            points.push(row?);
        }
        Self::new(points)
    }

    /// Writes the spectrum to CSV with the same columns as [`Spectrum::from_csv`].
    pub fn to_csv(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        let mut writer = csv::Writer::from_path(path)?;
        for point in &self.points {
            writer.serialize(point)?;
        }
        writer.flush()?;
        Ok(())
    }
}
