//! Native analysis-layer Top-5 contracts.
//!
//! The single-run contract (`RankedModel`, `TopKModels`, `raw_top5`,
//! `policy_top5`) lives in the parent module. This module aggregates stored
//! runs across seeds and adds the instrumentation that the campaign scripts
//! previously computed in Python. It never refits, reranks or changes the
//! production decision path.

mod aggregate;
mod calibration;
mod confidence;
mod decision;
mod envelope;
mod external;
mod fallback;
mod features;
mod fingerprint;
mod io;
mod metrics;
mod stability;
mod transition;

pub use aggregate::{
    aggregate_reports, AggregatedModel, AggregatedTop5, SeedTransition, Top5PredictiveSummary,
};
pub use calibration::{ConformalCalibration, IntervalMetrics, PredictionInterval};
pub use confidence::{ConfidenceCriteria, ConfidenceMember, ConfidenceSet};
pub use decision::{
    CompetitionConditions, DecisionCriteria, DecisionState, ModelSetDecision, SUPPORT_WINDOW,
};
pub use envelope::{PredictionPoint, PredictionSample, PredictionSeries, Top5PredictionEnvelope};
pub use external::Top5ExternalComparison;
pub use fallback::reconstruct_top5_from_ranking;
pub use features::{FeatureConsensusEntry, Top5FeatureConsensus};
pub use fingerprint::CandidateSetFingerprint;
pub use io::{
    load_reports, LoadedReport, LoadedReports, SkippedReport, SpectrumModelSet, Top5AnalysisReport,
};
pub use metrics::PredictionMetrics;
pub use stability::Top5StabilitySummary;
pub use transition::{classify_transition, TransitionCause, WinnerChain, WinnerTransition};

use super::{ResultSchema, TopKModels};
use serde::{Deserialize, Serialize};
use std::collections::BTreeMap;

/// Evidence of one seed used by the aggregate.
///
/// `raw_top5` is the statistical view before any policy; `policy_top5` is the
/// selected-first view. Both are preserved so the aggregate never rewrites the
/// raw ranking.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SeedEvidence {
    /// Root seed of the run, when the report recorded it.
    pub seed: Option<u64>,
    /// Statistical Top-K before policy.
    pub raw_top5: TopKModels,
    /// Top-K after the selection policy.
    pub policy_top5: TopKModels,
    /// Winners at every ranking stage.
    pub winner_chain: WinnerChain,
    /// Candidate-set hashes and counts.
    pub fingerprint: CandidateSetFingerprint,
    /// Canonical signatures of the certified models in the raw Top-K.
    pub certified_top5: Vec<String>,
    /// Approximate number of multistart basins, when the report preserved it.
    pub approximate_basins: Option<usize>,
    /// Held-out prediction metrics keyed by canonical signature.
    ///
    /// Populated only when the run stored a frequency split and the per-model
    /// metrics could be attributed to a stored Top-K model. Empty otherwise.
    #[serde(default)]
    pub prediction: BTreeMap<String, PredictionMetrics>,
}

impl SeedEvidence {
    /// Extracts the aggregation evidence from a stored the result contract report.
    ///
    /// The function only reads fields already present in `report.json`; it
    /// does not rerun the fit and does not require the legacy report. Reports
    /// written before the Top-5 contract are reconstructed from
    /// `ranking.entries` without refitting.
    pub fn from_report(report: &ResultSchema) -> Self {
        let selected = report
            .decision
            .selected_circuit
            .as_deref()
            .or(report.decision.selected.as_deref());
        let (raw_top5, policy_top5) = if report.ranking.raw_top5.models.is_empty() {
            reconstruct_top5_from_ranking(&report.ranking, selected, 5)
        } else if report.ranking.policy_top5.models.is_empty() && selected.is_some() {
            let (_, policy) = reconstruct_top5_from_ranking(&report.ranking, selected, 5);
            (report.ranking.raw_top5.clone(), policy)
        } else {
            (
                report.ranking.raw_top5.clone(),
                report.ranking.policy_top5.clone(),
            )
        };
        let certified_top5 = raw_top5
            .models
            .iter()
            .filter(|model| model.certified)
            .map(|model| model.canonical.clone())
            .collect();
        let prediction = prediction_by_canonical(&raw_top5, &policy_top5, report.split.as_ref());
        Self {
            seed: report.seed,
            raw_top5,
            policy_top5,
            winner_chain: WinnerChain::from_ranking(&report.ranking),
            fingerprint: CandidateSetFingerprint::from_report(report),
            certified_top5,
            approximate_basins: report.multistarts.approximate_basins,
            prediction,
        }
    }
}

/// Attributes the stored held-out metrics to canonical signatures.
///
/// New reports carry the signature in each metric row. Older reports only
/// carry the candidate name, which is resolved against the stored raw and
/// policy Top-K; an unresolvable row is dropped rather than guessed.
fn prediction_by_canonical(
    raw: &TopKModels,
    policy: &TopKModels,
    split: Option<&crate::report::SplitEvidence>,
) -> BTreeMap<String, PredictionMetrics> {
    let Some(split) = split else {
        return BTreeMap::new();
    };
    let mut names: BTreeMap<&str, &str> = BTreeMap::new();
    for model in raw.models.iter().chain(policy.models.iter()) {
        names.entry(model.name.as_str()).or_insert(&model.canonical);
    }
    let mut metrics: BTreeMap<String, PredictionMetrics> = BTreeMap::new();
    for entry in &split.top5_metrics {
        let canonical = entry
            .canonical
            .as_deref()
            .filter(|value| !value.is_empty())
            .or_else(|| names.get(entry.model.as_str()).copied());
        if let Some(canonical) = canonical {
            metrics
                .entry(canonical.to_string())
                .or_insert_with(|| entry.metrics.clone());
        }
    }
    metrics
}

#[cfg(test)]
mod tests;
