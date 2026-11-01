//! End-to-end EIS analysis pipeline: ingestion, quality control, Lin-KK, DRT,
//! ML proposals, circuit fitting, ranking and abstention.
#![forbid(unsafe_code)]

pub mod artifacts;
pub mod bench;
pub mod candidates;
pub mod config;
pub mod connector;
pub mod hints;
pub mod multiseed;
pub mod pipeline;
pub mod report;
pub mod topology;
pub mod trace;

pub use artifacts::{max_deviation, write_artifacts};
pub use candidates::{generate_candidates, Candidate, CandidateOptions};
pub use config::{AnalysisConfig, AnalysisMode, ArtifactLevel, RunManifest, SplitConfig};
pub use connector::{DirectorySource, SpectrumSource};
pub use hints::{Hint, HintReport, HintSeverity};
pub use multiseed::{
    consensus_from_evidence, run_multiseed, ConsensusDecision, ConsensusModel, MultiseedConsensus,
    MultiseedReport, SeedFailure, SeedPanel, CRITICAL_SEEDS, PROTOCOL, STANDARD_SEEDS,
};
pub use pipeline::{analyze, analyze_path, load_imported};
pub use report::model::{
    CandidateDefinition, DecisionResult, FitAttempt, FittedCandidate, RankingResult, ResultSchema,
    StabilitySummary, StageChange, TerminationReason, TypedError,
};
pub use report::{AnalysisReport, ModelPredictionMetrics, SplitEvidence};
pub use topology::{topology_bootstrap_from_report, TopologyBootstrapOptions};
pub use trace::{Trace, TraceCandidate, TraceDecision, TraceEvidence, TraceStage};
