//! Reference-standard calibration at the pipeline boundary.

use crate::config::AnalysisConfig;
use crate::report::model::CalibrationEvidence;
use eis_core::ingest::ImportedSpectrum;
use eis_fit::calibration::ComplexGain;
use eis_fit::fixture::FixtureModel;
use serde::Deserialize;
use std::path::Path;

#[derive(Debug, Deserialize)]
struct FixtureFile {
    gain_re: f64,
    gain_im: f64,
    inductance_h: f64,
    capacitance_f: f64,
}

/// Applies the fixture to every point of the imported spectrum and returns
/// the evidence block. The original file is not modified.
pub(super) fn apply(
    imported: &mut ImportedSpectrum,
    path: &Path,
) -> anyhow::Result<CalibrationEvidence> {
    let fixture: FixtureFile = serde_json::from_slice(&std::fs::read(path)?)?;
    let model = FixtureModel {
        gain: ComplexGain {
            re: fixture.gain_re,
            im: fixture.gain_im,
        },
        inductance_h: fixture.inductance_h,
        capacitance_f: fixture.capacitance_f,
        rss: 0.0,
        iterations: 0,
    };
    for point in &mut imported.spectrum.points {
        let value = model.deembed(point.z(), point.frequency_hz);
        point.z_re = value.re;
        point.z_im = value.im;
    }
    Ok(CalibrationEvidence {
        source: path.display().to_string(),
        identifiable: true,
        reason: "applied".to_string(),
        gain_re: Some(fixture.gain_re),
        gain_im: Some(fixture.gain_im),
        gain_magnitude: Some(model.gain.magnitude()),
        gain_phase_deg: Some(model.gain.phase_deg()),
        inductance_h: Some(fixture.inductance_h),
        capacitance_f: Some(fixture.capacitance_f),
        n_points: imported.spectrum.points.len(),
    })
}

/// Returns the spectrum to analyse and the calibration evidence.
///
/// - a fixture: de-embed and mark `identifiable = true`;
/// - no fixture and `require_calibration`: keep the data and mark
///   `identifiable = false`, so the model-set state is
///   `CalibrationNotIdentifiable`;
/// - no fixture and no requirement: `None`, the default path.
pub(super) fn calibrate_imported(
    imported: &ImportedSpectrum,
    config: &AnalysisConfig,
) -> anyhow::Result<(ImportedSpectrum, Option<CalibrationEvidence>)> {
    let mut current = imported.clone();
    if let Some(path) = &config.calibration {
        let evidence = apply(&mut current, path)?;
        return Ok((current, Some(evidence)));
    }
    if config.require_calibration {
        return Ok((
            current,
            Some(CalibrationEvidence {
                source: String::new(),
                identifiable: false,
                reason: "no_fixture".to_string(),
                gain_re: None,
                gain_im: None,
                gain_magnitude: None,
                gain_phase_deg: None,
                inductance_h: None,
                capacitance_f: None,
                n_points: imported.spectrum.points.len(),
            }),
        ));
    }
    Ok((current, None))
}
