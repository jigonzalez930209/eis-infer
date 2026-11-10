//! Command-line argument definitions for the `eis` binary.

use clap::{Parser, Subcommand, ValueEnum};
use eis_core::split::SplitScheme;
use eis_fit::drt::DrtMethod;
use eis_fit::fitting::StartStrategy;
use eis_fit::Weighting;
use eis_pipeline::{AnalysisMode, ArtifactLevel, SeedPanel};
use std::path::PathBuf;

/// Execution mode selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum Mode {
    /// Quality, Lin-KK and DRT only.
    Diagnose,
    /// Reduced top-K and few multistarts.
    Quick,
    /// Full catalogue and complete ranking.
    Full,
}

/// Deterministic seed panel selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum SeedPanelArg {
    /// Eleven frozen seeds for scientific consensus.
    Standard,
    /// Twenty frozen seeds for a critical audit.
    Critical,
}

impl From<SeedPanelArg> for SeedPanel {
    fn from(value: SeedPanelArg) -> Self {
        match value {
            SeedPanelArg::Standard => Self::Standard,
            SeedPanelArg::Critical => Self::Critical,
        }
    }
}

/// Artifact set selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum ArtifactMode {
    /// The twelve artifacts of gate D5.1.
    Full,
    /// Only `final_report.json`/`md` (plus `trace.json` when tracing).
    Report,
}

impl From<ArtifactMode> for ArtifactLevel {
    fn from(mode: ArtifactMode) -> Self {
        match mode {
            ArtifactMode::Full => ArtifactLevel::Full,
            ArtifactMode::Report => ArtifactLevel::Report,
        }
    }
}

impl From<Mode> for AnalysisMode {
    fn from(mode: Mode) -> Self {
        match mode {
            Mode::Diagnose => AnalysisMode::Diagnose,
            Mode::Quick => AnalysisMode::Quick,
            Mode::Full => AnalysisMode::Full,
        }
    }
}

#[derive(Parser)]
pub(crate) struct Cli {
    #[command(subcommand)]
    pub(crate) command: Cmd,
}

/// Frequency-split scheme selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum SplitSchemeArg {
    /// Every `1/fraction`-th point.
    Interleaved,
    /// A contiguous block in the middle.
    Block,
    /// The highest-frequency tail.
    HighTail,
    /// The lowest-frequency tail.
    LowTail,
    /// Deterministic random holdout over the log-spaced index grid.
    RandomLogFrequency,
    /// Hold out every point of one populated frequency decade.
    LeaveOneDecadeOut,
}

impl From<SplitSchemeArg> for SplitScheme {
    fn from(value: SplitSchemeArg) -> Self {
        match value {
            SplitSchemeArg::Interleaved => Self::Interleaved,
            SplitSchemeArg::Block => Self::Block,
            SplitSchemeArg::HighTail => Self::HighTail,
            SplitSchemeArg::LowTail => Self::LowTail,
            SplitSchemeArg::RandomLogFrequency => Self::RandomLogFrequency,
            SplitSchemeArg::LeaveOneDecadeOut => Self::LeaveOneDecadeOut,
        }
    }
}

/// DRT solver selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum DrtMethodArg {
    /// Historical Tikhonov-regularized grid solver.
    TrNnls,
    /// Tikhonov-regularized Gaussian RBF solver.
    TrRbf,
}

impl From<DrtMethodArg> for DrtMethod {
    fn from(value: DrtMethodArg) -> Self {
        match value {
            DrtMethodArg::TrNnls => Self::TrNnls,
            DrtMethodArg::TrRbf => Self::TrRbf,
        }
    }
}

/// Multistart strategy selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum StartStrategyArg {
    /// Independent log-uniform draws (production).
    LogUniform,
    /// Stratified Latin-hypercube draws.
    LatinHypercube,
    /// Low-discrepancy Halton sequence.
    Halton,
    /// Low-discrepancy Sobol sequence with a seeded digital shift.
    Sobol,
    /// Differential evolution followed by the LM refinement.
    DifferentialEvolution,
    /// Perturb-and-accept basin-hopping proposals followed by the LM
    /// refinement.
    BasinHopping,
    /// Deterministic diagonal-covariance CMA-ES followed by the LM
    /// refinement.
    #[value(name = "cma-es")]
    CmaEs,
}

impl From<StartStrategyArg> for StartStrategy {
    fn from(value: StartStrategyArg) -> Self {
        match value {
            StartStrategyArg::LogUniform => Self::LogUniform,
            StartStrategyArg::LatinHypercube => Self::LatinHypercube,
            StartStrategyArg::Halton => Self::Halton,
            StartStrategyArg::Sobol => Self::Sobol,
            StartStrategyArg::DifferentialEvolution => Self::DifferentialEvolution,
            StartStrategyArg::BasinHopping => Self::BasinHopping,
            StartStrategyArg::CmaEs => Self::CmaEs,
        }
    }
}

/// Residual weighting selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum WeightingArg {
    /// Real and imaginary parts weigh the same.
    Unit,
    /// Each point weighs `1/|Z|` (relative residual).
    Modulus,
}

impl From<WeightingArg> for Weighting {
    fn from(value: WeightingArg) -> Self {
        match value {
            WeightingArg::Unit => Weighting::Unit,
            WeightingArg::Modulus => Weighting::Modulus,
        }
    }
}

/// Effective-sample selector.
#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub(crate) enum EffectiveSampleArg {
    /// Whenever Lin-KK estimates a fraction below one.
    Always,
    /// Only when the Lin-KK residual signs are serially correlated.
    Correlated,
    /// Never.
    Off,
}

#[derive(Clone, Copy, Debug, ValueEnum)]
pub(crate) enum AccuracyPartsArg {
    /// The selection rule and the reserved ideal candidate.
    Both,
    /// The accuracy-aware selection rule only.
    Rule,
    /// The reserved ideal two-arc candidate only.
    Reserve,
}

impl From<AccuracyPartsArg> for eis_pipeline::config::AccuracyParts {
    fn from(value: AccuracyPartsArg) -> Self {
        match value {
            AccuracyPartsArg::Both => Self::Both,
            AccuracyPartsArg::Rule => Self::Rule,
            AccuracyPartsArg::Reserve => Self::Reserve,
        }
    }
}

impl From<EffectiveSampleArg> for eis_pipeline::config::EffectiveSample {
    fn from(value: EffectiveSampleArg) -> Self {
        match value {
            EffectiveSampleArg::Always => Self::Always,
            EffectiveSampleArg::Correlated => Self::Correlated,
            EffectiveSampleArg::Off => Self::Off,
        }
    }
}

// The CLI is parsed once at startup and never stored in a hot collection;
// the size difference between the variants is irrelevant.
#[allow(clippy::large_enum_variant)]
#[derive(Subcommand)]
pub(crate) enum Cmd {
    /// Runs the full analysis pipeline on an instrument file.
    Analyze {
        /// Input file (CSV or instrument export).
        #[arg(long)]
        input: PathBuf,
        /// Output directory for `final_report.json` and `final_report.md`.
        #[arg(long)]
        output: PathBuf,
        /// Optional trained model artifact.
        #[arg(long)]
        model: Option<PathBuf>,
        /// Optional metadata sidecar JSON (auto-detected as `<input>.metadata.json`).
        #[arg(long)]
        metadata: Option<PathBuf>,
        /// Reference circuit to compare the measurement against (for example a
        /// published model). It is fitted with the same protocol and reported
        /// with its ΔAICc and its impedance discrepancy against the selection.
        #[arg(long)]
        reference_expression: Option<String>,
        /// Deterministic frequency-split scheme. When set, the pipeline fits
        /// only the training indices and evaluates the selected model on the
        /// held-out frequencies; the split never enters candidate generation
        /// or the selection rule.
        #[arg(long, value_enum)]
        split_scheme: Option<SplitSchemeArg>,
        /// Held-out fraction for `--split-scheme` (default: 0.2).
        #[arg(long, default_value_t = 0.2)]
        split_fraction: f64,
        /// Seed of `--split-scheme random-log-frequency` (default: 0).
        #[arg(long, default_value_t = 0)]
        split_seed: u64,
        /// Use Huber IRLS reweighting in the Lin-KK validation.
        #[arg(long, default_value_t = false)]
        kk_robust: bool,
        /// Execution mode.
        #[arg(long, value_enum, default_value_t = Mode::Full)]
        mode: Mode,
        /// Skip bootstrap, profile-likelihood and sensitivity analyses.
        #[arg(long, default_value_t = false)]
        no_uncertainty: bool,
        /// Run profile/bootstrap for every raw Top-5 model, not only the
        /// selected model. Sensitivities and the multiseed block stay off.
        #[arg(long, default_value_t = false)]
        top5_uncertainty: bool,
        /// Residual-bootstrap samples for the uncertainty analysis (default: 50).
        #[arg(long)]
        bootstrap_samples: Option<usize>,
        /// Profile-likelihood points per parameter (default: 21).
        #[arg(long)]
        profile_points: Option<usize>,
        /// Independent multistart runs for the stability analysis (default: 8).
        #[arg(long)]
        stability_seeds: Option<usize>,
        /// Skip the weighting/truncation/robust-loss sensitivity variants.
        #[arg(long, default_value_t = false)]
        no_sensitivity: bool,
        /// DRT grid density in points per decade (default: 10).
        #[arg(long)]
        drt_terms_per_decade: Option<usize>,
        /// DRT solver family (default: tr-nnls).
        #[arg(long, value_enum)]
        drt_method: Option<DrtMethodArg>,
        /// RBF centers per decade for TR-RBF (default: 5).
        #[arg(long)]
        drt_rbf_centers_per_decade: Option<usize>,
        /// Gaussian RBF width in decades of tau for TR-RBF (default: 0.4).
        #[arg(long)]
        drt_rbf_width_decades: Option<f64>,
        /// DRT minimum peak height relative to the largest gamma (default: 0.05).
        #[arg(long)]
        drt_peak_threshold: Option<f64>,
        /// DRT minimum persistence across the regularization grid (default: 0.8).
        #[arg(long)]
        drt_min_persistence: Option<f64>,
        /// Do not fit a series inductance together with the DRT.
        #[arg(long, default_value_t = false)]
        drt_no_inductance: bool,
        /// Explicit DRT regularization grid, comma-separated (default: internal grid).
        #[arg(long, value_delimiter = ',')]
        drt_regularization: Option<Vec<f64>>,
        /// Record the decision trace and write `trace.json` next to the report.
        #[arg(long, default_value_t = false)]
        trace: bool,
        /// Artifact set to write.
        #[arg(long, value_enum, default_value_t = ArtifactMode::Full)]
        artifacts: ArtifactMode,
        /// Previous `run_manifest.json` (or its run directory): re-runs the
        /// analysis and verifies that the fitted parameters and residuals
        /// reproduce the reference `final_report.json` within 1e-12.
        #[arg(long)]
        manifest: Option<PathBuf>,
        /// ΔAICc window of the parsimony tie-break: within it, the simplest
        /// candidate is preferred over the AICc winner (never across an
        /// evidenced diffusion drop). The default (8.0) answers with the most
        /// parsimonious model the measurement cannot separate from the best
        /// one; 2.0 is the Akaike convention.
        #[arg(long)]
        parsimony_delta_aicc: Option<f64>,
        /// Widening of the DRT's time-constant grid beyond the measured
        /// band, in decades (0 = the grid stops at the band's edges).
        ///
        /// A band cannot represent a relaxation slower than its slowest
        /// frequency: the distribution then piles its mass up on the boundary
        /// cell, which reads as a distribution with no resolved structure
        ///.
        #[arg(long, default_value_t = 0.0)]
        drt_tau_extension: f64,
        /// Number of multistarts per candidate (production default: 1024 in
        /// full mode, 32 in quick mode). Exposed for the multistart-budget
        /// and baseline experiments; the default keeps the production value.
        #[arg(long)]
        multistarts: Option<usize>,
        /// Number of best screened starts refined to convergence per candidate
        /// (default: 16). Exposed for the seed-stability experiments; the
        /// default keeps the production value.
        #[arg(long)]
        refine_starts: Option<usize>,
        /// Function-evaluation budget shared by the screening and refinement
        /// phases of one candidate's multistart (default: 50 000). Exposed for
        /// the optimiser-budget experiments.
        #[arg(long)]
        max_evaluations: Option<usize>,
        /// Random multistarts of a warm-started fit, a neighbour or a nesting
        /// refit (default: 256). Exposed for the seed-stability experiments.
        #[arg(long)]
        neighbour_starts: Option<usize>,
        /// Rounds of the neighbourhood search (default: 2). Exposed for the
        /// seed-stability experiments.
        #[arg(long)]
        neighbour_rounds: Option<usize>,
        /// Independent analysis passes; the most frequent selected topology
        /// is reported (default: 1).
        #[arg(long)]
        consensus_passes: Option<usize>,
        /// Multistart generation strategy (default: the frozen log-uniform
        /// stream). The research alternatives are `latin-hypercube`, `halton`,
        /// `sobol`, `differential-evolution`, `basin-hopping` and `cma-es`.
        #[arg(long, value_enum)]
        start_strategy: Option<StartStrategyArg>,
        /// Seed of the log-uniform multistart sampling (default: 42).
        #[arg(long)]
        seed: Option<u64>,
        /// Derive one stream per multistart from the root seed, spectrum and
        /// candidate identifiers. Off by default to preserve the frozen v1
        /// sequence.
        #[arg(long, default_value_t = false)]
        derived_seeds: bool,
        /// Residual weighting (default: modulus).
        #[arg(long, value_enum)]
        weighting: Option<WeightingArg>,
        /// Maximum relative standard error for a parameter to be called
        /// identifiable (default: 0.5).
        #[arg(long)]
        identifiability_ratio: Option<f64>,
        /// Disable the DRT-driven structural enumeration while keeping the
        /// heuristics, the literature entries and the ML proposals.
        #[arg(long, default_value_t = false)]
        no_structural: bool,
        /// Disable the neighbourhood search (the one-edit neighbours of the
        /// best-ranked models fitted after the library pass).
        #[arg(long, default_value_t = false)]
        no_neighbours: bool,
        /// Fit and rank exactly these circuits (`;`-separated codes; the
        /// codes themselves contain commas) instead of the library: a
        /// harmonized comparison with another tool.
        #[arg(long, value_delimiter = ';')]
        candidates: Option<Vec<String>>,
        /// Enable the extended distributed elements (Wog, Wsg, Gf, Gs, Wsph).
        #[arg(long, default_value_t = false)]
        extended_diffusion: bool,
        /// Disable the nesting repair (no model may fit worse than a model it
        /// contains).
        #[arg(long, default_value_t = false)]
        no_nesting_repair: bool,
        /// Select at instrument accuracy: on a measured spectrum far cleaner
        /// than the instrument's relative accuracy (fraction of |Z|),
        /// structure that changes the impedance by less is not attributed to
        /// the cell. Off by default; the bare flag uses 0.003, a value is given
        /// as `--instrument-accuracy=0.002`.
        #[arg(long, num_args = 0..=1, require_equals = true, default_missing_value = "0.003")]
        instrument_accuracy: Option<f64>,
        /// Ablation of the instrument-accuracy mode: run only its selection
        /// rule or only its reserved ideal candidate (default: both).
        #[arg(long, value_enum)]
        accuracy_parts: Option<AccuracyPartsArg>,
        /// When the information criteria count only the effective sample
        /// size estimated from the serial correlation of the Lin-KK residuals
        /// (default: always).
        #[arg(long, value_enum)]
        effective_sample: Option<EffectiveSampleArg>,
        /// Lower bound of the effective sample fraction (default: 0.2).
        #[arg(long)]
        effective_fraction_floor: Option<f64>,
        /// AICc small-sample correction on the effective sample size instead
        /// of the nominal one (default: nominal, the QAICc of Burnham and
        /// Anderson). Reproduces the engine before QAICc became the default.
        #[arg(long, default_value_t = false)]
        effective_small_sample: bool,
        /// Maximum number of elements in structurally generated circuits.
        #[arg(long)]
        max_elements: Option<usize>,
        /// Number of ML proposals kept.
        #[arg(long)]
        top_k: Option<usize>,
        /// Maximum number of fitted candidates.
        #[arg(long)]
        max_candidates: Option<usize>,
        /// Disable the DRT candidate source (evaluation ablation B3).
        #[arg(long = "no-drt-source", default_value_t = false)]
        no_drt_source: bool,
        /// Disable the heuristic candidate source (evaluation ablation B4).
        #[arg(long = "no-heuristic-source", default_value_t = false)]
        no_heuristic_source: bool,
    },
    /// Aggregates stored `report.json` Top-5 evidence across seeds.
    ///
    /// The command is offline: it reads the reports, does not refit and does
    /// not touch the production decision path.
    AggregateTop5 {
        /// A `report.json` file or a directory tree that contains them.
        #[arg(long)]
        input: PathBuf,
        /// Output directory for `top5_analysis.json` and `.md`.
        #[arg(long)]
        output: PathBuf,
        /// Number of Top-K models per run (default: 5).
        #[arg(long, default_value_t = 5)]
        k: usize,
    },
    /// Fits a frozen seed panel and writes the deterministic consensus.
    ///
    /// The command is the scientific entry point for DMCF: 11 seeds by
    /// default, 20 for a critical audit, each at the requested multistart
    /// budget. Seed frequencies are descriptive, not probabilities.
    Multiseed {
        /// Input spectrum file (CSV or instrument export).
        #[arg(long)]
        input: PathBuf,
        /// Output directory for per-seed reports and `multiseed_consensus.*`.
        #[arg(long)]
        output: PathBuf,
        /// Execution mode.
        #[arg(long, value_enum, default_value_t = Mode::Full)]
        mode: Mode,
        /// Frozen seed panel.
        #[arg(long, value_enum, default_value_t = SeedPanelArg::Standard)]
        panel: SeedPanelArg,
        /// Explicit comma-separated seeds; overrides the panel.
        #[arg(long, value_delimiter = ',')]
        seeds: Option<Vec<u64>>,
        /// Multistart budget per seed.
        #[arg(long, default_value_t = 1024)]
        starts: usize,
        /// Optional trained model artifact.
        #[arg(long)]
        model: Option<PathBuf>,
        /// Skip the selected-candidate uncertainty analysis.
        #[arg(long, default_value_t = false)]
        no_uncertainty: bool,
        /// Deterministic frequency-split scheme.
        #[arg(long, value_enum)]
        split_scheme: Option<SplitSchemeArg>,
        /// Held-out fraction for `--split-scheme`.
        #[arg(long, default_value_t = 0.2)]
        split_fraction: f64,
        /// Seed of `--split-scheme random-log-frequency`.
        #[arg(long, default_value_t = 0)]
        split_seed: u64,
        /// Number of Top-K models per seed.
        #[arg(long, default_value_t = 5)]
        top_k: usize,
    },
    /// Runs a topology-switching residual bootstrap from a stored report.
    ///
    /// The command is offline: it reuses the stored ranking, DRT and fit
    /// parameters, and recomputes the deterministic parameter ranges. It does
    /// not rerun candidate generation or the production decision.
    TopologyBootstrap {
        /// Stored `final_report.json` (the legacy report) that carries the ranking and DRT.
        #[arg(long)]
        report: PathBuf,
        /// Original spectrum file, used for the frequency grid and hash check.
        #[arg(long)]
        input: PathBuf,
        /// Output JSON file for the bootstrap report.
        #[arg(long)]
        output: PathBuf,
        /// Number of Top-K candidates to include (default: 5).
        #[arg(long, default_value_t = 5)]
        top_k: usize,
        /// Bootstrap replicas (default: 100).
        #[arg(long, default_value_t = 100)]
        samples: usize,
        /// Reference candidate index whose residuals are resampled (default: 0).
        #[arg(long, default_value_t = 0)]
        reference: usize,
        /// Root seed of the bootstrap (default: 42).
        #[arg(long, default_value_t = 42)]
        seed: u64,
    },
    /// Runs and scores a synthetic-truth bank (`eis_pipeline::bench`).
    Bench(eis_pipeline::bench::BenchArgs),
    /// Seed stability of scored banks (`eis_pipeline::bench::stability`).
    BenchStability(eis_pipeline::bench::stability::StabilityArgs),
    /// Runs quality control, Lin-KK and DRT only.
    Diagnose {
        /// Input file (CSV or instrument export).
        #[arg(long)]
        input: PathBuf,
        /// Optional output directory for the diagnostic report.
        #[arg(long)]
        output: Option<PathBuf>,
        /// Optional metadata sidecar JSON.
        #[arg(long)]
        metadata: Option<PathBuf>,
    },
    /// Watches a directory for new instrument exports and analyzes them.
    Watch {
        /// Directory with instrument exports.
        #[arg(long)]
        input_dir: PathBuf,
        /// Output directory for the per-file reports.
        #[arg(long)]
        output_dir: PathBuf,
        /// Optional trained model artifact.
        #[arg(long)]
        model: Option<PathBuf>,
        /// Execution mode.
        #[arg(long, value_enum, default_value_t = Mode::Full)]
        mode: Mode,
        /// Record the decision trace of every analyzed file.
        #[arg(long, default_value_t = false)]
        trace: bool,
        /// Artifact set to write for every file.
        #[arg(long, value_enum, default_value_t = ArtifactMode::Full)]
        artifacts: ArtifactMode,
        /// Analyze the files present once and exit.
        #[arg(long, default_value_t = false)]
        once: bool,
        /// Seconds between scans when not in `--once` mode.
        #[arg(long, default_value_t = 10)]
        interval_seconds: u64,
    },
}
