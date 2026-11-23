//! Physical analysis of EIS spectra: Lin-KK consistency validation, DRT,
//! equivalent-circuit fitting, model statistics and abstention.
#![forbid(unsafe_code)]

pub mod calibration;
pub mod covariance;
pub mod decision;
pub mod drt;
pub mod fitting;
pub mod fixture;
pub mod kk;
pub mod linalg;
pub mod quality;
pub mod rng_policy;
pub mod stats;
pub mod uncertainty;
pub mod weighting;

pub use calibration::{
    calibrate, estimate_gain, gain_rss, median_gain, CalibrationConfig, CalibrationPoint,
    ComplexGain, GainCalibration, GainSegment,
};
pub use covariance::{
    covariance_from_fit, impedance_covariance, is_positive_semidefinite, ImpedanceCovariance,
};
pub use decision::{active_frequencies, decide, Decision, DecisionConfig, DecisionStatus};
pub use drt::{drt, DrtConfig, DrtPeak, DrtReport};
pub use fitting::{
    certify_fit, fit_circuit, BasinClustering, BasinSummary, BasinThresholdCount,
    CertificationConfig, CertificationStatus, FitCertification, FitConfig, FitDiagnostics,
    FitResult, ParameterEstimate, ResidualPoint, RobustLoss, StartSummary,
};
pub use fixture::{fit_fixture, FixtureModel, FixturePoint};
pub use kk::{lin_kk, KkConfig, KkPoint, KkReport};
pub use quality::{
    apply_parameter_ratio, assess, assess_imported, assess_train_sufficiency, QualityConfig,
    QualityReport, TrainSufficiencyConfig, TrainSufficiencyReport, TrainSufficiencyState,
};
pub use rng_policy::{derive_seed, start_seed, SeedPolicy, CONFIRMATION_SEEDS, CRITICAL_SEEDS};
pub use stats::{rank_candidates, Candidate, ModelStatistics, RankedCandidate};
pub use uncertainty::{
    analyze_uncertainty, BootstrapReport, ParameterDistribution, ProfileReport, SensitivityReport,
    StabilityReport, UncertaintyConfig, UncertaintyReport,
};
pub use weighting::Weighting;
