//! Offline loading and serialization of the native Top-5 aggregate.

use super::{AggregatedTop5, ConfidenceSet, ModelSetDecision, SeedEvidence};
use crate::report::model::ResultSchema;
use anyhow::{Context, Result};
use serde::{Deserialize, Serialize};
use std::path::{Path, PathBuf};

/// One report file that could not be parsed.
#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub struct SkippedReport {
    pub path: String,
    pub reason: String,
}

/// One parsed report together with the source directory that produced it.
#[derive(Clone, Debug, PartialEq)]
pub struct LoadedReport {
    /// Path of the `report.json` file.
    pub source_path: String,
    /// Human-readable label: the parent directory name, or the file stem.
    pub label: String,
    /// Parsed the result contract report.
    pub report: ResultSchema,
}

/// Reports loaded from a file or directory, with parse failures preserved.
#[derive(Clone, Debug, Default)]
pub struct LoadedReports {
    pub reports: Vec<LoadedReport>,
    pub skipped: Vec<SkippedReport>,
}

/// Descriptive decision block for one spectrum in the aggregate.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SpectrumModelSet {
    pub spectrum_id: String,
    pub dataset_hash: String,
    pub confidence_set: ConfidenceSet,
    pub model_set_decision: ModelSetDecision,
}

/// Aggregated analysis document written by `eis aggregate-top5`.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5AnalysisReport {
    pub schema_version: String,
    pub engine: String,
    pub spectra: Vec<AggregatedTop5>,
    /// Optional descriptive decision for each aggregated spectrum.
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub decisions: Vec<SpectrumModelSet>,
    pub skipped: Vec<SkippedReport>,
}

impl Top5AnalysisReport {
    /// Aggregates every loaded report and keeps the skipped-file inventory.
    pub fn from_loaded(loaded: LoadedReports, k: usize) -> Self {
        let mut groups: std::collections::BTreeMap<
            (String, String),
            (Vec<SeedEvidence>, ResultSchema),
        > = std::collections::BTreeMap::new();
        for loaded_report in loaded.reports {
            let report = loaded_report.report;
            let label = if loaded_report.label.is_empty() {
                if report.spectrum_id.is_empty() {
                    report.run_id.clone()
                } else {
                    report.spectrum_id.clone()
                }
            } else {
                loaded_report.label
            };
            groups
                .entry((label, report.dataset_hash.clone()))
                .or_insert_with(|| (Vec::new(), report.clone()))
                .0
                .push(SeedEvidence::from_report(&report));
        }
        let mut decisions = Vec::with_capacity(groups.len());
        let spectra = groups
            .into_iter()
            .map(|((label, dataset_hash), (evidence, representative))| {
                let aggregate =
                    AggregatedTop5::from_evidence(label, dataset_hash.clone(), &evidence, k);
                let data_valid = representative.decision.data_valid.unwrap_or_else(|| {
                    let reason = representative
                        .decision
                        .reason
                        .as_deref()
                        .unwrap_or("")
                        .to_lowercase();
                    !(reason.contains("quality") || reason.contains("lin-kk"))
                });
                let absolute_limit = representative
                    .decision
                    .effective_max_relative_rmse
                    .unwrap_or(0.1);
                let train_sufficient = representative
                    .split
                    .as_ref()
                    .and_then(|split| split.train_sufficiency.as_ref())
                    .is_none_or(|report| report.is_usable());
                let (confidence_set, model_set_decision) =
                    crate::report::model::model_set::decision_for_spectrum(
                        &representative,
                        &aggregate,
                        data_valid,
                        train_sufficient,
                        absolute_limit,
                    );
                decisions.push(SpectrumModelSet {
                    spectrum_id: aggregate.spectrum_id.clone(),
                    dataset_hash,
                    confidence_set,
                    model_set_decision,
                });
                aggregate
            })
            .collect();
        Self {
            schema_version: "1.1.0".to_string(),
            engine: format!("eis-pipeline {}", env!("CARGO_PKG_VERSION")),
            spectra,
            decisions,
            skipped: loaded.skipped,
        }
    }

    /// Writes the document as pretty JSON.
    ///
    /// # Errors
    ///
    /// Fails when the file cannot be created or serialized.
    pub fn write_json(&self, path: impl AsRef<Path>) -> Result<()> {
        let file = std::fs::File::create(path.as_ref())
            .with_context(|| format!("creating {}", path.as_ref().display()))?;
        serde_json::to_writer_pretty(file, self)
            .with_context(|| format!("writing {}", path.as_ref().display()))?;
        Ok(())
    }

    /// Human-readable summary with one row per spectrum.
    pub fn to_markdown(&self) -> String {
        let mut lines = vec![
            "# Native Top-5 aggregate".to_string(),
            String::new(),
            format!(
                "**Spectra:** {}; **skipped reports:** {}; **engine:** {}",
                self.spectra.len(),
                self.skipped.len(),
                self.engine
            ),
            String::new(),
            "| spectrum | dataset | runs | modal top-1 | frequency | mean Jaccard | unique fingerprints | models | held-out RMSE best/median/worst | Pareto |"
                .to_string(),
            "| --- | --- | ---: | --- | ---: | ---: | ---: | ---: | --- | ---: |".to_string(),
        ];
        for spectrum in &self.spectra {
            let dataset = spectrum
                .dataset_hash
                .get(..12)
                .unwrap_or(&spectrum.dataset_hash);
            let prediction = &spectrum.prediction;
            let prediction = format!(
                "{}/{}/{}",
                number(prediction.best_mean_relative_rmse),
                number(prediction.median_mean_relative_rmse),
                number(prediction.worst_mean_relative_rmse)
            );
            lines.push(format!(
                "| {} | `{}` | {} | {} | {} | {} | {} | {} | {} | {} |",
                spectrum.spectrum_id,
                dataset,
                spectrum.stability.runs,
                spectrum.stability.modal_top1.as_deref().unwrap_or("—"),
                spectrum
                    .stability
                    .modal_top1_frequency
                    .map_or("—".to_string(), |value| format!("{value:.3}")),
                spectrum
                    .stability
                    .mean_jaccard
                    .map_or("—".to_string(), |value| format!("{value:.3}")),
                spectrum.stability.unique_fingerprints,
                spectrum.models.len(),
                prediction,
                spectrum.pareto_front.len()
            ));
        }
        if !self.skipped.is_empty() {
            lines.push(String::new());
            lines.push("## Skipped reports".to_string());
            lines.push(String::new());
            for skipped in &self.skipped {
                lines.push(format!("- `{}`: {}", skipped.path, skipped.reason));
            }
        }
        lines.push(String::new());
        lines.join("\n")
    }
}

/// Loads `report.json` files from a file or a directory tree.
///
/// Hidden directories and `target`, `node_modules` and `.git` are skipped, so
/// pointing the command at a repository does not scan build output. Parse
/// failures are returned in `skipped`; they do not abort the aggregation.
///
/// # Errors
///
/// Fails when the input path does not exist or a directory cannot be read.
pub fn load_reports(input: impl AsRef<Path>) -> Result<LoadedReports> {
    let mut paths = Vec::new();
    collect_paths(input.as_ref(), &mut paths)?;
    paths.sort();
    let mut loaded = LoadedReports::default();
    for path in paths {
        match std::fs::read_to_string(&path) {
            Ok(text) => match serde_json::from_str::<ResultSchema>(&text) {
                Ok(report) => loaded.reports.push(LoadedReport {
                    source_path: path.display().to_string(),
                    label: label_for(&path),
                    report,
                }),
                Err(error) => loaded.skipped.push(SkippedReport {
                    path: path.display().to_string(),
                    reason: error.to_string(),
                }),
            },
            Err(error) => loaded.skipped.push(SkippedReport {
                path: path.display().to_string(),
                reason: error.to_string(),
            }),
        }
    }
    Ok(loaded)
}

/// Formats an optional metric for the Markdown table.
fn number(value: Option<f64>) -> String {
    value.map_or_else(|| "—".to_string(), |value| format!("{value:.4}"))
}

fn label_for(path: &Path) -> String {
    path.parent()
        .and_then(Path::file_name)
        .or_else(|| path.file_stem())
        .map(|name| name.to_string_lossy().to_string())
        .unwrap_or_default()
}

fn collect_paths(path: &Path, out: &mut Vec<PathBuf>) -> Result<()> {
    let metadata =
        std::fs::metadata(path).with_context(|| format!("reading input {}", path.display()))?;
    if metadata.is_file() {
        out.push(path.to_path_buf());
        return Ok(());
    }
    if !metadata.is_dir() {
        return Ok(());
    }
    let mut entries = std::fs::read_dir(path)
        .with_context(|| format!("reading directory {}", path.display()))?
        .collect::<std::io::Result<Vec<_>>>()
        .with_context(|| format!("reading directory {}", path.display()))?;
    entries.sort_by_key(|entry| entry.file_name());
    for entry in entries {
        let file_type = entry.file_type()?;
        if file_type.is_symlink() {
            continue;
        }
        let name = entry.file_name();
        let name = name.to_string_lossy();
        if name == ".git" || name == "target" || name == "node_modules" {
            continue;
        }
        if file_type.is_dir() {
            collect_paths(&entry.path(), out)?;
        } else if name == "report.json" {
            out.push(entry.path());
        }
    }
    Ok(())
}
