//! The analysis behind the Python functions; no Python types in this module.

use std::collections::HashMap;
use std::fmt::Write as _;

use anyhow::Context;
use eis_core::ingest::IngestConfig;
use eis_core::ImportedSpectrum;
use eis_pipeline::{AnalysisConfig, AnalysisMode, AnalysisReport};
use serde_json::{json, Map, Value};

/// Run options the Python layer may set.
pub struct Options {
    config: AnalysisConfig,
}

impl Options {
    /// Builds the configuration of a mode, with optional multistart budget and
    /// seed; `extended_diffusion` enables the extended distributed elements.
    ///
    /// # Errors
    ///
    /// Fails on an unknown mode or a zero multistart budget.
    pub fn new(
        mode: &str,
        multistarts: Option<usize>,
        seed: Option<u64>,
        extended_diffusion: bool,
    ) -> anyhow::Result<Self> {
        let mode = match mode {
            "diagnose" => AnalysisMode::Diagnose,
            "quick" => AnalysisMode::Quick,
            "full" => AnalysisMode::Full,
            other => anyhow::bail!("mode must be diagnose, quick or full, not {other:?}"),
        };
        let mut config = AnalysisConfig::for_mode(mode);
        // `eis analyze` always enables the structural enumeration (its
        // `--no-structural` flag is the only way off), while the library preset
        // disables it in quick mode. Follow the CLI so both entry points agree.
        config.structural_search = true;
        if let Some(value) = multistarts {
            anyhow::ensure!(value > 0, "multistarts must be greater than zero");
            config.fitting.multistarts = value;
        }
        if let Some(value) = seed {
            config.fitting.seed = value;
        }
        config.extended_diffusion = extended_diffusion;
        Ok(Self { config })
    }
}

/// Analyses arrays by going through the same ingestion as a CSV file.
///
/// # Errors
///
/// Fails when the spectrum is invalid or the analysis cannot run.
pub fn from_arrays(
    frequency_hz: &[f64],
    z_re: &[f64],
    z_im: &[f64],
    options: &Options,
) -> anyhow::Result<String> {
    let mut text = String::from("frequency_hz,z_re,z_im\n");
    for ((frequency, re), im) in frequency_hz.iter().zip(z_re).zip(z_im) {
        // `{:?}` keeps full f64 precision and prints non-finite values, which ingestion rejects.
        writeln!(text, "{frequency:?},{re:?},{im:?}")?;
    }
    let imported = ImportedSpectrum::from_csv_str(&text, "arrays.csv", &IngestConfig::default())
        .context("invalid spectrum")?;
    analyse(&imported, &options.config)
}

/// Analyses a file with the metadata sidecar rules of the CLI.
///
/// # Errors
///
/// Fails when the file cannot be ingested or the analysis cannot run.
pub fn from_file(path: &str, options: &Options) -> anyhow::Result<String> {
    let imported = eis_pipeline::load_imported(path, &options.config)
        .with_context(|| format!("could not read {path}"))?;
    analyse(&imported, &options.config)
}

fn analyse(imported: &ImportedSpectrum, config: &AnalysisConfig) -> anyhow::Result<String> {
    let report = eis_pipeline::analyze(imported, config)?;
    let schema = serde_json::to_value(report.schema())?;
    let top5: Vec<&str> = schema["ranking"]["raw_top5"]["models"]
        .as_array()
        .map(|models| {
            models
                .iter()
                .filter_map(|m| m["circuit"].as_str())
                .collect()
        })
        .unwrap_or_default();
    let bundle = json!({
        "report": schema,
        "spectrum": imported
            .spectrum
            .points
            .iter()
            .map(|p| json!([p.frequency_hz, p.z_re, p.z_im]))
            .collect::<Vec<_>>(),
        "curves": curves(&report, imported, &top5),
    });
    Ok(serde_json::to_string(&bundle)?)
}

/// Model impedance of each raw Top-5 circuit: the observed value minus its residual.
fn curves(report: &AnalysisReport, imported: &ImportedSpectrum, circuits: &[&str]) -> Value {
    let observed: HashMap<u64, (f64, f64)> = imported
        .spectrum
        .points
        .iter()
        .map(|p| (p.frequency_hz.to_bits(), (p.z_re, p.z_im)))
        .collect();
    let mut out = Map::new();
    for circuit in circuits {
        let Some(fit) = report.fits.iter().find(|fit| fit.circuit == *circuit) else {
            continue;
        };
        let points: Vec<Value> = fit
            .residuals
            .iter()
            .filter_map(|r| {
                let (re, im) = observed.get(&r.frequency_hz.to_bits())?;
                Some(json!([
                    r.frequency_hz,
                    re - r.residual_re,
                    im - r.residual_im
                ]))
            })
            .collect();
        out.insert((*circuit).to_string(), Value::Array(points));
    }
    Value::Object(out)
}
