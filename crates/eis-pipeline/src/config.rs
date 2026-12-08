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
    /// Fit the one-edit neighbours of the best-ranked models after the
    /// library pass (`crate::candidates::neighbours`).
    #[serde(default = "default_true")]
    pub neighbour_search: bool,
    /// Random multistarts of a warm-started fit (a neighbour, a nesting
    /// refit), beside its warm starts. The warm start carries a good optimum,
    /// so the random starts are a guard against a poor conversion; the
    /// library pass keeps the production budget. The default, 1, fits from
    /// the explicit starts only: on frozen500 it keeps the accuracy of 256
    /// (top-1 457, top-5 492), is more stable across seeds and 11 % faster.
    #[serde(default = "default_neighbour_starts")]
    pub neighbour_starts: usize,
    /// Rounds of the neighbourhood search; a round after the first runs only
    /// when a neighbour took the lead.
    #[serde(default = "default_neighbour_rounds")]
    pub neighbour_rounds: usize,
    /// Independent analysis passes whose most frequent selected topology is
    /// reported (`pipeline::analyze`); 1 runs the analysis once.
    #[serde(default = "default_consensus_passes")]
    pub consensus_passes: usize,
    /// Independent search passes (library, nesting repair, neighbourhood)
    /// whose pools are merged before the decision: every model reached in
    /// any pass competes with its best fit over the passes
    /// (`pipeline::pool_union`); 1 searches once.
    #[serde(default = "default_search_passes")]
    pub search_passes: usize,
    /// Refit every library model that fits worse than a model it contains,
    /// from the embedding of the submodel's fit (`pipeline::nesting_repair`).
    #[serde(default = "default_true")]
    pub nesting_repair: bool,
    /// When the information criteria count only the observations the serial
    /// correlation of the Lin-KK residuals leaves independent
    /// (`LinKkReport::effective_sample_fraction`).
    #[serde(default)]
    pub effective_sample: EffectiveSample,
    /// The error model of the fits and the information criteria
    /// (`eis_fit::kk::ErrorProfile`). The default, proportional, is not
    /// serialised, so the default configuration hash is unchanged.
    #[serde(default, skip_serializing_if = "ErrorModel::is_proportional")]
    pub error_model: ErrorModel,
    /// Lower bound of the effective fraction the analysis applies (the
    /// Lin-KK estimate is already floored at
    /// `eis_fit::kk::EFFECTIVE_FRACTION_FLOOR`).
    #[serde(default = "default_effective_fraction_floor")]
    pub effective_fraction_floor: f64,
    /// AICc small-sample correction on the nominal `n` (QAICc) instead of
    /// `n_eff` (`eis_fit::FitConfig::nominal_small_sample`). On by default:
    /// the correction on `n_eff` gives an infinite AICc to every model with
    /// `k >= n_eff - 1` on short spectra and discards them.
    #[serde(default = "default_true")]
    pub nominal_small_sample: bool,
    /// Multiply the profile-likelihood threshold by the ranking's
    /// overdispersion factor `ĉ` (`eis_fit::FitConfig::profile_overdispersion`).
    /// Off by default and not serialised, so the default hash is unchanged.
    #[serde(default, skip_serializing_if = "std::ops::Not::not")]
    pub profile_overdispersion: bool,
    /// Decide the identifiability of the models within 8 AICc units of the
    /// best by the profile likelihood instead of the local standard error
    /// (`eis_fit::uncertainty::profile_identifiability`).
    #[serde(default = "default_true")]
    pub profile_primary: bool,
    /// Relative accuracy of the instrument (fraction of |Z|). On a measured
    /// spectrum whose Lin-KK residual is far below it, structure the data
    /// resolve but that changes the impedance by less than this fraction is
    /// not attributed to the cell: the simplest submodel of the AICc winner
    /// that fits within it is selected (`pipeline::accuracy`), and the ideal
    /// two-arc network is always proposed. The default is 0.003; 0 disables
    /// both. A stored configuration without the field predates the default
    /// and reads as 0 (off), so old run manifests reproduce.
    #[serde(default, skip_serializing_if = "is_zero")]
    pub instrument_accuracy: f64,
    /// Which of the mode's two interventions run, for an ablation: the
    /// accuracy-aware selection rule, the reserved ideal two-arc candidate, or
    /// both (the default, not serialised).
    #[serde(default, skip_serializing_if = "AccuracyParts::is_both")]
    pub accuracy_parts: AccuracyParts,
    /// Apply the declared-accuracy parsimony to **every** certified candidate,
    /// not only to the submodels of the AICc winner. This is the final-engine
    /// mode for calibrated measurements: the simplest model that fits within
    /// the declared accuracy wins even when it is a different topology from
    /// the AICc winner.
    #[serde(default, skip_serializing_if = "is_false")]
    pub accuracy_all_candidates: bool,
    /// Enable the extended distributed elements (`Wog`, `Wsg`, `Gf`, `Gs`,
    /// `Wsph`): their library tier, their neighbourhood moves, and their use
    /// in the explicit candidate set and the reference circuit. Off by
    /// default: the default engine works with `W`, `Wo`, `Ws` and `G`.
    #[serde(default, skip_serializing_if = "is_false")]
    pub extended_diffusion: bool,
    /// Let the neighbourhood replace an inductance `L` by the constant-phase
    /// inductance `La` (`Z = L (jω)^n`). On by default; off reproduces the
    /// library without `La` (not serialised when on).
    #[serde(default = "default_true", skip_serializing_if = "is_true")]
    pub anomalous_inductor: bool,
    /// Propose the ideal-capacitor networks beside their CPE forms
    /// (`crate::candidates::CandidateOptions::ideal_variants`). On by default
    /// since the unsealed revision; off reproduces the released engine.
    #[serde(default = "default_true")]
    pub ideal_variants: bool,
    /// Declared relative accuracy of the measurement (fraction of |Z|),
    /// entered in the error model of the ranking: the information criteria
    /// rank on `rss + 2n * floor^2`, i.e. the variance of each residual is
    /// the measurement noise plus the instrument's accuracy, so structure
    /// that changes the impedance by less than the instrument's accuracy
    /// earns no likelihood. Zero keeps the noise-only model of the released
    /// engine. Unlike the instrument-accuracy selection rule, it applies to
    /// every candidate through the likelihood, with no gate.
    #[serde(default, skip_serializing_if = "is_zero")]
    pub accuracy_floor: f64,
    /// An explicit candidate set (circuit codes). When non-empty it replaces
    /// the library and the neighbourhood search: exactly these circuits are
    /// fitted and ranked (`crate::candidates::fixed_candidates`).
    #[serde(default, skip_serializing_if = "Vec::is_empty")]
    pub candidates: Vec<String>,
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
    /// Optional reference-standard fixture JSON. When present, the spectrum is
    /// de-embedded before quality control, fitting and sizing.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub calibration: Option<PathBuf>,
    /// Require a calibration fixture. If true and `calibration` is `None`, the
    /// run still returns the top-5 but its model-set state is
    /// `CalibrationNotIdentifiable`.
    #[serde(default, skip_serializing_if = "is_false")]
    pub require_calibration: bool,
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
            neighbour_search: true,
            neighbour_starts: default_neighbour_starts(),
            neighbour_rounds: default_neighbour_rounds(),
            consensus_passes: default_consensus_passes(),
            search_passes: default_search_passes(),
            candidates: Vec::new(),
            extended_diffusion: false,
            anomalous_inductor: true,
            ideal_variants: true,
            accuracy_floor: 0.0,
            nesting_repair: true,
            effective_sample: EffectiveSample::default(),
            error_model: ErrorModel::default(),
            effective_fraction_floor: default_effective_fraction_floor(),
            nominal_small_sample: true,
            profile_overdispersion: false,
            profile_primary: true,
            instrument_accuracy: 0.003,
            accuracy_parts: AccuracyParts::Both,
            accuracy_all_candidates: false,
            max_elements: 10,
            disabled_sources: Vec::new(),
            abstain_on_ml_disagreement: true,
            model_path: None,
            metadata_path: None,
            reference_expression: None,
            split: None,
            calibration: None,
            require_calibration: false,
            top5_uncertainty: false,
        }
    }
}

impl AnalysisConfig {
    /// Rejects an explicit candidate or a reference circuit that uses the
    /// extended distributed elements while [`Self::extended_diffusion`] is
    /// off. Codes that do not parse are left to the stage that reads them.
    ///
    /// # Errors
    ///
    /// Names the first offending circuit.
    pub fn validate_elements(&self) -> anyhow::Result<()> {
        if self.extended_diffusion {
            return Ok(());
        }
        let codes = self
            .candidates
            .iter()
            .map(String::as_str)
            .chain(self.reference_expression.as_deref());
        for code in codes {
            if code
                .parse::<eis_core::Circuit>()
                .is_ok_and(|circuit| circuit.uses_extended_elements())
            {
                anyhow::bail!(
                    "circuit '{code}' uses an extended diffusion element (Wog, Wsg, Gf, Gs, Wsph); \
                     enable `extended_diffusion` (CLI: --extended-diffusion)"
                );
            }
        }
        Ok(())
    }
}

fn is_zero(value: &f64) -> bool {
    *value == 0.0
}

fn is_false(value: &bool) -> bool {
    !*value
}

fn is_true(value: &bool) -> bool {
    *value
}

fn default_neighbour_starts() -> usize {
    1
}

fn default_effective_fraction_floor() -> f64 {
    eis_fit::kk::EFFECTIVE_FRACTION_FLOOR
}

/// The interventions of the instrument-accuracy mode.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum AccuracyParts {
    /// The selection rule and the reserved ideal candidate.
    #[default]
    Both,
    /// The accuracy-aware selection rule only.
    Rule,
    /// The reserved ideal two-arc candidate only.
    Reserve,
}

impl AccuracyParts {
    fn is_both(&self) -> bool {
        *self == Self::Both
    }
}

impl AnalysisConfig {
    /// The accuracy the selection rule applies (0 when the rule is off).
    pub fn accuracy_rule(&self) -> f64 {
        if self.accuracy_parts == AccuracyParts::Reserve {
            0.0
        } else {
            self.instrument_accuracy
        }
    }

    /// Whether the ideal two-arc network keeps a reserved candidate slot.
    pub fn ideal_reserve(&self) -> bool {
        self.instrument_accuracy > 0.0 && self.accuracy_parts != AccuracyParts::Rule
    }
}

/// The error model of the fits and of the information criteria.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum ErrorModel {
    /// Errors proportional to `|Z|` with one unknown scale per model: the
    /// criteria use `n ln(RSS / n)`.
    #[default]
    Proportional,
    /// The shape of the Lin-KK stochastic error over frequency weighs the
    /// points; the scale stays unknown (`n ln(RSS / n)`).
    KkShape,
    /// The Lin-KK stochastic error over frequency is the known standard
    /// deviation of every point: the criteria use the chi-square.
    KkKnown,
    /// The global Lin-KK stochastic error is the known standard deviation of
    /// every point (no frequency dependence): the criteria use the
    /// chi-square.
    KkKnownGlobal,
}

impl ErrorModel {
    fn is_proportional(&self) -> bool {
        *self == Self::Proportional
    }
}

/// When the effective sample size enters the information criteria.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Serialize, Deserialize)]
#[serde(rename_all = "snake_case")]
pub enum EffectiveSample {
    /// Whenever Lin-KK estimates a fraction below one.
    #[default]
    Always,
    /// Only when the Lin-KK residual signs are serially correlated
    /// (`residual_runs_z` below `eis_fit::kk::STRUCTURED_RUNS_Z`).
    Correlated,
    /// Never: every observation counts.
    Off,
}

fn default_consensus_passes() -> usize {
    1
}

fn default_search_passes() -> usize {
    1
}

fn default_neighbour_rounds() -> usize {
    2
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
