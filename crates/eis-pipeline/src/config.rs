//! Pipeline configuration and run manifest.

use eis_core::ingest::IngestConfig;
use eis_core::split::SplitScheme;
use eis_fit::decision::DecisionConfig;
use eis_fit::drt::DrtConfig;
use eis_fit::fitting::FitConfig;
use eis_fit::kk::KkConfig;
use eis_fit::quality::QualityConfig;
use eis_fit::uncertainty::UncertaintyConfig;
use serde::{Deserialize, Serialize};
use std::path::PathBuf;

/// Artifact set written by one run.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
pub enum ArtifactLevel {
    /// The twelve artifacts of gate D5.1 (plus `trace.json` when tracing).
    #[default]
    Full,
    /// Only the report pair and, when tracing, `trace.json`. Intended for
    /// corpus-wide evaluations, where twelve artifacts per spectrum would
    /// dominate the disk cost.
    Report,
}

/// Execution mode.
#[derive(Clone, Copy, Debug, PartialEq, Eq, Serialize, Deserialize)]
pub enum AnalysisMode {
    /// Quality, Lin-KK and DRT only; no fitting.
    Diagnose,
    /// Reduced top-K, few multistarts and strict limits.
    Quick,
    /// Full catalogue, global optimization and complete ranking.
    Full,
}

/// Frequency-split experiment configuration.
///
/// When present, the pipeline fits only the training indices and evaluates
/// the selected model on the held-out frequencies. The plan never enters the
/// candidate generation or the selection rule.
#[derive(Clone, Copy, Debug, PartialEq, Serialize, Deserialize)]
pub struct SplitConfig {
    pub scheme: SplitScheme,
    pub fraction: f64,
    /// Seed of the deterministic random-holdout scheme; zero for the
    /// geometric schemes and omitted from serialized older configs.
    #[serde(default)]
    pub seed: u64,
}

/// Complete analysis configuration.
#[derive(Clone, Debug, Serialize, Deserialize)]
pub struct AnalysisConfig {
    pub mode: AnalysisMode,
    pub ingest: IngestConfig,
    pub quality: QualityConfig,
    pub kk: KkConfig,
    pub drt: DrtConfig,
    pub fitting: FitConfig,
    pub decision: DecisionConfig,
    pub uncertainty: UncertaintyConfig,
    /// Run the uncertainty analyses on the selected candidate.
    pub run_uncertainty: bool,
    /// Record the decision trace: every stage, the alternatives and the
    /// evidence behind each choice. The trace is written to `trace.json` and
    /// embedded in the report.
    #[serde(default)]
    pub trace: bool,
    /// Use one derived stream per multistart instead of the frozen
    /// root-seed stream. Off by default: the frozen initial decisions stay
    /// reproducible.
    #[serde(default)]
    pub derived_seeds: bool,
    /// Which artifact set the run writes.
    #[serde(default)]
    pub artifacts: ArtifactLevel,
    /// Number of ML proposals kept.
    pub top_k: usize,
    /// Maximum number of fitted candidates.
    pub max_candidates: usize,
    /// Enumerate additional topologies from the DRT evidence.
    #[serde(default = "default_true")]
    pub structural_search: bool,
    /// Maximum number of elements in structurally generated circuits.
    #[serde(default = "default_max_elements")]
    pub max_elements: usize,
    /// Candidate sources disabled for an evaluation ablation. Empty in
    /// production; the B3/B4 ablations pass `drt` or `heuristic`.
    #[serde(default)]
    pub disabled_sources: Vec<String>,
    /// Abstain when a confident ML top-K excludes the selected circuit.
    #[serde(default = "default_true")]
    pub abstain_on_ml_disagreement: bool,
    /// Optional trained model artifact.
    pub model_path: Option<PathBuf>,
    /// Optional metadata sidecar JSON; auto-detected as `<input>.metadata.json`.
    #[serde(default)]
    pub metadata_path: Option<PathBuf>,
    /// Optional reference circuit to compare the measurement against (a
    /// published model, a literature circuit, the truth of a labelled bank).
    ///
    /// It is fitted with the same protocol as the other candidates and
    /// reported with its ΔAICc and its impedance discrepancy against the
    /// selection, so the report can state whether the data can tell the
    /// reference apart from the model the engine chose.
    #[serde(default)]
    pub reference_expression: Option<String>,
    /// Optional deterministic frequency split. `None` keeps the production
    /// full-spectrum path and omits the field from the serialized config, so
    /// the frozen config hashes are not perturbed.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub split: Option<SplitConfig>,
    /// Run profile/bootstrap for each raw Top-5 model. Off by default; the
    /// field is omitted from the serialized config so the frozen config hash
    /// is preserved.
    #[serde(default, skip_serializing_if = "is_false")]
    pub top5_uncertainty: bool,
}

impl Default for AnalysisConfig {
    fn default() -> Self {
        Self::for_mode(AnalysisMode::Full)
    }
}

impl AnalysisConfig {
    /// Preset for the given mode.
    pub fn for_mode(mode: AnalysisMode) -> Self {
        let (multistarts, max_candidates) = match mode {
            AnalysisMode::Diagnose => (0, 0),
            AnalysisMode::Quick => (32, 4),
            AnalysisMode::Full => (1024, 16),
        };
        Self {
            mode,
            ingest: IngestConfig::default(),
            quality: QualityConfig::default(),
            kk: KkConfig::default(),
            drt: DrtConfig::default(),
            fitting: FitConfig {
                multistarts,
                ..crate::candidates::baseline_fit_config()
            },
            decision: DecisionConfig::default(),
            uncertainty: UncertaintyConfig::default(),
            run_uncertainty: mode == AnalysisMode::Full,
            trace: false,
            derived_seeds: false,
            artifacts: ArtifactLevel::Full,
            top_k: 5,
            max_candidates,
            structural_search: mode == AnalysisMode::Full,
            max_elements: 10,
            disabled_sources: Vec::new(),
            abstain_on_ml_disagreement: true,
            model_path: None,
            metadata_path: None,
            reference_expression: None,
            split: None,
            top5_uncertainty: false,
        }
    }
}

fn is_false(value: &bool) -> bool {
    !*value
}

fn default_true() -> bool {
    true
}

fn default_max_elements() -> usize {
    10
}

/// Reproducibility manifest of one run.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct RunManifest {
    /// Deterministic identifier: source, configuration and model hashes.
    pub run_id: String,
    pub library_version: String,
    /// Commit recorded at compile time when `EIS_GIT_COMMIT` is set.
    #[serde(default)]
    pub engine_commit: Option<String>,
    pub parser: String,
    pub taxonomy_hash: String,
    pub model_hash: Option<String>,
    pub config_hash: String,
    pub seeds: Vec<u64>,
    /// Root seed of the fit when the report records it.
    #[serde(default)]
    pub seed: Option<u64>,
    /// Multistart budget requested for this run.
    #[serde(default)]
    pub multistarts: Option<usize>,
    /// Stable spectrum identifier (the source file name in the legacy report).
    #[serde(default)]
    pub spectrum_id: Option<String>,
    pub backend: String,
    pub started_at: String,
    pub duration_ms: u64,
    pub source_hash: String,
    pub file_name: String,
    /// The comparison model the caller supplied, if any.
    ///
    /// The reference is fitted outside the ranking, so it never changes the
    /// engine's answer; it is recorded so an artifact says which model the
    /// report was compared against (`docs/LIMITATIONS.md`).
    #[serde(default)]
    pub reference: Option<String>,
    /// Tally of the candidate pool by source tier.
    #[serde(default)]
    pub candidates: CandidateManifest,
}

/// What the candidate pool was made of.
///
/// The pool mixes the generic heuristics with the *literature* library (the
/// published equivalent circuits), the structural enumeration and the ML
/// proposals. The tally makes the mix visible
/// in every artifact, so a reader can tell how much of the published answer
/// key was in play for a given run (`docs/LIMITATIONS.md`). A candidate
/// may carry several sources, so the per-tier counts can sum to more than
/// `count`.
#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct CandidateManifest {
    /// Number of fitted candidates.
    pub count: usize,
    /// Candidates per source tier.
    pub sources: std::collections::BTreeMap<String, usize>,
}
