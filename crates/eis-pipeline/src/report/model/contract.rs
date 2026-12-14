//! Versioned result contract the result contract.
//!
//! The the legacy report is a flat document. the result contract separates the candidate definition,
//! the fit attempt, the fitted candidate, the ranking and the decision, so a
//! consumer can tell which stage produced each value. Missing diagnostics are
//! `Option`/`null`, never zero or `false`.

use super::analysis::{ConfidenceSet, ModelSetDecision};
use crate::report::{SplitEvidence, Top5Uncertainty};
use eis_fit::fitting::ParameterEstimate;
use serde::{Deserialize, Serialize};

pub const SCHEMA_VERSION: &str = "2.0.0";

/// One candidate as generated, before fitting.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CandidateDefinition {
    pub name: String,
    pub circuit: String,
    /// Source tiers (`heuristic`, `drt`, `literature`, `structural`, `ml`).
    pub sources: Vec<String>,
}

/// Numeric termination taxonomy of the optimizer.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum TerminationReason {
    ConvergedGradient,
    ConvergedStep,
    ConvergedObjective,
    MaxIterations,
    MaxEvaluations,
    Stalled,
    BoundStuck,
    Singular,
    InvalidObjective,
    NumericalError,
    UserTimeout,
    /// the legacy report did not preserve enough information to classify the stop.
    Unknown,
}

/// One fit attempt and its diagnostics.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitAttempt {
    pub circuit: String,
    pub termination_reason: TerminationReason,
    /// The optimizer stopped for a known numerical reason.
    pub optimizer_terminated: bool,
    /// The fit is certified under the strict criterion (not merely stopped).
    pub fit_certified: bool,
    /// the result contract certification status (`certified`, `uncertified`, `failed`, `unknown`).
    pub certification: String,
    /// Human-readable reasons behind the certification status.
    pub certification_reasons: Vec<String>,
    pub iteration_count: Option<usize>,
    pub function_evaluation_count: Option<usize>,
    pub gradient_norm: Option<f64>,
    pub step_norm: Option<f64>,
    pub objective_delta: Option<f64>,
    pub active_bound_count: usize,
    pub active_bound_parameters: Vec<String>,
    pub normal_matrix_condition_estimate: Option<f64>,
    /// Rank of the weighted Jacobian reconstructed at the fitted parameters.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub jacobian_rank: Option<usize>,
    pub nan_or_overflow: bool,
    pub singular_normal_matrix: bool,
    pub line_search_failure: bool,
    pub rss: Option<f64>,
    pub relative_rmse: Option<f64>,
    pub warnings: Vec<String>,
}

/// A fitted candidate ready for ranking.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FittedCandidate {
    pub name: String,
    pub circuit: String,
    pub sources: Vec<String>,
    pub parameters: Vec<ParameterEstimate>,
    pub covariance_available: bool,
    pub warnings: Vec<String>,
}

/// One entry of the ranking, with its stable position.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct RankingEntry {
    pub rank: usize,
    pub name: String,
    pub circuit: String,
    pub aicc: Option<f64>,
    pub delta_aicc: Option<f64>,
    pub weight: Option<f64>,
    pub relative_rmse: Option<f64>,
    pub parameters: usize,
    pub converged: bool,
    pub identifiable: bool,
    /// Largest relative standard error among the parameters.
    #[serde(default)]
    pub worst_relative_error: Option<f64>,
    pub discarded: Option<String>,
}

/// A recorded change between two ranking stages.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct StageChange {
    pub stage: String,
    pub from: Option<String>,
    pub to: Option<String>,
    pub reason: String,
}

/// One model in the Top-K view, with both raw and policy positions.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct RankedModel {
    pub rank_raw: usize,
    pub rank_policy: usize,
    pub name: String,
    pub circuit: String,
    pub canonical: String,
    pub class: String,
    pub sources: Vec<String>,
    pub parameters: usize,
    pub rss: Option<f64>,
    pub relative_rmse: Option<f64>,
    pub aic: Option<f64>,
    pub aicc: Option<f64>,
    pub bic: Option<f64>,
    pub delta_aicc: Option<f64>,
    pub weight: Option<f64>,
    pub certified: bool,
    pub identifiable: bool,
    /// Not identifiable only through parameters on their box bounds
    /// (`eis_fit::stats::RankedCandidate::boundary_only`).
    #[serde(default)]
    pub boundary_only: bool,
    /// Largest relative standard error among the parameters.
    #[serde(default)]
    pub worst_relative_error: Option<f64>,
    pub discarded: Option<String>,
    pub diffusion_elements: usize,
    pub inductance_elements: usize,
    pub cpe_elements: usize,
    pub policy_reason: String,
}

/// Ordered Top-K view. `truncated` is true when fewer than `k` candidates
/// survived; no padding is ever added.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TopKModels {
    pub k: usize,
    pub truncated: bool,
    pub models: Vec<RankedModel>,
}

impl Default for TopKModels {
    fn default() -> Self {
        Self {
            k: 5,
            truncated: true,
            models: Vec::new(),
        }
    }
}

/// Ranking result, including the winner at each stage.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct RankingResult {
    /// Candidate with the smallest fitted RSS.
    pub raw_objective_winner: Option<String>,
    /// Candidate at the top of the AICc ranking.
    pub raw_aicc_winner: Option<String>,
    /// Candidate after the parsimony/decision policy.
    pub post_parsimony_winner: Option<String>,
    /// Name or circuit returned to the caller (`None` on abstention).
    pub returned_decision: Option<String>,
    /// SHA-256 of the sorted raw candidate spellings.
    #[serde(default)]
    pub candidate_set_hash_raw: Option<String>,
    /// SHA-256 of the sorted canonical candidate signatures.
    #[serde(default)]
    pub candidate_set_hash_canonical: Option<String>,
    /// Statistical Top-5, before any policy adjustment.
    #[serde(default)]
    pub raw_top5: TopKModels,
    /// Top-5 after the parsimony/decision policy.
    #[serde(default)]
    pub policy_top5: TopKModels,
    pub entries: Vec<RankingEntry>,
    pub stage_changes: Vec<StageChange>,
}

/// Final decision and its abstention metadata.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct DecisionResult {
    pub status: String,
    pub abstain: bool,
    pub selected: Option<String>,
    pub selected_circuit: Option<String>,
    pub reason: Option<String>,
    pub warnings: Vec<String>,
    pub equivalent_variants: Vec<String>,
    pub active_frequencies: Vec<f64>,
    /// Whether the spectrum passed the QC and Lin-KK gates.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub data_valid: Option<bool>,
    /// Whether the measurement residuals look serially independent (the
    /// error model of the information criterion); `None` in older reports.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub residuals_independent: Option<bool>,
    /// The measurement was analysed corrected for a drift during the sweep;
    /// `None` when no correction was made.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub drift_corrected: Option<bool>,
    /// Effective absolute relative-RMSE limit used by the decision.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub effective_max_relative_rmse: Option<f64>,
    /// The model selected at instrument accuracy (a submodel of the AICc
    /// winner that fits within it) and the accuracy applied; `None` when the
    /// rule did not apply.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub accuracy_primary: Option<String>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub instrument_accuracy: Option<f64>,
}

/// One start of a multistart fit when the engine preserved it.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct StartDiagnostic {
    pub start_index: usize,
    /// Root seed of the stream that generated this start.
    pub root_seed: Option<u64>,
    /// Seed used by this start under the configured policy.
    pub start_seed: u64,
    pub screening_cost: Option<f64>,
    pub final_cost: Option<f64>,
    pub refined: bool,
    pub converged: Option<bool>,
    pub stalled: Option<bool>,
    pub iterations: Option<usize>,
    pub initial_parameters: Option<Vec<f64>>,
    pub final_parameters: Option<Vec<f64>>,
}

/// One row of the diagnostic basin-threshold sweep.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct BasinSweepEntry {
    pub threshold: f64,
    pub basins: usize,
    pub supported_basins: usize,
    pub multimodal: bool,
}

/// Multistart summary. `available` is false when the legacy report did not preserve starts.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MultistartSummary {
    pub available: bool,
    pub root_seed: Option<u64>,
    pub starts_requested: Option<usize>,
    pub starts_observed: Option<usize>,
    pub starts_valid: Option<usize>,
    pub starts_converged: Option<usize>,
    pub unique_solutions: Option<usize>,
    pub approximate_basins: Option<usize>,
    /// Clusters of the screening solutions at the normalized-distance
    /// threshold (development diagnostics; `None` in migrated reports).
    #[serde(default)]
    pub basin_count: Option<usize>,
    /// Basins with at least 10 % of the valid starts.
    #[serde(default)]
    pub supported_basins: Option<usize>,
    /// More than one basin.
    #[serde(default)]
    pub multimodal: Option<bool>,
    /// Cluster counts at the diagnostic threshold sweep.
    #[serde(default)]
    pub basin_sweep: Vec<BasinSweepEntry>,
    pub starts: Vec<StartDiagnostic>,
    pub note: String,
}

/// Stability summary over repeated seeds. A single the legacy report run cannot fill it.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct StabilitySummary {
    pub available: bool,
    pub runs: usize,
    pub modal_top1: Option<String>,
    pub modal_top1_frequency: Option<f64>,
    pub modal_class: Option<String>,
    pub modal_class_frequency: Option<f64>,
    pub topology_entropy: Option<f64>,
    pub normalized_entropy: Option<f64>,
    pub modal_margin: Option<f64>,
    pub production_seed_matches_modal: Option<bool>,
    pub note: String,
}

/// Fields that a the legacy report could not provide during migration.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct MigrationInfo {
    pub from_schema: String,
    pub missing_fields: Vec<String>,
    pub notes: String,
}

/// Candidate section of the result contract.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CandidateSection {
    pub definitions: Vec<CandidateDefinition>,
}

/// Fit section of the result contract.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct FitSection {
    pub attempts: Vec<FitAttempt>,
    pub fitted: Vec<FittedCandidate>,
}

/// Reference-standard calibration attached to a report.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct CalibrationEvidence {
    /// Fixture file used for the de-embedding.
    pub source: String,
    /// True when a fixture was applied; false when the run required one and
    /// the data are therefore not calibrated.
    pub identifiable: bool,
    /// Human-readable reason, `"applied"` or `"no_fixture"`.
    pub reason: String,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub gain_re: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub gain_im: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub gain_magnitude: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub gain_phase_deg: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub inductance_h: Option<f64>,
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub capacitance_f: Option<f64>,
    #[serde(default)]
    pub n_points: usize,
}

/// Complete the result contract report.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct ResultSchema {
    pub schema_version: String,
    pub engine_commit: Option<String>,
    pub library_version: String,
    pub config_hash: String,
    pub dataset_hash: String,
    pub run_id: String,
    pub spectrum_id: String,
    pub seed: Option<u64>,
    pub candidate: CandidateSection,
    pub fit: FitSection,
    pub ranking: RankingResult,
    pub decision: DecisionResult,
    pub multistarts: MultistartSummary,
    pub stability: StabilitySummary,
    /// Frequency-split evidence, present only when the run used a split.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub split: Option<SplitEvidence>,
    /// Reference-standard calibration, present when the run requested one.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub calibration: Option<CalibrationEvidence>,
    /// Per-model uncertainty, present only when requested.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub top5_uncertainty: Option<Top5Uncertainty>,
    /// Descriptive confidence set over the stored raw Top-K.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub confidence_set: Option<ConfidenceSet>,
    /// Descriptive multimodel decision state.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub model_set_decision: Option<ModelSetDecision>,
    pub error: Option<super::TypedError>,
    pub migration: MigrationInfo,
}
