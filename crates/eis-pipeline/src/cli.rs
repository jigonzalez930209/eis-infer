//! Command-line argument definitions for the `eis` binary.

mod options;

pub(crate) use options::{
    AccuracyPartsArg, ArtifactMode, DrtMethodArg, EffectiveSampleArg, ErrorModelArg, Mode,
    SeedPanelArg, SplitSchemeArg, StartStrategyArg, WeightingArg,
};

use clap::{Parser, Subcommand};
use std::path::PathBuf;

#[derive(Parser)]
pub(crate) struct Cli {
    #[command(subcommand)]
    pub(crate) command: Cmd,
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
        /// Reference-standard fixture JSON written by `eis calibrate-standard`.
        #[arg(long)]
        calibration: Option<PathBuf>,
        /// Require a calibration fixture. Without one, the run returns the
        /// top-5 but the model-set state is `CalibrationNotIdentifiable`.
        #[arg(long, default_value_t = false)]
        require_calibration: bool,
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
        /// refit (default: 1, the explicit starts only). Exposed for the seed-stability experiments.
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
        /// Independent search passes whose pools are merged, each model
        /// keeping its best fit over the passes (default: 1).
        #[arg(long)]
        search_passes: Option<usize>,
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
        /// Do not propose the constant-phase inductance `La` in the
        /// neighbourhood (reproduces the library without it).
        #[arg(long, default_value_t = false)]
        no_anomalous_inductor: bool,
        /// Do not propose the ideal-capacitor networks beside their CPE forms
        /// (reproduces the released engine's library).
        #[arg(long, default_value_t = false)]
        no_ideal_variants: bool,
        /// Declared relative accuracy of the measurement (fraction of |Z|)
        /// entered in the ranking's error model; 0 keeps the noise-only model.
        #[arg(long)]
        accuracy_floor: Option<f64>,
        /// Disable the nesting repair (no model may fit worse than a model it
        /// contains).
        #[arg(long, default_value_t = false)]
        no_nesting_repair: bool,
        /// Select at instrument accuracy: on a measured spectrum far cleaner
        /// than the instrument's relative accuracy (fraction of |Z|),
        /// structure that changes the impedance by less is not attributed to
        /// the cell. On by default at 0.003 (a declaration about measured
        /// data: use `--instrument-accuracy=0` for model-generated spectra); a
        /// value is given as `--instrument-accuracy=0.002`.
        #[arg(long, num_args = 0..=1, require_equals = true, default_missing_value = "0.003")]
        instrument_accuracy: Option<f64>,
        /// Ablation of the instrument-accuracy mode: run only its selection
        /// rule or only its reserved ideal candidate (default: both).
        #[arg(long, value_enum)]
        accuracy_parts: Option<AccuracyPartsArg>,
        /// Apply the declared-accuracy parsimony to every certified candidate,
        /// not only to the submodels of the AICc winner.
        #[arg(long, default_value_t = false)]
        accuracy_all_candidates: bool,
        /// When the information criteria count only the effective sample
        /// size estimated from the serial correlation of the Lin-KK residuals
        /// (default: always).
        #[arg(long, value_enum)]
        effective_sample: Option<EffectiveSampleArg>,
        /// Error model of the fits and the information criteria, from the
        /// Lin-KK error profile (default: proportional). Experimental.
        #[arg(long, value_enum)]
        error_model: Option<ErrorModelArg>,
        /// Lower bound of the effective sample fraction (default: 0.2).
        #[arg(long)]
        effective_fraction_floor: Option<f64>,
        /// AICc small-sample correction on the effective sample size instead
        /// of the nominal one (default: nominal, the QAICc of Burnham and
        /// Anderson). Reproduces the engine before QAICc became the default.
        #[arg(long, default_value_t = false)]
        effective_small_sample: bool,
        /// Multiply the profile-likelihood identifiability threshold by the
        /// overdispersion factor ĉ of the ranking (post hoc analysis; off by
        /// default, which reproduces the published results).
        #[arg(long, default_value_t = false)]
        profile_overdispersion: bool,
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
    /// Fits a series-L/shunt-C/complex-gain fixture to a known resistor
    /// measured in the same session and de-embeds a sample.
    ///
    /// This is the identifiable calibration route: the standard fixes the
    /// frequency-dependent fixture, so `g`, `L` and `C` are not confounded with
    /// the sample's circuit parameters.
    CalibrateStandard {
        /// Sample spectrum to de-embed.
        #[arg(long)]
        input: PathBuf,
        /// Output directory for `fixture.json`, `fixture.md` and
        /// `calibrated.csv`.
        #[arg(long)]
        output: PathBuf,
        /// Spectra of precision resistors measured with the same setup. Repeat
        /// the flag for several standards; pair each with one `--standard-ohm`.
        #[arg(long, num_args = 1.., action = clap::ArgAction::Append)]
        standard: Vec<PathBuf>,
        /// Resistance of each standard in ohm, in the same order as
        /// `--standard`. Repeat the flag for several standards.
        #[arg(long, num_args = 1.., action = clap::ArgAction::Append)]
        standard_ohm: Vec<f64>,
    },
    /// Estimates a piecewise-constant complex gain from a reference circuit.
    ///
    /// The command is a calibration tool: it fits the reference circuit,
    /// estimates the gain from the fit residuals, and writes the gain report
    /// and a calibrated copy of the spectrum. It does not modify the default
    /// analysis path.
    Calibrate {
        /// Input file (CSV or instrument export).
        #[arg(long)]
        input: PathBuf,
        /// Output directory for `calibration.json`, `calibration.md` and
        /// `calibrated.csv`.
        #[arg(long)]
        output: PathBuf,
        /// Circuit code used as the calibration reference, for example
        /// `R0-p(R1,CPE1)`.
        #[arg(long)]
        reference: String,
        /// Maximum number of constant-gain segments (default: 1).
        #[arg(long, default_value_t = 1)]
        max_segments: usize,
        /// Penalty per additional segment; default is the BIC `2 ln(n)`.
        #[arg(long)]
        segment_penalty: Option<f64>,
        /// Huber threshold on the relative residual (default: 0.05). Set 0 to
        /// use plain least squares.
        #[arg(long, default_value_t = 0.05)]
        huber_delta: f64,
        /// Hard rejection threshold for gross outliers (default: none).
        #[arg(long)]
        reject_above: Option<f64>,
        /// Optimiser seed (default: 42).
        #[arg(long, default_value_t = 42)]
        seed: u64,
        /// Execution mode (default: full).
        #[arg(long, value_enum, default_value_t = Mode::Full)]
        mode: Mode,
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
    /// Recomputes the stored model-set decision under alternate thresholds.
    ///
    /// The command is offline: it deserialises one `report.json`, rebuilds the
    /// one-seed aggregate from the stored ranking and reruns only the
    /// descriptive decision. It never refits, reranks or touches the default
    /// production path.
    Reclassify {
        /// Stored `report.json`.
        #[arg(long)]
        input: PathBuf,
        /// Output JSON file; stdout when omitted.
        #[arg(long)]
        output: Option<PathBuf>,
        /// ΔAICc window of the support set (default: 8, the production value).
        #[arg(long, default_value_t = 8.0)]
        support_window: f64,
        /// Absolute relative-RMSE limit of the library-insufficiency gate.
        /// When omitted, the effective limit stored in the report is reused.
        /// A noise-free spectrum used 1e-8; the contract report does not carry
        /// that flag, so pass `--fit-limit 1e-8` for it.
        #[arg(long)]
        fit_limit: Option<f64>,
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
