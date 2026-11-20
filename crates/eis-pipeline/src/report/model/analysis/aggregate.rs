//! Native aggregation of the Top-K across seeds.

use super::features::Top5FeatureConsensus;
use super::stability::{fraction, mean, median, stability_summary, Top5StabilitySummary};
use super::transition::{classify_transition, TransitionCause};
use super::SeedEvidence;
use crate::report::model::{RankedModel, ResultSchema};
use serde::{Deserialize, Serialize};
use std::collections::{BTreeMap, BTreeSet};

/// One canonical model aggregated across seeds.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct AggregatedModel {
    pub canonical: String,
    /// Structural class from the result contract.
    pub class: String,
    /// Most frequent circuit spelling among the seeds.
    pub circuit: String,
    /// Number of seeds whose raw Top-K contains the model.
    pub seed_count: usize,
    /// `seed_count / runs`.
    pub frequency: f64,
    /// Number of seeds where the model is the raw top-1.
    pub top1_count: usize,
    /// Number of seeds where the model is in the raw top-3.
    pub top3_count: usize,
    /// Number of seeds where the model is the policy top-1.
    pub policy_top1_count: usize,
    /// Number of seeds whose policy Top-K contains the model.
    pub policy_seed_count: usize,
    /// `policy_seed_count / runs`.
    pub policy_frequency: f64,
    /// Number of seeds where the model is certified.
    pub certified_count: usize,
    /// Number of seeds where the model is locally identifiable.
    pub identifiable_count: usize,
    /// Number of seeds where the model is not identifiable only through
    /// parameters on their box bounds (a boundary solution).
    #[serde(default)]
    pub boundary_count: usize,
    /// Mean raw rank; `None` when the model only appears in the policy view.
    pub mean_rank_raw: Option<f64>,
    /// Median raw rank; `None` when the model only appears in the policy view.
    pub median_rank_raw: Option<f64>,
    /// Mean AICc over the seeds where it is finite.
    pub mean_aicc: Option<f64>,
    /// Best (lowest) AICc observed across the seeds.
    pub best_aicc: Option<f64>,
    /// Median AICc across the seeds.
    pub median_aicc: Option<f64>,
    /// Union of the candidate source tiers that proposed the model.
    pub sources: Vec<String>,
    pub parameters: usize,
    pub diffusion_elements: usize,
    pub inductance_elements: usize,
    pub cpe_elements: usize,
    /// Seeds whose held-out split evaluated this model.
    #[serde(default)]
    pub prediction_runs: usize,
    /// Mean relative RMSE on the held-out frequencies across seeds.
    #[serde(default)]
    pub mean_prediction_rmse: Option<f64>,
    /// Median relative RMSE on the held-out frequencies across seeds.
    #[serde(default)]
    pub median_prediction_rmse: Option<f64>,
    /// Lowest relative RMSE observed across seeds.
    #[serde(default)]
    pub best_prediction_rmse: Option<f64>,
    /// Highest relative RMSE observed across seeds.
    #[serde(default)]
    pub worst_prediction_rmse: Option<f64>,
    /// Best in-sample relative RMSE across the seeds where the model appears.
    ///
    /// This is the fit residual of the stored ranking, not the held-out
    /// prediction error.
    #[serde(default)]
    pub best_fit_relative_rmse: Option<f64>,
    /// Median in-sample relative RMSE across the seeds where the model appears.
    #[serde(default)]
    pub median_fit_relative_rmse: Option<f64>,
    /// Median across the seeds of the largest relative standard error among
    /// the model's parameters.
    #[serde(default)]
    pub median_worst_relative_error: Option<f64>,
}

/// One classified transition between consecutive seed runs.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct SeedTransition {
    pub from_seed: Option<u64>,
    pub to_seed: Option<u64>,
    pub cause: TransitionCause,
}

/// Predictive performance of the aggregated models on held-out frequencies.
#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
pub struct Top5PredictiveSummary {
    /// Runs that stored usable per-model metrics.
    pub runs: usize,
    /// Models with at least one held-out metric.
    pub models: usize,
    /// Lowest model mean relative RMSE.
    pub best_mean_relative_rmse: Option<f64>,
    /// Median model mean relative RMSE.
    pub median_mean_relative_rmse: Option<f64>,
    /// Highest model mean relative RMSE.
    pub worst_mean_relative_rmse: Option<f64>,
    /// `worst - best` across the model means; the prediction spread.
    pub spread: Option<f64>,
}

/// Aggregated Top-K evidence of one spectrum across seeds.
///
/// `models` is the **union** of the raw and policy Top-K views; it can contain
/// more than `k` entries. A model that only appears in the policy view has
/// `seed_count = 0` and a positive `policy_seed_count`.
#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct AggregatedTop5 {
    pub spectrum_id: String,
    pub dataset_hash: String,
    pub k: usize,
    /// Runs aggregated after deduplicating repeated reports of one seed.
    pub seeds: usize,
    /// Reports ignored because their seed was already present.
    pub duplicate_runs: usize,
    pub models: Vec<AggregatedModel>,
    pub stability: Top5StabilitySummary,
    pub feature_consensus: Top5FeatureConsensus,
    pub transitions: Vec<SeedTransition>,
    /// Held-out prediction summary of the raw Top-K models.
    #[serde(default)]
    pub prediction: Top5PredictiveSummary,
    /// Canonical signatures on the Pareto frontier of seed frequency,
    /// held-out error and parameter count, in aggregate order.
    ///
    /// Only models with at least one held-out metric participate; an empty
    /// list means that no run stored a split.
    #[serde(default)]
    pub pareto_front: Vec<String>,
}

impl AggregatedTop5 {
    /// Aggregates seed evidence for one spectrum.
    ///
    /// The function never refits. The raw and policy Top-K views are read as
    /// stored; the aggregate is sorted by raw frequency, then policy
    /// frequency, then mean raw rank and finally canonical signature. It also
    /// merges the per-model held-out metrics and computes the Pareto frontier
    /// of seed frequency, held-out error and parameter count.
    pub fn from_evidence(
        spectrum_id: impl Into<String>,
        dataset_hash: impl Into<String>,
        evidence: &[SeedEvidence],
        k: usize,
    ) -> Self {
        let k = k.max(1);
        let mut ordered = evidence.iter().collect::<Vec<_>>();
        ordered.sort_by(|left, right| {
            left.seed
                .unwrap_or(u64::MAX)
                .cmp(&right.seed.unwrap_or(u64::MAX))
                .then_with(|| left.fingerprint.raw_hash.cmp(&right.fingerprint.raw_hash))
        });
        let loaded = ordered.len();
        // A campaign can copy a run into more than one seed directory. Count
        // each seed once; a missing seed cannot be deduplicated safely.
        ordered.dedup_by(|left, right| left.seed.is_some() && left.seed == right.seed);
        let duplicate_runs = loaded - ordered.len();
        let runs = ordered.len();
        let mut accumulators: BTreeMap<String, Accumulator> = BTreeMap::new();
        for seed in &ordered {
            let mut raw_seen = BTreeSet::new();
            for model in seed.raw_top5.models.iter().take(k) {
                if !raw_seen.insert(model.canonical.clone()) {
                    continue;
                }
                accumulators
                    .entry(model.canonical.clone())
                    .or_insert_with(|| Accumulator::new(model))
                    .record_raw(model);
            }
            let mut policy_seen = BTreeSet::new();
            for model in seed.policy_top5.models.iter().take(k) {
                if !policy_seen.insert(model.canonical.clone()) {
                    continue;
                }
                accumulators
                    .entry(model.canonical.clone())
                    .or_insert_with(|| Accumulator::new(model))
                    .record_policy(model);
            }
            // One held-out metric per canonical model per run; the metric does
            // not depend on whether the model entered the raw or policy view.
            for (canonical, metrics) in &seed.prediction {
                if let Some(accumulator) = accumulators.get_mut(canonical) {
                    accumulator.record_prediction(metrics.relative_rmse);
                }
            }
        }
        let mut models = accumulators
            .into_values()
            .map(|accumulator| accumulator.finish(runs))
            .collect::<Vec<_>>();
        models.sort_by(|left, right| {
            right
                .frequency
                .total_cmp(&left.frequency)
                .then_with(|| right.policy_frequency.total_cmp(&left.policy_frequency))
                .then_with(|| {
                    left.mean_rank_raw
                        .unwrap_or(f64::INFINITY)
                        .total_cmp(&right.mean_rank_raw.unwrap_or(f64::INFINITY))
                })
                .then_with(|| left.canonical.cmp(&right.canonical))
        });
        let runs_with_prediction = ordered
            .iter()
            .filter(|seed| !seed.prediction.is_empty())
            .count();
        let prediction = predictive_summary(&models, runs_with_prediction);
        let pareto_front = pareto_frontier(&models);
        let transitions = ordered
            .windows(2)
            .map(|pair| SeedTransition {
                from_seed: pair[0].seed,
                to_seed: pair[1].seed,
                cause: classify_transition(pair[0], pair[1]),
            })
            .collect::<Vec<_>>();
        let stability = stability_summary(&ordered, &models, &transitions);
        let feature_consensus = Top5FeatureConsensus::from_seed_refs(&ordered, k);
        Self {
            spectrum_id: spectrum_id.into(),
            dataset_hash: dataset_hash.into(),
            k,
            seeds: runs,
            duplicate_runs,
            models,
            stability,
            feature_consensus,
            transitions,
            prediction,
            pareto_front,
        }
    }
}

/// Groups stored the result contract reports by spectrum and aggregates each group.
///
/// The group key is `(spectrum_id, dataset_hash)`; an empty `spectrum_id`
/// falls back to the run identifier. The output is sorted by key.
pub fn aggregate_reports(reports: &[ResultSchema], k: usize) -> Vec<AggregatedTop5> {
    let mut groups: BTreeMap<(String, String), Vec<SeedEvidence>> = BTreeMap::new();
    for report in reports {
        let spectrum_id = if report.spectrum_id.is_empty() {
            report.run_id.clone()
        } else {
            report.spectrum_id.clone()
        };
        groups
            .entry((spectrum_id, report.dataset_hash.clone()))
            .or_default()
            .push(SeedEvidence::from_report(report));
    }
    groups
        .into_iter()
        .map(|((spectrum_id, dataset_hash), evidence)| {
            AggregatedTop5::from_evidence(spectrum_id, dataset_hash, &evidence, k)
        })
        .collect()
}

struct Accumulator {
    canonical: String,
    class: String,
    parameters: usize,
    diffusion_elements: usize,
    inductance_elements: usize,
    cpe_elements: usize,
    spellings: BTreeMap<String, usize>,
    ranks: Vec<f64>,
    aicc: Vec<f64>,
    prediction: Vec<f64>,
    fit_rmse: Vec<f64>,
    worst_relative_error: Vec<f64>,
    sources: BTreeSet<String>,
    seed_count: usize,
    top1_count: usize,
    top3_count: usize,
    policy_top1_count: usize,
    policy_seed_count: usize,
    certified_count: usize,
    identifiable_count: usize,
    boundary_count: usize,
}

impl Accumulator {
    fn new(model: &RankedModel) -> Self {
        Self {
            canonical: model.canonical.clone(),
            class: model.class.clone(),
            parameters: model.parameters,
            diffusion_elements: model.diffusion_elements,
            inductance_elements: model.inductance_elements,
            cpe_elements: model.cpe_elements,
            spellings: BTreeMap::new(),
            ranks: Vec::new(),
            aicc: Vec::new(),
            prediction: Vec::new(),
            fit_rmse: Vec::new(),
            worst_relative_error: Vec::new(),
            sources: BTreeSet::new(),
            seed_count: 0,
            top1_count: 0,
            top3_count: 0,
            policy_top1_count: 0,
            policy_seed_count: 0,
            certified_count: 0,
            identifiable_count: 0,
            boundary_count: 0,
        }
    }

    fn record_raw(&mut self, model: &RankedModel) {
        self.seed_count += 1;
        self.top1_count += usize::from(model.rank_raw == 1);
        self.top3_count += usize::from(model.rank_raw <= 3);
        self.certified_count += usize::from(model.certified);
        self.identifiable_count += usize::from(model.identifiable);
        self.boundary_count += usize::from(model.boundary_only);
        self.ranks.push(model.rank_raw as f64);
        if let Some(aicc) = model.aicc.filter(|value| value.is_finite()) {
            self.aicc.push(aicc);
        }
        if let Some(relative_rmse) = model.relative_rmse.filter(|value| value.is_finite()) {
            self.fit_rmse.push(relative_rmse);
        }
        if let Some(error) = model.worst_relative_error.filter(|value| value.is_finite()) {
            self.worst_relative_error.push(error);
        }
        self.sources.extend(model.sources.iter().cloned());
        *self.spellings.entry(model.circuit.clone()).or_default() += 1;
    }

    fn record_policy(&mut self, model: &RankedModel) {
        self.policy_seed_count += 1;
        self.policy_top1_count += usize::from(model.rank_policy == 1);
        *self.spellings.entry(model.circuit.clone()).or_default() += 1;
        // A selection from outside the raw view (the instrument-accuracy
        // submodel, or a parsimony pick beyond the raw Top-K) has no raw
        // record in this seed: its fit evidence comes with the policy entry.
        // It still counts no raw seed, so it never competes as a raw model.
        if model.rank_raw == 0 {
            self.certified_count += usize::from(model.certified);
            self.identifiable_count += usize::from(model.identifiable);
            self.boundary_count += usize::from(model.boundary_only);
            if let Some(aicc) = model.aicc.filter(|value| value.is_finite()) {
                self.aicc.push(aicc);
            }
            if let Some(relative_rmse) = model.relative_rmse.filter(|value| value.is_finite()) {
                self.fit_rmse.push(relative_rmse);
            }
            if let Some(error) = model.worst_relative_error.filter(|value| value.is_finite()) {
                self.worst_relative_error.push(error);
            }
        }
    }

    fn record_prediction(&mut self, relative_rmse: f64) {
        if relative_rmse.is_finite() {
            self.prediction.push(relative_rmse);
        }
    }

    fn finish(self, runs: usize) -> AggregatedModel {
        let circuit = self
            .spellings
            .iter()
            .max_by(|left, right| left.1.cmp(right.1).then_with(|| right.0.cmp(left.0)))
            .map_or_else(|| self.canonical.clone(), |(circuit, _)| circuit.clone());
        let mean_rank_raw = mean(&self.ranks);
        let median_rank_raw = median(&self.ranks);
        AggregatedModel {
            canonical: self.canonical,
            class: self.class,
            circuit,
            seed_count: self.seed_count,
            frequency: fraction(self.seed_count, runs),
            top1_count: self.top1_count,
            top3_count: self.top3_count,
            policy_top1_count: self.policy_top1_count,
            policy_seed_count: self.policy_seed_count,
            policy_frequency: fraction(self.policy_seed_count, runs),
            certified_count: self.certified_count,
            identifiable_count: self.identifiable_count,
            boundary_count: self.boundary_count,
            mean_rank_raw,
            median_rank_raw,
            mean_aicc: mean(&self.aicc),
            best_aicc: self.aicc.iter().copied().reduce(f64::min),
            median_aicc: median(&self.aicc),
            sources: self.sources.into_iter().collect(),
            parameters: self.parameters,
            diffusion_elements: self.diffusion_elements,
            inductance_elements: self.inductance_elements,
            cpe_elements: self.cpe_elements,
            prediction_runs: self.prediction.len(),
            mean_prediction_rmse: mean(&self.prediction),
            median_prediction_rmse: median(&self.prediction),
            best_prediction_rmse: self.prediction.iter().copied().reduce(f64::min),
            worst_prediction_rmse: self.prediction.iter().copied().reduce(f64::max),
            best_fit_relative_rmse: self.fit_rmse.iter().copied().reduce(f64::min),
            median_fit_relative_rmse: median(&self.fit_rmse),
            median_worst_relative_error: median(&self.worst_relative_error),
        }
    }
}

/// Summarizes the held-out performance of the aggregated models.
fn predictive_summary(models: &[AggregatedModel], runs: usize) -> Top5PredictiveSummary {
    let values = models
        .iter()
        .filter_map(|model| model.mean_prediction_rmse)
        .collect::<Vec<_>>();
    let best = values.iter().copied().reduce(f64::min);
    let worst = values.iter().copied().reduce(f64::max);
    Top5PredictiveSummary {
        runs,
        models: values.len(),
        best_mean_relative_rmse: best,
        median_mean_relative_rmse: median(&values),
        worst_mean_relative_rmse: worst,
        spread: match (best, worst) {
            (Some(best), Some(worst)) => Some(worst - best),
            _ => None,
        },
    }
}

/// Canonical models that no other model dominates on frequency, held-out
/// error and parameter count.
fn pareto_frontier(models: &[AggregatedModel]) -> Vec<String> {
    let candidates = models
        .iter()
        .filter(|model| model.mean_prediction_rmse.is_some())
        .collect::<Vec<_>>();
    candidates
        .iter()
        .filter(|candidate| !candidates.iter().any(|other| dominates(other, candidate)))
        .map(|model| model.canonical.clone())
        .collect()
}

/// Strict Pareto dominance: at least as good in every dimension and strictly
/// better in one. Higher frequency is better; lower error and fewer
/// parameters are better.
fn dominates(left: &AggregatedModel, right: &AggregatedModel) -> bool {
    let (Some(left_rmse), Some(right_rmse)) =
        (left.mean_prediction_rmse, right.mean_prediction_rmse)
    else {
        return false;
    };
    let at_least_as_good = left.frequency >= right.frequency
        && left_rmse <= right_rmse
        && left.parameters <= right.parameters;
    let strictly_better = left.frequency > right.frequency
        || left_rmse < right_rmse
        || left.parameters < right.parameters;
    at_least_as_good && strictly_better
}
