//! Auditable artifact set of a run (production gate D5.1).
//!
//! `write_artifacts` splits the consolidated report into the twelve the legacy report files
//! the gate requires plus the versioned `report.json`, so a run can be
//! audited file by file:
//! `normalized_spectrum.csv`, `quality_report.json`, `kk_residuals.csv`,
//! `drt.json`, `ml_predictions.json`, `candidates.json`, `fits/`,
//! `uncertainty/`, `final_report.json`, `final_report.md`, `run_config.yaml`,
//! `run_manifest.json` and `report.json`.

use crate::config::{AnalysisConfig, ArtifactLevel};
use crate::report::AnalysisReport;
use eis_core::Spectrum;
use std::fmt::Write as _;
use std::path::Path;

/// Writes `kk_residuals.csv`: the per-point Lin-KK relative residual and the
/// fitted model.
///
/// Reused by the full artifact set, by the diagnostic mode and by the gate
/// D3.1 physics-rejection contingency.
pub fn write_kk_residuals(report: &AnalysisReport, output: &Path) -> anyhow::Result<()> {
    let mut kk = String::from("frequency_hz,relative_residual,z_fit_re,z_fit_im\n");
    for point in &report.lin_kk.points {
        let _ = writeln!(
            kk,
            "{},{},{},{}",
            point.frequency_hz, point.relative_residual, point.z_fit_re, point.z_fit_im
        );
    }
    std::fs::write(output.join("kk_residuals.csv"), kk)?;
    Ok(())
}

/// Writes the auditable artifact set of `report` into `output`.
///
/// `spectrum` is the ingested (sorted, unit- and sign-normalized) spectrum the
/// run analyzed; it becomes `normalized_spectrum.csv`. A physics rejection
/// (Lin-KK `fail`, gate D3.1) exports only `kk_residuals.csv` plus the
/// diagnosis (`final_report.json`/`md`). `config.artifacts` selects the full
/// set or the report pair; `--trace` adds `trace.json` in both cases.
///
/// # Errors
///
/// Fails when a file or directory cannot be created or serialized.
pub fn write_artifacts(
    report: &AnalysisReport,
    spectrum: &Spectrum,
    output: &Path,
    config: &AnalysisConfig,
) -> anyhow::Result<()> {
    std::fs::create_dir_all(output)?;
    if report.decision.abstain && report.lin_kk.status == "fail" {
        write_kk_residuals(report, output)?;
        report.save_json(output.join("final_report.json"))?;
        report.save_schema_json(output.join("report.json"))?;
        report.save_markdown(output.join("final_report.md"))?;
        write_trace(report, output)?;
        return Ok(());
    }
    if config.artifacts == ArtifactLevel::Report {
        report.save_json(output.join("final_report.json"))?;
        report.save_schema_json(output.join("report.json"))?;
        report.save_markdown(output.join("final_report.md"))?;
        write_trace(report, output)?;
        return Ok(());
    }
    let mut csv = String::from("frequency_hz,z_re,z_im\n");
    for point in &spectrum.points {
        let _ = writeln!(csv, "{},{},{}", point.frequency_hz, point.z_re, point.z_im);
    }
    std::fs::write(output.join("normalized_spectrum.csv"), csv)?;
    write_json(&output.join("quality_report.json"), &report.quality)?;
    write_kk_residuals(report, output)?;
    write_json(&output.join("drt.json"), &report.drt)?;
    write_json(&output.join("ml_predictions.json"), &report.ml)?;
    write_json(&output.join("candidates.json"), &report.ranked)?;
    let fits = output.join("fits");
    std::fs::create_dir_all(&fits)?;
    for (index, fit) in report.fits.iter().enumerate() {
        write_json(
            &fits.join(format!("{index:02}-{}.json", sanitize(&fit.circuit))),
            fit,
        )?;
    }
    let uncertainty = output.join("uncertainty");
    std::fs::create_dir_all(&uncertainty)?;
    write_json(&uncertainty.join("report.json"), &report.uncertainty)?;
    report.save_json(output.join("final_report.json"))?;
    report.save_schema_json(output.join("report.json"))?;
    report.save_markdown(output.join("final_report.md"))?;
    std::fs::write(output.join("run_config.yaml"), run_config_yaml(config))?;
    write_json(&output.join("run_manifest.json"), &report.manifest)?;
    write_trace(report, output)?;
    Ok(())
}

/// Writes `trace.json` when the run recorded a decision trace.
fn write_trace(report: &AnalysisReport, output: &Path) -> anyhow::Result<()> {
    if let Some(trace) = &report.trace {
        write_json(&output.join("trace.json"), trace)?;
    }
    Ok(())
}

fn write_json<T: serde::Serialize>(path: &Path, value: &T) -> anyhow::Result<()> {
    std::fs::write(path, serde_json::to_string_pretty(value)?)?;
    Ok(())
}

/// Filesystem-safe fragment of a circuit expression.
fn sanitize(name: &str) -> String {
    name.chars()
        .map(|character| {
            if character.is_ascii_alphanumeric() {
                character
            } else {
                '_'
            }
        })
        .collect()
}

/// Minimal YAML of the decision-relevant run configuration.
fn run_config_yaml(config: &AnalysisConfig) -> String {
    let mut yaml = String::new();
    let _ = writeln!(yaml, "mode: {:?}", config.mode);
    let _ = writeln!(yaml, "top_k: {}", config.top_k);
    let _ = writeln!(yaml, "max_candidates: {}", config.max_candidates);
    let _ = writeln!(yaml, "run_uncertainty: {}", config.run_uncertainty);
    let _ = writeln!(yaml, "trace: {}", config.trace);
    let _ = writeln!(yaml, "artifacts: {:?}", config.artifacts);
    let _ = writeln!(yaml, "structural_search: {}", config.structural_search);
    let _ = writeln!(yaml, "neighbour_search: {}", config.neighbour_search);
    let _ = writeln!(yaml, "nesting_repair: {}", config.nesting_repair);
    let _ = writeln!(yaml, "effective_sample: {:?}", config.effective_sample);
    let _ = writeln!(yaml, "error_model: {:?}", config.error_model);
    let _ = writeln!(
        yaml,
        "effective_fraction_floor: {}",
        config.effective_fraction_floor
    );
    let _ = writeln!(
        yaml,
        "nominal_small_sample: {}",
        config.nominal_small_sample
    );
    let _ = writeln!(yaml, "max_elements: {}", config.max_elements);
    let _ = writeln!(
        yaml,
        "abstain_on_ml_disagreement: {}",
        config.abstain_on_ml_disagreement
    );
    let _ = writeln!(
        yaml,
        "model_path: {}",
        path_yaml(config.model_path.as_deref())
    );
    let _ = writeln!(
        yaml,
        "metadata_path: {}",
        path_yaml(config.metadata_path.as_deref())
    );
    let _ = writeln!(
        yaml,
        "reference_expression: {}",
        match config.reference_expression.as_deref() {
            Some(expression) => format!("\"{expression}\""),
            None => "null".to_string(),
        }
    );
    yaml.push_str("thresholds:\n");
    let _ = writeln!(yaml, "  kk_pass_rms: {}", config.kk.pass_rms);
    let _ = writeln!(yaml, "  kk_pass_low_rms: {}", config.kk.pass_low_rms);
    let _ = writeln!(yaml, "  kk_conditional_rms: {}", config.kk.conditional_rms);
    let _ = writeln!(yaml, "  min_delta_aicc: {}", config.decision.min_delta_aicc);
    let _ = writeln!(
        yaml,
        "  resolved_delta_aicc: {}",
        config.decision.resolved_delta_aicc
    );
    let _ = writeln!(
        yaml,
        "  max_relative_rmse: {}",
        config.decision.max_relative_rmse
    );
    yaml
}

fn path_yaml(path: Option<&Path>) -> String {
    match path {
        Some(path) => format!("\"{}\"", path.display()),
        None => "null".to_string(),
    }
}

/// Maximum absolute deviation between the fitted parameters and the residual
/// points of two runs (the gate's `<= 1e-12` reproducibility check).
///
/// Fits are matched by their circuit expression; a circuit missing from the
/// candidate run is skipped.
pub fn max_deviation(reference: &AnalysisReport, candidate: &AnalysisReport) -> f64 {
    let mut deviation = 0.0f64;
    for reference_fit in &reference.fits {
        let Some(candidate_fit) = candidate
            .fits
            .iter()
            .find(|fit| fit.circuit == reference_fit.circuit)
        else {
            continue;
        };
        for (left, right) in reference_fit
            .parameters
            .iter()
            .zip(&candidate_fit.parameters)
        {
            deviation = deviation.max((left.value - right.value).abs());
        }
        for (left, right) in reference_fit.residuals.iter().zip(&candidate_fit.residuals) {
            deviation = deviation.max((left.frequency_hz - right.frequency_hz).abs());
            deviation = deviation.max((left.residual_re - right.residual_re).abs());
            deviation = deviation.max((left.residual_im - right.residual_im).abs());
        }
    }
    deviation
}
