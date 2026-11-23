//! Analysis report and its JSON/Markdown serialization.

use crate::config::RunManifest;
use crate::hints::HintReport;
use crate::report::model::analysis::{PredictionMetrics, Top5PredictionEnvelope};
use crate::report::model::CalibrationEvidence;
use crate::trace::Trace;
use eis_core::ingest::SpectrumMetadata;
use eis_core::split::FrequencySplitPlan;
use eis_fit::decision::Decision;
use eis_fit::drt::DrtReport;
use eis_fit::fitting::{FitDiagnostics, FitResult};
use eis_fit::kk::KkReport;
use eis_fit::quality::{QualityReport, TrainSufficiencyReport};
use eis_fit::stats::RankedCandidate;
use eis_fit::uncertainty::UncertaintyReport;
use serde::{Deserialize, Serialize};

mod markdown;
pub mod model;
use std::path::Path;

/// One ML class proposal.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MlPrediction {
    pub class: String,
    pub circuit: String,
    pub probability: f32,
}

/// ML proposal summary.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MlProposal {
    pub predictions: Vec<MlPrediction>,
    /// Shannon entropy of the class distribution (nats).
    pub entropy: f32,
    pub top_k: Vec<String>,
}

/// Input summary.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct InputSummary {
    pub file_name: String,
    pub source_hash: String,
    pub point_count: usize,
    pub frequency_min_hz: f64,
    pub frequency_max_hz: f64,
}

/// Split plan and its held-out evaluation for one run.
///
/// The selected model is fitted on `plan.train_indices` only. The test points
/// are used after the decision to report `test_relative_rmse`; they never
/// enter candidate generation, fitting or selection.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SplitEvidence {
    pub plan: FrequencySplitPlan,
    pub train_points: usize,
    pub test_points: usize,
    /// The fit used the training indices only.
    pub strict_train_only: bool,
    /// The selected model was evaluated on the held-out frequencies.
    pub test_evaluated: bool,
    /// `sqrt(mean(|Z_pred - Z_obs|^2 / |Z_obs|^2))` on the test points.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub test_relative_rmse: Option<f64>,
    /// Pointwise envelope of the raw Top-K models on the test frequencies.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_prediction: Option<Top5PredictionEnvelope>,
    /// Pointwise envelope of the support set only: the raw Top-K models
    /// within the support window
    /// ([`crate::report::model::analysis::SUPPORT_WINDOW`]) of the
    /// best AICc. The decision reads this one; `top5_prediction` stays the
    /// descriptive disagreement of the whole Top-K.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub support_prediction: Option<Top5PredictionEnvelope>,
    /// Per-model pointwise metrics on the held-out frequencies.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub prediction: Option<PredictionMetrics>,
    /// Metrics of each raw Top-K model, when available.
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub top5_metrics: Vec<ModelPredictionMetrics>,
    /// Pointwise absolute relative residuals of the selected model on the test
    /// points, in stored order.
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub test_relative_residuals: Vec<f64>,
    /// Best relative RMSE among the raw Top-K models on the held-out points.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_best_relative_rmse: Option<f64>,
    /// Median relative RMSE among the raw Top-K models.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_median_relative_rmse: Option<f64>,
    /// Worst relative RMSE among the raw Top-K models.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_worst_relative_rmse: Option<f64>,
    /// Median Top-K RMSE minus the selected model RMSE.
    ///
    /// Positive means the selected model beats the median competitor; negative
    /// means the policy promoted a model that is worse out of sample.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top1_advantage: Option<f64>,
    /// Structural sufficiency of the training subset (the current contract).
    ///
    /// Describes the split, not the measurement: an insufficient subset is a
    /// property of the experiment and must never be reported as invalid data.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub train_sufficiency: Option<TrainSufficiencyReport>,
    /// Scope of the quality report (the current contract marker).
    #[serde(default = "full_measurement_scope")]
    pub qc_scope: String,
    /// Scope of candidate generation, fitting and selection (the current contract marker).
    #[serde(default = "train_only_scope")]
    pub modeling_scope: String,
}

pub(crate) fn full_measurement_scope() -> String {
    "full_measurement".to_string()
}

pub(crate) fn train_only_scope() -> String {
    "train_only".to_string()
}

/// One Top-5 model and its per-model uncertainty analysis.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5UncertaintyEntry {
    pub circuit: String,
    pub canonical: String,
    pub class: String,
    pub rank_raw: usize,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub report: Option<UncertaintyReport>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub error: Option<String>,
}

/// Per-model profile/bootstrap of the raw Top-5.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Top5Uncertainty {
    pub models: Vec<Top5UncertaintyEntry>,
}

/// Prediction metrics of one raw Top-K model on the held-out frequencies.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ModelPredictionMetrics {
    /// Candidate name, as emitted in `RankedModel::name`.
    pub model: String,
    /// Commutative canonical signature of the model, when the writer knew it.
    ///
    /// Reports written before the field existed omit it; consumers then fall
    /// back to resolving `model` against the stored ranking.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub canonical: Option<String>,
    pub metrics: PredictionMetrics,
}

/// Complete analysis report.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct AnalysisReport {
    pub run_id: String,
    pub input: InputSummary,
    /// Experimental metadata from the sidecar.
    pub metadata: SpectrumMetadata,
    /// Quality of the ingested measurement.
    ///
    /// Always computed on the full imported spectrum, including when a
    /// frequency split is active: the split removes points on purpose, so it
    /// must not be reported as missing frequencies or robust outliers. Use
    /// `split.train_points` / `split.test_points` for the analysed partition.
    pub quality: QualityReport,
    pub lin_kk: KkReport,
    pub drt: DrtReport,
    pub ml: Option<MlProposal>,
    /// Ranked candidates (valid first, then discarded).
    pub ranked: Vec<RankedCandidate>,
    /// Fits that converged, in candidate-generation order (failed candidates
    /// are omitted and reported as warnings).
    pub fits: Vec<FitResult>,
    /// Per-candidate multistart diagnostics, index-aligned with `fits`.
    ///
    /// These records are large (one row per start), so the legacy report does not serialize
    /// them; `report.json` carries the selected candidate's summary.
    #[serde(skip)]
    pub fit_diagnostics: Vec<Option<FitDiagnostics>>,
    /// Uncertainty analysis of the selected candidate (full mode).
    pub uncertainty: Option<UncertaintyReport>,
    /// Whether the physics-selected circuit appears in the ML top-K.
    pub ml_agreement: Option<bool>,
    pub decision: Decision,
    pub manifest: RunManifest,
    pub warnings: Vec<String>,
    /// Researcher hints derived from this run: what limited the measurement
    /// and what to change next.
    #[serde(default)]
    pub hints: HintReport,
    /// Decision trace, present only when the run was started with `--trace`.
    #[serde(default)]
    pub trace: Option<Trace>,
    /// Frequency-split evidence, present only when the run used a split.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub split: Option<SplitEvidence>,
    /// Reference-standard calibration applied to the spectrum, when requested.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub calibration: Option<CalibrationEvidence>,
    /// Per-model uncertainty, present only when requested.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_uncertainty: Option<Top5Uncertainty>,
    /// The selection made at instrument accuracy, present only when the rule
    /// moved a submodel of the AICc winner to the top (`pipeline::accuracy`).
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub accuracy_selection: Option<crate::pipeline::accuracy::AccuracySelection>,
}

impl AnalysisReport {
    /// Reads a report written by [`Self::save_json`].
    ///
    /// # Errors
    ///
    /// Fails when the file is missing or invalid.
    pub fn load_json(path: impl AsRef<Path>) -> anyhow::Result<Self> {
        let text = std::fs::read_to_string(path)?;
        Ok(serde_json::from_str(&text)?)
    }

    /// Writes the report as JSON.
    ///
    /// # Errors
    ///
    /// Fails when the file cannot be created or serialized.
    pub fn save_json(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        serde_json::to_writer(std::fs::File::create(path)?, self)?;
        Ok(())
    }

    /// Builds the versioned the result contract from this the legacy report.
    pub fn schema(&self) -> model::ResultSchema {
        model::ResultSchema::from_analysis(self)
    }

    /// Writes `report.json` next to the legacy report.
    ///
    /// # Errors
    ///
    /// Fails when the file cannot be created or serialized.
    pub fn save_schema_json(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        self.schema().save_json(path)
    }

    /// Writes the readable summary as Markdown.
    ///
    /// # Errors
    ///
    /// Fails when the file cannot be created.
    pub fn save_markdown(&self, path: impl AsRef<Path>) -> anyhow::Result<()> {
        std::fs::write(path, self.to_markdown())?;
        Ok(())
    }

    /// Ranked entry of the candidate the decision selected.
    ///
    /// Falls back to the first valid entry when the decision does not name a
    /// candidate present in the ranking (for example an abstention without
    /// `selected`), so callers can always print a label.
    pub fn selected_entry(&self) -> Option<&RankedCandidate> {
        selected_ranked_entry(
            &self.ranked,
            self.decision.selected.as_deref(),
            self.decision.selected_circuit.as_deref(),
        )
        .or_else(|| self.ranked.iter().find(|entry| entry.discarded.is_none()))
    }

    /// Human-readable summary.
    pub fn to_markdown(&self) -> String {
        markdown::render(self)
    }
}

/// Best ranked entry matching the decision's `selected` name.
///
/// Class names are not unique, so the first valid, identifiable entry with the
/// name is used — the rule `eis_fit::decision::decide` applies to pick its
/// candidate — falling back to any valid entry with that name. When the
/// decision carries the selected **circuit code** (`Decision::selected_circuit`),
/// the entry with that code wins: it is the model the decision actually chose,
/// even when another candidate shares its name. Returns `None` when the name
/// is absent or the ranking has no valid entry with it.
pub(crate) fn selected_ranked_entry<'a>(
    ranked: &'a [RankedCandidate],
    selected: Option<&str>,
    selected_circuit: Option<&str>,
) -> Option<&'a RankedCandidate> {
    let name = selected?;
    if let Some(code) = selected_circuit {
        if let Some(entry) = ranked
            .iter()
            .find(|entry| entry.circuit == code && entry.discarded.is_none())
        {
            return Some(entry);
        }
    }
    let identifiable = ranked
        .iter()
        .find(|entry| entry.name == name && entry.discarded.is_none() && entry.identifiable);
    identifiable.or_else(|| {
        ranked
            .iter()
            .find(|entry| entry.name == name && entry.discarded.is_none())
    })
}
