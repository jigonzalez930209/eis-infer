//! Value types of the `eis` command-line options and their conversions to the
//! engine types.

use clap::ValueEnum;
use eis_core::split::SplitScheme;
use eis_fit::drt::DrtMethod;
use eis_fit::fitting::StartStrategy;
use eis_fit::Weighting;
use eis_pipeline::{AnalysisMode, ArtifactLevel, SeedPanel};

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
pub(crate) enum ErrorModelArg {
    /// Errors proportional to |Z|, one unknown scale per model.
    Proportional,
    /// Lin-KK stochastic error shape over frequency, unknown scale.
    KkShape,
    /// Lin-KK stochastic error over frequency as the known deviation.
    KkKnown,
    /// Global Lin-KK stochastic error as the known deviation.
    KkKnownGlobal,
}

impl From<ErrorModelArg> for eis_pipeline::config::ErrorModel {
    fn from(value: ErrorModelArg) -> Self {
        match value {
            ErrorModelArg::Proportional => Self::Proportional,
            ErrorModelArg::KkShape => Self::KkShape,
            ErrorModelArg::KkKnown => Self::KkKnown,
            ErrorModelArg::KkKnownGlobal => Self::KkKnownGlobal,
        }
    }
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
