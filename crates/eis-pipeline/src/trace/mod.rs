//! Decision trace of one spectrum: every stage, the alternatives it
//! considered and the evidence behind the choice.
//!
//! The trace is built after the analysis from the report and the candidate
//! fits, so it does not duplicate any computation. It is meant for two uses:
//! a human reading `trace.json` (or the Markdown section) to understand why
//! the engine answered what it answered, and a program consuming the
//! candidate table and the hints to prioritise the next measurement.
//!
//! The trace is deterministic for a given spectrum and configuration.

use crate::candidates::Candidate;
use crate::config::AnalysisMode;
use crate::hints::HintReport;
use crate::report::AnalysisReport;
use eis_core::ingest::ImportedSpectrum;
use eis_fit::fitting::FitResult;
use serde::{Deserialize, Serialize};

mod candidates;
mod outcome;
mod stages;

use candidates::candidate_table;
use outcome::{
    decision_stage, design_stage, ml_stage, ranking_stage, reference_stage, uncertainty_stage,
};
use stages::{candidates_stage, drt_stage, fitting_stage, ingest_stage, kk_stage, quality_stage};

/// One key/value evidence item of a decision.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TraceEvidence {
    pub key: String,
    pub value: String,
}

/// A choice taken at one stage, with the alternatives and the evidence.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TraceDecision {
    /// What was decided (a stable, short label).
    pub choice: String,
    /// The rule or measurement that decided it.
    pub reason: String,
    /// The options that were available but not chosen.
    pub alternatives: Vec<String>,
    /// Numeric or textual evidence supporting the choice.
    pub evidence: Vec<TraceEvidence>,
}

/// One stage of the analysis.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TraceStage {
    /// Stable stage identifier.
    pub stage: String,
    /// `ok`, `warning`, `rejected` or `skipped`.
    pub status: String,
    /// One-line description of what happened.
    pub summary: String,
    /// The decisions taken at this stage, in execution order.
    pub decisions: Vec<TraceDecision>,
}

/// One candidate as it travelled through generation, fitting and ranking.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct TraceCandidate {
    pub name: String,
    pub circuit: String,
    /// Source tiers of the candidate (`heuristic`, `drt`, `literature`,
    /// `structural`, `ml`).
    pub sources: Vec<String>,
    /// 1-based position in the ranking; `None` when the fit failed or the
    /// candidate was collapsed into an equivalent spelling.
    pub rank: Option<usize>,
    pub aicc: Option<f64>,
    pub delta_aicc: Option<f64>,
    pub weight: Option<f64>,
    pub relative_rmse: Option<f64>,
    pub parameters: Option<usize>,
    pub converged: Option<bool>,
    pub stalled: Option<bool>,
    pub identifiable: Option<bool>,
    /// Why the ranking excluded it (`did not converge`, `non-identifiable`,
    /// ...); `None` when it remains a valid candidate.
    pub discarded: Option<String>,
    /// The surviving spelling of the same network when the equivalence
    /// collapse removed this candidate.
    pub collapsed_into: Option<String>,
    /// Parameters pinned at a bound.
    pub at_bound: Vec<String>,
    /// Parameters correlated above the threshold.
    pub correlated: Vec<String>,
}

/// Complete decision trace of one spectrum.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Trace {
    pub run_id: String,
    pub file_name: String,
    pub mode: AnalysisMode,
    pub stages: Vec<TraceStage>,
    /// Every generated candidate with its fitting and ranking outcome.
    pub candidates: Vec<TraceCandidate>,
    /// The researcher hints derived from the same run.
    pub hints: HintReport,
}

impl Trace {
    /// Builds the trace of one analysed spectrum.
    ///
    /// `candidates` is the generated pool and `fits` is index-aligned with
    /// it (`None` marks a failed fit). The function is pure: it reads the
    /// report and the candidate vectors and never re-runs a fit.
    pub fn build(
        report: &AnalysisReport,
        imported: &ImportedSpectrum,
        candidates: &[Candidate],
        fits: &[Option<FitResult>],
        mode: AnalysisMode,
    ) -> Self {
        let table = candidate_table(report, candidates, fits);
        let stages = vec![
            ingest_stage(report, imported),
            quality_stage(report),
            kk_stage(report),
            drt_stage(report),
            candidates_stage(report),
            fitting_stage(
                report,
                candidates.len(),
                fits.iter().filter(|fit| fit.is_some()).count(),
            ),
            ranking_stage(report, &table),
            decision_stage(report),
            design_stage(report),
            reference_stage(report),
            uncertainty_stage(report),
            ml_stage(report),
        ]
        .into_iter()
        .flatten()
        .collect();
        Self {
            run_id: report.run_id.clone(),
            file_name: report.input.file_name.clone(),
            mode,
            stages,
            candidates: table,
            hints: report.hints.clone(),
        }
    }
}

pub(super) fn evidence(key: &str, value: impl ToString) -> TraceEvidence {
    TraceEvidence {
        key: key.to_string(),
        value: value.to_string(),
    }
}

pub(super) fn decision(
    choice: impl Into<String>,
    reason: impl Into<String>,
    alternatives: Vec<String>,
    evidence: Vec<TraceEvidence>,
) -> TraceDecision {
    TraceDecision {
        choice: choice.into(),
        reason: reason.into(),
        alternatives,
        evidence,
    }
}

pub(super) fn stage(
    stage: &str,
    status: &str,
    summary: impl Into<String>,
    decisions: Vec<TraceDecision>,
) -> TraceStage {
    TraceStage {
        stage: stage.to_string(),
        status: status.to_string(),
        summary: summary.into(),
        decisions,
    }
}
